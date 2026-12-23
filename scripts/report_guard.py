#!/usr/bin/env python3
"""Guard a gremlins mutation report and process exit code.

Fails on a non-zero, missing or unparsable exit code, a missing report without
the exact no-mutants marker in the log, an empty/malformed/foreign report, or
an unsupported schema_version. Status counts are recounted from
files[].mutations[] and compared with the top-level counters; ERRORED,
TIMED OUT, RUN TIMED OUT and FLAKY mutants only warn. Exit: 0 OK, 1 FAIL.
"""
import argparse
import json
import sys

SCHEMA_VERSION = 1
MUTATION_STATUSES = {"KILLED", "LIVED", "NOT COVERED", "NOT VIABLE",
                     "RUNNABLE", "TIMED OUT", "ERRORED", "SKIPPED",
                     "RUN TIMED OUT", "FLAKY"}
NO_MUTANTS_MARKER = "No mutants in scope: nothing was tested."
COUNTERS = (("mutants_total", None), ("mutants_killed", "KILLED"),
            ("mutants_lived", "LIVED"), ("mutants_not_covered", "NOT COVERED"),
            ("mutants_not_viable", "NOT VIABLE"),
            ("mutants_timed_out", "TIMED OUT"),
            ("mutants_run_timed_out", "RUN TIMED OUT"),
            ("mutants_errored", "ERRORED"), ("mutants_flaky", "FLAKY"))


def _mutant_id(file_name, m):
    return "%s:%s:%s#%s (line %s)" % (
        file_name, m.get("function", "?"), m.get("operator", "?"),
        m.get("index", "?"), m.get("line", "?"))


def _classify(doc):
    """Classify a parsed report; returns (verdict, details)."""
    if not isinstance(doc, dict):
        return "MALFORMED", {"structure_problems":
                             ["top-level JSON is not an object"]}
    files = doc.get("files")
    if not isinstance(files, list):
        return "FOREIGN", {"structure_problems": ["no 'files' array"]}
    problems, counts, errored, timed_out, run_timed_out, flaky = \
        [], {}, [], [], [], []
    n_files = 0
    for entry in files:
        if not isinstance(entry, dict) or "file_name" not in entry:
            problems.append("files[] entry without file_name")
            continue
        n_files += 1
        muts = entry.get("mutations", [])
        if not isinstance(muts, list):
            problems.append("file %r: 'mutations' is not a list"
                            % entry["file_name"])
            continue
        for m in muts:
            if not isinstance(m, dict):
                problems.append("file %r: non-object mutation entry: %r"
                                % (entry["file_name"], m))
                continue
            status = m.get("status")
            if status not in MUTATION_STATUSES:
                problems.append("file %r: unknown mutant status %r"
                                % (entry["file_name"], status))
                continue
            counts[status] = counts.get(status, 0) + 1
            if status == "ERRORED":
                errored.append(_mutant_id(entry["file_name"], m))
            elif status == "TIMED OUT":
                timed_out.append(_mutant_id(entry["file_name"], m))
            elif status == "RUN TIMED OUT":
                run_timed_out.append(_mutant_id(entry["file_name"], m))
            elif status == "FLAKY":
                flaky.append(_mutant_id(entry["file_name"], m))
    schema = doc.get("schema_version")
    if schema != SCHEMA_VERSION:
        problems.append("unsupported schema_version %r (expected %d)"
                        % (schema, SCHEMA_VERSION))
    discrepancies = []
    for key, status in COUNTERS:
        if key in doc:
            expected = (sum(counts.values()) if status is None
                        else counts.get(status, 0))
            if doc[key] != expected:
                discrepancies.append("%s: report says %s, mutations[] recount "
                                     "gives %d" % (key, doc[key], expected))
    total = sum(counts.values())
    details = {"files": n_files, "mutations_total": total,
               "status_counts": dict(sorted(counts.items())),
               "errored": errored, "timed_out": timed_out,
               "run_timed_out": run_timed_out, "flaky": flaky,
               "structure_problems": problems,
               "counter_discrepancies": discrepancies,
               "elapsed_time": doc.get("elapsed_time"),
               "test_efficacy": doc.get("test_efficacy")}
    if problems:
        return "MALFORMED", details
    if total == 0:
        if doc.get("mutants_total") != 0 or "test_efficacy" not in doc:
            problems.append("empty files array but missing/invalid top-level "
                            "gremlins fields (mutants_total, test_efficacy)")
            return "MALFORMED", details
        return "NO_MUTANTS_OK", details
    if errored or timed_out or run_timed_out or flaky:
        return "EXEC_ERRORS", details
    return "VALID", details


def guard(report_path, log_path, gremlins_exit):
    """Return (ok, verdict, details, lines) for one report."""
    if gremlins_exit is None or gremlins_exit != 0:
        return False, "NONZERO_EXIT", {}, [
            "FAIL: gremlins exited %r (missing/unparsable or non-zero)"
            % (gremlins_exit,)]
    lines = []
    try:
        with open(report_path, encoding="utf-8") as fh:
            raw = fh.read()
    except FileNotFoundError:
        marker = False
        if log_path:
            try:
                with open(log_path, encoding="utf-8", errors="replace") as fh:
                    marker = NO_MUTANTS_MARKER in fh.read()
            except OSError:
                marker = False
        if marker:
            return True, "NO_MUTANTS_NO_REPORT", {}, [
                "OK: no report, log contains the no-mutants marker and exit "
                "code is 0", "  marker: %s" % NO_MUTANTS_MARKER]
        return False, "MISSING", {}, [
            "FAIL: report file not found: %s" % report_path]
    except OSError as exc:
        return False, "MALFORMED", {}, ["FAIL: report unreadable: %s" % exc]
    if not raw.strip():
        return False, "EMPTY", {}, [
            "FAIL: report file is empty: %s" % report_path]
    try:
        doc = json.loads(raw)
    except json.JSONDecodeError as exc:
        return False, "MALFORMED", {}, [
            "FAIL: report is not valid JSON: %s" % exc]
    verdict, details = _classify(doc)
    if verdict == "FOREIGN":
        return False, verdict, details, [
            "FAIL: " + details["structure_problems"][0]]
    if verdict == "MALFORMED":
        lines.append("FAIL: report structure problems:")
        lines += ["  - " + p for p in details["structure_problems"]]
        return False, verdict, details, lines
    if verdict == "NO_MUTANTS_OK":
        lines += ["OK: valid report, 0 mutants",
                  "  files: %d, elapsed: %s"
                  % (details["files"], details["elapsed_time"])]
        return True, verdict, details, lines
    if details["counter_discrepancies"]:
        lines.append("NOTE: top-level counters diverge from mutations[]:")
        lines += ["  - " + d for d in details["counter_discrepancies"]]
    lines += ["OK: valid report: %d mutants across %d files"
              % (details["mutations_total"], details["files"]),
              "  statuses: %s" % details["status_counts"]]
    if verdict == "EXEC_ERRORS":
        lines += ["  ERRORED: %s" % details["errored"],
                  "  TIMED OUT: %s" % details["timed_out"]]
        if details["run_timed_out"]:
            lines += ["  RUN TIMED OUT: %s" % details["run_timed_out"]]
        if details["flaky"]:
            lines += ["  FLAKY: %s" % details["flaky"]]
        lines.insert(0, "WARN: execution errors present (ERRORED=%d, "
                        "TIMED OUT=%d, RUN TIMED OUT=%d, FLAKY=%d)"
                     % (len(details["errored"]), len(details["timed_out"]),
                        len(details["run_timed_out"]), len(details["flaky"])))
    return True, verdict, details, lines


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("report", help="path to gremlins -o report JSON")
    ap.add_argument("--log", required=True, help="gremlins run log")
    ap.add_argument("--exit-code", default=None, metavar="N",
                    help="gremlins process exit code")
    args = ap.parse_args(argv)
    gremlins_exit = None
    if args.exit_code not in (None, ""):
        try:
            gremlins_exit = int(args.exit_code)
        except ValueError:
            gremlins_exit = None
    ok, _verdict, _details, lines = guard(
        args.report, args.log, gremlins_exit)
    for line in lines:
        print(line)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
