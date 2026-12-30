"""Test pretorsion incidence as a possible linear proof of OP.

Rows are quotient-closed classes, columns are submodule-closed classes, and
an entry is one exactly for a pretorsion pair.  The script tests raw ranks,
the quotient by equal partner neighbourhoods, and the rank filtration.

This is a fixed diagnostic over the stored exact pretorsion censuses, not a
new algebra census.
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
INPUTS = (
    ROOT / "data/pretorsion_residual_qpa.json",
    ROOT / "data/pretorsion_residual_qpa_a5_linear.json",
    ROOT / "data/pretorsion-partner/pretorsion_census_dynkin_d.json",
)
OUT_JSON = ROOT / "data/op-invariance/pretorsion_incidence_obstruction.json"
OUT_MD = ROOT / "results/op-invariance/pretorsion_incidence_obstruction.md"
PRIMES = (2, 3, 5, 1_000_003)


def modular_rank(rows: list[set[int]], prime: int) -> int:
    """Sparse Gaussian rank over the prime field."""
    pivots: dict[int, dict[int, int]] = {}
    for support in rows:
        row = {column: 1 for column in support}
        while row:
            pivot = min(row)
            old = pivots.get(pivot)
            if old is None:
                inverse = pow(row[pivot], -1, prime)
                if inverse != 1:
                    row = {
                        column: coefficient * inverse % prime
                        for column, coefficient in row.items()
                    }
                pivots[pivot] = row
                break
            factor = row[pivot]
            for column, coefficient in old.items():
                new = (row.get(column, 0) - factor * coefficient) % prime
                if new:
                    row[column] = new
                else:
                    row.pop(column, None)
    return len(pivots)


def polynomial(fiber: list[int]) -> tuple[tuple[int, int], ...]:
    return tuple(sorted(Counter(mask.bit_count() for mask in fiber).items()))


def polynomial_string(value: tuple[tuple[int, int], ...]) -> str:
    terms = []
    for degree, coefficient in value:
        if degree == 0:
            monomial = "1"
        elif degree == 1:
            monomial = "q"
        else:
            monomial = f"q^{degree}"
        terms.append(monomial if coefficient == 1 else f"{coefficient}*{monomial}")
    return "+".join(terms) if terms else "0"


def serialize_difference(
    difference: Counter[tuple[tuple[int, int], ...]],
) -> list[dict[str, int | str]]:
    return [
        {"polynomial": polynomial_string(value), "multiplicity": multiplicity}
        for value, multiplicity in sorted(difference.items())
    ]


def analyze_case(source: str, case: dict) -> dict:
    pairs = case["pretorsion_pairs"]
    q_masks = sorted({entry["T_mask"] for entry in pairs})
    s_masks = sorted({entry["F_mask"] for entry in pairs})
    if len(q_masks) != case["qclosed_count"] or len(s_masks) != case["sclosed_count"]:
        raise AssertionError("pretorsion relation omitted a closure-system vertex")
    if len(q_masks) != len(s_masks):
        raise AssertionError("stored OP-positive control unexpectedly became rectangular")

    q_position = {mask: position for position, mask in enumerate(q_masks)}
    s_position = {mask: position for position, mask in enumerate(s_masks)}
    rows = [set() for _ in q_masks]
    for entry in pairs:
        rows[q_position[entry["T_mask"]]].add(s_position[entry["F_mask"]])
    columns = [set() for _ in s_masks]
    for row, support in enumerate(rows):
        for column in support:
            columns[column].add(row)

    row_fibers: dict[tuple[int, ...], list[int]] = defaultdict(list)
    for mask, support in zip(q_masks, rows, strict=True):
        row_fibers[tuple(sorted(support))].append(mask)
    column_fibers: dict[tuple[int, ...], list[int]] = defaultdict(list)
    for mask, support in zip(s_masks, columns, strict=True):
        column_fibers[tuple(sorted(support))].append(mask)

    row_polynomials = Counter(polynomial(fiber) for fiber in row_fibers.values())
    column_polynomials = Counter(polynomial(fiber) for fiber in column_fibers.values())
    row_only = row_polynomials - column_polynomials
    column_only = column_polynomials - row_polynomials

    maximum_degree = max(
        max(mask.bit_count() for mask in q_masks),
        max(mask.bit_count() for mask in s_masks),
    )
    prefix_data = {}
    for prime in PRIMES:
        q_prefix = [
            modular_rank(
                [
                    support
                    for mask, support in zip(q_masks, rows, strict=True)
                    if mask.bit_count() <= degree
                ],
                prime,
            )
            for degree in range(maximum_degree + 1)
        ]
        s_prefix = [
            modular_rank(
                [
                    support
                    for mask, support in zip(s_masks, columns, strict=True)
                    if mask.bit_count() <= degree
                ],
                prime,
            )
            for degree in range(maximum_degree + 1)
        ]
        q_increments = [q_prefix[0]] + [
            right - left for left, right in zip(q_prefix, q_prefix[1:])
        ]
        s_increments = [s_prefix[0]] + [
            right - left for left, right in zip(s_prefix, s_prefix[1:])
        ]
        prefix_data[str(prime)] = {
            "Q_rank_increments": q_increments,
            "S_rank_increments": s_increments,
            "equal": q_increments == s_increments,
        }

    ranks = {str(prime): modular_rank(rows, prime) for prime in PRIMES}
    exact_rank = None
    determinant = None
    if len(q_masks) <= 24:
        dense = [
            [int(column in support) for column in range(len(s_masks))]
            for support in rows
        ]
        matrix = sp.Matrix(dense)
        exact_rank = matrix.rank()
        determinant = int(matrix.det())

    return {
        "source": source,
        "case": case["case"],
        "module_count": case["module_count"],
        "Q_count": len(q_masks),
        "S_count": len(s_masks),
        "pretorsion_pair_count": len(pairs),
        "incidence_rank_mod_prime": ranks,
        "exact_Q_rank_when_computed": exact_rank,
        "exact_determinant_when_computed": determinant,
        "equal_partner_neighborhood_quotient": {
            "Q_class_count": len(row_fibers),
            "S_class_count": len(column_fibers),
            "fiber_rank_polynomial_multisets_equal": not row_only and not column_only,
            "Q_only_fiber_polynomials": serialize_difference(row_only),
            "S_only_fiber_polynomials": serialize_difference(column_only),
        },
        "rank_filtered_incidence": prefix_data,
    }


def a2_symbolic_certificate(case: dict) -> dict:
    pairs = case["pretorsion_pairs"]
    q_masks = sorted({entry["T_mask"] for entry in pairs})
    s_masks = sorted({entry["F_mask"] for entry in pairs})
    q_position = {mask: position for position, mask in enumerate(q_masks)}
    s_position = {mask: position for position, mask in enumerate(s_masks)}
    rows = [set() for _ in q_masks]
    for entry in pairs:
        rows[q_position[entry["T_mask"]]].add(s_position[entry["F_mask"]])
    dense = [
        [int(column in support) for column in range(len(s_masks))]
        for support in rows
    ]
    matrix = sp.Matrix(dense)

    q = sp.symbols("q")
    module_variables = sp.symbols(f"x0:{case['module_count']}")
    middle_variables = sp.symbols(f"z0:{1 << case['module_count']}")

    weighted_by_size = sp.Matrix(
        [
            [
                q ** ((q_mask & s_mask).bit_count()) if column in support else 0
                for column, s_mask in enumerate(s_masks)
            ]
            for q_mask, support in zip(q_masks, rows, strict=True)
        ]
    )
    weighted_multiplicatively = sp.Matrix(
        [
            [
                sp.prod(
                    module_variables[index]
                    for index in range(case["module_count"])
                    if (q_mask & s_mask) >> index & 1
                )
                if column in support
                else 0
                for column, s_mask in enumerate(s_masks)
            ]
            for q_mask, support in zip(q_masks, rows, strict=True)
        ]
    )
    weighted_by_middle = sp.Matrix(
        [
            [
                middle_variables[q_mask & s_mask] if column in support else 0
                for column, s_mask in enumerate(s_masks)
            ]
            for q_mask, support in zip(q_masks, rows, strict=True)
        ]
    )
    middle_kernel = weighted_by_middle.nullspace()
    if len(middle_kernel) != 1:
        raise AssertionError("A2 independent-middle kernel changed")

    return {
        "Q_masks": q_masks,
        "S_masks": s_masks,
        "incidence_matrix": dense,
        "rank_over_Q": matrix.rank(),
        "right_kernel_over_Q": [[str(entry) for entry in vector] for vector in matrix.nullspace()],
        "left_kernel_over_Q": [
            [str(entry) for entry in vector] for vector in matrix.T.nullspace()
        ],
        "det_weighted_by_intersection_cardinality": str(sp.factor(weighted_by_size.det())),
        "det_weighted_multiplicatively_by_intersection": str(
            sp.factor(weighted_multiplicatively.det())
        ),
        "det_weighted_by_independent_middle_variable": str(
            sp.factor(weighted_by_middle.det())
        ),
        "independent_middle_generic_rank": weighted_by_middle.rank(),
        "independent_middle_right_kernel": [
            [str(sp.factor(entry)) for entry in vector] for vector in middle_kernel
        ],
    }


def main() -> None:
    records = []
    a2_case = None
    for path in INPUTS:
        data = json.loads(path.read_text(encoding="utf-8"))
        for case in data["cases"]:
            records.append(analyze_case(path.name, case))
            if case["case"] == "A2_hereditary":
                a2_case = case
    if a2_case is None:
        raise AssertionError("A2 control is absent")

    symbolic = a2_symbolic_certificate(a2_case)
    if symbolic["rank_over_Q"] != 5:
        raise AssertionError("A2 incidence obstruction regressed")

    mandatory_failures = {
        record["case"]: not record["equal_partner_neighborhood_quotient"][
            "fiber_rank_polynomial_multisets_equal"
        ]
        for record in records
        if record["case"] in {"A3_fork_hereditary", "lollipop_rad3", "D4_0in_hereditary"}
    }
    if mandatory_failures != {
        "A3_fork_hereditary": True,
        "lollipop_rad3": True,
        "D4_0in_hereditary": True,
    }:
        raise AssertionError("mandatory equal-neighborhood obstruction regressed")

    now = datetime.now().astimezone().isoformat(timespec="seconds")
    command = (
        "bash tools/uv-run python "
        "experiments/op-invariance/pretorsion_incidence_obstruction.py"
    )
    payload = {
        "schema": "pretorsion_incidence_obstruction_v1",
        "date": now,
        "command": command,
        "scope": (
            "fourteen fixed stored pretorsion controls; exact relation analysis, "
            "not a new algebra census"
        ),
        "module_convention": "right modules",
        "incidence_convention": (
            "rows L_Q(A), columns L_S(A), entry 1 iff (T,F) is a pretorsion pair"
        ),
        "A2_symbolic_obstruction": symbolic,
        "cases": records,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# Pretorsion-incidence obstruction to OP",
        "",
        f"Date: `{now}`",
        "",
        f"Command: `{command}`",
        "",
        "Rows are quotient-closed classes, columns are submodule-closed classes,",
        "and an entry is one exactly for a pretorsion pair.  Already for `A2`",
        "the `6 x 6` matrix has rational rank `5`.  Its determinant remains zero",
        "after weighting a pair by `q^|T cap F|`, by the product of variables in",
        "`T cap F`, or even by an independent variable for the full middle",
        "subcategory `T cap F`.",
        "",
        "The quotient by equal partner neighbourhoods does not repair the route:",
        "the multisets of rank-generating polynomials of its fibers already differ",
        "for the hereditary `A3` fork, the lollipop, and outward `D4`.",
        "",
        "| case | size | pairs | incidence ranks mod 2/3/5/1000003 | distinct Q/S neighbourhoods | fiber profiles match | filtered ranks match |",
        "|---|---:|---:|---|---|---|---|",
    ]
    for record in records:
        ranks = record["incidence_rank_mod_prime"]
        quotient = record["equal_partner_neighborhood_quotient"]
        filtered = all(
            item["equal"] for item in record["rank_filtered_incidence"].values()
        )
        lines.append(
            f"| `{record['case']}` | {record['Q_count']} | "
            f"{record['pretorsion_pair_count']} | "
            f"{ranks['2']}/{ranks['3']}/{ranks['5']}/{ranks['1000003']} | "
            f"{quotient['Q_class_count']}/{quotient['S_class_count']} | "
            f"{'yes' if quotient['fiber_rank_polynomial_multisets_equal'] else '**no**'} | "
            f"{'yes' if filtered else '**no**'} |"
        )
    lines.extend(
        [
            "",
            "Thus the unweighted incidence, its middle-weighted versions, and the",
            "canonical equal-neighbourhood/degree-filtration repairs do not yield a",
            "nondegenerate Q/S pairing.  Any pretorsion-based continuation must retain",
            "strictly more trace/reject data than the pair relation and its middle.",
            "",
        ]
    )
    OUT_MD.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    main()
