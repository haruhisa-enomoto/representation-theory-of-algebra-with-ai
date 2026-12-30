"""Fixed controls for Gaussian pivot support in coordinate presentations.

The accompanying theorem proves that the legal unit-pivot support of

    Gamma e_C Gamma -> Gamma

is exactly C whenever C is quotient-closed.  Therefore this pivot extraction
produces a left-projective coordinate ideal exactly on the bi-closed states.
This script counts those successes/failures on three mandatory controls using
the exact Fac/Sub Horn systems (all Hom-image spans / joint kernels).
"""
from __future__ import annotations

import argparse
import json
import os
import tempfile
from collections import deque
from datetime import datetime
from pathlib import Path

from subcat import faithful_oracle as fo
from subcat import nonsb_op_test as nt


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_JSON = REPO_ROOT / "data/op-invariance/coordinate_gaussian_pivot_probe.json"
DEFAULT_MD = REPO_ROOT / "results/op-invariance/coordinate_gaussian_pivot_probe.md"

CASES = ("A3_zigzag", "D4_hereditary", "lollipop_r3")
EXPECTED = {
    "A3_zigzag": {
        "n": 6,
        "closed": 24,
        "intersection": 13,
        "smallest_failure": [1, 4],
    },
    "D4_hereditary": {
        "n": 12,
        "closed": 192,
        "intersection": 35,
        "smallest_failure": [5, 6],
    },
    "lollipop_r3": {
        "n": 7,
        "closed": 20,
        "intersection": 11,
        "smallest_failure": [1, 3],
    },
}


def parse_horn(path: Path) -> tuple[int, list[tuple[int, int]]]:
    lines = path.read_text(encoding="utf-8").splitlines()
    header = lines[0].split()
    if header[0] != "OP_PROFILE_V1":
        raise RuntimeError("fixed controls are expected to have at most 64 modules")
    n = int(header[1])
    rules: list[tuple[int, int]] = []
    for line in lines[1:]:
        target, premise = line.split()
        rules.append((int(premise), int(target)))
    return n, rules


def close(seed: int, rules: list[tuple[int, int]]) -> int:
    while True:
        previous = seed
        for premise, target in rules:
            if premise & ~seed == 0:
                seed |= 1 << target
        if seed == previous:
            return seed


def closed_family(n: int, rules: list[tuple[int, int]]) -> set[int]:
    bottom = close(0, rules)
    family = {bottom}
    queue = deque([bottom])
    while queue:
        state = queue.popleft()
        for index in range(n):
            closed = close(state | (1 << index), rules)
            if closed not in family:
                family.add(closed)
                queue.append(closed)
    return family


def indices(state: int, n: int) -> list[int]:
    return [index + 1 for index in range(n) if state & (1 << index)]


def compute_case(name: str, temporary: Path) -> dict:
    prefix = temporary / name
    old_prefix = os.environ.get("OP_PROFILE_DUMP_PREFIX")
    os.environ["OP_PROFILE_DUMP_PREFIX"] = str(prefix)
    try:
        profile_q, profile_s, error = nt.profiles(
            fo.FL1_CASES[name], want_sub=True, timeout=300
        )
    finally:
        if old_prefix is None:
            os.environ.pop("OP_PROFILE_DUMP_PREFIX", None)
        else:
            os.environ["OP_PROFILE_DUMP_PREFIX"] = old_prefix
    if error is not None or profile_q is None or profile_s is None:
        raise RuntimeError(error)
    n = len(profile_q) - 1
    nq, q_rules = parse_horn(Path(f"{prefix}_FAC_n{n}.horn"))
    ns, s_rules = parse_horn(Path(f"{prefix}_SUB_n{n}.horn"))
    if nq != n or ns != n:
        raise AssertionError("Horn ground-set size mismatch")
    q_family = closed_family(n, q_rules)
    s_family = closed_family(n, s_rules)
    intersection = q_family & s_family
    failures = sorted(q_family - s_family, key=lambda state: (state.bit_count(), state))
    record = {
        "module_count": n,
        "profile_Q": profile_q,
        "profile_S": profile_s,
        "number_Q_closed": len(q_family),
        "number_S_closed": len(s_family),
        "number_bi_closed": len(intersection),
        "gaussian_pivot_successes": len(intersection),
        "gaussian_pivot_failures": len(failures),
        "smallest_Q_closed_not_S_closed": indices(failures[0], n),
        "first_ten_failures": [indices(state, n) for state in failures[:10]],
    }
    expected = EXPECTED[name]
    assert n == expected["n"]
    assert len(q_family) == expected["closed"]
    assert len(s_family) == expected["closed"]
    assert len(intersection) == expected["intersection"]
    assert record["smallest_Q_closed_not_S_closed"] == expected["smallest_failure"]
    return record


def build_payload() -> dict:
    with tempfile.TemporaryDirectory(prefix="coordinate-pivot-") as directory:
        temporary = Path(directory)
        cases = {name: compute_case(name, temporary) for name in CASES}
    return {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/coordinate_gaussian_pivot_probe.py"
        ),
        "field": "GF(2)",
        "module_convention": "right modules; QPA deterministic module numbering",
        "closure_conventions": {
            "Fac": "all Hom-image spans, hence quotients of arbitrary finite direct sums",
            "Sub": "independent joint-kernel criterion",
        },
        "interpretation": (
            "legal Gaussian unit pivots equal C; success means the same C is "
            "also S-closed, equivalently its coordinate ideal is left-projective"
        ),
        "scope": "three fixed mandatory controls, not a census",
        "cases": cases,
    }


def write_markdown(payload: dict, path: Path) -> None:
    rows = []
    for name, record in payload["cases"].items():
        rows.append(
            f"| {name} | {record['module_count']} | {record['number_Q_closed']} | "
            f"{record['number_bi_closed']} | {record['gaussian_pivot_failures']} | "
            f"`{record['smallest_Q_closed_not_S_closed']}` |"
        )
    text = f"""# Coordinate Gaussian-pivot controls

Date: {payload['date']}

Command: `{payload['command']}`

Conventions: `{payload['field']}`, {payload['module_convention']}.  Fac uses
{payload['closure_conventions']['Fac']}; Sub uses
{payload['closure_conventions']['Sub']}.

Interpretation: {payload['interpretation']}.

| case | #ind | #Q closed | pivot successes (=bi-closed) | pivot failures | smallest failure |
|---|---:|---:|---:|---:|---|
{chr(10).join(rows)}

The pivot extraction is therefore frozen to the input coordinate set and
succeeds only on the bi-closed locus.  In particular it fails on `11/24`
quotient-closed hereditary A3 states, `157/192` hereditary D4 states, and
`9/20` lollipop states.

Scope: {payload['scope']}.
"""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    args = parser.parse_args()
    payload = build_payload()
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    write_markdown(payload, args.out_md)
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
