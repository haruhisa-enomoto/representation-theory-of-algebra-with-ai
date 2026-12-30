"""Exact Xiao/Green Hall-antipode calculations for hereditary A2 and A3.

Convention
----------
For representations of an acyclic quiver over GF(q), let F^L_(M1,...,Mr)
count flags whose successive quotients from top to bottom are M1,...,Mr, and
let a_M=|Aut(M)|.  The twisted antipode used here is the operational
Takeuchi/Xiao formula

  S^t([M]) = sum_{r>=1} (-1)^r sum_(N,M_i != 0)
      q^(sum_{i<j}<dim M_i,dim M_j>)
      F^M_(M_i) F^N_(M_i) prod_i(a_Mi)/a_M [N].

This is obtained by applying both the Euler-twisted r-fold multiplication and
the Euler-twisted r-fold Green coproduct.  The strict inequality i<j is forced
by the operational definition: the r=1 term is -[M].  The untwisted formula
is computed alongside it by deleting the Euler power.

The implementation enumerates actual subrepresentation flags and actual
automorphism groups over the requested prime fields.  It is intentionally
small and fixed to the dimension vectors needed for the campaign tests.
"""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter
from dataclasses import dataclass
from datetime import datetime
from fractions import Fraction
from functools import lru_cache
from pathlib import Path


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_JSON = REPO_ROOT / "data/op-invariance/hall_antipode_small.json"
DEFAULT_MD = REPO_ROOT / "results/op-invariance/hall_antipode_small.md"

A2_NAMES = ("a", "b", "x")
A3_NAMES = ("a", "b", "c", "x", "y", "t")

A2_DIMS = ((1, 0), (0, 1), (1, 1))
A3_DIMS = (
    (1, 0, 0),
    (0, 1, 0),
    (0, 0, 1),
    (1, 1, 0),
    (0, 1, 1),
    (1, 1, 1),
)


@dataclass(frozen=True)
class Representation:
    kind: str
    p: int
    module_type: tuple[int, ...]
    dims: tuple[int, ...]
    f: tuple[tuple[int, ...], ...]
    g: tuple[tuple[int, ...], ...] = ()


def rank_mod(rows, p: int) -> int:
    matrix = [list(row) for row in rows if any(value % p for value in row)]
    if not matrix:
        return 0
    ncols = len(matrix[0])
    rank = 0
    for column in range(ncols):
        pivot = next(
            (row for row in range(rank, len(matrix)) if matrix[row][column] % p),
            None,
        )
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        inverse = pow(matrix[rank][column] % p, -1, p)
        matrix[rank] = [(value * inverse) % p for value in matrix[rank]]
        for row in range(len(matrix)):
            if row == rank or not matrix[row][column] % p:
                continue
            factor = matrix[row][column] % p
            matrix[row] = [
                (left - factor * right) % p
                for left, right in zip(matrix[row], matrix[rank])
            ]
        rank += 1
        if rank == len(matrix):
            break
    return rank


def matmul(left, right, p: int):
    if not left:
        return tuple()
    if not right:
        return tuple(tuple() for _ in range(len(left)))
    return tuple(
        tuple(
            sum(left[i][k] * right[k][j] for k in range(len(right))) % p
            for j in range(len(right[0]))
        )
        for i in range(len(left))
    )


def transpose(matrix):
    if not matrix:
        return tuple()
    if not matrix[0]:
        return tuple()
    return tuple(tuple(matrix[i][j] for i in range(len(matrix))) for j in range(len(matrix[0])))


def all_subspaces(p: int, dimension: int):
    if dimension == 0:
        return (tuple(),)
    if dimension == 1:
        return (tuple(), ((1,),))
    if dimension == 2:
        lines = [((1, value),) for value in range(p)] + [((0, 1),)]
        return (tuple(), *lines, ((1, 0), (0, 1)))
    raise ValueError(f"subspace enumeration only implemented through dimension two, got {dimension}")


def contains(big, small, p: int) -> bool:
    if not small:
        return True
    return rank_mod((*big, *small), p) == len(big)


def image_rows(subspace, matrix, p: int):
    if not subspace:
        return tuple()
    return tuple(
        tuple(
            sum(vector[k] * matrix[row][k] for k in range(len(vector))) % p
            for row in range(len(matrix))
        )
        for vector in subspace
    )


def type_dimension(kind: str, module_type: tuple[int, ...]) -> tuple[int, ...]:
    indec_dims = A2_DIMS if kind == "A2" else A3_DIMS
    return tuple(
        sum(multiplicity * indec[vertex] for multiplicity, indec in zip(module_type, indec_dims))
        for vertex in range(len(indec_dims[0]))
    )


def type_name(kind: str, module_type: tuple[int, ...]) -> str:
    names = A2_NAMES if kind == "A2" else A3_NAMES
    pieces = []
    for name, multiplicity in zip(names, module_type):
        if multiplicity == 1:
            pieces.append(name)
        elif multiplicity > 1:
            pieces.append(f"{multiplicity}{name}")
    return "+".join(pieces) if pieces else "0"


def type_from_invariants(
    kind: str,
    dims: tuple[int, ...],
    rank_f: int,
    rank_g: int = 0,
    rank_combined: int = 0,
) -> tuple[int, ...]:
    if kind == "A2":
        d1, d2 = dims
        result = (d1 - rank_f, d2 - rank_f, rank_f)
    else:
        d1, d2, d3 = dims
        mt = rank_f + rank_g - rank_combined
        mx = rank_f - mt
        my = rank_g - mt
        result = (d1 - rank_f, d2 - rank_combined, d3 - rank_g, mx, my, mt)
    if any(value < 0 for value in result) or type_dimension(kind, result) != dims:
        raise RuntimeError(
            f"invalid decomposition invariants kind={kind} dims={dims} "
            f"ranks={(rank_f, rank_g, rank_combined)} result={result}"
        )
    return result


def canonical_representation(kind: str, module_type: tuple[int, ...], p: int) -> Representation:
    dims = type_dimension(kind, module_type)
    if kind == "A2":
        d1, d2 = dims
        f = [[0] * d1 for _ in range(d2)]
        offsets = [0, 0]
        indec_dims = A2_DIMS
        for indec_index, multiplicity in enumerate(module_type):
            for _ in range(multiplicity):
                if indec_index == 2:
                    f[offsets[1]][offsets[0]] = 1
                offsets[0] += indec_dims[indec_index][0]
                offsets[1] += indec_dims[indec_index][1]
        return Representation(kind, p, module_type, dims, tuple(map(tuple, f)))

    d1, d2, d3 = dims
    f = [[0] * d1 for _ in range(d2)]
    g = [[0] * d3 for _ in range(d2)]
    offsets = [0, 0, 0]
    for indec_index, multiplicity in enumerate(module_type):
        indec_dim = A3_DIMS[indec_index]
        for _ in range(multiplicity):
            if indec_index in (3, 5):
                f[offsets[1]][offsets[0]] = 1
            if indec_index in (4, 5):
                g[offsets[1]][offsets[2]] = 1
            offsets = [offsets[i] + indec_dim[i] for i in range(3)]
    return Representation(
        kind,
        p,
        module_type,
        dims,
        tuple(map(tuple, f)),
        tuple(map(tuple, g)),
    )


def submodules(rep: Representation):
    p = rep.p
    spaces = [all_subspaces(p, dimension) for dimension in rep.dims]
    output = []
    for choice in itertools.product(*spaces):
        if not contains(choice[1], image_rows(choice[0], rep.f, p), p):
            continue
        if rep.kind == "A3" and not contains(choice[1], image_rows(choice[2], rep.g, p), p):
            continue
        output.append(choice)
    return output


def interval_type(rep: Representation, lower, upper) -> tuple[int, ...]:
    p = rep.p
    dims = tuple(len(upper[i]) - len(lower[i]) for i in range(len(rep.dims)))
    f_upper = image_rows(upper[0], rep.f, p)
    rank_f = rank_mod((*f_upper, *lower[1]), p) - len(lower[1])
    if rep.kind == "A2":
        return type_from_invariants("A2", dims, rank_f)
    g_upper = image_rows(upper[2], rep.g, p)
    rank_g = rank_mod((*g_upper, *lower[1]), p) - len(lower[1])
    rank_combined = rank_mod((*f_upper, *g_upper, *lower[1]), p) - len(lower[1])
    return type_from_invariants("A3", dims, rank_f, rank_g, rank_combined)


@lru_cache(maxsize=None)
def flag_counts(kind: str, module_type: tuple[int, ...], p: int):
    rep = canonical_representation(kind, module_type, p)
    subs = submodules(rep)
    zero = tuple(tuple() for _ in rep.dims)
    full = tuple(tuple(tuple(1 if i == j else 0 for j in range(d)) for i in range(d)) for d in rep.dims)
    index = {submodule: position for position, submodule in enumerate(subs)}
    zero_index = index[zero]
    full_index = index[full]
    successors = {}
    for i, lower in enumerate(subs):
        successors[i] = [
            j
            for j, upper in enumerate(subs)
            if i != j
            and all(contains(upper[vertex], lower[vertex], p) for vertex in range(len(rep.dims)))
        ]

    counts: Counter[tuple[tuple[int, ...], ...]] = Counter()

    def explore(current: int, bottom_factors: list[tuple[int, ...]]) -> None:
        if current == full_index:
            # Hall's F_(M1,...,Mr) uses the factors from top to bottom.
            counts[tuple(reversed(bottom_factors))] += 1
            return
        for successor in successors[current]:
            factor = interval_type(rep, subs[current], subs[successor])
            explore(successor, [*bottom_factors, factor])

    explore(zero_index, [])
    return dict(counts)


def all_gl(p: int, dimension: int):
    if dimension == 0:
        return (tuple(),)
    output = []
    for entries in itertools.product(range(p), repeat=dimension * dimension):
        matrix = tuple(
            tuple(entries[row * dimension + column] for column in range(dimension))
            for row in range(dimension)
        )
        if rank_mod(matrix, p) == dimension:
            output.append(matrix)
    return tuple(output)


@lru_cache(maxsize=None)
def automorphism_count(kind: str, module_type: tuple[int, ...], p: int) -> int:
    rep = canonical_representation(kind, module_type, p)
    groups = [all_gl(p, dimension) for dimension in rep.dims]
    count = 0
    for choice in itertools.product(*groups):
        if matmul(choice[1], rep.f, p) != matmul(rep.f, choice[0], p):
            continue
        if rep.kind == "A3" and matmul(choice[1], rep.g, p) != matmul(rep.g, choice[2], p):
            continue
        count += 1
    return count


def candidate_types(kind: str, dims: tuple[int, ...]):
    number = len(A2_NAMES if kind == "A2" else A3_NAMES)
    bound = sum(dims)
    output = []
    for module_type in itertools.product(range(bound + 1), repeat=number):
        if type_dimension(kind, module_type) == dims:
            output.append(module_type)
    return sorted(output)


def euler(kind: str, left: tuple[int, ...], right: tuple[int, ...]) -> int:
    if kind == "A2":
        return left[0] * right[0] + left[1] * right[1] - left[0] * right[1]
    return (
        sum(a * b for a, b in zip(left, right))
        - left[0] * right[1]
        - left[2] * right[1]
    )


def antipode_expansion(
    kind: str,
    source_type: tuple[int, ...],
    p: int,
    twisted: bool,
):
    dims = type_dimension(kind, source_type)
    candidates = candidate_types(kind, dims)
    source_flags = flag_counts(kind, source_type, p)
    source_aut = automorphism_count(kind, source_type, p)
    output = {}
    for target_type in candidates:
        target_flags = flag_counts(kind, target_type, p)
        coefficient = Fraction(0)
        for sequence, source_count in source_flags.items():
            target_count = target_flags.get(sequence, 0)
            if not target_count:
                continue
            auto_product = 1
            dimensions = []
            for factor in sequence:
                auto_product *= automorphism_count(kind, factor, p)
                dimensions.append(type_dimension(kind, factor))
            exponent = 0
            if twisted:
                exponent = sum(
                    euler(kind, dimensions[i], dimensions[j])
                    for i in range(len(dimensions))
                    for j in range(i + 1, len(dimensions))
                )
            numerator = ((-1) ** len(sequence)) * source_count * target_count * auto_product
            if exponent >= 0:
                numerator *= p**exponent
                term = Fraction(numerator, source_aut)
            else:
                term = Fraction(numerator, source_aut * p ** (-exponent))
            coefficient += term
        if coefficient:
            output[type_name(kind, target_type)] = coefficient
    return output


def fraction_text(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def expansion_text(expansion: dict[str, Fraction]) -> dict[str, str]:
    return {name: fraction_text(value) for name, value in expansion.items()}


def named_type(kind: str, **multiplicities: int) -> tuple[int, ...]:
    names = A2_NAMES if kind == "A2" else A3_NAMES
    return tuple(multiplicities.get(name, 0) for name in names)


def run_field(p: int) -> dict:
    a2_semisimple = named_type("A2", a=1, b=1)
    a2_x = named_type("A2", x=1)
    a3_x = named_type("A3", x=1)
    a3_y = named_type("A3", y=1)
    a3_t = named_type("A3", t=1)
    a3_xy = named_type("A3", x=1, y=1)
    tests = [
        ("A2", "a+b", a2_semisimple),
        ("A2", "x", a2_x),
        ("A3", "x", a3_x),
        ("A3", "y", a3_y),
        ("A3", "t", a3_t),
        ("A3", "x+y", a3_xy),
    ]
    rows = []
    for kind, label, source_type in tests:
        twisted_expansion = antipode_expansion(kind, source_type, p, twisted=True)
        rows.append(
            {
                "kind": kind,
                "source": label,
                "dimension_vector": type_dimension(kind, source_type),
                "source_automorphism_count": automorphism_count(kind, source_type, p),
                "flag_sequence_count": len(flag_counts(kind, source_type, p)),
                "twisted_antipode": expansion_text(twisted_expansion),
                "untwisted_antipode": expansion_text(
                    antipode_expansion(kind, source_type, p, twisted=False)
                ),
            }
        )

    expected = {
        ("A2", "a+b"): {"x": Fraction(1, p), "a+b": Fraction(1, p)},
        ("A2", "x"): {
            "x": Fraction(-1, p),
            "a+b": Fraction(p - 1, p),
        },
        ("A3", "x"): {
            "x": Fraction(-1, p),
            "a+b": Fraction(p - 1, p),
        },
        ("A3", "y"): {
            "y": Fraction(-1, p),
            "b+c": Fraction(p - 1, p),
        },
        ("A3", "t"): {
            "t": Fraction(-1, p * p),
            "c+x": Fraction(p - 1, p * p),
            "a+y": Fraction(p - 1, p * p),
            "a+b+c": Fraction(-(p - 1) ** 2, p * p),
        },
        ("A3", "x+y"): {
            "x+y": Fraction(1, p * p),
            "b+t": Fraction(-(p - 1), p * p),
            "b+c+x": Fraction(-(p - 1), p * p),
            "a+b+y": Fraction(-(p - 1), p * p),
            "a+2b+c": Fraction((p - 1) * (p * p - 1), p * p),
        },
    }
    for row in rows:
        actual = {
            name: Fraction(value)
            for name, value in row["twisted_antipode"].items()
        }
        target = expected[(row["kind"], row["source"])]
        if actual != target:
            raise AssertionError(
                f"twisted formula mismatch over GF({p}) for "
                f"{row['kind']} {row['source']}: {actual} != {target}"
            )
    return {"field": f"GF({p})", "q": p, "rows": rows}


def markdown(payload: dict) -> str:
    lines = [
        "# Small hereditary Hall-antipode calculation",
        "",
        f"Date: `{payload['date']}`",
        "",
        f"Command: `{payload['command']}`",
        "",
        "Convention: Xiao/Green twisted Takeuchi formula with top-to-bottom flag "
        "factors and Euler weight `q^(sum_{i<j}<dim Mi,dim Mj>)`.  Right modules "
        "for `1 -> 2` and `1 -> 2 <- 3`.  Coefficients are exact rational numbers.",
        "",
        "The exact general-`q` formulas checked by every requested field are:",
        "",
        "```text",
        "A2: Sbar[u_(a+b)] = q^-1 (u_x + u_(a+b))",
        "A2: Sbar[u_x]     = q^-1 ((q-1)u_(a+b) - u_x)",
        "A3: Sbar[u_t]     = q^-2 (-u_t + (q-1)(u_(c+x)+u_(a+y))",
        "                           - (q-1)^2 u_(a+b+c))",
        "A3: Sbar[u_(x+y)] = q^-2 (u_(x+y)",
        "                           - (q-1)(u_(b+t)+u_(b+c+x)+u_(a+b+y))",
        "                           + (q-1)(q^2-1)u_(a+2b+c))",
        "```",
        "",
        "Here `Sbar` is the module-basis coefficient part.  In the standard "
        "extended twisted Hall algebra, every displayed expansion has the common "
        "left factor `K_{-dim(source)}`.",
        "",
    ]
    for field in payload["fields"]:
        lines += [f"## {field['field']}", ""]
        for row in field["rows"]:
            lines += [
                f"- `{row['kind']} S^t([{row['source']}]) = {row['twisted_antipode']}`",
                f"  (untwisted: `{row['untwisted_antipode']}`)",
            ]
        lines.append("")
    lines += [
        "## Coordinate support conclusions",
        "",
        "For A2, the quotient-closed coordinate set `{a,b}` has degree `(1,1)` "
        "line spanned by `[a+b]`; its final twisted antipode has nonzero `[x]` "
        "coefficient.  For A3, the mandatory coordinate set "
        "`{a,c,x,y,t}` omits `b`, and its degree `(1,2,1)` line is spanned by "
        "`[x+y]`; the final antipode has nonzero coefficients on modules with a "
        "`b` summand, including `[b+t]`.  These are final summed coefficients, "
        "not uncancelled intermediate flag terms.",
        "",
    ]
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--fields", default="2,3")
    parser.add_argument("--json", type=Path, default=DEFAULT_JSON)
    parser.add_argument("--markdown", type=Path, default=DEFAULT_MD)
    arguments = parser.parse_args()
    fields = [int(value) for value in arguments.fields.split(",") if value]
    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "scope": "hereditary A2 and A3 fixed coordinate-coideal tests",
        "convention": (
            "Xiao/Green twisted Takeuchi antipode; top-to-bottom factors; "
            "Euler exponent q^(sum i<j); exact flag and automorphism enumeration"
        ),
        "command": (
            "bash tools/uv-run python "
            "experiments/op-invariance/hall_antipode_small.py --fields 2,3"
        ),
        "fields": [run_field(p) for p in fields],
    }
    arguments.json.parent.mkdir(parents=True, exist_ok=True)
    arguments.markdown.parent.mkdir(parents=True, exist_ok=True)
    arguments.json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    arguments.markdown.write_text(markdown(payload), encoding="utf-8")
    print(json.dumps(payload["fields"], indent=2))


if __name__ == "__main__":
    main()
