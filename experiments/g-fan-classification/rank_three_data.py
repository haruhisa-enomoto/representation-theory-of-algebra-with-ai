"""Reconstruct the numerical census in arXiv:2508.18678v1, Section 5.

This enumerates finite integer data and checks the published table; it does
not perform algebra/module computations or independently prove realization.
Run from the repository root with uv run python and --out PATH.
"""

from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
from itertools import permutations, product
import json
from pathlib import Path
import platform
import re
import sys
import time


CODES = ("000", "110", "120", "210", "111", "121", "211")
PAIRS = tuple((i, j) for i in range(3) for j in range(3) if i != j)
PAIR_INDEX = {pair: i for i, pair in enumerate(PAIRS)}
ORTHANT_DATA = (
    ("000", "000"),  # d(0)
    ("111", "000"),
    ("121", "000"),
    ("211", "000"),
    ("111", "110"),
    ("111", "120"),
    ("211", "210"),
    ("111", "111"),
    ("211", "111"),
    ("211", "211"),
    ("121", "110"),
    ("121", "120"),
    ("111", "121"),
    ("211", "121"),
)
ORTHANT_INDEX = {pair: i for i, pair in enumerate(ORTHANT_DATA)}
ALLOWED_PAIRS = set(ORTHANT_DATA) | {pair[::-1] for pair in ORTHANT_DATA}
GROUP = tuple((p, opposite) for p in permutations(range(3)) for opposite in (False, True))


def transform(data: tuple[str, ...], p: tuple[int, ...], opposite: bool) -> tuple[str, ...]:
    """p lists old vertices in new order; opposite transposes and swaps l,r."""
    if opposite:
        return tuple(
            (code := data[PAIR_INDEX[p[j], p[i]]])[1] + code[0] + code[2]
            for i, j in PAIRS
        )
    return tuple(data[PAIR_INDEX[p[i], p[j]]] for i, j in PAIRS)


def orbit(data: tuple[str, ...]) -> set[tuple[str, ...]]:
    return {transform(data, p, opposite) for p, opposite in GROUP}


def gen_a(data: tuple[str, ...]) -> bool:
    """Table 1 and Proposition Gen A in 5_proof_mainthm.tex:32–105."""
    d12, d13, _d21, _d23, d31, d32 = data
    pair = (d12, d32)
    if pair not in ALLOWED_PAIRS:
        return False
    m = ORTHANT_INDEX.get(pair)
    # The reversed orientation is tested by another permutation in GROUP.
    if m is None:
        return True
    if m == 0:
        return True
    if d12[2] != "1" and d32[2] != "1":
        return False
    if m in (1, 3):
        return d31 == "000" or d31[2] == "1"
    if m == 2:
        return d31 == "000" and d13[2] == "0"
    if m in (4, 6):
        return d31 in ("211", "111")
    if m == 5:
        return d31 == "121" and d13[2] == "0"
    if m == 7:
        return d31 not in ("211", "210") and d13 not in ("211", "210")
    if m == 8:
        return d31 not in ("211", "210") and d13 != "000"
    if m == 9:
        return d31 != "000" and d13 != "000"
    if m == 10:
        return d31 == "211" if d13[2] == "0" else d31 in ("211", "111")
    if m == 11:
        return d31 == "121" and d13[2] == "1"
    if m == 12:
        return d31 in ("110", "120", "000") and d13 == "000"
    if m == 13:
        return d31 in ("110", "120", "000") and d13 == "210"
    raise AssertionError(m)


def gen_x(data: tuple[str, ...]) -> bool:
    """True if Proposition Gen X, in this orientation, excludes the datum."""
    d12, d13, d21, d23, _d31, d32 = data
    return (
        d12 == "211" and d13 == "210" and d23 == "211" and d32 == "111"
    ) or (
        d12 == "211" and d13 == "110" and d21 == "111" and d23 == "121" and d32[2] == "0"
    )


def published_data(source: Path) -> dict[tuple[str, ...], int]:
    """Read numerical matrices, not drawings or algebra presentations."""
    result = {}
    for path in sorted((source / "Tables/Figures_61alg_poly").glob("poly*.tex")):
        text = "\n".join(line.split("%", 1)[0] for line in path.read_text().splitlines())
        number = int(re.search(r"poly(\d+)v", path.name).group(1))
        matrices = re.findall(r"\\begin\{bmatrix\}(.*?)\\end\{bmatrix\}", text, re.S)
        matches = [tuple(re.findall(r"\b[012]{3}\b", matrix)) for matrix in matrices]
        matches = [data for data in matches if len(data) == 6 and set(data) <= set(CODES)]
        if len(matches) != 1:
            raise ValueError(f"Expected one numerical data matrix in {path}: {matches}")
        canonical = min(orbit(matches[0]))
        if canonical in result:
            raise ValueError(f"Duplicate source orbit: {result[canonical]}, {number}")
        result[canonical] = number
    if set(result.values()) != set(range(1, 62)):
        raise ValueError("Source table must contain exactly entries 1 through 61")
    return result


def reconstruct(source: Path) -> dict:
    start = time.monotonic()
    candidates = {}
    labelled = 0
    # Check cheap oriented constraints before generating the full orbit.
    for data in product(CODES, repeat=6):
        if not gen_a(data):
            continue
        images = orbit(data)
        if not all(gen_a(image) for image in images):
            continue
        labelled += 1
        canonical = min(images)
        if canonical not in candidates:
            candidates[canonical] = {
                "data": list(canonical),
                "orbit_size": len(images),
                "excluded_by_gen_x": any(gen_x(image) for image in images),
            }
    published = published_data(source)
    admitted = {data for data, row in candidates.items() if not row["excluded_by_gen_x"]}
    if admitted != set(published):
        raise AssertionError({"not_in_source": sorted(admitted - set(published)), "missing": sorted(set(published) - admitted)})
    if len(candidates) != 66:
        raise AssertionError(f"Expected 66 orbits; got {len(candidates)}")
    if labelled != sum(row["orbit_size"] for row in candidates.values()):
        raise AssertionError("Orbit sizes do not cover the labelled census")
    for data, row in candidates.items():
        row["source_table_number"] = published.get(data)
    return {
        "scope": "All 7^6 numerical data, Table 1 and every symmetry of Propositions Gen A and Gen X; source-table comparison only, not an independent realization proof",
        "source": "arXiv:2508.18678v1",
        "date": datetime.now().astimezone().isoformat(),
        "python": platform.python_version(),
        "command": [sys.executable, *sys.argv],
        "pairs_zero_based": PAIRS,
        "codes": CODES,
        "raw_data": len(CODES) ** 6,
        "labelled_candidates": labelled,
        "candidate_orbits": len(candidates),
        "excluded_orbits": len(candidates) - len(admitted),
        "admitted_orbits": len(admitted),
        "admitted_labelled_data": sum(candidates[data]["orbit_size"] for data in admitted),
        "orbit_size_histogram": dict(sorted(Counter(row["orbit_size"] for row in candidates.values()).items())),
        "source_table_matches": True,
        "elapsed_seconds": time.monotonic() - start,
        "candidates": [candidates[data] for data in sorted(candidates)],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=Path("references/items/arxiv/2508.18678v1/source"))
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    result = reconstruct(args.source)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({key: value for key, value in result.items() if key != "candidates"}, indent=2))


if __name__ == "__main__":
    main()
