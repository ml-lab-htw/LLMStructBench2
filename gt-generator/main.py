import os
from pathlib import Path
from dotenv import load_dotenv
from jinja2 import Environment, FileSystemLoader, DebugUndefined
import yaml
try:
    import tomllib  # Python 3.11+
except ModuleNotFoundError:
    import tomli as tomllib  # Python ≤ 3.10
import json
from utils.openAI_api import OpenAIAdapter as openApi

# The run name is set once for all pipeline stages, as RUN_NAME in the .env file of
# the project root (see .env.example).
load_dotenv(Path(__file__).resolve().parent.parent / ".env")
OUTPUT_RUN = os.getenv("RUN_NAME")

if __name__ == "__main__":

    if not OUTPUT_RUN:
        raise SystemExit("RUN_NAME is not set. Set it in the .env file of the project root (see .env.example).")

    # 0. Base-Jinja Template Laden
    env = Environment(
        loader=FileSystemLoader('./template'),
        undefined=DebugUndefined,
    )
    base_template = env.get_template('base.jinja')

    # 0. General Config laden (standart-Variabeln)
    with open("configurations/general.yaml", 'r') as f:
        general_variables = yaml.safe_load(f)

    base_prompt = base_template.render(general_variables)

    # Token cost tracking
    input_token_summ = 0
    output_token_summ = 0
    input_token_cost = 2.50
    output_token_cost = 15.0

    # 1. Scenarios definieren
    scenarios = [
        "borrowed_item_reminder",
        "employee_sickleave_request",
        "employee_summit_requests",
        "invoice_payment_request",
        "meeting_reschedule",
        "permissions_change",
        "shift_swap",
        "visitor_access_notification"
    ]

    # 2. Durch alle definierten scenarios loopen
    for scenario in scenarios:

        # 1. Base-Jinja kopieren
        scenario_template = env.from_string(base_prompt)

        print(f"\n{'=' * 50}")
        print(f"Generating GTs for scenario: {scenario}")
        print(f"{'=' * 50}\n")

        # 2. Config toml für spezifisches Szenario laden
        with open(f"configurations/use-case/{scenario}.toml", 'rb') as s:
            scenario_toml = tomllib.load(s)

        # 3. Load custom parameter template
        scenario_parameter_template = env.get_template(f"use-case/{scenario}.jinja")
        scenario_parameter_text = scenario_parameter_template.render(scenario_toml)

        with open(f"schemas/{scenario}.json", "r") as f:
            schema_scenario = json.load(f)

        # 4. Template zusammenbauen
        full_scenario_prompt = scenario_template.render(
            **scenario_toml,
            parameters_usecase_definition=scenario_parameter_text,
            json_schema = json.dumps(schema_scenario, indent=8)
        )

        # 5. OpenAI-Prompten
        response, (input_tokens, output_tokens) = openApi.completion(full_scenario_prompt, schema_scenario)
        input_token_summ += input_tokens
        output_token_summ += output_tokens

        gt_requests = response.get("requests", [])
        num_generated = len(gt_requests)

        print(json.dumps(gt_requests, indent=3))

        print(f"\n{'=' * 50}")
        print(f"✓ Generated {num_generated} GTs for scenario: {scenario}")
        print(f"{'=' * 50}\n\n")

        # Running cost estimation
        print(f"----------\nRunning cost estimation: \n")
        print(
            f"--- Input:\n ${input_token_cost:>8.2f} $ / M  x {input_token_summ:>8,} tokens = ${(input_token_cost / 1e6) * input_token_summ :.4f} $\n")
        print(
            f"--- Output:\n ${output_token_cost:>8.2f} $ / M  x {output_token_summ:>8,} tokens = ${(output_token_cost / 1e6) * output_token_summ :.4f} $\n")
        print(f"{'-' * 50}\n")

        # 6. Output abspeichern
        # Create subfolder with output run name
        output_dir = f"output/{scenario}/{OUTPUT_RUN}/"
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # build scenario_config with only keys used in the rendered parameter text
        scenario_config = {}
        for key, value in scenario_toml.items():
            # very simple heuristic: keep key if it appears in the rendered text
            # you can refine this if needed
            if str(key) in scenario_parameter_text:
                scenario_config[key] = value


        export_object_full = {
            "gt": gt_requests,
            "config": general_variables,
            "scenario_config": scenario_config,
        }

        # Save full file with all GT objects
        full_filename = "_full.json"
        full_path = os.path.join(output_dir, full_filename)

        with open(full_path, "w", encoding="utf-8") as outfile:
            json.dump(export_object_full, outfile, indent=2, ensure_ascii=False)

        # Create split files with max 5 GT objects each
        split_size = 5
        for i in range(0, len(gt_requests), split_size):
            chunk = gt_requests[i:i + split_size]
            split_index = (i // split_size) + 1
            split_filename = f"split_{split_index}.json"
            split_path = os.path.join(output_dir, split_filename)

            split_object = {
                "gt": chunk,
            }

            with open(split_path, "w", encoding="utf-8") as outfile:
                json.dump(split_object, outfile, indent=2, ensure_ascii=False)
