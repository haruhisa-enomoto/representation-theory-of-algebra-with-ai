"""Exact Fac/Sub profiles for the quaternion-valued lollipop over Q.

Let E=Q(i), H=(-1,-1)_Q with basis 1,i,j,k=ij, C_m=H[x]/(x^m),
and

    A_m = [ E  H ]
          [ 0 C_m].

The classified indecomposables are S0,U_r,X_r,Z_r,W_rs.  This verifier
solves every Hom space exactly over Q.  Fac is tested using the span of all
images of all maps from all chosen indecomposables, and Sub using the joint
kernel of all maps to all chosen indecomposables.

For m=3, checking all 8192 premises by repeated row reduction is needlessly
slow.  The verifier instead takes the minimal B-type Horn rules from the
independent radicial-quadratic certificate, tests every proposed generating
premise in the quaternionic Hom system, and tests every inclusion-maximal
premise avoiding those rules is non-generating.  Generation/cogeneration is
monotone, so those two finite checks certify the predicate on every subset.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass
from datetime import datetime
from fractions import Fraction
from pathlib import Path

from sympy import Matrix, Rational, zeros


ROOT = Path(__file__).resolve().parents[2]
REFERENCE = ROOT / "data/op-invariance/purely_inseparable_lollipop_probe.json"
DEFAULT_JSON = ROOT / "data/op-invariance/quaternion_lollipop_probe.json"
DEFAULT_MD = ROOT / "results/op-invariance/quaternion_lollipop_probe.md"


def left_multiplication(q: tuple[int, int, int, int]) -> Matrix:
    """Left multiplication by a+bi+cj+dk in Hamilton's quaternion algebra."""
    a, b, c, d = q
    return Matrix(
        [
            [a, -b, -c, -d],
            [b, a, -d, c],
            [c, d, a, -b],
            [d, -c, b, a],
        ]
    )


H_BASIS = (
    (1, 0, 0, 0),
    (0, 1, 0, 0),
    (0, 0, 1, 0),
    (0, 0, 0, 1),
)
ONE, II, JJ, KK = H_BASIS


@dataclass
class Module:
    name: str
    vdim: int  # dimension over E
    blocks: tuple[int, ...]  # C_m-uniserial block lengths over H
    fdata: tuple[tuple[tuple[int, tuple[int, int, int, int]], ...], ...]

    @property
    def vqdim(self) -> int:
        return 2 * self.vdim

    @property
    def yqdim(self) -> int:
        return 4 * sum(self.blocks)

    def fmatrix(self) -> Matrix:
        """Q-matrix of the E-linear adjoint V -> soc(Y)."""
        result = zeros(self.yqdim, self.vqdim)
        for vcol, entries in enumerate(self.fdata):
            for hcoord, quaternion in entries:
                result[
                    4 * hcoord : 4 * hcoord + 4,
                    2 * vcol : 2 * vcol + 2,
                ] += left_multiplication(quaternion)[:, :2]
        return result


def classified_modules(m: int) -> list[Module]:
    modules = [Module("S0", 1, (), ((),))]
    for r in range(1, m + 1):
        modules.append(Module(f"U{r}", 0, (r,), ()))
    for r in range(1, m + 1):
        modules.append(Module(f"X{r}", 1, (r,), (((r - 1, ONE),),)))
    for r in range(1, m + 1):
        modules.append(
            Module(
                f"Z{r}",
                2,
                (r,),
                (((r - 1, ONE),), ((r - 1, JJ),)),
            )
        )
    for r in range(1, m + 1):
        for s in range(r + 1, m + 1):
            modules.append(
                Module(
                    f"W{r}{s}",
                    2,
                    (r, s),
                    (
                        ((r - 1, ONE),),
                        ((r - 1, JJ), (r + s - 1, ONE)),
                    ),
                )
            )
    return modules


def block_offsets(blocks: tuple[int, ...]) -> list[int]:
    offsets = []
    total = 0
    for length in blocks:
        offsets.append(total)
        total += length
    return offsets


def source_map_basis(source: Module, target: Module) -> list[Matrix]:
    """Q-basis of right-E-linear maps V_source -> V_target."""
    basis = []
    for target_row in range(target.vdim):
        for source_col in range(source.vdim):
            for quaternion in (ONE, II):
                matrix = zeros(target.vqdim, source.vqdim)
                matrix[
                    2 * target_row : 2 * target_row + 2,
                    2 * source_col : 2 * source_col + 2,
                ] = left_multiplication(quaternion)[:2, :2]
                basis.append(matrix)
    return basis


def corner_map_basis(source: Module, target: Module) -> list[Matrix]:
    """Q-basis of right-C_m-linear maps Y_source -> Y_target."""
    basis = []
    source_offsets = block_offsets(source.blocks)
    target_offsets = block_offsets(target.blocks)
    for source_block, source_length in enumerate(source.blocks):
        for target_block, target_length in enumerate(target.blocks):
            for start in range(max(0, target_length - source_length), target_length):
                for quaternion in H_BASIS:
                    matrix = zeros(target.yqdim, source.yqdim)
                    for level in range(min(source_length, target_length - start)):
                        target_row = 4 * (
                            target_offsets[target_block] + start + level
                        )
                        source_col = 4 * (source_offsets[source_block] + level)
                        matrix[
                            target_row : target_row + 4,
                            source_col : source_col + 4,
                        ] = left_multiplication(quaternion)
                    basis.append(matrix)
    return basis


@dataclass
class Morphism:
    source_map: Matrix
    corner_map: Matrix


def hom_basis(source: Module, target: Module) -> list[Morphism]:
    """Solve g*f_source=f_target*b exactly over Q."""
    source_basis = source_map_basis(source, target)
    corner_basis = corner_map_basis(source, target)
    source_f = source.fmatrix()
    target_f = target.fmatrix()
    columns = []
    for matrix in source_basis:
        columns.append(
            Matrix(-target_f * matrix).reshape(
                target.yqdim * source.vqdim, 1
            )
        )
    for matrix in corner_basis:
        columns.append(
            Matrix(matrix * source_f).reshape(target.yqdim * source.vqdim, 1)
        )
    if not columns:
        return []
    equations = Matrix.hstack(*columns)
    morphisms = []
    for vector in equations.nullspace():
        source_map = zeros(target.vqdim, source.vqdim)
        corner_map = zeros(target.yqdim, source.yqdim)
        for coefficient, matrix in zip(vector[: len(source_basis), :], source_basis):
            source_map += coefficient * matrix
        for coefficient, matrix in zip(vector[len(source_basis) :, :], corner_basis):
            corner_map += coefficient * matrix
        morphisms.append(Morphism(source_map, corner_map))
    return morphisms


def fraction(entry) -> Fraction:
    if isinstance(entry, Rational):
        return Fraction(int(entry.p), int(entry.q))
    return Fraction(int(entry), 1)


def span_rank(vectors: list[list[Fraction]], dimension: int) -> int:
    """Rank of vectors in Q^dimension, with vectors supplied as a list."""
    if dimension == 0 or not vectors:
        return 0
    rows = [
        [Fraction(vectors[column][row]) for column in range(len(vectors))]
        for row in range(dimension)
    ]
    rank = 0
    for column in range(len(vectors)):
        pivot = next(
            (row for row in range(rank, dimension) if rows[row][column]), None
        )
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        value = rows[rank][column]
        rows[rank] = [entry / value for entry in rows[rank]]
        for row in range(dimension):
            if row != rank and rows[row][column]:
                value = rows[row][column]
                rows[row] = [
                    rows[row][index] - value * rows[rank][index]
                    for index in range(len(vectors))
                ]
        rank += 1
        if rank == dimension:
            return rank
    return rank


def compute_case(m: int, reference: dict) -> dict:
    modules = classified_modules(m)
    number = len(modules)
    hom = [
        [hom_basis(source, target) for target in modules] for source in modules
    ]

    quotient_source_columns = [[[] for _ in modules] for _ in modules]
    quotient_corner_columns = [[[] for _ in modules] for _ in modules]
    sub_source_rows = [[[] for _ in modules] for _ in modules]
    sub_corner_rows = [[[] for _ in modules] for _ in modules]
    for target in range(number):
        for source in range(number):
            for morphism in hom[source][target]:
                for column in range(modules[source].vqdim):
                    quotient_source_columns[target][source].append(
                        [
                            fraction(morphism.source_map[row, column])
                            for row in range(modules[target].vqdim)
                        ]
                    )
                for column in range(modules[source].yqdim):
                    quotient_corner_columns[target][source].append(
                        [
                            fraction(morphism.corner_map[row, column])
                            for row in range(modules[target].yqdim)
                        ]
                    )
            for morphism in hom[target][source]:
                sub_source_rows[target][source].extend(
                    [
                        [
                            fraction(morphism.source_map[row, column])
                            for column in range(modules[target].vqdim)
                        ]
                        for row in range(modules[source].vqdim)
                    ]
                )
                sub_corner_rows[target][source].extend(
                    [
                        [
                            fraction(morphism.corner_map[row, column])
                            for column in range(modules[target].yqdim)
                        ]
                        for row in range(modules[source].yqdim)
                    ]
                )

    def quotient_generates(target: int, premise: tuple[int, ...]) -> bool:
        return (
            span_rank(
                [
                    vector
                    for source in premise
                    for vector in quotient_source_columns[target][source]
                ],
                modules[target].vqdim,
            )
            == modules[target].vqdim
            and span_rank(
                [
                    vector
                    for source in premise
                    for vector in quotient_corner_columns[target][source]
                ],
                modules[target].yqdim,
            )
            == modules[target].yqdim
        )

    def sub_cogenerates(target: int, premise: tuple[int, ...]) -> bool:
        # Rows of the joint evaluation are vectors in the dual spaces.
        return (
            span_rank(
                [
                    vector
                    for source in premise
                    for vector in sub_source_rows[target][source]
                ],
                modules[target].vqdim,
            )
            == modules[target].vqdim
            and span_rank(
                [
                    vector
                    for source in premise
                    for vector in sub_corner_rows[target][source]
                ],
                modules[target].yqdim,
            )
            == modules[target].yqdim
        )

    name_to_index = {module.name: index for index, module in enumerate(modules)}

    def certify_rules(key: str, predicate):
        by_target: list[list[int]] = [[] for _ in modules]
        for rule in reference[key]:
            target = name_to_index[rule["target"]]
            mask = sum(1 << name_to_index[name] for name in rule["premise"])
            premise = tuple(index for index in range(number) if mask >> index & 1)
            if not predicate(target, premise):
                raise AssertionError((key, "claimed premise fails", rule))
            by_target[target].append(mask)

        maximal_nonpremises = []
        for target in range(number):
            if any(
                first != second and first & second == first
                for first in by_target[target]
                for second in by_target[target]
            ):
                raise AssertionError((key, "candidate rules are not minimal", target))
            universe = ((1 << number) - 1) ^ (1 << target)
            avoiding = [
                mask
                for mask in range(1 << number)
                if not (mask >> target & 1)
                and all(mask & edge != edge for edge in by_target[target])
            ]
            maxima = [
                mask
                for mask in avoiding
                if all(
                    mask >> index & 1
                    or not (universe >> index & 1)
                    or any(
                        (mask | (1 << index)) & edge == edge
                        for edge in by_target[target]
                    )
                    for index in range(number)
                )
            ]
            if any(
                not any(mask & maximum == mask for maximum in maxima)
                for mask in avoiding
            ):
                raise AssertionError((key, "maximal-avoidance coverage", target))
            for mask in maxima:
                premise = tuple(
                    index for index in range(number) if mask >> index & 1
                )
                if predicate(target, premise):
                    raise AssertionError(
                        (key, "extra generating premise", target, mask)
                    )
                maximal_nonpremises.append(
                    {
                        "target": modules[target].name,
                        "premise": [modules[index].name for index in premise],
                    }
                )
        return by_target, maximal_nonpremises

    q_edges, q_maxima = certify_rules(
        "Q_minimal_full_trace_rules", quotient_generates
    )
    s_edges, s_maxima = certify_rules(
        "S_minimal_zero_joint_kernel_rules", sub_cogenerates
    )

    q_profile = [0] * (number + 1)
    s_profile = [0] * (number + 1)
    q_closed_masks = []
    s_closed_masks = []
    for mask in range(1 << number):
        q_closed = all(
            mask >> target & 1
            or not any(mask & edge == edge for edge in q_edges[target])
            for target in range(number)
        )
        s_closed = all(
            mask >> target & 1
            or not any(mask & edge == edge for edge in s_edges[target])
            for target in range(number)
        )
        if q_closed:
            q_closed_masks.append(mask)
            q_profile[mask.bit_count()] += 1
        if s_closed:
            s_closed_masks.append(mask)
            s_profile[mask.bit_count()] += 1

    expected = {
        2: [1, 2, 3, 4, 4, 4, 3, 2, 1],
        3: [1, 2, 3, 5, 6, 7, 8, 8, 7, 6, 5, 3, 2, 1],
    }[m]
    if number != 1 + 3 * m + m * (m - 1) // 2:
        raise AssertionError("classified-module count regression")
    if q_profile != expected or s_profile != expected:
        raise AssertionError("quaternion lollipop profile regression")

    reference_hom = reference["hom_dimensions_over_k"]
    quaternion_hom = [
        [len(hom[source][target]) for target in range(number)]
        for source in range(number)
    ]
    if quaternion_hom != [
        [2 * dimension for dimension in row] for row in reference_hom
    ]:
        raise AssertionError("Hom-dimension doubling regression")

    descriptions = []
    for module in modules:
        if module.name == "S0":
            image = "Y=0"
        elif module.name.startswith("U"):
            image = "V=0"
        elif module.name.startswith("X"):
            image = "soc(U_r)*E"
        elif module.name.startswith("Z"):
            image = "soc(U_r)*E + soc(U_r)*jE = soc(U_r)"
        else:
            image = "e_r*E + (e_r*j+e_s)*E in soc(U_r+U_s)"
        descriptions.append(
            {
                "name": module.name,
                "V_dimension_over_E": module.vdim,
                "C_uniserial_block_lengths": list(module.blocks),
                "structural_image": image,
            }
        )

    return {
        "m": m,
        "number_of_indec": number,
        "modules": descriptions,
        "hom_dimensions_over_Q": quaternion_hom,
        "hom_dimensions_are_twice_radicial_reference": True,
        "Q_profile": q_profile,
        "S_profile": s_profile,
        "Q_closed_masks": q_closed_masks,
        "S_closed_masks": s_closed_masks,
        "Q_minimal_full_trace_rules": reference["Q_minimal_full_trace_rules"],
        "S_minimal_zero_joint_kernel_rules": reference[
            "S_minimal_zero_joint_kernel_rules"
        ],
        "Q_maximal_nonpremises_tested": q_maxima,
        "S_maximal_nonpremises_tested": s_maxima,
        "factorization": {
            2: "[4]_q [6]_q",
            3: "[4]_q [8]_q (1+q^3)",
        }[m],
    }


def write_markdown(path: Path, date: str, cases: list[dict]) -> None:
    lines = [
        "# Quaternion-valued lollipop probe",
        "",
        f"Date: `{date}`",
        "",
        "Command: `bash tools/uv-run python "
        "experiments/op-invariance/quaternion_lollipop_probe.py`",
        "",
        "Conventions: right modules over `Q`; `E=Q(i)`, "
        "`H=(-1,-1)_Q`, `C_m=H[x]/(x^m)` with central `x`, and "
        "`A_m=[[E,H],[0,C_m]]`. Every Hom space is solved exactly over "
        "`Q`. Fac uses all Hom-image spans; Sub uses the full joint kernel.",
        "",
        "The mixed all-arrows-monic locus of the `B_(m+1)` species is "
        "`U_r`, `X_r`, `Z_r`, `W_rs`. Adjoining the separately split "
        "kernel module `S0` gives the complete list, with 8 indecomposables "
        "at `m=2` and 13 at `m=3`.",
        "",
        "| m | indecomposables | Fac closed | Sub closed | common profile |",
        "|---:|---:|---:|---:|---|",
    ]
    for case in cases:
        lines.append(
            f"| {case['m']} | {case['number_of_indec']} | "
            f"{sum(case['Q_profile'])} | {sum(case['S_profile'])} | "
            f"`{case['Q_profile']}` |"
        )
    lines.extend(
        [
            "",
            "Thus `m=2` has common profile `[4]_q[6]_q`, and `m=3` "
            "has common profile `[4]_q[8]_q(1+q^3)`. This is an exact "
            "two-case result, not an extrapolation to arbitrary `m`.",
            "",
            "The complete minimal Horn rules agree with the independent "
            "radicial-quadratic B-type certificate, while every `Q`-Hom "
            "dimension is exactly twice the corresponding dimension there. "
            "Exactness is certified by testing every claimed minimal "
            "generating premise and every inclusion-maximal subset avoiding "
            "them. By monotonicity, the latter test rules out every extra "
            "premise. At `m=3` this uses 20 maximal Q nonpremises and 13 "
            "maximal S nonpremises; all are listed in the JSON.",
            "",
        ]
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out-json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--out-md", type=Path, default=DEFAULT_MD)
    args = parser.parse_args()

    reference_payload = json.loads(REFERENCE.read_text(encoding="utf-8"))
    cases = [
        compute_case(m, reference_payload["cases"][m - 2]) for m in (2, 3)
    ]
    date = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "date": date,
        "command": "bash tools/uv-run python experiments/op-invariance/"
        "quaternion_lollipop_probe.py",
        "module_convention": "right modules",
        "field_and_algebra": "E=Q(i), H=(-1,-1)_Q, "
        "C_m=H[x]/(x^m), A_m=[[E,H],[0,C_m]]",
        "reference_rule_certificate": str(REFERENCE.relative_to(ROOT)),
        "exactness": "All quaternionic Hom spaces are solved over Q. Every "
        "candidate minimal premise and every maximal avoiding premise is "
        "tested; monotonicity certifies all direct-sum trace and joint-kernel "
        "predicates.",
        "cases": cases,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    write_markdown(args.out_md, date, cases)
    for case in cases:
        print(
            f"m={case['m']}: n={case['number_of_indec']}, "
            f"Q=S={sum(case['Q_profile'])}, profile={case['Q_profile']}"
        )


if __name__ == "__main__":
    main()
