import json
import os
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from utils.colors import CliColors as cli
from utils.validation_handler import ValidationHandler
from utils.validation_helper import check_config_alignment
from utils.llm_validator import LLMValidator
from utils.md_generator import MarkdownValidationReport

from utils.ollama_api import OllamaApi as oApi

if __name__ == '__main__':

    # ---- Configuration ----
    with open("configurations/config.json", 'r') as f:
        config_json = json.load(f)

    # ---- Console verbosity ----
    # VERBOSE_CONFIG_NOTES:  list every untyped (text-fallback) schema field.
    # VERBOSE_REGEX_MATCHES: print every matched field + the substring it matched.
    # VERBOSE_LLM_STEPS:     print the raw P1/P2/P3 LLM sub-steps (interleaved, while
    #                        the calls happen). Errors always show.
    # VERBOSE_LLM_TRACE:     under each element verdict, print the re-prompting
    #                        chain (P1 evidence → P2 judgement → P3 tiebreaker).
    VERBOSE_CONFIG_NOTES = True
    VERBOSE_REGEX_MATCHES = True
    VERBOSE_LLM_STEPS = True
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

    # The run name is set once for all pipeline stages, as RUN_NAME in the .env file
    # of the project root (see .env.example).
    load_dotenv(Path(__file__).resolve().parent.parent / ".env")
    OUTPUT_RUN = os.getenv("RUN_NAME")
    if not OUTPUT_RUN:
        cli.error("RUN_NAME is not set. Set it in the .env file of the project root (see .env.example).")
        exit(1)
    ollama_model = "gemma4:31b" # "gemma4:e4b"

    # The dataset's reference "today" (DD.MM.YYYY). Used to ground temporal boolean
    # judgements (e.g. isOverdue) so the LLM never invents a current date. Keep this
    # in sync with gt-generator/configurations/general.yaml -> base_date.
    BASE_DATE = "05.07.2026"

    # New dir structure: output/{OUTPUT_RUN}/{scenario}/{flavour}.json
    outputs_root = Path("../json-to-mail-generator/output") / OUTPUT_RUN

    if not outputs_root.exists():
        cli.error(f"Output directory not found: {outputs_root}")
        exit(1)

    # ---- Logging callback for LLM validator ----
    def llm_log(msg: str, level: str = "info"):
        if level == "error":
            cli.fail(msg)               # failures always surface
        elif level == "warn":
            if VERBOSE_LLM_STEPS:
                cli.flag(msg)
        elif VERBOSE_LLM_STEPS:
            cli.dim(msg)

    # ---- LLM Validator setup ----
    # Per-pass thinking. Pass 1 (evidence) is a verbatim copy-paste task that a
    # reasoning model tends to paraphrase, so it runs WITHOUT thinking. Passes 2
    # (judgement) and 3 (tiebreaker) are genuine reasoning tasks (format
    # equivalence, counting, name derivation) and keep thinking on.
    THINK_EVIDENCE = False
    THINK_JUDGEMENT = True
    THINK_TIEBREAKER = True

    def llm_fn(prompt: str, schema=None, think=True) -> dict:
        return oApi.completion(prompt, model=ollama_model, schema=schema, think=think)

    llm_validator = LLMValidator(
        llm_fn=llm_fn,
        template_dir="template",
        use_tiebreaker=True,
        model=ollama_model,
        log_fn=llm_log,
        think_evidence=THINK_EVIDENCE,
        think_judgement=THINK_JUDGEMENT,
        think_tiebreaker=THINK_TIEBREAKER,
        reference_date=BASE_DATE,
    )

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
    regex_fields_missed = 0      # non-boolean leaves the regex could not match
    boolean_to_llm = 0          # boolean leaves always handed to the LLM by design
    cases_clean = 0             # cases needing no LLM at all
    cases_regex_miss = 0        # cases with >=1 real (non-boolean) regex miss

    cli.headline(f"Validation run: {OUTPUT_RUN}")
    print(f"Model: {ollama_model}")
    print(f"Output root: {outputs_root}")
    print(f"Verbose: regex_matches={VERBOSE_REGEX_MATCHES}  llm_steps={VERBOSE_LLM_STEPS}")

    # ================================================================
    # PHASE 1: Regex validation + LLM dual-pass for each scenario
    # ================================================================

    for scenario_dir in sorted(outputs_root.iterdir()):
        if not scenario_dir.is_dir():
            continue

        scenario = scenario_dir.name

        if scenario not in config_json:
            cli.error(f"Missing variable configuration for {scenario}")
            continue

        scenario_config = config_json[scenario]
        cli.headline(f"Scenario: {scenario}")

        # Each .json file in the scenario dir is a flavour/tier
        for json_file in sorted(scenario_dir.glob("*.json")):

            with json_file.open("r", encoding="utf-8") as f:
                scenario_json = json.load(f)
                cases = scenario_json.get("cases", [])

            # Flavour = filename without extension (e.g. "config_mid_clean")
            flavour = json_file.stem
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

            for i, case in enumerate(cases):
                case_gt = case.get("groundTruth", {})
                case_text = case.get("emailText", "")

                # ---- Step 1: Regex validation ----
                handler = ValidationHandler(scenario_config)
                handler.validate_recursive(case_gt, case_text, case_id=i)

                case_cnt += 1

                missing = handler.missing_elements
                bool_miss = [e for e in missing if e.type == "boolean"]
                regex_miss = [e for e in missing if e.type != "boolean"]
                matched_n = len(handler.matches)
                total_n = matched_n + len(missing)

                regex_fields_matched += matched_n
                regex_fields_missed += len(regex_miss)
                boolean_to_llm += len(bool_miss)

                # ---- Per-case regex console line ----
                # Booleans are never regex-matchable by design, so a case whose only
                # misses are booleans still counts as a clean regex pass.
                if regex_miss:
                    f_regex_miss += 1
                    cases_regex_miss += 1
                    cli.flag(
                        f"  ⚑ #{i:<3} regex {matched_n}/{total_n} matched · "
                        f"{len(regex_miss)} miss + {len(bool_miss)} bool → LLM"
                    )
                    miss_desc = ", ".join(
                        f"{e.key.split('.')[-1]}={e.value!r} ({e.type})" for e in regex_miss
                    )
                    cli.dim(f"        regex could not match: {miss_desc}")
                elif bool_miss:
                    f_bool_only += 1
                    cli.success(
                        f"  ✓ #{i:<3} regex {matched_n}/{total_n} matched · "
                        f"{len(bool_miss)} bool → LLM"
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

                # ---- Step 2: LLM dual-pass for flagged elements ----
                cli.dim(f"        ↳ LLM checking {len(missing)} element(s) (email {len(case_text)} chars)")

                # Build enum resolver from handler's parsed enums
                def enum_resolver(key_path, _handler=handler):
                    leaf = _handler._leaf_name_from_path(key_path)
                    allowed = _handler.enums.get(leaf, None)
                    if allowed:
                        return ", ".join(map(str, allowed))
                    return None

                llm_results = llm_validator.validate_all(
                    missing_elements=missing,
                    email_text=case_text,
                    gt_json=case_gt,
                    enum_resolver=enum_resolver,
                )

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
                        })

                    # ---- Re-prompting trace: P1 evidence → P2 judgement → P3 tiebreaker ----
                    if VERBOSE_LLM_TRACE:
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
                    patterns_tried = "; ".join(r.name for r in rules[:5])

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

            # ---- Per-file regex rollup ----
            cli.dim(
                f"  └ regex summary: {f_clean} clean, {f_bool_only} bool-only, "
                f"{f_regex_miss} with regex misses  (of {len(cases)} cases)"
            )

            report_entries.append(file_report)

    # ================================================================
    # PHASE 2: Summary + Report
    # ================================================================

    accepted_by_llm = check_count - error_count
    regex_total_fields = regex_fields_matched + regex_fields_missed + boolean_to_llm
    pct = (100 * regex_fields_matched / regex_total_fields) if regex_total_fields else 0.0

    print("\n")
    cli.headline("Summary")
    cli.info(f"Total cases:            {case_cnt}")
    cli.dim(f"  clean (no LLM):       {cases_clean}")
    cli.dim(f"  with regex misses:    {cases_regex_miss}")
    print("-" * 40)
    cli.info(f"Regex fields matched:   {regex_fields_matched}/{regex_total_fields}  ({pct:.1f}%)")
    cli.dim(f"  regex misses (non-bool): {regex_fields_missed}")
    cli.dim(f"  booleans → LLM (by design): {boolean_to_llm}")
    print("-" * 40)
    cli.info(f"Elements sent to LLM:   {check_count}")
    cli.success(f"  accepted by LLM:      {accepted_by_llm}")
    cli.error(f"  rejected by LLM:      {error_count}")
    cli.dim(f"    confirmed missing:  {error_count - inconclusive_count}")
    if inconclusive_count:
        cli.warning(f"    inconclusive (LLM call failed): {inconclusive_count}")
    print("=" * 40)

    report = MarkdownValidationReport.from_run(
        run_id=OUTPUT_RUN,
        model=ollama_model,
        total_cases=case_cnt,
        total_flagged=check_count,
        total_errors=error_count,
        file_reports=report_entries,
    )

    report_path = report.save(output_dir="reports")
    cli.success(f"Report saved to {report_path}")

    # ---- Failed cases JSON (consumed by clean.py) ----
    failed_path = Path("reports") / f"{OUTPUT_RUN}_failed_cases.json"
    failed_payload = {
        "run_id": OUTPUT_RUN,
        "model": ollama_model,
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
    for d in all_decisions:
        if d["type"] == "boolean":
            st = d.get("condition_state") or "unknown"
            bool_states[st] = bool_states.get(st, 0) + 1
    decisions_path = Path("reports") / f"{OUTPUT_RUN}_decisions.json"
    decisions_payload = {
        "run_id": OUTPUT_RUN,
        "model": ollama_model,
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "total_decisions": len(all_decisions),
        "accepted": sum(1 for d in all_decisions if d["accepted"]),
        "rejected": sum(1 for d in all_decisions if not d["accepted"]),
        "boolean_state_counts": bool_states,
        "decisions": all_decisions,
    }
    with decisions_path.open("w", encoding="utf-8") as f:
        json.dump(decisions_payload, f, ensure_ascii=False, indent=2)
    cli.success(f"Decision log saved to {decisions_path} ({len(all_decisions)} decisions)")