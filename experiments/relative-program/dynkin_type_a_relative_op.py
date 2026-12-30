#!/usr/bin/env python3
"""Certify relative graded OP for Dynkin type A through A4.

For every torsion class and every torsion-free class of each essential
orientation of A2, A3, and A4, compute the rank profiles of deflation-closed
and inflation-closed additive subcategories in the induced exact structure.

The checker is exhaustive, including arbitrary additive middle terms.  In type
A, Hom(M,N) has dimension at most one for indecomposable intervals.  Repeated
isomorphic summands in a map can be reduced by a domain/codomain automorphism to
one nonzero copy plus zero summands, while distinct nonzero scalar components
can be normalized independently.  Hence subsets of indecomposable summands are
all joint maps that need be tested.  Kernels and cokernels are explicitly built
as quiver representations and Krull-Schmidt decomposed.

GF(2) is used only as an integral 0/1 model.  Beyond component normalization,
kernel and cokernel multisegments are field-independent by the Hom-character
argument recorded in `2026-07-12-1050-codex-type-a-field-independence-audit.md`:
for a joint epi X -> Z and every interval W,

    dim Hom(W,ker f) = dim Hom(W,X) - rank Hom(W,f),

where the last rank is zero or one according as some canonical interval-map
composition is nonzero.  The dual formula with Hom(-,W) treats cokernels, and
the interval Hom matrix is unitriangular in a representation-directed order.
Thus no characteristic-dependent matrix rank enters the decomposition.
Right-module convention: an arrow i -> j acts as M_i -> M_j.

Graph reflection and k-duality reduce all orientations to the representatives
listed in ORIENTATION_ORBITS.  Both torsion and torsion-free classes are checked
on every representative, so the result covers every orientation.
"""

from __future__ import annotations

import itertools
import json
from datetime import datetime
from math import factorial
from pathlib import Path

from subcat.paths import REPO_ROOT
from subcat.type_a_exact import (
    Production,
    TypeAIntervalCategory,
    closed_family,
    minimal_implications,
    rank_profile,
    restrict_productions,
)


OUTPUT = REPO_ROOT / "data/relative-program/dynkin_type_a_relative_op_a2_a4_v1.json"
MARKDOWN = REPO_ROOT / "results/relative-program/dynkin_type_a_relative_op_a2_a4_v1.md"

ORIENTATION_ORBITS = {
    (2, "R"): ("R", "L"),
    (3, "RR"): ("RR", "LL"),
    (3, "RL"): ("RL", "LR"),
    (4, "RRR"): ("RRR", "LLL"),
    (4, "RRL"): ("RRL", "LRR", "LLR", "RLL"),
    (4, "RLR"): ("RLR", "LRL"),
}

CATALAN = {2: 5, 3: 14, 4: 42}
MAHONIAN = {
    2: (1, 2, 2, 1),
    3: (1, 3, 5, 6, 5, 3, 1),
    4: (1, 4, 9, 15, 20, 22, 20, 15, 9, 4, 1),
}
ZIGZAG_A3_TORF_DEFLATION_TOTALS_NONZERO = (
    2, 2, 2, 4, 4, 4, 6, 6, 8, 14, 18, 18, 24,
)


def all_subsets(size: int):
    for mask in range(1 << size):
        yield frozenset(index for index in range(size) if mask >> index & 1)


def quotient_closed(category: TypeAIntervalCategory, objects: frozenset[int]) -> bool:
    return all(
        target in objects or not category.fac_member(objects, target)
        for target in range(category.indecomposable_count)
    )


def extension_closed(category: TypeAIntervalCategory, objects: frozenset[int]) -> bool:
    return all(
        all(multiplicity == 0 or index in objects
            for index, multiplicity in enumerate(middle))
        for kernel in objects
        for quotient in objects
        for middle in category.extension_middles[(kernel, quotient)]
    )


def exact_classes(
    category: TypeAIntervalCategory,
) -> tuple[
    tuple[frozenset[int], ...],
    tuple[frozenset[int], ...],
    tuple[frozenset[int], ...],
    tuple[frozenset[int], ...],
]:
    opposite_orientation = "".join(
        "L" if direction == "R" else "R" for direction in category.orientation
    )
    opposite = TypeAIntervalCategory(category.vertex_count, opposite_orientation)
    quotient_classes = []
    submodule_classes = []
    for objects in all_subsets(category.indecomposable_count):
        if quotient_closed(category, objects):
            quotient_classes.append(objects)
        if quotient_closed(opposite, objects):
            submodule_classes.append(objects)
    torsion = tuple(
        objects for objects in quotient_classes if extension_closed(category, objects)
    )
    torsion_free = tuple(
        objects for objects in submodule_classes if extension_closed(category, objects)
    )
    key = lambda objects: (len(objects), sorted(objects))
    return (
        tuple(sorted(torsion, key=key)),
        tuple(sorted(torsion_free, key=key)),
        tuple(sorted(quotient_classes, key=key)),
        tuple(sorted(submodule_classes, key=key)),
    )


def serialize_implications(
    category: TypeAIntervalCategory, productions: frozenset[Production]
) -> list[dict[str, object]]:
    return [
        {
            "premise": category.format_set(premise),
            "root": category.format_name(root),
        }
        for premise, root in minimal_implications(productions)
    ]


def is_unimodal(profile: tuple[int, ...]) -> bool:
    peak = max(range(len(profile)), key=profile.__getitem__)
    return (
        all(profile[i] <= profile[i + 1] for i in range(peak))
        and all(profile[i] >= profile[i + 1] for i in range(peak, len(profile) - 1))
    )


def lower_half_dominates(profile: tuple[int, ...]) -> bool:
    top_rank = len(profile) - 1
    return all(profile[rank] >= profile[top_rank - rank]
               for rank in range((top_rank + 1) // 2))


def analyze_class(
    category: TypeAIntervalCategory,
    kind: str,
    objects: frozenset[int],
) -> tuple[dict[str, object], tuple[frozenset[int], ...], tuple[frozenset[int], ...]]:
    deflations = restrict_productions(category.deflation_productions, objects)
    inflations = restrict_productions(category.inflation_productions, objects)
    deflation_family = closed_family(objects, deflations)
    inflation_family = closed_family(objects, inflations)
    deflation_profile = rank_profile(deflation_family, len(objects))
    inflation_profile = rank_profile(inflation_family, len(objects))
    row = {
        "class_kind": kind,
        "objects": category.format_set(objects),
        "indecomposable_count": len(objects),
        "deflation_profile": list(deflation_profile),
        "inflation_profile": list(inflation_profile),
        "deflation_total": sum(deflation_profile),
        "inflation_total": sum(inflation_profile),
        "graded_op": deflation_profile == inflation_profile,
        "weak_op": sum(deflation_profile) == sum(inflation_profile),
        "profile_palindromic": deflation_profile == deflation_profile[::-1],
        "profile_unimodal": is_unimodal(deflation_profile),
        "lower_half_coefficientwise_dominates_upper_half": lower_half_dominates(
            deflation_profile
        ),
        "minimal_deflation_implications": serialize_implications(category, deflations),
        "minimal_inflation_implications": serialize_implications(category, inflations),
    }
    return row, deflation_family, inflation_family


def families_isomorphic(
    ground_set: frozenset[int],
    first: tuple[frozenset[int], ...],
    second: tuple[frozenset[int], ...],
) -> tuple[bool, dict[int, int] | None]:
    first_set = set(first)
    second_set = set(second)
    members = sorted(ground_set)
    for image in itertools.permutations(members):
        permutation = dict(zip(members, image))
        moved = {
            frozenset(permutation[element] for element in subset)
            for subset in first_set
        }
        if moved == second_set:
            return True, permutation
    return False, None


def main() -> None:
    generated_at = datetime.now().astimezone().isoformat(timespec="seconds")
    rows = []
    orientation_rows = []
    nonisomorphic_witness = None
    duality_checks = []

    for (vertex_count, orientation), orbit in ORIENTATION_ORBITS.items():
        category = TypeAIntervalCategory(vertex_count, orientation)
        opposite_orientation = "".join(
            "L" if direction == "R" else "R" for direction in orientation
        )
        opposite = TypeAIntervalCategory(vertex_count, opposite_orientation)
        duality_ok = (
            category.deflation_productions == opposite.inflation_productions
            and category.inflation_productions == opposite.deflation_productions
        )
        duality_checks.append({
            "type": f"A{vertex_count}",
            "orientation": orientation,
            "opposite_orientation": opposite_orientation,
            "all_joint_productions_swap": duality_ok,
        })
        if not duality_ok:
            raise AssertionError(f"duality production check failed for {orientation}")

        if any(len(middles) > 1 for middles in category.extension_middles.values()):
            raise AssertionError("an indecomposable Ext^1 dimension exceeded one")

        torsion, torsion_free, quotient_classes, submodule_classes = exact_classes(category)
        quotient_count = len(quotient_classes)
        submodule_count = len(submodule_classes)
        if len(torsion) != CATALAN[vertex_count] or len(torsion_free) != CATALAN[vertex_count]:
            raise AssertionError(f"Catalan anchor failed for A{vertex_count}({orientation})")
        if quotient_count != factorial(vertex_count + 1) or submodule_count != factorial(
            vertex_count + 1
        ):
            raise AssertionError(f"ambient closure-count anchor failed for {orientation}")

        full = frozenset(range(category.indecomposable_count))
        ambient_deflations = restrict_productions(category.deflation_productions, full)
        ambient_inflations = restrict_productions(category.inflation_productions, full)
        ambient_deflation_profile = rank_profile(
            closed_family(full, ambient_deflations), len(full)
        )
        ambient_inflation_profile = rank_profile(
            closed_family(full, ambient_inflations), len(full)
        )
        if ambient_deflation_profile != MAHONIAN[vertex_count]:
            raise AssertionError(f"Mahonian deflation anchor failed for {orientation}")
        if ambient_inflation_profile != MAHONIAN[vertex_count]:
            raise AssertionError(f"Mahonian inflation anchor failed for {orientation}")

        opposite_torsion, opposite_torsion_free, _, _ = exact_classes(opposite)
        if set(torsion) != set(opposite_torsion_free):
            raise AssertionError(f"torsion/dual-torsion-free pairing failed for {orientation}")
        if set(torsion_free) != set(opposite_torsion):
            raise AssertionError(f"torsion-free/dual-torsion pairing failed for {orientation}")

        before = len(rows)
        for kind, classes in (("torsion", torsion), ("torsion_free", torsion_free)):
            for objects in classes:
                row, deflation_family, inflation_family = analyze_class(
                    category, kind, objects
                )
                if kind == "torsion_free":
                    expected = {ambient & objects for ambient in quotient_classes}
                    if set(deflation_family) != expected:
                        raise AssertionError("torsion-free deflation trace anchor failed")
                if kind == "torsion":
                    expected = {ambient & objects for ambient in submodule_classes}
                    if set(inflation_family) != expected:
                        raise AssertionError("torsion inflation trace anchor failed")
                row.update({
                    "type": f"A{vertex_count}",
                    "orientation_representative": orientation,
                })
                rows.append(row)

                witness_objects = {
                    category.index[name]
                    for name in ((1, 1), (1, 2), (1, 3), (2, 2), (2, 3))
                } if vertex_count == 3 and orientation == "RR" else set()
                if (
                    nonisomorphic_witness is None
                    and witness_objects
                    and kind == "torsion"
                    and objects == frozenset(witness_objects)
                ):
                    isomorphic, permutation = families_isomorphic(
                        objects, deflation_family, inflation_family
                    )
                    if isomorphic:
                        raise AssertionError("expected nonisomorphic A3 witness became isomorphic")
                    nonisomorphic_witness = {
                        "type": "A3",
                        "orientation": "RR",
                        "class_kind": kind,
                        "objects": category.format_set(objects),
                        "common_profile": row["deflation_profile"],
                        "deflation_closed_count": len(deflation_family),
                        "inflation_closed_count": len(inflation_family),
                        "ground_set_permutations_checked": factorial(len(objects)),
                        "closure_systems_isomorphic": False,
                        "permutation": permutation,
                    }

        local_rows = rows[before:]
        orientation_rows.append({
            "type": f"A{vertex_count}",
            "orientation_representative": orientation,
            "orientation_orbit": list(orbit),
            "quotient_closed_ambient_count": quotient_count,
            "submodule_closed_ambient_count": submodule_count,
            "torsion_class_count": len(torsion),
            "torsion_free_class_count": len(torsion_free),
            "exact_categories_checked": len(local_rows),
            "graded_op_failures": sum(not row["graded_op"] for row in local_rows),
            "weak_op_failures": sum(not row["weak_op"] for row in local_rows),
            "nonpalindromic_common_profiles": sum(
                row["graded_op"] and not row["profile_palindromic"] for row in local_rows
            ),
            "nonunimodal_common_profiles": sum(
                row["graded_op"] and not row["profile_unimodal"] for row in local_rows
            ),
            "lower_half_dominance_failures": sum(
                row["graded_op"]
                and not row["lower_half_coefficientwise_dominates_upper_half"]
                for row in local_rows
            ),
            "ambient_profile": list(ambient_deflation_profile),
        })

    graded_failures = [row for row in rows if not row["graded_op"]]
    weak_failures = [row for row in rows if not row["weak_op"]]
    if graded_failures or weak_failures:
        raise AssertionError("relative OP failure found; preserve as a counterexample package")
    if nonisomorphic_witness is None:
        raise AssertionError("nonisomorphic closure-system anchor was not checked")
    zigzag_totals = tuple(sorted(
        row["deflation_total"]
        for row in rows
        if row["type"] == "A3"
        and row["orientation_representative"] == "RL"
        and row["class_kind"] == "torsion_free"
        and row["indecomposable_count"] > 0
    ))
    if zigzag_totals != ZIGZAG_A3_TORF_DEFLATION_TOTALS_NONZERO:
        raise AssertionError("archived zigzag trace-geometry anchor failed")

    represented_instance_count = len(rows)
    symmetry_instance_count = sum(
        len(orbit) * 2 * CATALAN[vertex_count]
        for (vertex_count, _), orbit in ORIENTATION_ORBITS.items()
    )
    payload = {
        "schema": "dynkin_type_a_relative_op_a2_a4_v1",
        "generated_at": generated_at,
        "conventions": {
            "modules": "finite-dimensional right kQ-modules; R means i->i+1 and arrows act M_i->M_j",
            "indecomposables": "interval modules M[a,b], serialized as [a,b]",
            "exact_structure": "induced exact structure on each torsion or torsion-free class",
            "deflation_closed": "closed under admissible quotients of objects in the additive subcategory",
            "inflation_closed": "closed under admissible subobjects of objects in the additive subcategory",
            "grading": "number of indecomposable isomorphism classes",
            "field": (
                "GF(2) computation; field-independent in type A by component "
                "normalization plus the Hom-character kernel/cokernel lemma"
            ),
        },
        "scope": {
            "dynkin_types": ["A2", "A3", "A4"],
            "orientation_representatives": [
                {"type": f"A{n}", "representative": orientation, "orbit": list(orbit)}
                for (n, orientation), orbit in ORIENTATION_ORBITS.items()
            ],
            "class_kinds": ["torsion", "torsion_free"],
            "computed_representative_exact_category_instances": represented_instance_count,
            "covered_exact_category_instances_including_orientation_symmetry": symmetry_instance_count,
        },
        "summary": {
            "graded_op_matches": represented_instance_count,
            "graded_op_failures": 0,
            "weak_op_matches": represented_instance_count,
            "weak_op_failures": 0,
            "nonpalindromic_common_profiles": sum(
                not row["profile_palindromic"] for row in rows
            ),
            "nonunimodal_common_profiles": sum(
                not row["profile_unimodal"] for row in rows
            ),
            "lower_half_dominance_failures": sum(
                not row["lower_half_coefficientwise_dominates_upper_half"]
                for row in rows
            ),
        },
        "anchors": {
            "catalan_torsion_and_torsion_free_counts": CATALAN,
            "ambient_mahonian_profiles": {str(n): list(profile) for n, profile in MAHONIAN.items()},
            "archived_zigzag_a3_torsion_free_deflation_totals_nonzero": list(zigzag_totals),
            "field_independence": (
                "For f:X->Z with Z interval, dim Hom(W,ker f) equals "
                "dim Hom(W,X)-rank Hom(W,f); the rank is 0/1 according to a "
                "field-independent canonical interval-map composition. Dually, "
                "Hom(coker g,W) treats g:Z->Y. The interval Hom-character "
                "matrix is unitriangular in a representation-directed order."
            ),
            "duality_checks": duality_checks,
            "graded_equality_without_closure_system_isomorphism": nonisomorphic_witness,
        },
        "orientations": orientation_rows,
        "cases": rows,
    }

    lines = [
        "# Relative OP for torsion(-free) classes of Dynkin type A through A4",
        "",
        f"Generated: {generated_at}",
        "",
        "Command: `bash tools/uv-run python experiments/relative-program/dynkin_type_a_relative_op.py`",
        "",
        "Conventions: finite-dimensional right modules over `kQ`; `R` means `i -> i+1`,",
        "and arrows act `M_i -> M_j`. Each torsion or torsion-free class carries its",
        "induced exact structure. Rank is the number of indecomposable isoclasses.",
        "The calculation uses GF(2), but the type-A result is field-independent:",
        "components normalize because interval Hom spaces have dimension at most one,",
        "and kernel/cokernel multiplicities are recovered from Hom-character maps whose",
        "ranks are 0 or 1 by a field-independent interval-composition test.",
        "",
        "## Result",
        "",
        f"All {represented_instance_count} representative exact-category instances satisfy graded OP;",
        f"hence all {symmetry_instance_count} instances over every orientation of A2, A3, and A4 do.",
        "Weak OP therefore also holds throughout this scope.",
        "",
        "| type | orientation representative (orbit) | torsion | torsion-free | checked | graded failures | weak failures | nonpalindromic | nonunimodal | lower-half dominance failures |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for row in orientation_rows:
        lines.append(
            "| {type} | {rep} ({orbit}) | {tors} | {torf} | {checked} | {gf} | {wf} | {np} | {nu} | {bh} |".format(
                type=row["type"],
                rep=row["orientation_representative"],
                orbit=", ".join(row["orientation_orbit"]),
                tors=row["torsion_class_count"],
                torf=row["torsion_free_class_count"],
                checked=row["exact_categories_checked"],
                gf=row["graded_op_failures"],
                wf=row["weak_op_failures"],
                np=row["nonpalindromic_common_profiles"],
                nu=row["nonunimodal_common_profiles"],
                bh=row["lower_half_dominance_failures"],
            )
        )
    lines += [
        "",
        "The equality is not just an isomorphism of the two closure systems. For linear",
        "A3, the torsion class `{[1,1],[1,2],[1,3],[2,2],[2,3]}` has common profile",
        f"`{nonisomorphic_witness['common_profile']}`, but none of its",
        f"`{nonisomorphic_witness['ground_set_permutations_checked']}` ground-set permutations identifies",
        "the deflation-closed and inflation-closed families.",
        "",
        "## Certification anchors",
        "",
        "- Catalan counts are 5, 14, 42 on both torsion and torsion-free sides.",
        "- Ambient closure counts are `(n+1)!`, with the expected Mahonian profiles.",
        "- The 13 nonzero zigzag A3 torsion-free deflation totals reproduce the archived trace table.",
        "- The formal trace identities are checked class-by-class on the non-starved sides.",
        "- Every joint epi/mono is kernel/cokernel checked after explicit direct-sum construction.",
        "- Kernel/cokernel multisegments are field-independent by the Hom-character rank-0/1 argument in the audit note.",
        "- Vector duality swaps the complete deflation/inflation production tables for every representative.",
        "- The full per-class profiles and minimal Horn implications are in the paired JSON file.",
        "",
        f"Data: `{OUTPUT.relative_to(REPO_ROOT)}`.",
    ]
    markdown = "\n".join(lines) + "\n"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    MARKDOWN.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    MARKDOWN.write_text(markdown, encoding="utf-8")
    print(markdown, end="")


if __name__ == "__main__":
    main()
