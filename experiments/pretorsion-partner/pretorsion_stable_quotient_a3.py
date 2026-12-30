#!/usr/bin/env python3
"""Certificate that a pretorsion stable quotient need not be preabelian.

Conventions: A = k(1 -> 2 -> 3), with interval modules M[a,b].  The
pretorsion pair is

    T = add(M11, M12, M13),
    F = add(M13, M22, M23, M33),
    Z = add(M13).

The ideal quotient is by all maps factoring through Z.  All indecomposable
Hom spaces in linear type A are zero- or one-dimensional, so the quotient
Hom table and the kernel-functor obstruction are field-independent.
"""

from __future__ import annotations

import json
from itertools import product
from typing import Any

from subcat.qpa_pipeline_lib import REPO_ROOT


OUTPUT = REPO_ROOT / "data/pretorsion-partner/pretorsion_stable_quotient_a3.json"
MARKDOWN = REPO_ROOT / "results/pretorsion-partner/pretorsion_stable_quotient_a3.md"
INPUT = REPO_ROOT / "data/pretorsion_residual_qpa.json"

Interval = tuple[int, int]


def intervals(n: int) -> list[Interval]:
    return [(a, b) for a in range(1, n + 1) for b in range(a, n + 1)]


def hom(source: Interval, target: Interval) -> bool:
    a, b = source
    c, d = target
    return c <= a <= d <= b


def composite_nonzero(
    source: Interval, middle: Interval, target: Interval
) -> bool:
    if not (hom(source, middle) and hom(middle, target)):
        return False
    source_left, _ = source
    _, target_right = target
    return source_left <= target_right


def factors_through(
    source: Interval, target: Interval, trivial: set[Interval]
) -> bool:
    return hom(source, target) and any(
        composite_nonzero(source, z_object, target) for z_object in trivial
    )


def quotient_hom(
    source: Interval, target: Interval, trivial: set[Interval]
) -> bool:
    return hom(source, target) and not factors_through(source, target, trivial)


def quotient_composite_nonzero(
    source: Interval,
    middle: Interval,
    target: Interval,
    trivial: set[Interval],
) -> bool:
    return (
        quotient_hom(source, middle, trivial)
        and quotient_hom(middle, target, trivial)
        and composite_nonzero(source, middle, target)
        and not factors_through(source, target, trivial)
    )


def stored_pair_present(t_objects: set[Interval], f_objects: set[Interval]) -> bool:
    payload = json.loads(INPUT.read_text(encoding="utf-8"))
    case = next(
        row for row in payload["cases"] if row["case"] == "A3_linear_hereditary"
    )
    stored_intervals = []
    for module in case["modules"]:
        support = [
            vertex + 1
            for vertex, dimension in enumerate(module["dimension_vector"])
            if dimension
        ]
        stored_intervals.append((min(support), max(support)))
    t_mask = sum(
        1 << i for i, interval in enumerate(stored_intervals) if interval in t_objects
    )
    f_mask = sum(
        1 << i for i, interval in enumerate(stored_intervals) if interval in f_objects
    )
    return any(
        row["T_mask"] == t_mask and row["F_mask"] == f_mask
        for row in case["pretorsion_pairs"]
    )


def render(payload: dict[str, Any]) -> str:
    names = payload["survivors"]
    lines = [
        "# A pretorsion stable quotient that is not preabelian",
        "",
        "Conventions: `A = k(1 -> 2 -> 3)`; quotient by maps factoring",
        "through `Z = add(M13)`. The calculation is field-independent.",
        "",
        "Exact command:",
        "`bash tools/uv-run python experiments/pretorsion-partner/pretorsion_stable_quotient_a3.py`",
        "",
        f"Stored-QPA pretorsion-pair check: **{'pass' if payload['stored_pair_present'] else 'FAIL'}**.",
        "",
        "Quotient Hom dimensions (rows are sources, columns are targets):",
        "",
        "| | " + " | ".join(names) + " |",
        "|---|" + "---:|" * len(names),
    ]
    for name, row in zip(names, payload["quotient_hom_matrix"]):
        lines.append("| " + name + " | " + " | ".join(map(str, row)) + " |")
    lines.extend(
        [
            "",
            "For `p: M12 -> M11`, the pointwise dimension vector of its",
            f"kernel functor is `{payload['kernel_functor_vector']}`.",
            "The columns of the table are the indecomposable representable",
            "vectors, and no nonnegative sum of them equals this vector.",
            f"Representable: **{payload['kernel_functor_representable']}**.",
            "Thus `p` has no kernel in the ideal quotient, so the quotient",
            "is not preabelian.",
        ]
    )
    return "\n".join(lines) + "\n"


def main() -> None:
    all_objects = intervals(3)
    m11, m12, m13 = (1, 1), (1, 2), (1, 3)
    m22, m23, m33 = (2, 2), (2, 3), (3, 3)
    t_objects = {m11, m12, m13}
    f_objects = {m13, m22, m23, m33}
    trivial = {m13}
    survivors = [m11, m12, m22, m23, m33]
    names = [f"M{a}{b}" for a, b in survivors]

    hom_matrix = [
        [int(quotient_hom(source, target, trivial)) for target in survivors]
        for source in survivors
    ]
    p_source, p_target = m12, m11
    kernel_vector = tuple(
        int(
            quotient_hom(test, p_source, trivial)
            and not quotient_composite_nonzero(
                test, p_source, p_target, trivial
            )
        )
        for test in survivors
    )
    representable_vectors = [
        tuple(int(quotient_hom(test, target, trivial)) for test in survivors)
        for target in survivors
    ]
    representations = []
    for multiplicities in product(range(2), repeat=len(survivors)):
        vector = tuple(
            sum(
                multiplicity * representable_vectors[j][i]
                for j, multiplicity in enumerate(multiplicities)
            )
            for i in range(len(survivors))
        )
        if vector == kernel_vector:
            representations.append(multiplicities)

    payload = {
        "schema": "pretorsion_stable_quotient_a3_v1",
        "command": "bash tools/uv-run python experiments/pretorsion-partner/pretorsion_stable_quotient_a3.py",
        "conventions": {
            "algebra": "k(1->2->3)",
            "hom_rule": "Hom(M[a,b],M[c,d]) nonzero iff c<=a<=d<=b",
            "quotient_ideal": "maps factoring through add(M13)",
        },
        "input": str(INPUT.relative_to(REPO_ROOT)),
        "T": ["M11", "M12", "M13"],
        "F": ["M13", "M22", "M23", "M33"],
        "Z": ["M13"],
        "stored_pair_present": stored_pair_present(t_objects, f_objects),
        "survivors": names,
        "quotient_hom_matrix": hom_matrix,
        "map_without_kernel": {"source": "M12", "target": "M11"},
        "kernel_functor_vector": kernel_vector,
        "indecomposable_representable_vectors": {
            name: vector for name, vector in zip(names, representable_vectors)
        },
        "kernel_functor_representable": bool(representations),
        "representations": representations,
        "all_ambient_indec_objects_accounted_for": set(all_objects)
        == t_objects | f_objects,
    }
    assert payload["stored_pair_present"]
    assert payload["all_ambient_indec_objects_accounted_for"]
    assert kernel_vector == (0, 0, 1, 0, 0)
    assert not representations

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    MARKDOWN.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    summary = render(payload)
    MARKDOWN.write_text(summary, encoding="utf-8")
    print(summary, end="")


if __name__ == "__main__":
    main()
