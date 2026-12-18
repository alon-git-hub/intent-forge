#!/usr/bin/env python3
"""
Offline routing benchmark for Intent Forge.

Scores a candidate router against frozen JSON case files and, optionally, a
baseline router from another checkout. Exact set match only: order does not
matter, but a missing or extra specialist is a miss.

Usage:
  python tools/benchmark.py                      # candidate vs auto-detected baseline
  python tools/benchmark.py --baseline ../forge-lab/tools/forge.py
  python tools/benchmark.py --cases tests/held-he.json --verbose
  python tools/benchmark.py --self-test

Case file format: JSON array of {"brief": str, "expected": [str, ...]}.
No network, no writes, standard library only.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
DEFAULT_LAB_BASELINE = ROOT.parent / "forge-lab" / "tools" / "forge.py"


def load_router(path: Path):
    """Import a router module from an explicit file path."""
    path = path.resolve()
    if not path.is_file():
        raise SystemExit(f"Router not found: {path}")
    spec = importlib.util.spec_from_file_location(f"forge_router_{abs(hash(str(path)))}", path)
    if spec is None or spec.loader is None:
        raise SystemExit(f"Cannot import router: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    if not hasattr(module, "route"):
        raise SystemExit(f"Router has no route(): {path}")
    return module


def load_cases(path: Path) -> list[dict]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise SystemExit(f"Case file must be a JSON array: {path}")
    cases = []
    for i, item in enumerate(data, 1):
        if not isinstance(item, dict) or not isinstance(item.get("brief"), str):
            raise SystemExit(f"Bad case {i} in {path.name}: missing string 'brief'")
        expected = item.get("expected")
        if not isinstance(expected, list) or not all(isinstance(x, str) for x in expected):
            raise SystemExit(f"Bad case {i} in {path.name}: 'expected' must be a string array")
        cases.append({"brief": item["brief"], "expected": sorted(expected)})
    return cases


def score(router, cases: list[dict]) -> dict:
    misses = []
    for case in cases:
        try:
            got = sorted(router.route(case["brief"])["specialists"])
        except Exception as exc:  # a crash is a miss, not a benchmark failure
            got = [f"<error: {type(exc).__name__}>"]
        if got != case["expected"]:
            misses.append({
                "brief": case["brief"],
                "expected": case["expected"],
                "got": got,
                "missing": [k for k in case["expected"] if k not in got],
                "extra": [k for k in got if k not in case["expected"]],
            })
    total = len(cases)
    hits = total - len(misses)
    return {
        "total": total,
        "exact": hits,
        "accuracy": round(hits / total, 4) if total else 0.0,
        "misses": misses,
    }


def self_test() -> int:
    """Verify scoring against a router with known answers."""
    with tempfile.TemporaryDirectory() as tmp:
        fake = Path(tmp) / "fake_router.py"
        fake.write_text(
            "def route(brief, select='auto'):\n"
            "    if 'boom' in brief:\n"
            "        raise ValueError('x')\n"
            "    return {'specialists': ['ui', 'type']}\n",
            encoding="utf-8",
        )
        cases = [
            {"brief": "ok", "expected": sorted(["type", "ui"])},
            {"brief": "wrong", "expected": ["ui"]},
            {"brief": "boom", "expected": ["ui", "type"]},
        ]
        result = score(load_router(fake), cases)
        assert result["total"] == 3 and result["exact"] == 1, result
        assert result["accuracy"] == round(1 / 3, 4), result
        assert len(result["misses"]) == 2
        assert result["misses"][0]["missing"] == [] and result["misses"][0]["extra"] == ["type"]
        assert result["misses"][1]["got"][0].startswith("<error:")

        bad = Path(tmp) / "bad.json"
        bad.write_text('[{"brief": "x", "expected": "ui"}]', encoding="utf-8")
        try:
            load_cases(bad)
        except SystemExit:
            pass
        else:
            raise AssertionError("non-array expected value should be rejected")
    print("PASS: benchmark self-test (exact match, misses, crash, bad input)")
    return 0


def main(argv: list[str]) -> int:
    default_baseline_str = str(DEFAULT_LAB_BASELINE) if DEFAULT_LAB_BASELINE.is_file() else None
    parser = argparse.ArgumentParser(description="Offline routing benchmark (exact set match).")
    parser.add_argument("--candidate", default=str(TOOLS / "forge.py"), help="candidate router file")
    parser.add_argument("--baseline", default=default_baseline_str, help="optional baseline router file")
    parser.add_argument("--cases", action="append", default=None, help="case file (repeatable)")
    parser.add_argument("--verbose", action="store_true", help="print every miss")
    parser.add_argument("--json", action="store_true", help="machine-readable output")
    parser.add_argument("--self-test", action="store_true", help="run scoring self-test and exit")
    args = parser.parse_args(argv)

    if args.self_test:
        return self_test()

    case_files = [Path(p) for p in args.cases] if args.cases else sorted((ROOT / "tests").glob("held-*.json"))
    if not case_files:
        raise SystemExit("No case files found (expected tests/held-*.json)")

    candidate = load_router(Path(args.candidate))
    baseline_path = Path(args.baseline) if args.baseline and args.baseline.strip() else None
    baseline = load_router(baseline_path) if baseline_path else None

    report = {"candidate": str(Path(args.candidate).resolve()), "suites": []}
    if baseline is not None and baseline_path is not None:
        report["baseline"] = str(baseline_path.resolve())

    for path in case_files:
        cases = load_cases(path)
        suite = {"suite": path.name, "cases": len(cases)}
        suite["candidate"] = score(candidate, cases)
        if baseline is not None:
            suite["baseline"] = score(baseline, cases)
        report["suites"].append(suite)

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    print(f"Candidate: {report['candidate']}")
    if baseline is not None:
        print(f"Baseline:  {report['baseline']}")
    for suite in report["suites"]:
        cand = suite["candidate"]
        line = f"{suite['suite']}: candidate {cand['exact']}/{cand['total']} ({cand['accuracy']:.1%})"
        if baseline is not None:
            base = suite["baseline"]
            line += f" | baseline {base['exact']}/{base['total']} ({base['accuracy']:.1%})"
        print(line)
        if args.verbose:
            for miss in cand["misses"]:
                print(f"  MISS expected={miss['expected']} got={miss['got']}")
                print(f"       brief: {miss['brief'][:120]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
