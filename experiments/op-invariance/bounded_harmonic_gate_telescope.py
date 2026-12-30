"""Verify the bounded-harmonic Q/S gate telescope on real AR controls.

For a representation-directed algebra let K be its AR mesh matrix, h its
dimension-vector ceiling, and use the bounded-harmonic gate factors

    F_Q(y; d) = q                         if d_y = h_y,
                1[(K^T d)_y = 0]         otherwise,

    F_S(x; d) = q                         if d_x = h_x,
                1[(K d)_x = 0]           otherwise.

If y is nonprojective and x=tau(y), translation incidence identifies the
two relation predicates.  The script verifies pointwise that

    F_Q(y; d)-F_S(x; d)
      = (1[d_y=h_y]-1[d_x=h_x]) (q-R_y(d)).

The Nakayama boundary pairs a projective p with the unique injective nu(p)
whose Hom column equals the Hom row of p.  Pairing every Q factor with the
corresponding S factor gives a permutation sigma and the exact product
replacement telescope

    product F_Q - product F_S
      = sum_i (A_i-B_i) product_{j<i} A_j product_{j>i} B_j.

We enumerate the full bounded boxes for hereditary inward A3, hereditary
subspace D4, and equioriented A4.  The result distinguishes interior mesh
current from projective/injective boundary current and aggregates it along
the cycles of sigma.  This is a mechanism test, not a proof of OP.

Artifacts:
  data/op-invariance/bounded_harmonic_gate_telescope.json
  results/op-invariance/bounded_harmonic_gate_telescope.md
"""

from __future__ import annotations

from collections import Counter
from datetime import datetime
from fractions import Fraction
from itertools import product
import json
import os


HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
MESH_INPUT = os.path.join(
    ROOT, "data", "op-invariance", "ladder_law_full_verification_v1.json"
)
CONE_INPUT = os.path.join(
    ROOT, "data", "op-invariance", "ar_principal_cone_probe.json"
)
DATA = os.path.join(
    ROOT, "data", "op-invariance", "bounded_harmonic_gate_telescope.json"
)
RESULTS = os.path.join(
    ROOT, "results", "op-invariance", "bounded_harmonic_gate_telescope.md"
)


CONTROLS = (
    ("A3_fork", "hereditary inward A3"),
    ("D4_star", "hereditary subspace D4"),
    ("A4_line", "hereditary equioriented A4"),
)


def invert_matrix(matrix: list[list[int]]) -> list[list[Fraction]]:
    """Exact Gauss-Jordan inverse; fail if the matrix is singular."""
    n = len(matrix)
    a = [
        [Fraction(x) for x in row]
        + [Fraction(int(i == j)) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for col in range(n):
        pivot = next((r for r in range(col, n) if a[r][col]), None)
        assert pivot is not None, "singular mesh matrix"
        a[col], a[pivot] = a[pivot], a[col]
        scale = a[col][col]
        a[col] = [x / scale for x in a[col]]
        for r in range(n):
            if r == col or not a[r][col]:
                continue
            scale = a[r][col]
            a[r] = [x - scale * y for x, y in zip(a[r], a[col])]
    return [row[n:] for row in a]


def mesh_matrix(mesh: dict) -> list[list[int]]:
    n = mesh["n"]
    proj = {int(k): bool(v) for k, v in mesh["proj"].items()}
    tau = {int(k): int(v) for k, v in mesh["tau"].items()}
    middle = {int(k): list(map(int, v)) for k, v in mesh["mid"].items()}
    radicals = {
        int(k): list(map(int, v)) for k, v in mesh["radp"].items()
    }
    k = [[0] * n for _ in range(n)]
    for y in range(n):
        k[y][y] += 1
        if proj[y]:
            for z in radicals[y]:
                k[z][y] -= 1
        else:
            k[tau[y]][y] += 1
            for z in middle[y]:
                k[z][y] -= 1
    return k


def sparse_columns(k: list[list[int]]) -> list[list[tuple[int, int]]]:
    n = len(k)
    return [
        [(i, k[i][j]) for i in range(n) if k[i][j]] for j in range(n)
    ]


def sparse_rows(k: list[list[int]]) -> list[list[tuple[int, int]]]:
    return [[(j, x) for j, x in enumerate(row) if x] for row in k]


def monomial_product(factors: list[int | None]) -> int | None:
    if any(x is None for x in factors):
        return None
    return sum(x for x in factors if x is not None)


def add_monomial(counter: Counter[int], exponent: int | None, sign: int) -> None:
    if exponent is not None:
        counter[exponent] += sign
        if counter[exponent] == 0:
            del counter[exponent]


def add_counter(target: Counter[int], source: Counter[int]) -> None:
    target.update(source)
    for exponent in list(target):
        if target[exponent] == 0:
            del target[exponent]


def dense(counter: Counter[int], n: int) -> list[int]:
    return [counter.get(i, 0) for i in range(n + 1)]


def characteristic_cycles(sigma: dict[int, int], projectives: set[int]):
    unseen = set(sigma)
    cycles: list[list[int]] = []
    while unseen:
        raw = []
        start = min(unseen)
        x = start
        while x not in raw:
            raw.append(x)
            unseen.discard(x)
            x = sigma[x]
        assert x == start, (raw, x)
        anchors = [i for i, y in enumerate(raw) if y in projectives]
        rotate = anchors[0] if anchors else raw.index(min(raw))
        cycle = raw[rotate:] + raw[:rotate]
        cycles.append(cycle)
    cycles.sort(key=lambda cycle: cycle[0])
    return cycles


def polynomial_string(coefficients: list[int]) -> str:
    terms = []
    for exponent, coefficient in enumerate(coefficients):
        if not coefficient:
            continue
        monomial = "1" if exponent == 0 else ("q" if exponent == 1 else f"q^{exponent}")
        if coefficient == 1:
            term = monomial
        elif coefficient == -1:
            term = f"-{monomial}"
        else:
            term = f"{coefficient}*{monomial}"
        terms.append(term)
    if not terms:
        return "0"
    return " + ".join(terms).replace("+ -", "- ")


def verify_transfer_decomposition(hx: int, hy: int, s: int) -> None:
    """Check T_Q-T_S^T = z_y r_x^T-r_y z_x^T in Z[q]."""
    # A polynomial a+bq is represented by (a,b).
    for b in range(hy + 1):
        for a in range(hx + 1):
            relation = int(a + b == s)
            tq = (0, 1) if b == hy else (relation, 0)
            st = (0, 1) if a == hx else (relation, 0)
            lhs = (tq[0] - st[0], tq[1] - st[1])
            rx = (-int(a + hy == s), 1)
            ry = (-int(hx + b == s), 1)
            rhs = (
                (rx[0] if b == hy else 0) - (ry[0] if a == hx else 0),
                (rx[1] if b == hy else 0) - (ry[1] if a == hx else 0),
            )
            assert lhs == rhs, (hx, hy, s, a, b, lhs, rhs)


def verify_control(tag: str, label: str, mesh: dict, cone: dict) -> dict:
    n = mesh["n"]
    h = list(map(int, cone["height"]))
    assert len(h) == n
    k = mesh_matrix(mesh)
    h_matrix = invert_matrix(k)
    assert all(x.denominator == 1 for row in h_matrix for x in row)
    hom = [[int(x) for x in row] for row in h_matrix]

    projectives = {i for i, value in mesh["proj"].items() if value}
    projectives = set(map(int, projectives))
    injectives = {i for i, value in mesh["inj"].items() if value}
    injectives = set(map(int, injectives))
    tau = {int(a): int(b) for a, b in mesh["tau"].items()}
    middle = {int(a): list(map(int, b)) for a, b in mesh["mid"].items()}

    # Translation incidence: the y-column is the tau(y)-row.
    for y, x in tau.items():
        assert [k[i][y] for i in range(n)] == k[x], (tag, y, x)

    # Evaluation pairing determines the projective/injective Nakayama match.
    nu: dict[int, int] = {}
    for p in sorted(projectives):
        candidates = [
            i
            for i in sorted(injectives)
            if hom[p] == [hom[x][i] for x in range(n)]
        ]
        assert len(candidates) == 1, (tag, p, candidates)
        nu[p] = candidates[0]

    sigma = {**tau, **nu}
    assert set(sigma) == set(range(n))
    assert set(sigma.values()) == set(range(n))
    cycles = characteristic_cycles(sigma, projectives)
    order = [y for cycle in cycles for y in cycle]

    columns = sparse_columns(k)
    rows = sparse_rows(k)
    q_profile: Counter[int] = Counter()
    s_profile: Counter[int] = Counter()
    pair_current = {y: Counter() for y in range(n)}
    local_patterns = {y: Counter() for y in tau}
    boundary_patterns = {p: Counter() for p in projectives}

    # The rectangular local transfer identity is independent of middle values;
    # verify it for every possible middle sum in each actual mesh.
    transfer_instances = 0
    for y, x in tau.items():
        maximum_sum = sum(h[z] for z in middle[y])
        for s in range(maximum_sum + 1):
            verify_transfer_decomposition(h[x], h[y], s)
            transfer_instances += 1

    box_size = 1
    for ceiling in h:
        box_size *= ceiling + 1

    for delta in product(*(range(ceiling + 1) for ceiling in h)):
        q_relation = [
            sum(coefficient * delta[i] for i, coefficient in column) == 0
            for column in columns
        ]
        s_relation = [
            sum(coefficient * delta[j] for j, coefficient in row) == 0
            for row in rows
        ]
        q_factor = [
            1 if delta[y] == h[y] else (0 if q_relation[y] else None)
            for y in range(n)
        ]
        s_factor = [
            1 if delta[x] == h[x] else (0 if s_relation[x] else None)
            for x in range(n)
        ]

        q_exponent = monomial_product(q_factor)
        s_exponent = monomial_product(s_factor)
        add_monomial(q_profile, q_exponent, 1)
        add_monomial(s_profile, s_exponent, 1)

        for y, x in tau.items():
            assert q_relation[y] == s_relation[x], (tag, delta, y, x)
            relation = int(q_relation[y])
            ceiling_y = int(delta[y] == h[y])
            ceiling_x = int(delta[x] == h[x])
            local_patterns[y][(ceiling_y, ceiling_x, relation)] += 1

            # Check F_Q-F_S=(c_y-c_x)(q-R) coefficientwise.
            fq = q_factor[y]
            fs = s_factor[x]
            lhs = Counter()
            add_monomial(lhs, fq, 1)
            add_monomial(lhs, fs, -1)
            rhs = Counter()
            coefficient = ceiling_y - ceiling_x
            if coefficient:
                rhs[1] += coefficient
                if relation:
                    rhs[0] -= coefficient
            assert lhs == rhs, (tag, delta, y, lhs, rhs)

        for p, i in nu.items():
            boundary_patterns[p][
                (
                    int(delta[p] == h[p]),
                    int(delta[i] == h[i]),
                    int(q_relation[p]),
                    int(s_relation[i]),
                )
            ] += 1

        # Prefixes use Q factors, suffixes use the sigma-paired S factors.
        a = [q_factor[y] for y in order]
        b = [s_factor[sigma[y]] for y in order]
        prefix: list[int | None] = [0]
        for factor in a:
            previous = prefix[-1]
            prefix.append(
                None if previous is None or factor is None else previous + factor
            )
        suffix: list[int | None] = [None] * (n + 1)
        suffix[n] = 0
        for pos in range(n - 1, -1, -1):
            following = suffix[pos + 1]
            factor = b[pos]
            suffix[pos] = (
                None if following is None or factor is None else factor + following
            )

        state_telescope = Counter()
        for pos, y in enumerate(order):
            left = prefix[pos]
            right = suffix[pos + 1]
            if left is None or right is None:
                continue
            if a[pos] is not None:
                add_monomial(
                    pair_current[y], left + a[pos] + right, 1
                )
                add_monomial(state_telescope, left + a[pos] + right, 1)
            if b[pos] is not None:
                add_monomial(
                    pair_current[y], left + b[pos] + right, -1
                )
                add_monomial(state_telescope, left + b[pos] + right, -1)

        state_difference = Counter()
        add_monomial(state_difference, q_exponent, 1)
        add_monomial(state_difference, s_exponent, -1)
        assert state_telescope == state_difference, (
            tag,
            delta,
            state_telescope,
            state_difference,
        )

    expected = list(map(int, cone["common_profile"]))
    assert dense(q_profile, n) == expected, (tag, q_profile, expected)
    assert dense(s_profile, n) == expected, (tag, s_profile, expected)

    total_current = Counter()
    interior_current = Counter()
    boundary_current = Counter()
    for y, current in pair_current.items():
        add_counter(total_current, current)
        add_counter(
            boundary_current if y in projectives else interior_current, current
        )
    assert not total_current, (tag, total_current)
    cancellation = interior_current.copy()
    add_counter(cancellation, boundary_current)
    assert not cancellation

    cycle_rows = []
    for cycle in cycles:
        current = Counter()
        for y in cycle:
            add_counter(current, pair_current[y])
        cycle_rows.append(
            {
                "vertices": cycle,
                "projectives": [y for y in cycle if y in projectives],
                "current": dense(current, n),
                "vanishes": not current,
            }
        )

    pair_rows = []
    for y in order:
        pair_rows.append(
            {
                "q_vertex": y,
                "s_vertex": sigma[y],
                "type": "boundary" if y in projectives else "interior",
                "current": dense(pair_current[y], n),
                "vanishes": not pair_current[y],
            }
        )

    return {
        "tag": tag,
        "label": label,
        "n": n,
        "box_size": box_size,
        "projectives": sorted(projectives),
        "injectives": sorted(injectives),
        "tau": {str(k): v for k, v in sorted(tau.items())},
        "nakayama": {str(k): v for k, v in sorted(nu.items())},
        "sigma_cycles": cycles,
        "characteristic_order": order,
        "translation_incidence_verified": True,
        "evaluation_pairing_verified": True,
        "local_gate_factorization_verified": True,
        "transfer_outer_product_instances": transfer_instances,
        "transfer_difference_rank_bound": 2,
        "product_telescope_verified_pointwise": True,
        "telescope_pair_currents_depend_on_displayed_order": True,
        "q_profile": dense(q_profile, n),
        "s_profile": dense(s_profile, n),
        "expected_profile": expected,
        "interior_current": dense(interior_current, n),
        "boundary_current": dense(boundary_current, n),
        "boundary_cancels_interior": True,
        "cycle_currents": cycle_rows,
        "pair_currents": pair_rows,
        "local_pattern_counts": {
            str(y): {str(key): value for key, value in sorted(patterns.items())}
            for y, patterns in sorted(local_patterns.items())
        },
        "boundary_pattern_counts": {
            str(y): {str(key): value for key, value in sorted(patterns.items())}
            for y, patterns in sorted(boundary_patterns.items())
        },
    }


def write_summary(payload: dict) -> None:
    lines = [
        "# Bounded-harmonic gate telescope",
        "",
        f"Run: `{payload['run_at']}`",
        "",
        "Command: `uv run python experiments/op-invariance/bounded_harmonic_gate_telescope.py`",
        "",
        "| control | box states | Q/S profile | characteristic cycles | cyclewise zero? |",
        "|---|---:|---|---|---|",
    ]
    for row in payload["controls"]:
        cycles = " ; ".join("→".join(map(str, cycle)) for cycle in row["sigma_cycles"])
        cyclewise = all(item["vanishes"] for item in row["cycle_currents"])
        lines.append(
            f"| {row['label']} | {row['box_size']} | "
            f"`{row['q_profile']}` | `{cycles}` | {'yes' if cyclewise else 'no'} |"
        )
    lines.extend(
        [
            "",
            "For every nonprojective mesh `y` with `x=τy`, the run checks "
            "pointwise on the complete box that",
            "",
            "`F_Q(y)−F_S(x)=(1_{δ_y=h_y}−1_{δ_x=h_x})(q−R_y)`,",
            "",
            "and checks the equivalent rectangular transfer identity as the "
            "difference of two outer products (rank at most two). It then "
            "pairs the projective factors with injective factors through the "
            "Nakayama evaluation pairing and verifies the full ordered product "
            "telescope for every box state.",
            "",
            "## Endpoint diagnostic",
            "",
        ]
    )
    for row in payload["controls"]:
        interior = polynomial_string(row["interior_current"])
        boundary = polynomial_string(row["boundary_current"])
        lines.extend(
            [
                f"- {row['label']}: interior current `{interior}`; "
                f"boundary current `{boundary}`.",
                "",
            ]
        )
    lines.extend(
        [
            "In all three controls the boundary current is the exact negative "
            "of the interior current. The `cyclewise zero?` column records "
            "whether this cancellation already occurs within each complete "
            "cycle of the extended translation permutation in the displayed "
            "characteristic-block product order. Product-replacement currents "
            "depend on that order, so the nonzero entries rule out this literal "
            "cycle-block telescope, not every possible invertible-pair "
            "transport. This calculation does not prove the cancellation for "
            "an arbitrary directed AR quiver; it isolates the remaining "
            "theorem as transport of the rank-two endpoint defect through the "
            "projective/injective characteristic boundary and across branching "
            "middle terms.",
            "",
        ]
    )
    with open(RESULTS, "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines))


def main() -> None:
    with open(MESH_INPUT, encoding="utf-8") as handle:
        mesh_payload = json.load(handle)["mesh_data"]
    with open(CONE_INPUT, encoding="utf-8") as handle:
        cone_rows = {
            row["tag"]: row for row in json.load(handle)["battery"]
        }
    run_at = datetime.now().astimezone().isoformat(timespec="seconds")
    controls = []
    for tag, label in CONTROLS:
        print(f"{label}: enumerating bounded box")
        controls.append(
            verify_control(tag, label, mesh_payload[tag], cone_rows[tag])
        )
        print(
            f"  {controls[-1]['box_size']} states; "
            f"cycles={controls[-1]['sigma_cycles']}"
        )
    payload = {
        "name": "bounded_harmonic_gate_telescope",
        "run_at": run_at,
        "conventions": {
            "modules": "right modules over an algebraically closed field",
            "mesh_matrix": "K=I-Theta^++Tau^+",
            "Q_gate": "q at a ceiling coordinate; otherwise 1[(K^T delta)_y=0]",
            "S_gate": "q at a ceiling coordinate; otherwise 1[(K delta)_x=0]",
            "grade": "number of ceiling coordinates, hence kept-set size",
            "pairing": "nonprojective y->tau(y), projective p->nu(p)",
        },
        "inputs": [
            os.path.relpath(MESH_INPUT, ROOT),
            os.path.relpath(CONE_INPUT, ROOT),
        ],
        "controls": controls,
        "scope": (
            "Complete bounded-box enumeration on hereditary inward A3, "
            "hereditary subspace D4, and equioriented A4; exact integer and "
            "rational arithmetic. This is not a general reciprocity proof."
        ),
    }
    with open(DATA, "w", encoding="utf-8") as handle:
        json.dump(payload, handle, indent=2, sort_keys=True)
        handle.write("\n")
    write_summary(payload)
    print(f"wrote {os.path.relpath(DATA, ROOT)}")
    print(f"wrote {os.path.relpath(RESULTS, ROOT)}")


if __name__ == "__main__":
    main()
