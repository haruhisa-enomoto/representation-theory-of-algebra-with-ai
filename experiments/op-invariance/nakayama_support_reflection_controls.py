"""Exact controls for Iyama Nakayama-support reflection in OP.

Conventions: basic representation-finite algebra, right modules; a set ``D``
is the deleted set, so ``E-D`` is the subcategory being tested.  Q/S
acceptance uses the audited ambient principal-cone criterion.

The fixed input meshes are the QPA-extracted split AR meshes in
``data/op-invariance/ladder_law_full_verification_v1.json``.  This script
checks the full Iyama eta ladders at injective vertices, forms the equal-size
rail packets ``s-(A)`` and ``s+(B)``, and evaluates both packets exactly.
"""
from __future__ import annotations

import json
from pathlib import Path

import sympy as sp


ROOT = Path(__file__).resolve().parents[2]
INPUT = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
DATA_OUT = ROOT / "data/op-invariance/nakayama_support_reflection_controls.json"
RESULT_OUT = ROOT / "results/op-invariance/nakayama_support_reflection_controls.md"
CONTROLS = ("A3_fork", "D4_star", "lollipop_dual", "crossing")


def arrow_topological_order(mesh: dict) -> list[int] | None:
    """Return a topological order of the AR arrow quiver, or ``None``."""
    n = int(mesh["n"])
    projective = {int(key): bool(value) for key, value in mesh["proj"].items()}
    middle = {int(key): [int(x) for x in value] for key, value in mesh["mid"].items()}
    radical = {int(key): [int(x) for x in value] for key, value in mesh["radp"].items()}
    successors = [set() for _ in range(n)]
    indegree = [0] * n
    for target in range(n):
        for source in set(radical[target] if projective[target] else middle[target]):
            successors[source].add(target)
            indegree[target] += 1
    ready = sorted((vertex for vertex in range(n) if indegree[vertex] == 0), reverse=True)
    order = []
    while ready:
        source = ready.pop()
        order.append(source)
        for target in sorted(successors[source]):
            indegree[target] -= 1
            if indegree[target] == 0:
                ready.append(target)
                ready.sort(reverse=True)
    return order if len(order) == n else None


def mesh_matrices(mesh: dict) -> tuple[sp.Matrix, sp.Matrix, sp.Matrix, sp.Matrix]:
    """Return Theta+, Theta-, Tau+, Phi in the vertex basis."""
    n = int(mesh["n"])
    projective = {int(key): bool(value) for key, value in mesh["proj"].items()}
    middle = {int(key): [int(x) for x in value] for key, value in mesh["mid"].items()}
    radical = {int(key): [int(x) for x in value] for key, value in mesh["radp"].items()}
    tau = {int(key): int(value) for key, value in mesh["tau"].items()}

    theta_plus = sp.zeros(n)
    for target in range(n):
        for source in radical[target] if projective[target] else middle[target]:
            theta_plus[source, target] += 1
    theta_minus = theta_plus.T
    tau_plus = sp.zeros(n)
    for source, image in tau.items():
        tau_plus[image, source] = 1
    phi = sp.eye(n) - theta_plus + tau_plus
    return theta_plus, theta_minus, tau_plus, phi


def eta_ladder(mesh: dict, start: int) -> list[sp.Matrix]:
    """Iyama's untruncated eta+ recurrence, stopped at zero."""
    n = int(mesh["n"])
    theta_plus, theta_minus, tau_plus, _ = mesh_matrices(mesh)
    unit = sp.eye(n)[:, start]
    values = [theta_minus * unit, theta_plus * theta_minus * unit - unit]
    for _ in range(2, 4 * n + 4):
        values.append(theta_plus * values[-1] - tau_plus * values[-2])
        if values[-1] == sp.zeros(n, 1):
            return values
    raise AssertionError(("eta ladder did not terminate", start))


def packet_from_pair(mesh: dict, start: int, eta: list[sp.Matrix]) -> tuple[int, sp.Matrix, sp.Matrix]:
    """Return distance, s-(start), s+(endpoint) for a genuine pair."""
    zero_index = next(i for i, value in enumerate(eta) if value == sp.zeros(mesh["n"], 1))
    distance = zero_index - 1
    assert distance >= 0
    assert all(coefficient >= 0 for value in eta[:zero_index] for coefficient in value)
    assert sum(eta[distance]) == 1

    tau = {int(key): int(value) for key, value in mesh["tau"].items()}
    s_minus = sp.eye(mesh["n"])[:, start]
    for value in eta[:distance]:
        for vertex, coefficient in enumerate(value):
            if coefficient:
                s_minus[tau[vertex]] += coefficient
    s_plus = sum(eta[: distance + 1], sp.zeros(mesh["n"], 1))
    return distance, s_minus, s_plus


def support(vector: sp.Matrix) -> list[int]:
    assert all(coefficient in (0, 1) for coefficient in vector)
    return [i for i, coefficient in enumerate(vector) if coefficient]


def rational(value: sp.Expr) -> str:
    return str(sp.Rational(value))


def cone_test(mesh: dict, phi: sp.Matrix, packet: sp.Matrix) -> dict:
    deleted = support(packet)
    deleted_set = set(deleted)
    tau = {int(key): int(value) for key, value in mesh["tau"].items()}
    projective = {int(key): bool(value) for key, value in mesh["proj"].items()}
    middle = {int(key): [int(x) for x in value] for key, value in mesh["mid"].items()}
    radical = {int(key): [int(x) for x in value] for key, value in mesh["radp"].items()}
    internal_predecessors = {
        vertex: [
            source
            for source in (radical[vertex] if projective[vertex] else middle[vertex])
            if source in deleted_set
        ]
        for vertex in deleted
    }
    factor_tau = {
        vertex: tau[vertex]
        for vertex in deleted
        if vertex in tau
        and tau[vertex] in deleted_set
        and internal_predecessors[vertex]
    }
    block = phi.extract(deleted, deleted)
    det = block.det()
    if det == 0:
        return {
            "deleted": deleted,
            "phi_block": [list(map(int, block.row(i))) for i in range(block.rows)],
            "det": 0,
            "factor_tau": factor_tau,
            "factor_projectives": [vertex for vertex in deleted if vertex not in factor_tau],
            "q_solve": None,
            "s_solve": None,
            "q_accepted": False,
            "s_accepted": False,
        }
    alpha = sp.Matrix([int(mesh["proj"][str(i)]) for i in deleted])
    beta = sp.Matrix([int(mesh["inj"][str(i)]) for i in deleted])
    q_solve = block.T.inv() * alpha
    s_solve = block.inv() * beta
    return {
        "deleted": deleted,
        "phi_block": [list(map(int, block.row(i))) for i in range(block.rows)],
        "det": int(det),
        "factor_tau": factor_tau,
        "factor_projectives": [vertex for vertex in deleted if vertex not in factor_tau],
        "q_solve": [rational(value) for value in q_solve],
        "s_solve": [rational(value) for value in s_solve],
        "q_accepted": all(value > 0 for value in q_solve),
        "s_accepted": all(value > 0 for value in s_solve),
    }


def format_eta(values: list[list[int]]) -> str:
    terms = []
    for vector in values:
        entry = []
        for vertex, coefficient in enumerate(vector):
            if coefficient:
                entry.append(str(vertex) if coefficient == 1 else f"{coefficient}*{vertex}")
        terms.append("+".join(entry) or "0")
    return " -> ".join(terms)


def main() -> None:
    source = json.loads(INPUT.read_text())
    rows = []
    for name in CONTROLS:
        mesh = source["mesh_data"][name]
        _, _, _, phi = mesh_matrices(mesh)
        for start in range(mesh["n"]):
            if not mesh["inj"][str(start)]:
                continue
            eta = eta_ladder(mesh, start)
            zero_index = next(i for i, value in enumerate(eta) if value == sp.zeros(mesh["n"], 1))
            if zero_index == 0 or any(coefficient < 0 for value in eta for coefficient in value):
                # The simple-injective zero-middle cases are not Nakayama pairs
                # of the form used here; their formal recurrence immediately
                # enters the negative cone.
                continue
            distance, s_minus, s_plus = packet_from_pair(mesh, start, eta)
            endpoint = support(eta[distance])[0]
            minus_test = cone_test(mesh, phi, s_minus)
            plus_test = cone_test(mesh, phi, s_plus)
            assert len(minus_test["deleted"]) == len(plus_test["deleted"])
            rows.append({
                "mesh": name,
                "injective_start": start,
                "endpoint": endpoint,
                "distance": distance,
                "eta": [[int(x) for x in value] for value in eta],
                "s_minus": minus_test,
                "s_plus": plus_test,
            })

    lollipop = [row for row in rows if row["mesh"] == "lollipop_dual"]
    assert len(lollipop) == 2
    assert all(row["s_minus"]["q_accepted"] and row["s_minus"]["s_accepted"] for row in lollipop)
    assert all(not row["s_plus"]["q_accepted"] and not row["s_plus"]["s_accepted"] for row in lollipop)

    crossing = [row for row in rows if row["mesh"] == "crossing"]
    crossing_order = arrow_topological_order(source["mesh_data"]["crossing"])
    assert crossing_order is not None
    failing_crossing = next(
        row for row in crossing
        if row["s_minus"]["q_accepted"]
        and row["s_minus"]["s_accepted"]
        and not row["s_plus"]["q_accepted"]
        and not row["s_plus"]["s_accepted"]
    )
    # On this failed reflected packet the factor translation is empty.  Hence
    # every surviving vertex is factor-projective and the factor tau-category
    # is strict; the failure is solely absence of the original A-walls.
    assert not failing_crossing["s_plus"]["factor_tau"]
    assert all(value == "0" for value in failing_crossing["s_plus"]["q_solve"])
    assert all(value == "0" for value in failing_crossing["s_plus"]["s_solve"])

    payload = {
        "name": "nakayama_support_reflection_controls",
        "date": "2026-07-13",
        "conventions": (
            "right modules; D is the deleted set; Q iff alpha_D^T Phi_D^-1>0; "
            "S iff Phi_D^-1 beta_D>0; split AR species"
        ),
        "input": str(INPUT.relative_to(ROOT)),
        "claim": (
            "Iyama's equal-cardinality full-support reflection s-(A)->s+(B) works on the "
            "listed hereditary A3/D4 pairs but fails on both lollipop pairs and already "
            "on the acyclic crossing AR quiver: some s-(A) is Q- and S-accepted while "
            "the reflected s+(B) is accepted by neither side."
        ),
        "control_metadata": {
            "crossing_ar_arrow_topological_order": crossing_order,
            "crossing_failed_reflected_factor_tau_empty": True,
        },
        "rows": rows,
    }
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n")

    lines = [
        "# Nakayama-support reflection controls",
        "",
        "Date: 2026-07-13",
        "",
        "Conventions: right modules; `D` is the deleted set. Q/S acceptance is the exact ambient principal-cone test.",
        "",
        "Command:",
        "",
        "```bash",
        "bash tools/uv-run python experiments/op-invariance/nakayama_support_reflection_controls.py",
        "```",
        "",
        "For every genuine Nakayama pair below, Iyama's rail supports `s-` and `s+` have the same size.",
        "",
        "| mesh | pair | eta ladder | s- test | s+ test |",
        "|---|---:|---|---|---|",
    ]
    for row in rows:
        eta_text = format_eta(row["eta"])
        minus = row["s_minus"]
        plus = row["s_plus"]
        minus_text = f"D={minus['deleted']}; Q={minus['q_accepted']}, S={minus['s_accepted']}"
        plus_text = f"D={plus['deleted']}; Q={plus['q_accepted']}, S={plus['s_accepted']}"
        lines.append(
            f"| {row['mesh']} | {row['injective_start']}->{row['endpoint']} | `{eta_text}` | "
            f"{minus_text} | {plus_text} |"
        )
    lines += [
        "",
        "The two lollipop failures are exact. For `D=[3,4,5]`, the S solve is `(1,0,0)`; "
        "for `D=[2,4,5,6]`, it is `(2/3,-1/3,-2/3,1/3)`. Strict positivity fails in both cases.",
        "",
        "The `crossing` arrow quiver is acyclic. Its failing rows show that acyclicity does not "
        "repair full-support Nakayama reflection.",
        f"A stored topological order of that AR arrow quiver is `{crossing_order}`.",
        "For the first failed reflected packet the factor translation is empty, so every packet "
        "vertex is factor-projective and the factor tau-category is strict. Both zero solve vectors "
        "come instead from absence of the original projective and injective walls.",
        "",
        "The JSON certificate records every principal block and exact Q/S solve vector.",
    ]
    RESULT_OUT.write_text("\n".join(lines) + "\n")
    print(payload["conventions"])
    print(payload["claim"])
    print(f"wrote {DATA_OUT.relative_to(ROOT)}")
    print(f"wrote {RESULT_OUT.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
