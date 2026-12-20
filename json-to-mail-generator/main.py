import os
import sys
from pathlib import Path
from dotenv import load_dotenv
from jinja2 import Environment, FileSystemLoader, DebugUndefined
try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib
import json
from utils.openAI_api import OpenAIAdapter as openApi
from utils.md_generator import MarkdownDatasetReport as MDGen

# The model returns its emails as JSON and sometimes writes a broken escape for a
# typographic character, for example \u0019 where \u2019 was meant. The JSON parser
# turns such an escape into a control character. The repair rules live with the
# cleaning step of the validation, which applies them to runs generated before this fix.
sys.path.append(str(Path(__file__).resolve().parent.parent / "validation" / "utils"))
from text_repair import repair_text, has_control_chars

# The run name is set once for all pipeline stages, as RUN_NAME in the .env file of
# the project root (see .env.example).
load_dotenv(Path(__file__).resolve().parent.parent / ".env")
OUTPUT_RUN = os.getenv("RUN_NAME")
INPUT_FOLDER = "output"

if __name__ == "__main__":

    # 0. Base-Jinja Templaten
    env = Environment(
        loader=FileSystemLoader('./template'),
        undefined=DebugUndefined,
    )
    base_template = env.get_template('base.jinja')

    # Run name from RUN_NAME; a command line argument overrides it for a single call
    run_name = sys.argv[1] if len(sys.argv) > 1 else OUTPUT_RUN
    if not run_name:
        raise SystemExit("RUN_NAME is not set. Set it in the .env file of the project root (see .env.example).")
    print(f"Processing with run name: {run_name}")

    # Base folder with GT\-exports from gt\-generator: ../gt-generator/outputs/*
    outputs_root = Path(f"../gt-generator/{INPUT_FOLDER}")

    input_token_summ = 0
    output_token_summ = 0

    input_token_cost = 2.50
    output_token_cost = 15.0

    # General config
    with open("config/general.json", 'r') as f:
        json_config_file = json.load(f)
        Tiers = json_config_file.get("tiers", [])

    for Tier in Tiers:
        tier_id = Tier.get("id")
        tier_name = Tier.get("name")
        tier_config = Tier.get("config")

        # Render base prompt template with tier config
        # New scenario template instance per file
        base_prompt = base_template.render(tier_config)
        print(f"\n\n=== Processing Tier: {tier_name} (ID: {tier_id}) ===\n")

        # Each subfolder is a scenario
        for scenario_dir in outputs_root.iterdir():
            if not scenario_dir.is_dir():
                continue

            scenario = scenario_dir.name

            print(f"Processing scenario: {scenario}")

            # Path to the run-specific folder
            run_dir = scenario_dir / run_name
            if not run_dir.exists():
                print(f"Run directory not found: {run_dir}, skipping scenario...")
                continue

            # Load config from _full.json
            full_json_path = run_dir / "_full.json"
            if not full_json_path.exists():
                print(f"Full config file not found: {full_json_path}, skipping scenario...")
                continue

            with full_json_path.open("r", encoding="utf-8") as f:
                full_json_data = json.load(f)
                general_config = full_json_data.get("config", {})
                scenario_config_from_full = full_json_data.get("scenario_config", {})

            # Get total GT count from _full.json for progress tracking
            total_gt_count = len(full_json_data.get("gt", []))

            # Initialize accumulator for all cases
            accumulated_cases = []
            scenario_config = {}
            output_dir = f"output/{run_name}/{scenario}/"
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)

            # Define intermediate file path (will be overwritten after each split)
            intermediate_filename = f"{tier_id}_intermediate.json"
            intermediate_path = os.path.join(output_dir, intermediate_filename)

            # Process all split files in the run folder
            split_files = sorted(run_dir.glob("split_*.json"))
            total_splits = len(split_files)
            processed_gt_count = 0

            for split_index, json_file in enumerate(split_files, 1):

                filename = json_file.name
                # Load GT\-array from split JSON file
                with json_file.open("r", encoding="utf-8") as f:
                    split_json = json.load(f)
                    scenario_gt = split_json.get("gt", [])

                # Track progress
                processed_gt_count += len(scenario_gt)

                # New scenario template instance per file
                scenario_template = env.from_string(base_prompt)

                # Scenario config
                toml_path = Path("config/use-case") / f"{scenario}.toml"
                if not toml_path.exists():
                    # Skip if no matching scenario config
                    print(f"No config found for {scenario} @ {toml_path}, skipping ...")
                    continue

                with toml_path.open("rb") as s:
                    scenario_toml = tomllib.load(s)

                # Scenario\-specific parameter template
                scenario_parameter_template = env.get_template(f"use-case/{scenario}.jinja")
                scenario_parameter_text = scenario_parameter_template.render(scenario_toml)

                # Build scenario_config with only keys used in the rendered parameter text
                scenario_config = {}
                for key, value in scenario_toml.items():
                    if str(key) in scenario_parameter_text:
                        scenario_config[key] = value

                # Build full mail\-generation prompt
                full_scenario_prompt = scenario_template.render(
                    **scenario_toml,
                    parameters_usecase_definition=scenario_parameter_text,
                    json_gt=json.dumps(scenario_gt, indent=6, ensure_ascii=False),
                )

                print(f"--- Scenario: {scenario}, split {split_index}/{total_splits} (GT: {processed_gt_count}/{total_gt_count}) ---")
                print(f"\n\nSending to OpenAI...")
                response, (input_tokens, output_tokens) = openApi.completion(full_scenario_prompt)

                output_token_summ += output_tokens
                input_token_summ += input_tokens
                result = response.get("cases", [])

                # Replace control characters from broken escapes by the intended characters
                for i, case in enumerate(result):
                    repaired, edits = repair_text(case.get("emailText", ""))
                    if edits:
                        case["emailText"] = repaired
                        print(f"[INFO] Case {i+1}: replaced {len(edits)} control character(s) from broken escapes")
                    if has_control_chars(repaired):
                        print(f"[WARNING] Case {i+1}: the email keeps a control character that no repair rule covers")

                # Accumulate cases
                accumulated_cases.extend(result)

                # Print result
                for i, case in enumerate(result):
                    print("-----------------------------------------------\n")
                    print(f"\n--- Case {i+1} ---")
                    print(case.get("emailText", "[ERROR] - Text missing"))
                    print(f"\n--- Ground Truth ---")
                    print(json.dumps(case.get("groundTruth"), indent=2, ensure_ascii=False))
                    print("\n")

                print(f"----------\nRunning cost estimation: \n")
                print(
                    f"--- Input:\n ${input_token_cost:>8.2f} $ / M  x {input_token_summ:>8,} tokens = ${(input_token_cost / 1e6) * input_token_summ :.4f} $\n")
                print(
                    f"--- Output:\n ${output_token_cost:>8.2f} $ / M  x {output_token_summ:>8,} tokens = ${(output_token_cost / 1e6) * output_token_summ :.4f} $\n")
                print(f"----------")

                # Save intermediate file (overwrite after each split)
                intermediate_export = {
                    "scenario": scenario,
                    "run_name": run_name,
                    "progress": f"{split_index}/{total_splits}",
                    "processed_gt": processed_gt_count,
                    "total_gt": total_gt_count,
                    "cases": accumulated_cases,
                    "configs": {
                        "gt": {
                            "tier_id": tier_id,
                            "tier_name": tier_name,
                            "general": general_config,
                            "scenario": scenario_config_from_full
                        },
                        "json_message": {
                            "general": tier_config,
                            "scenario": scenario_config,
                        }
                    }
                }

                with open(intermediate_path, "w", encoding="utf-8") as outfile:
                    json.dump(intermediate_export, outfile, indent=4, ensure_ascii=False)
                    print(f"✓ Progress saved ({split_index}/{total_splits}): {intermediate_path}\n")

            # After all splits processed, create final file
            print(f"\n\n=== FINALIZING: {scenario} (Tier: {tier_name}) ===\n")

            final_export = {
                "scenario": scenario,
                "run_name": run_name,
                "total_cases": len(accumulated_cases),
                "cases": accumulated_cases,
                "configs": {
                    "gt": {
                        "tier_id": tier_id,
                        "tier_name": tier_name,
                        "general": general_config,
                        "scenario": scenario_config_from_full
                    },
                    "json_message": {
                        "general": tier_config,
                        "scenario": scenario_config,
                    }
                }
            }

            # Final filename with run name
            final_filename = f"{tier_id}.json"
            final_path = os.path.join(output_dir, final_filename)

            with open(final_path, "w", encoding="utf-8") as outfile:
                json.dump(final_export, outfile, indent=4, ensure_ascii=False)
                print(f"✓ Saved final results: {final_path}")

            # Remove intermediate file
            if os.path.exists(intermediate_path):
                os.remove(intermediate_path)
                print(f"✓ Removed intermediate file: {intermediate_path}")

            # Generate final markdown report
            final_report = MDGen.from_dict(final_export)
            final_md_filename = f"{tier_id}_report.md"
            final_report.save(output_dir=output_dir, filename=final_md_filename)
            print(f"✓ Saved markdown report: {os.path.join(output_dir, final_md_filename)}")