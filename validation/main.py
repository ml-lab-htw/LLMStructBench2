import argparse
import hashlib
import json
import os
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from utils.colors import CliColors as cli
from utils.validation_handler import ValidationHandler
from utils.validation_helper import check_config_alignment
from utils.llm_validator import LLMValidator, LLMValidationResult
from utils.md_generator import MarkdownValidationReport

from utils.litellm_api import LiteLlmApi as lApi


# The default generator run is set once for all pipeline stages, as RUN_NAME in the
# .env file of the project root (see .env.example). --run overrides it.
load_dotenv(Path(__file__).resolve().parent.parent / ".env")


def parse_args():
    parser = argparse.ArgumentParser(description="Validate the generated emails against their ground truth.")
    parser.add_argument("--run", default=os.getenv("RUN_NAME"),
                        help="generator output level to validate, read from json-to-mail-generator/output/<run>")
    parser.add_argument("--tag", default=None,
                        help="name of the report files, reports/<tag>_*.json (default: the run)")
    parser.add_argument("--scenarios", default="",
                        help="comma-separated scenarios to validate (default: all)")
    parser.add_argument("--flavours", default="",
                        help="comma-separated flavour files to validate, e.g. config_mid_clean (default: all)")
    parser.add_argument("--max-cases", type=int, default=0,
                        help="validate only the first N cases of every file, for tests (default: all)")
    parser.add_argument("--workers", type=int, default=5,
                        help="cases validated in parallel; the LLM service allows up to 5 requests at once")
    parser.add_argument("--model", default=lApi.DEFAULT_MODEL, help="model id of the LLM service")
    parser.add_argument("--quiet", action="store_true",
                        help="hide the per-step LLM log and the matched substrings")
    return parser.parse_args()


def fingerprint(model, base_date, think_flags):
    """Hash of everything that changes an LLM verdict.

    The resume cache is reused only while the model, the prompts, the configs, and
    the validator code are unchanged, so a changed prompt never mixes old verdicts
    into a new run.
    """
    here = Path(__file__).resolve().parent
    files = sorted((here / "template").glob("*.jinja")) + sorted((here / "configurations").glob("*")) + [
        here / "utils" / "llm_validator.py", here / "utils" / "validation_handler.py",
    ]
    h = hashlib.sha256()
    for f in files:
        if f.is_file():
            h.update(f.name.encode())
            h.update(f.read_bytes())
    h.update(json.dumps([model, base_date, think_flags, lApi.DEFAULT_OPTIONS], sort_keys=True).encode())
    return h.hexdigest()[:16]


if __name__ == '__main__':
    args = parse_args()

    # ---- Configuration ----
    with open("configurations/config.json", 'r') as f:
        config_json = json.load(f)

    # ---- Console verbosity ----
    # VERBOSE_CONFIG_NOTES:  list every untyped (text-fallback) schema field.
    # VERBOSE_REGEX_MATCHES: print every matched field + the substring it matched.
    # VERBOSE_LLM_STEPS:     print the raw LLM sub-steps of every element. Cases run
    #                        in parallel, so the steps of a case are buffered and
    #                        printed together with its verdicts. Errors always show.
    # VERBOSE_LLM_TRACE:     under each element verdict, print the re-prompting
    #                        chain (P1 evidence → P2 judgement → P3 tiebreaker).
    VERBOSE_CONFIG_NOTES = True
    VERBOSE_REGEX_MATCHES = not args.quiet
    VERBOSE_LLM_STEPS = not args.quiet
    VERBOSE_LLM_TRACE = True

    # ---- Abort if config drifted from the gt-generator schemas ----
    # hard_issues are real drift (abort). info_notes are advisory: schema fields
    # with no explicit type in config that fall back to plain text matching.
    hard_issues, info_notes = check_config_alignment(config_json)
    if hard_issues:
        cli.error("Config is misaligned with gt-generator schemas; aborting run:")
        for issue in hard_issues:
            cli.error(f"  - {issue}")
        exit(1)
    if info_notes:
        if VERBOSE_CONFIG_NOTES:
            for note in info_notes:
                cli.dim(f"  config note: {note}")
        else:
            n_suggest = sum(1 for n in info_notes if "suggest:" in n)
            extra = f", {n_suggest} with a type suggestion" if n_suggest else ""
            cli.dim(
                f"  {len(info_notes)} schema field(s) fall back to text matching"
                f"{extra} — set VERBOSE_CONFIG_NOTES=True to list"
            )
    cli.success("Config aligned with gt-generator schemas\n")

    OUTPUT_RUN = args.run
    if not OUTPUT_RUN:
        cli.error("RUN_NAME is not set. Set it in the .env file of the project root (see .env.example) or pass --run.")
        exit(1)
    REPORT_TAG = args.tag or OUTPUT_RUN
    llm_model = args.model

    # The dataset's reference "today" (DD.MM.YYYY). Used to ground temporal boolean
    # judgements (e.g. isOverdue) so the LLM never invents a current date. Keep this
    # in sync with gt-generator/configurations/general.yaml -> base_date.
    BASE_DATE = "05.07.2026"

    # New dir structure: output/{OUTPUT_RUN}/{scenario}/{flavour}.json
    outputs_root = Path("../json-to-mail-generator/output") / OUTPUT_RUN

    if not outputs_root.exists():
        cli.error(f"Output directory not found: {outputs_root}")
        exit(1)

    available = lApi.get_models()
    if not available:
        cli.error("The LLM service is not reachable. It needs the HTW network or the HTW VPN.")
        exit(1)
    if llm_model not in available:
        cli.error(f"Model {llm_model} is not offered by the LLM service, which offers {available}")
        exit(1)

    # ---- Logging callback for LLM validator ----
    # Every worker thread collects the log lines of its case in a buffer, which the
    # main thread prints in case order. Lines outside a worker print directly.
    _log_buffer = threading.local()

    def llm_log(msg: str, level: str = "info"):
        if level == "error":
            fn = cli.fail               # failures always surface
        elif level == "warn":
            fn = cli.flag if VERBOSE_LLM_STEPS else None
        else:
            fn = cli.dim if VERBOSE_LLM_STEPS else None
        if fn is None:
            return
        lines = getattr(_log_buffer, "lines", None)
        if lines is None:
            fn(msg)
        else:
            lines.append((fn, msg))

    # ---- LLM Validator setup ----
    # Per-pass thinking. Pass 1 (evidence) is a verbatim copy-paste task that a
    # reasoning model tends to paraphrase, so it runs WITHOUT thinking. Passes 2
    # (judgement) and 3 (tiebreaker) are genuine reasoning tasks (format
    # equivalence, counting, name derivation) and keep thinking on. The boolean and
    # enum judges use the judgement flag, their recovery passes the tiebreaker flag.
    THINK_EVIDENCE = False
    THINK_JUDGEMENT = True
    THINK_TIEBREAKER = True

    def llm_fn(prompt: str, schema=None, think=True) -> dict:
        return lApi.completion(prompt, model=llm_model, schema=schema, think=think)

    llm_validator = LLMValidator(
        llm_fn=llm_fn,
        template_dir="template",
        use_tiebreaker=True,
        model=llm_model,
        log_fn=llm_log,
        think_evidence=THINK_EVIDENCE,
        think_judgement=THINK_JUDGEMENT,
        think_tiebreaker=THINK_TIEBREAKER,
        reference_date=BASE_DATE,
    )

    # ---- Resume cache ----
    # The LLM verdicts of every finished case are appended to
    # reports/cache/<tag>/<scenario>/<flavour>.jsonl. A restarted run with the same
    # fingerprint reuses them, so an interrupted run continues where it stopped.
    FINGERPRINT = fingerprint(llm_model, BASE_DATE, [THINK_EVIDENCE, THINK_JUDGEMENT, THINK_TIEBREAKER])
    cache_root = Path("reports") / "cache" / REPORT_TAG
    cache_lock = threading.Lock()

    def load_cache(path: Path) -> dict:
        entries = {}
        if not path.exists():
            return entries
        stale = 0
        with path.open("r", encoding="utf-8") as f:
            for line in f:
                try:
                    entry = json.loads(line)
                except json.JSONDecodeError:
                    continue  # a line cut off by a crash
                if entry.get("fingerprint") != FINGERPRINT:
                    stale += 1
                    continue
                entries[entry["case_id"]] = entry
        if stale:
            cli.warning(f"  ignoring {stale} cached case(s) of {path} from a different configuration")
        return entries

    def store_cache(path: Path, case_id: int, missing, results):
        entry = {
            "fingerprint": FINGERPRINT,
            "case_id": case_id,
            "elements": [[m.key, m.value] for m in missing],
            "results": [asdict(r) for r in results],
        }
        with cache_lock:
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("a", encoding="utf-8") as f:
                f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    def validate_case(scenario_config, case, case_id, cache_path, cached_entry):
        """Regex stage and LLM stage of one case. Runs in a worker thread."""
        case_gt = case.get("groundTruth", {})
        case_text = case.get("emailText", "")
        handler = ValidationHandler(scenario_config)
        handler.validate_recursive(case_gt, case_text, case_id=case_id)
        missing = list(handler.missing_elements)
        outcome = {"handler": handler, "text": case_text, "missing": missing,
                   "results": [], "logs": [], "cached": False}
        if not missing:
            return outcome

        if cached_entry and cached_entry.get("elements") == [[m.key, m.value] for m in missing]:
            outcome["results"] = [LLMValidationResult(**r) for r in cached_entry["results"]]
            outcome["cached"] = True
            return outcome

        def enum_resolver(key_path, _handler=handler):
            leaf = _handler._leaf_name_from_path(key_path)
            allowed = _handler.enums.get(leaf, None)
            if allowed:
                return ", ".join(map(str, allowed))
            return None

        _log_buffer.lines = outcome["logs"]
        try:
            outcome["results"] = llm_validator.validate_all(
                missing_elements=missing,
                email_text=case_text,
                gt_json=case_gt,
                enum_resolver=enum_resolver,
            )
        finally:
            _log_buffer.lines = None
        store_cache(cache_path, case_id, missing, outcome["results"])
        return outcome

    # ---- Counters ----
    error_count = 0
    inconclusive_count = 0      # flagged elements the LLM could not evaluate (call failed)
    check_count = 0
    case_cnt = 0
    report_entries = []
    failed_cases = []
    all_decisions = []   # every LLM decision (accepted + rejected), reason-only

    # Regex-phase aggregates (run-wide)
    regex_fields_matched = 0     # leaf values matched by regex
    regex_fields_missed = 0      # non-boolean, non-enum leaves the regex could not match
    boolean_to_llm = 0          # boolean leaves always handed to the LLM by design
    enum_to_llm = 0             # enum leaves always handed to the LLM by design
    cases_clean = 0             # cases needing no LLM at all
    cases_regex_miss = 0        # cases with >=1 real regex miss
    cases_from_cache = 0

    cli.headline(f"Validation run: {OUTPUT_RUN} (reports: {REPORT_TAG})")
    print(f"Model: {llm_model}  ·  workers: {args.workers}  ·  fingerprint: {FINGERPRINT}")
    print(f"Output root: {outputs_root}")
    print(f"Verbose: regex_matches={VERBOSE_REGEX_MATCHES}  llm_steps={VERBOSE_LLM_STEPS}")

    # ================================================================
    # PHASE 1: Regex validation + LLM judges for each scenario
    # ================================================================
    # All cases of the run are submitted to one pool up front. The pool works in
    # submission order and the main thread consumes the results in the same order,
    # so the console output and the reports keep the order of a sequential run.

    wanted_scenarios = {s for s in args.scenarios.split(",") if s}
    wanted_flavours = {f for f in args.flavours.split(",") if f}
    executor = ThreadPoolExecutor(max_workers=max(1, args.workers))
    file_jobs = []

    for scenario_dir in sorted(outputs_root.iterdir()):
        if not scenario_dir.is_dir():
            continue
        scenario = scenario_dir.name
        if wanted_scenarios and scenario not in wanted_scenarios:
            continue
        if scenario not in config_json:
            cli.error(f"Missing variable configuration for {scenario}")
            continue
        scenario_config = config_json[scenario]

        # Each .json file in the scenario dir is a flavour/tier
        for json_file in sorted(scenario_dir.glob("*.json")):
            # Flavour = filename without extension (e.g. "config_mid_clean")
            flavour = json_file.stem
            if wanted_flavours and flavour not in wanted_flavours:
                continue
            with json_file.open("r", encoding="utf-8") as f:
                cases = json.load(f).get("cases", [])
            if args.max_cases:
                cases = cases[: args.max_cases]
            cache_path = cache_root / scenario / f"{flavour}.jsonl"
            cached = load_cache(cache_path)
            futures = [executor.submit(validate_case, scenario_config, case, i, cache_path, cached.get(i))
                       for i, case in enumerate(cases)]
            file_jobs.append((scenario, json_file, flavour, cases, futures))

    total_cases_run = sum(len(job[3]) for job in file_jobs)
    run_start = time.perf_counter()
    current_scenario = None

    for scenario, json_file, flavour, cases, futures in file_jobs:
        if scenario != current_scenario:
            cli.headline(f"Scenario: {scenario}")
            current_scenario = scenario
        cli.bold(f"\n[{scenario}][{flavour}] — {len(cases)} cases")

        file_report = {
            "file": str(json_file.relative_to(outputs_root)),
            "scenario": scenario,
            "flavour": flavour,
            "total_cases": len(cases),
            "case_results": [],
        }

        # Per-file regex tallies
        f_clean = f_bool_only = f_regex_miss = 0

        for i, future in enumerate(futures):
            outcome = future.result()
            handler = outcome["handler"]
            case_text = outcome["text"]
            missing = outcome["missing"]
            llm_results = outcome["results"]

            case_cnt += 1
            cases_from_cache += int(outcome["cached"])

            bool_miss = [e for e in missing if e.type == "boolean"]
            enum_miss = [e for e in missing if e.type == "enum"]
            regex_miss = [e for e in missing if e.type not in ValidationHandler.MODEL_DECIDED_TYPES]
            judge_n = len(bool_miss) + len(enum_miss)
            matched_n = len(handler.matches)
            total_n = matched_n + len(missing)

            regex_fields_matched += matched_n
            regex_fields_missed += len(regex_miss)
            boolean_to_llm += len(bool_miss)
            enum_to_llm += len(enum_miss)

            # ---- Per-case regex console line ----
            # Booleans and enums are never regex-matched by design, so a case whose
            # only misses are booleans or enums still counts as a clean regex pass.
            judged = f"{len(bool_miss)} bool + {len(enum_miss)} enum"
            if regex_miss:
                f_regex_miss += 1
                cases_regex_miss += 1
                cli.flag(
                    f"  ⚑ #{i:<3} regex {matched_n}/{total_n} matched · "
                    f"{len(regex_miss)} miss + {judged} → LLM"
                )
                miss_desc = ", ".join(
                    f"{e.key.split('.')[-1]}={e.value!r} ({e.type})" for e in regex_miss
                )
                cli.dim(f"        regex could not match: {miss_desc}")
            elif judge_n:
                f_bool_only += 1
                cli.success(
                    f"  ✓ #{i:<3} regex {matched_n}/{total_n} matched · {judged} → LLM"
                )
            else:
                f_clean += 1
                cases_clean += 1
                cli.success(f"  ✓ #{i:<3} regex {matched_n}/{total_n} matched · clean (no LLM)")

            if VERBOSE_REGEX_MATCHES:
                for m in handler.matches:
                    if m.span:
                        snip = case_text[m.span[0]:m.span[1]].replace("\n", " ")
                        cli.dim(f"          ✓ {m.key} [{m.val_type}] ⟵ \"{snip}\"")
                    else:
                        cli.dim(f"          ✓ {m.key} [{m.val_type}] ⟵ (implicit)")

            case_report = {
                "case_id": i,
                "matched": matched_n,
                "missing": [],
            }

            if not missing:
                file_report["case_results"].append(case_report)
                continue

            # ---- Step 2: LLM judges for flagged elements ----
            source = "cache" if outcome["cached"] else f"email {len(case_text)} chars"
            cli.dim(f"        ↳ LLM checking {len(missing)} element(s) ({source})")
            for fn, msg in outcome["logs"]:
                fn(msg)

            rejected_elements = []

            for item, llm_result in zip(missing, llm_results):
                check_count += 1

                tb = " +tiebreak" if llm_result.tiebreaker_used else ""
                timing = f"{llm_result.total_time:.1f}s, {llm_result.total_tokens} tok"

                if llm_result.accepted:
                    cli.success(
                        f"          ✅ {item.key} = '{item.value}' [{item.type}] → ACCEPTED "
                        f"(conf {llm_result.judgement_confidence:.0f}%{tb}, {timing})"
                    )
                elif llm_result.error:
                    # The LLM could not be evaluated (call failed / unparseable).
                    # Conservatively treated as a rejection so nothing slips
                    # through, but surfaced separately from confirmed errors.
                    error_count += 1
                    inconclusive_count += 1
                    cli.warning(
                        f"          ⚠️  {item.key} = '{item.value}' [{item.type}] → INCONCLUSIVE "
                        f"(LLM call failed, treated as reject; {timing})"
                    )
                    rejected_elements.append({
                        "key": item.key,
                        "value": item.value,
                        "type": item.type,
                        "evidence_found": llm_result.evidence_found,
                        "judgement_reason": llm_result.judgement_reason,
                        "enum_choice": llm_result.enum_choice,
                        "inconclusive": True,
                    })
                else:
                    error_count += 1
                    cli.fail(
                        f"          ❌ {item.key} = '{item.value}' [{item.type}] → REJECTED "
                        f"({timing})"
                    )
                    rejected_elements.append({
                        "key": item.key,
                        "value": item.value,
                        "type": item.type,
                        "evidence_found": llm_result.evidence_found,
                        "judgement_reason": llm_result.judgement_reason,
                        "enum_choice": llm_result.enum_choice,
                    })

                # ---- Re-prompting trace: P1 evidence → P2 judgement → P3 tiebreaker ----
                if VERBOSE_LLM_TRACE:
                    if item.type == "enum":
                        jr = (llm_result.judgement_reason or "").strip()
                        cli.dim(
                            f"               ENUM judge  : read '{llm_result.enum_first_choice}' "
                            f"(conf {llm_result.judgement_confidence:.0f}%) — {jr[:95]}"
                        )
                        if llm_result.tiebreaker_used:
                            if llm_result.tiebreaker_valid is None:
                                cli.dim("               ENUM recovery: FAILED (inconclusive)")
                            else:
                                cli.dim(f"               ENUM recovery: read '{llm_result.enum_choice}'")
                    else:
                        ev = (llm_result.evidence_quote or "").strip()
                        has_ev = llm_result.evidence_found and bool(ev) and ev.upper() != "NONE"

                        if has_ev:
                            cli.dim(f"               P1 evidence : found → \"{ev[:85]}\"")
                            jv = "VALID" if llm_result.judgement_valid else "INVALID"
                            jr = (llm_result.judgement_reason or "").strip()
                            cli.dim(
                                f"               P2 judgement: {jv} (conf {llm_result.judgement_confidence:.0f}%) "
                                f"— {jr[:95]}"
                            )
                        else:
                            cli.dim(f"               P1 evidence : none found in email")
                            note = (llm_result.judgement_reason or "no evidence → P2 skipped").strip()
                            cli.dim(f"               P2 judgement: (skipped) — {note[:85]}")

                        if llm_result.tiebreaker_used:
                            if llm_result.tiebreaker_valid is None:
                                tbtxt = "FAILED (inconclusive)"
                            elif llm_result.tiebreaker_valid:
                                tbtxt = "VALID — overrides P2 → ACCEPT"
                            else:
                                tbtxt = "INVALID — upholds P2 → REJECT"
                            label = "P3 recovery" if item.type == "boolean" else "P3 tiebreaker"
                            cli.dim(f"               {label}: {tbtxt}")
                        elif item.type == "boolean" and has_ev and not llm_result.judgement_valid:
                            cli.dim(f"               P3 recovery: (not run — recovery disabled)")
                        else:
                            cli.dim(f"               P3 tiebreaker: (not triggered)")

                # Collect regex pattern info for the report
                leaf_key = handler._leaf_name_from_path(item.key)
                rules = handler._get_rules(item.type, item.value, key=leaf_key)
                patterns_tried = ("" if item.type in ValidationHandler.MODEL_DECIDED_TYPES
                                  else "; ".join(r.name for r in rules[:5]))

                case_report["missing"].append({
                    "key": item.key,
                    "value": item.value,
                    "type": item.type,
                    "regex_patterns_tried": patterns_tried,
                    "evidence_found": llm_result.evidence_found,
                    "evidence_quote": llm_result.evidence_quote,
                    "judgement_valid": llm_result.judgement_valid,
                    "judgement_confidence": llm_result.judgement_confidence,
                    "judgement_reason": llm_result.judgement_reason,
                    "condition_state": llm_result.condition_state,
                    "enum_first_choice": llm_result.enum_first_choice,
                    "enum_choice": llm_result.enum_choice,
                    "tiebreaker_used": llm_result.tiebreaker_used,
                    "tiebreaker_valid": llm_result.tiebreaker_valid,
                    "accepted": llm_result.accepted,
                    "inconclusive": llm_result.error,
                    "total_time": llm_result.total_time,
                    "total_tokens": llm_result.total_tokens,
                })

                # Flat per-decision log (every LLM verdict, reason only — no
                # full prompt/email text) for the run-wide decisions JSON.
                all_decisions.append({
                    "file": str(json_file.relative_to(outputs_root)),
                    "scenario": scenario,
                    "flavour": flavour,
                    "case_id": i,
                    "key": item.key,
                    "value": item.value,
                    "type": item.type,
                    "accepted": llm_result.accepted,
                    "condition_state": llm_result.condition_state,
                    "enum_first_choice": llm_result.enum_first_choice,
                    "enum_choice": llm_result.enum_choice,
                    "evidence_found": llm_result.evidence_found,
                    "confidence": llm_result.judgement_confidence,
                    "reason": llm_result.judgement_reason,
                    "tiebreaker_used": llm_result.tiebreaker_used,
                    "tiebreaker_valid": llm_result.tiebreaker_valid,
                    "inconclusive": llm_result.error,
                })

            # Per-case LLM rollup
            n_acc = sum(1 for r in llm_results if r.accepted)
            n_rej = len(llm_results) - n_acc
            tot_t = sum(r.total_time for r in llm_results)
            tot_k = sum(r.total_tokens for r in llm_results)
            rollup = f"        └─ #{i}: {n_acc} accepted, {n_rej} rejected · {tot_t:.1f}s · {tot_k} tok"
            cli.fail(rollup) if n_rej else cli.dim(rollup)

            # A case fails validation if any flagged element was rejected
            if rejected_elements:
                failed_cases.append({
                    "file": str(json_file.relative_to(outputs_root)),
                    "scenario": scenario,
                    "flavour": flavour,
                    "case_id": i,
                    "rejected_elements": rejected_elements,
                })

            file_report["case_results"].append(case_report)

        # ---- Per-file regex rollup and progress ----
        cli.dim(
            f"  └ regex summary: {f_clean} clean, {f_bool_only} bool/enum-only, "
            f"{f_regex_miss} with regex misses  (of {len(cases)} cases)"
        )
        elapsed = time.perf_counter() - run_start
        eta = elapsed / case_cnt * (total_cases_run - case_cnt) if case_cnt else 0.0
        cli.info(
            f"  progress: {case_cnt}/{total_cases_run} cases · elapsed {elapsed / 60:.1f} min · "
            f"ETA {eta / 60:.1f} min · {datetime.now().strftime('%H:%M:%S')}"
        )

        report_entries.append(file_report)

    executor.shutdown(wait=True)

    # ================================================================
    # PHASE 2: Summary + Report
    # ================================================================

    accepted_by_llm = check_count - error_count
    regex_total_fields = regex_fields_matched + regex_fields_missed + boolean_to_llm + enum_to_llm
    pct = (100 * regex_fields_matched / regex_total_fields) if regex_total_fields else 0.0

    print("\n")
    cli.headline("Summary")
    cli.info(f"Total cases:            {case_cnt}")
    cli.dim(f"  clean (no LLM):       {cases_clean}")
    cli.dim(f"  with regex misses:    {cases_regex_miss}")
    if cases_from_cache:
        cli.dim(f"  verdicts from cache:  {cases_from_cache}")
    print("-" * 40)
    cli.info(f"Regex fields matched:   {regex_fields_matched}/{regex_total_fields}  ({pct:.1f}%)")
    cli.dim(f"  regex misses (other types): {regex_fields_missed}")
    cli.dim(f"  booleans → LLM (by design): {boolean_to_llm}")
    cli.dim(f"  enums → LLM (by design):    {enum_to_llm}")
    print("-" * 40)
    cli.info(f"Elements sent to LLM:   {check_count}")
    cli.success(f"  accepted by LLM:      {accepted_by_llm}")
    cli.error(f"  rejected by LLM:      {error_count}")
    cli.dim(f"    confirmed missing:  {error_count - inconclusive_count}")
    if inconclusive_count:
        cli.warning(f"    inconclusive (LLM call failed): {inconclusive_count}")
    print("=" * 40)

    report = MarkdownValidationReport.from_run(
        run_id=REPORT_TAG,
        model=llm_model,
        total_cases=case_cnt,
        total_flagged=check_count,
        total_errors=error_count,
        file_reports=report_entries,
    )

    report_path = report.save(output_dir="reports")
    cli.success(f"Report saved to {report_path}")

    # ---- Failed cases JSON (consumed by clean.py) ----
    failed_path = Path("reports") / f"{REPORT_TAG}_failed_cases.json"
    failed_payload = {
        "run_id": OUTPUT_RUN,
        "model": llm_model,
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_cases": case_cnt,
        "total_failed_cases": len(failed_cases),
        "failed_cases": failed_cases,
    }
    with failed_path.open("w", encoding="utf-8") as f:
        json.dump(failed_payload, f, ensure_ascii=False, indent=2)
    cli.success(f"Failed cases saved to {failed_path} ({len(failed_cases)} cases)")

    # ---- Full decision log JSON (every LLM verdict + reason, accepted + rejected) ----
    bool_states = {}
    enum_reads = {}
    for d in all_decisions:
        if d["type"] == "boolean":
            st = d.get("condition_state") or "unknown"
            bool_states[st] = bool_states.get(st, 0) + 1
        elif d["type"] == "enum":
            st = "matches expected" if d.get("enum_first_choice") == str(d.get("value")) else (
                "not stated" if d.get("enum_first_choice") == "not_stated" else "other value")
            enum_reads[st] = enum_reads.get(st, 0) + 1
    decisions_path = Path("reports") / f"{REPORT_TAG}_decisions.json"
    decisions_payload = {
        "run_id": OUTPUT_RUN,
        "model": llm_model,
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_decisions": len(all_decisions),
        "accepted": sum(1 for d in all_decisions if d["accepted"]),
        "rejected": sum(1 for d in all_decisions if not d["accepted"]),
        "boolean_state_counts": bool_states,
        "enum_first_read_counts": enum_reads,
        "decisions": all_decisions,
    }
    with decisions_path.open("w", encoding="utf-8") as f:
        json.dump(decisions_payload, f, ensure_ascii=False, indent=2)
    cli.success(f"Decision log saved to {decisions_path} ({len(all_decisions)} decisions)")
