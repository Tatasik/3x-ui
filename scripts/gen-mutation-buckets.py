#!/usr/bin/env python3
"""Generate balanced mutation-testing buckets for the internal/web/service package.

The mutation.yml matrix splits the service package into N buckets so that each
GitHub Actions job finishes inside its timeout budget. Balancing is done by
*mutant count* (measured with a gremlins dry run), not by lines of code — lines
proved to be a poor predictor of mutation-testing cost (~19 s per mutant on the
standard ubuntu-latest runner, dominated by package rebuild + test suite time).

Usage:
    # 1. produce a dry-run report (no tests executed, ~2 s):
    #    gremlins unleash --dry-run -o /tmp/service-all.json ./internal/web/service/
    # 2. regenerate the matrix entries:
    #    python3 scripts/gen-mutation-buckets.py /tmp/service-all.json 16

The script prints one matrix entry per bucket. Every bucket's `exclude` regex
matches all *other* buckets' files (plus the globally skipped big-5 files and
postgres test fixtures), anchored and package-relative (gremlins v0.6.0 matches
-E against paths relative to the selected directory). A file added upstream and
not yet assigned to any bucket is excluded by nobody and therefore runs in every
bucket job — rebalance after upstream syncs to fix that.
"""

import argparse
import json
import math
import sys

# Files skipped entirely (kept out of mutation testing on purpose, mirroring
# the upstream author's own mutation-testing setup).
SKIP_FILES = [
    "server.go",
    "xray.go",
    "inbound.go",
    "client_bulk.go",
    "inbound_traffic.go",
]


def esc(path: str) -> str:
    """Escape a package-relative path for an anchored gremlins regex."""
    return path.replace(".", "\\.")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("report", help="gremlins dry-run JSON report")
    ap.add_argument("buckets", type=int, help="number of buckets")
    ap.add_argument("--seconds-per-mutant", type=float, default=28.0,
                    help="cost model for the timeout estimate. 19.3 s was the "
                    "package-wide average, but the measured worst case for a "
                    "root-heavy bucket is ~28 s (a mutant in the package root "
                    "runs the whole 165-file test suite, a mutant in a "
                    "subpackage only that subpackage's tests). Default 28. "
                    "Re-measure after toolchain changes.")
    ap.add_argument("--setup-minutes", type=int, default=20,
                    help="per-job fixed overhead (checkout, toolchain, coverage "
                    "phase) added to the timeout estimate")
    ap.add_argument("--timeout", type=int,
                    help="override the emitted per-bucket timeout-minutes "
                    "instead of the cost-model estimate")
    args = ap.parse_args()

    with open(args.report, "r", encoding="utf-8") as fh:
        data = json.load(fh)

    skip = set(SKIP_FILES)
    weights = {}
    for f in data["files"]:
        name = f["file_name"]
        if name in skip or name.endswith("_postgres_test.go") or name.endswith("_test.go"):
            continue
        weights[name] = sum(1 for m in f["mutations"] if m["status"] == "RUNNABLE")

    # Longest-processing-time-first greedy bin packing (deterministic).
    files = sorted(weights.items(), key=lambda kv: (-kv[1], kv[0]))
    buckets: list[list[tuple[str, int]]] = [[] for _ in range(args.buckets)]
    loads = [0] * args.buckets
    for name, w in files:
        i = loads.index(min(loads))
        buckets[i].append((name, w))
        loads[i] += w

    all_names = [name for b in buckets for name, _ in b]
    print(f"# total mutants outside skip-list: {sum(loads)} "
          f"across {len(all_names)} files; bucket loads: {sorted(loads)}",
          file=sys.stderr)

    estimate = math.ceil(max(loads) * args.seconds_per_mutant / 60) + args.setup_minutes
    if args.timeout is not None and estimate > args.timeout:
        print(f"WARNING: cost model estimates {estimate} min but --timeout "
              f"is {args.timeout}; the slowest bucket may hit its budget",
              file=sys.stderr)
    timeout = args.timeout if args.timeout is not None else estimate
    print(f"# timeout estimate: {estimate} min "
          f"({max(loads)} mutants x {args.seconds_per_mutant}s + {args.setup_minutes} min setup)",
          file=sys.stderr)

    for idx, bucket in enumerate(buckets, start=1):
        mine = {name for name, _ in bucket}
        excluded = [n for n in all_names if n not in mine]
        parts = [esc(n) for n in SKIP_FILES] + [".*_postgres_test\\.go"]
        parts += [esc(n) for n in sorted(excluded)]
        regex = "^(" + "|".join(parts) + ")$"
        print(f"          - name: service-{idx:02d}")
        print(f"            path: ./internal/web/service/")
        # Single line on purpose: YAML folded scalars (>-) would inject spaces
        # into the regex and silently break the alternations.
        print(f"            exclude: '{regex}'")
        print(f"            timeout: {timeout}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
