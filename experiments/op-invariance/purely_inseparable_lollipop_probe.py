"""Exact Fac/Sub profiles for the quadratic purely inseparable lollipop.

Let k0=F_2(t), L0=k0(u) with u^2=t, C=L0[x]/(x^m), S=C/(x), and

    A = [ k0  S ]
        [  0  C ].

The classified indecomposables are represented as triples (V,Y,f), where V
is a k0-space, Y is a C-module, and f:V -> soc(Y) is k0-linear.  This script
solves every Hom system exactly, sums all Hom-image spans for Fac, stacks all
Hom maps for the Sub joint kernel, and enumerates the resulting closed sets
for m=2,3.  It does not use a single-source quotient/submodule shortcut.

The universal calculation applies to every purely inseparable quadratic
L/k.  If L=k(u), u^2=a and a is not a square, then a is transcendental over
F_2 (every element algebraic over F_2 lies in a finite perfect field).
Hence F_2(t) embeds in k by t |-> a, and all displayed linear systems and
their trace/joint-kernel ranks base-change faithfully.
"""
from __future__ import annotations

import argparse
import json
from collections import deque
from dataclasses import dataclass
from datetime import datetime
from itertools import combinations, permutations, product
from pathlib import Path

from sympy import symbols
from sympy.polys.domains import GF


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_JSON = ROOT / "data/op-invariance/purely_inseparable_lollipop_probe.json"
DEFAULT_MD = ROOT / "results/op-invariance/purely_inseparable_lollipop_probe.md"

t_sym = symbols("t")
K = GF(2).frac_field(t_sym)
ZERO = K.zero
ONE = K.one
T = K.from_sympy(t_sym)


@dataclass(frozen=True)
class LElt:
    """Element a+b*u of L=K[u]/(u^2-t)."""

    a: object = ZERO
    b: object = ZERO

    def __add__(self, other: "LElt") -> "LElt":
        return LElt(self.a + other.a, self.b + other.b)

    def __neg__(self) -> "LElt":
        return LElt(-self.a, -self.b)

    def __sub__(self, other: "LElt") -> "LElt":
        return self + (-other)

    def __mul__(self, other: "LElt") -> "LElt":
        return LElt(
            self.a * other.a + self.b * other.b * T,
            self.a * other.b + self.b * other.a,
        )

    def inv(self) -> "LElt":
        # In characteristic two, (a+bu)^2=a^2+b^2*t belongs to K.
        norm = self.a * self.a + self.b * self.b * T
        if norm == ZERO:
            raise ZeroDivisionError
        return LElt(self.a / norm, self.b / norm)

    def __truediv__(self, other: "LElt") -> "LElt":
        return self * other.inv()

    def __bool__(self) -> bool:
        return self.a != ZERO or self.b != ZERO


LZERO = LElt()
LONE = LElt(ONE, ZERO)
U = LElt(ZERO, ONE)


def k_rank(rows: list[list[object]], ncols: int | None = None) -> int:
    if not rows:
        return 0
    matrix = [row[:] for row in rows]
    nrows = len(matrix)
    ncols = len(matrix[0]) if ncols is None else ncols
    rank = 0
    for col in range(ncols):
        pivot = next(
            (row for row in range(rank, nrows) if matrix[row][col] != ZERO),
            None,
        )
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        value = matrix[rank][col]
        matrix[rank] = [entry / value for entry in matrix[rank]]
        for row in range(nrows):
            if row != rank and matrix[row][col] != ZERO:
                value = matrix[row][col]
                matrix[row] = [
                    matrix[row][j] - value * matrix[rank][j]
                    for j in range(ncols)
                ]
        rank += 1
        if rank == nrows:
            break
    return rank


def k_nullspace(rows: list[list[object]], ncols: int) -> list[list[object]]:
    matrix = [row[:] for row in rows if any(entry != ZERO for entry in row)]
    rank = 0
    pivots: list[int] = []
    for col in range(ncols):
        pivot = next(
            (row for row in range(rank, len(matrix)) if matrix[row][col] != ZERO),
            None,
        )
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        value = matrix[rank][col]
        matrix[rank] = [entry / value for entry in matrix[rank]]
        for row in range(len(matrix)):
            if row != rank and matrix[row][col] != ZERO:
                value = matrix[row][col]
                matrix[row] = [
                    matrix[row][j] - value * matrix[rank][j]
                    for j in range(ncols)
                ]
        pivots.append(col)
        rank += 1
        if rank == len(matrix):
            break
    free = [col for col in range(ncols) if col not in pivots]
    basis = []
    for free_col in free:
        vector = [ZERO] * ncols
        vector[free_col] = ONE
        for row, pivot_col in enumerate(pivots):
            vector[pivot_col] = -matrix[row][free_col]
        basis.append(vector)
    return basis


def l_rank(rows: list[list[LElt]], ncols: int | None = None) -> int:
    if not rows:
        return 0
    matrix = [row[:] for row in rows]
    nrows = len(matrix)
    ncols = len(matrix[0]) if ncols is None else ncols
    rank = 0
    for col in range(ncols):
        pivot = next(
            (row for row in range(rank, nrows) if matrix[row][col]), None
        )
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        value = matrix[rank][col]
        matrix[rank] = [entry / value for entry in matrix[rank]]
        for row in range(nrows):
            if row != rank and matrix[row][col]:
                value = matrix[row][col]
                matrix[row] = [
                    matrix[row][j] - value * matrix[rank][j]
                    for j in range(ncols)
                ]
        rank += 1
        if rank == nrows:
            break
    return rank


@dataclass
class Module:
    name: str
    vdim: int
    blocks: tuple[int, ...]
    x: list[list[LElt]]
    f: list[list[LElt]]

    @property
    def ydim(self) -> int:
        return len(self.x)


def make_module(
    name: str,
    vdim: int,
    blocks: tuple[int, ...],
    fcols: list[dict[int, LElt]],
) -> Module:
    ydim = sum(blocks)
    x = [[LZERO for _ in range(ydim)] for _ in range(ydim)]
    offset = 0
    for length in blocks:
        for level in range(length - 1):
            x[offset + level + 1][offset + level] = LONE
        offset += length
    f = [[LZERO for _ in range(vdim)] for _ in range(ydim)]
    for col, values in enumerate(fcols):
        for row, value in values.items():
            f[row][col] = value
    return Module(name, vdim, blocks, x, f)


def classified_modules(m: int) -> list[Module]:
    modules = [make_module("S0", 1, (), [{}])]
    for r in range(1, m + 1):
        modules.append(make_module(f"U{r}", 0, (r,), []))
    for r in range(1, m + 1):
        modules.append(make_module(f"X{r}", 1, (r,), [{r - 1: LONE}]))
    for r in range(1, m + 1):
        modules.append(
            make_module(f"Z{r}", 2, (r,), [{r - 1: LONE}, {r - 1: U}])
        )
    for r in range(1, m + 1):
        for s in range(r + 1, m + 1):
            short_socle = r - 1
            long_socle = r + s - 1
            modules.append(
                make_module(
                    f"W{r}{s}",
                    2,
                    (r, s),
                    [
                        {short_socle: LONE},
                        {short_socle: U, long_socle: LONE},
                    ],
                )
            )
    return modules


@dataclass
class Morphism:
    b: list[list[object]]
    g: list[list[LElt]]


def hom_basis(source: Module, target: Module) -> list[Morphism]:
    """Solve g*x=x*g and g*f_source=f_target*b exactly over K."""

    bvars = [
        ("b", row, col, 0)
        for row in range(target.vdim)
        for col in range(source.vdim)
    ]
    gvars = [
        ("g", row, col, component)
        for row in range(target.ydim)
        for col in range(source.ydim)
        for component in range(2)
    ]
    variables = bvars + gvars
    nvars = len(variables)
    equations: list[list[object]] = []

    def append_l_equation(coefficients: list[LElt]) -> None:
        equations.append([entry.a for entry in coefficients])
        equations.append([entry.b for entry in coefficients])

    for row in range(target.ydim):
        for col in range(source.ydim):
            coefficients = [LZERO for _ in range(nvars)]
            for index, specification in enumerate(variables):
                if specification[0] != "g":
                    continue
                _, grow, gcol, component = specification
                basis = LONE if component == 0 else U
                value = LZERO
                if gcol == col:
                    value = value + target.x[row][grow] * basis
                if grow == row:
                    value = value - basis * source.x[gcol][col]
                coefficients[index] = value
            append_l_equation(coefficients)

    for row in range(target.ydim):
        for col in range(source.vdim):
            coefficients = [LZERO for _ in range(nvars)]
            for index, specification in enumerate(variables):
                kind, first, second, component = specification
                if kind == "g" and first == row:
                    basis = LONE if component == 0 else U
                    coefficients[index] = (
                        coefficients[index] + basis * source.f[second][col]
                    )
                elif kind == "b" and second == col:
                    coefficients[index] = coefficients[index] - target.f[row][first]
            append_l_equation(coefficients)

    morphisms = []
    for vector in k_nullspace(equations, nvars):
        b = [
            [ZERO for _ in range(source.vdim)] for _ in range(target.vdim)
        ]
        g = [
            [LZERO for _ in range(source.ydim)] for _ in range(target.ydim)
        ]
        for coefficient, specification in zip(vector, variables):
            kind, row, col, component = specification
            if kind == "b":
                b[row][col] = b[row][col] + coefficient
            elif component == 0:
                g[row][col] = g[row][col] + LElt(coefficient, ZERO)
            else:
                g[row][col] = g[row][col] + LElt(ZERO, coefficient)
        morphisms.append(Morphism(b, g))
    return morphisms


def column_rank_k(columns: list[list[object]], dimension: int) -> int:
    if dimension == 0 or not columns:
        return 0
    return k_rank(
        [[column[row] for column in columns] for row in range(dimension)],
        len(columns),
    )


def column_rank_l(columns: list[list[LElt]], dimension: int) -> int:
    if dimension == 0 or not columns:
        return 0
    return l_rank(
        [[column[row] for column in columns] for row in range(dimension)],
        len(columns),
    )


def parabolic_order_data(m: int) -> dict:
    """Cover counts for W(B_{m+1})^{A_{m-1}} in weak/Bruhat order."""

    n = m + 1
    identity = tuple(range(1, n + 1))

    def compose(left: tuple[int, ...], right: tuple[int, ...]):
        return tuple(
            left[abs(value) - 1] if value > 0 else -left[abs(value) - 1]
            for value in right
        )

    def inverse(element: tuple[int, ...]):
        result = [0] * n
        for source, target in enumerate(element, 1):
            result[abs(target) - 1] = source if target > 0 else -source
        return tuple(result)

    generators = []
    first = list(identity)
    first[0] = -first[0]
    generators.append(tuple(first))
    for index in range(1, n):
        swap = list(identity)
        swap[index - 1], swap[index] = swap[index], swap[index - 1]
        generators.append(tuple(swap))

    length = {identity: 0}
    queue = deque([identity])
    while queue:
        element = queue.popleft()
        for generator in generators:
            neighbor = compose(element, generator)
            if neighbor not in length:
                length[neighbor] = length[element] + 1
                queue.append(neighbor)

    elements = [
        tuple(sign * value for sign, value in zip(signs, permutation))
        for permutation in permutations(range(1, n + 1))
        for signs in product((1, -1), repeat=n)
    ]
    tail_generators = range(2, n)
    representatives = [
        element
        for element in elements
        if all(
            length[compose(element, generators[index])] > length[element]
            for index in tail_generators
        )
    ]
    reflections = {
        compose(compose(element, generator), inverse(element))
        for element in elements
        for generator in generators
    }
    weak_covers = 0
    bruhat_covers = 0
    for lower in representatives:
        quotient = inverse(lower)
        for upper in representatives:
            if length[upper] != length[lower] + 1:
                continue
            difference = compose(quotient, upper)
            weak_covers += length[difference] == 1
            bruhat_covers += difference in reflections
    profile = [
        sum(length[element] == rank for element in representatives)
        for rank in range(max(length[element] for element in representatives) + 1)
    ]
    return {
        "number_of_minimal_coset_representatives": len(representatives),
        "length_profile": profile,
        "weak_order_covers": weak_covers,
        "bruhat_order_covers": bruhat_covers,
    }


def compute_case(m: int) -> dict:
    modules = classified_modules(m)
    n = len(modules)
    hom = [
        [hom_basis(source, target) for target in modules] for source in modules
    ]

    q_vcols = [[[] for _ in range(n)] for _ in range(n)]
    q_ycols = [[[] for _ in range(n)] for _ in range(n)]
    s_vrows = [[[] for _ in range(n)] for _ in range(n)]
    s_yrows = [[[] for _ in range(n)] for _ in range(n)]
    for source in range(n):
        for target in range(n):
            for morphism in hom[source][target]:
                for col in range(modules[source].vdim):
                    q_vcols[target][source].append(
                        [
                            morphism.b[row][col]
                            for row in range(modules[target].vdim)
                        ]
                    )
                for col in range(modules[source].ydim):
                    q_ycols[target][source].append(
                        [
                            morphism.g[row][col]
                            for row in range(modules[target].ydim)
                        ]
                    )
            for morphism in hom[target][source]:
                s_vrows[target][source].extend(row[:] for row in morphism.b)
                s_yrows[target][source].extend(row[:] for row in morphism.g)

    def q_generates(target: int, chosen: tuple[int, ...]) -> bool:
        module = modules[target]
        vcolumns = [
            vector for source in chosen for vector in q_vcols[target][source]
        ]
        ycolumns = [
            vector for source in chosen for vector in q_ycols[target][source]
        ]
        return (
            column_rank_k(vcolumns, module.vdim) == module.vdim
            and column_rank_l(ycolumns, module.ydim) == module.ydim
        )

    def s_cogenerates(target: int, chosen: tuple[int, ...]) -> bool:
        module = modules[target]
        vrows = [vector for source in chosen for vector in s_vrows[target][source]]
        yrows = [vector for source in chosen for vector in s_yrows[target][source]]
        return (
            k_rank(vrows, module.vdim) == module.vdim
            and l_rank(yrows, module.ydim) == module.ydim
        )

    q_closed: list[int] = []
    s_closed: list[int] = []
    q_profile = [0] * (n + 1)
    s_profile = [0] * (n + 1)
    for mask in range(1 << n):
        chosen = tuple(index for index in range(n) if (mask >> index) & 1)
        q_ok = all(
            (mask >> target) & 1 or not q_generates(target, chosen)
            for target in range(n)
        )
        s_ok = all(
            (mask >> target) & 1 or not s_cogenerates(target, chosen)
            for target in range(n)
        )
        if q_ok:
            q_closed.append(mask)
            q_profile[mask.bit_count()] += 1
        if s_ok:
            s_closed.append(mask)
            s_profile[mask.bit_count()] += 1

    # Record every inclusion-minimal direct-sum premise.  The profiles above
    # are computed from the Hom matrices themselves, not from these rules.
    q_rules = []
    s_rules = []
    for target in range(n):
        others = [index for index in range(n) if index != target]
        q_minima: list[int] = []
        s_minima: list[int] = []
        for size in range(1, len(others) + 1):
            for premise in combinations(others, size):
                mask = sum(1 << index for index in premise)
                if not any((old & mask) == old for old in q_minima):
                    if q_generates(target, premise):
                        q_minima.append(mask)
                if not any((old & mask) == old for old in s_minima):
                    if s_cogenerates(target, premise):
                        s_minima.append(mask)
        for mask in q_minima:
            q_rules.append(
                {
                    "premise": [
                        modules[index].name
                        for index in range(n)
                        if (mask >> index) & 1
                    ],
                    "target": modules[target].name,
                }
            )
        for mask in s_minima:
            s_rules.append(
                {
                    "premise": [
                        modules[index].name
                        for index in range(n)
                        if (mask >> index) & 1
                    ],
                    "target": modules[target].name,
                }
            )

    expected = {
        2: [1, 2, 3, 4, 4, 4, 3, 2, 1],
        3: [1, 2, 3, 5, 6, 7, 8, 8, 7, 6, 5, 3, 2, 1],
    }[m]
    if len(modules) != (m + 1) ** 2 - m * (m - 1) // 2:
        raise AssertionError("classified module count regression")
    if q_profile != expected or s_profile != expected:
        raise AssertionError("Fac/Sub profile regression")
    if sum(q_profile) != {2: 24, 3: 64}[m]:
        raise AssertionError("closed-set total regression")
    if any(len(rule["premise"]) != 1 for rule in s_rules):
        raise AssertionError("Sub implication-poset regression")

    q_covers = sum(
        1
        for mask in q_closed
        for index in range(n)
        if not ((mask >> index) & 1) and (mask | (1 << index)) in q_closed
    )
    s_covers = sum(
        1
        for mask in s_closed
        for index in range(n)
        if not ((mask >> index) & 1) and (mask | (1 << index)) in s_closed
    )
    parabolic = parabolic_order_data(m)
    if parabolic["length_profile"] != expected:
        raise AssertionError("parabolic Poincare profile regression")
    expected_covers = {
        2: (39, 42, 20, 50),
        3: (122, 138, 48, 162),
    }[m]
    if (
        q_covers,
        s_covers,
        parabolic["weak_order_covers"],
        parabolic["bruhat_order_covers"],
    ) != expected_covers:
        raise AssertionError("closure/parabolic cover-count regression")

    descriptions = []
    for module in modules:
        if module.name == "S0":
            image = "Y=0"
        elif module.name.startswith("U"):
            image = "V=0"
        elif module.name.startswith("X"):
            image = "span_k{soc(U_r)}"
        elif module.name.startswith("Z"):
            image = "span_k{soc(U_r),u*soc(U_r)}=soc(U_r)"
        else:
            image = "span_k{e_r,u*e_r+e_s} in soc(U_r+U_s)"
        descriptions.append(
            {
                "name": module.name,
                "V_dimension_over_k": module.vdim,
                "C_uniserial_block_lengths": list(module.blocks),
                "structural_image": image,
            }
        )

    return {
        "m": m,
        "number_of_indec": n,
        "modules": descriptions,
        "hom_dimensions_over_k": [
            [len(hom[source][target]) for target in range(n)]
            for source in range(n)
        ],
        "Q_profile": q_profile,
        "S_profile": s_profile,
        "Q_closed_masks": q_closed,
        "S_closed_masks": s_closed,
        "Q_minimal_full_trace_rules": q_rules,
        "S_minimal_zero_joint_kernel_rules": s_rules,
        "Q_binary_rule_count": sum(len(rule["premise"]) == 2 for rule in q_rules),
        "S_binary_rule_count": sum(len(rule["premise"]) == 2 for rule in s_rules),
        "inclusion_poset_covers": {"Q": q_covers, "S": s_covers},
        "parabolic_order_comparison": parabolic,
        "factorization": {
            2: "[4]_q [6]_q = P(B3)/P(A1)",
            3: "[4]_q [8]_q (1+q^3) = P(B4)/P(A2)",
        }[m],
    }


def write_markdown(path: Path, date: str, cases: list[dict]) -> None:
    lines = [
        "# Purely inseparable quadratic lollipop probe",
        "",
        f"Date: `{date}`",
        "",
        "Command: `bash tools/uv-run python "
        "experiments/op-invariance/purely_inseparable_lollipop_probe.py`",
        "",
        "Conventions: right modules; `k0=F_2(t)`, "
        "`L0=k0(u)/(u^2-t)`.  Every Hom space is solved exactly.  Fac uses "
        "the sum of all Hom-image spans from all selected indecomposables; "
        "Sub uses the joint kernel of all maps to all selected indecomposables.",
        "",
        "The classification is `S0`, `U_r`, `X_r`, `Z_r`, and `W_{r,s}` "
        "as specified in the JSON.  It gives 8 indecomposables at `m=2` and "
        "13 at `m=3`.",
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
            "Thus `m=2` has profile `[4]_q[6]_q`; `m=3` has profile "
            "`[4]_q[8]_q(1+q^3)`.  These are respectively the parabolic "
            "Poincare quotients `P(B3)/P(A1)` and `P(B4)/P(A2)`.",
            "",
            "This polynomial agreement is not a closure-poset dictionary.  "
            "For `m=2`, the Q/S inclusion posets have 39/42 covers, whereas "
            "the corresponding parabolic weak/Bruhat orders have 20/50.  "
            "For `m=3`, the four counts are 122/138 and 48/162.  The socle-"
            "flag functor is nonexact (already `U_2 ->> U_1` induces zero on "
            "socles), so these checks block an automatic all-`m` profile "
            "extrapolation from the valued-root classification.",
            "",
            "Universality: if `L/k` is any purely inseparable quadratic "
            "extension, write `L=k(u)`, `u^2=a`.  Since `a` is nonsquare it "
            "is transcendental over `F_2`, so `F_2(t)` embeds into `k` by "
            "`t -> a`.  The exact Hom systems above base-change to `k`, as "
            "do every image span and joint kernel.  The certificate therefore "
            "covers every such `L/k`, not only a generic example.",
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

    cases = [compute_case(2), compute_case(3)]
    date = datetime.now().astimezone().isoformat(timespec="seconds")
    payload = {
        "date": date,
        "command": "bash tools/uv-run python experiments/op-invariance/"
        "purely_inseparable_lollipop_probe.py",
        "module_convention": "right modules",
        "field": "k0=F_2(t), L0=k0(u)/(u^2-t)",
        "universality": "Every purely inseparable quadratic L/k is obtained "
        "by faithful scalar extension from the displayed universal systems; "
        "Hom, trace, and joint-kernel ranks base-change.",
        "cases": cases,
    }
    args.out_json.parent.mkdir(parents=True, exist_ok=True)
    args.out_json.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    write_markdown(args.out_md, date, cases)
    for case in cases:
        print(
            f"m={case['m']}: n={case['number_of_indec']}, "
            f"closed={sum(case['Q_profile'])}, profile={case['Q_profile']}"
        )


if __name__ == "__main__":
    main()
