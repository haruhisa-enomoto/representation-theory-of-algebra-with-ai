"""Exact D4 control for corank-five canonical-basis fibers.

This is a mechanism check, not an OP computation: it extracts the exact FAC
and SUB Horn closures for the hereditary D4 source orientation, decomposes
five-subsets by the size of their antimatroid basis, and records one-step
activation hyperedges.  It certifies that fixed-basis-size matching and a
scalar contact current are both too fine even though the corank-five totals
agree.
"""
from __future__ import annotations

from collections import Counter, deque
from datetime import datetime
from fractions import Fraction
import json
from math import comb
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from subcat.nonsb_op_test import CASES, profiles


ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = ROOT / "data/op-invariance/c5_basis_fiber_obstruction.json"
RESULT_OUT = ROOT / "results/op-invariance/c5_basis_fiber_obstruction.md"


def parse_horn(path: Path) -> tuple[int, list[list[int]], list[list[int]]]:
    rows = path.read_text(encoding="utf-8").splitlines()
    tag, n_raw, rule_count_raw = rows[0].split()
    assert tag == "OP_PROFILE_V1"
    n = int(n_raw)
    assert len(rows) == int(rule_count_raw) + 1
    rules = [[] for _ in range(n)]
    certificate = []
    for row in rows[1:]:
        target_raw, premise_raw = row.split()
        target, premise = int(target_raw), int(premise_raw)
        rules[target].append(premise)
        certificate.append([target, premise])
    return n, rules, certificate


def close(mask: int, rules: list[list[int]]) -> int:
    while True:
        old = mask
        for target, premises in enumerate(rules):
            if any(premise & ~mask == 0 for premise in premises):
                mask |= 1 << target
        if mask == old:
            return mask


def closed_family(n: int, rules: list[list[int]]) -> set[int]:
    bottom = close(0, rules)
    family = {bottom}
    queue = deque([bottom])
    while queue:
        current = queue.popleft()
        for x in range(n):
            if current >> x & 1:
                continue
            nxt = close(current | (1 << x), rules)
            if nxt not in family:
                family.add(nxt)
                queue.append(nxt)
    return family


def side_data(n: int, closed: set[int], horn_rules: list[list[int]]) -> dict:
    full = (1 << n) - 1
    feasible = {full ^ kept for kept in closed}
    unavailable = {
        deleted: {
            x
            for x in range(n)
            if not (deleted >> x & 1)
            and deleted | (1 << x) not in feasible
        }
        for deleted in feasible
    }

    boundary_histograms = {}
    moments: dict[tuple[int, int], int] = {}
    basis_five = []
    diagonal = []
    for e in range(6):
        hist = Counter(
            len(unavailable[deleted])
            for deleted in feasible
            if deleted.bit_count() == e
        )
        boundary_histograms[str(e)] = {
            str(b): multiplicity for b, multiplicity in sorted(hist.items())
        }
        for k in range(n + 1):
            moments[e, k] = sum(
                multiplicity * comb(b, k)
                for b, multiplicity in hist.items()
                if k <= b
            )
        k = 5 - e
        count = sum(multiplicity * comb(b, k) for b, multiplicity in hist.items())
        basis_five.append(count)
        if e < 5:
            diagonal.append(count)

    activations = {}
    edge_balances = []
    for e in range(4):
        joint = Counter()
        currents = [0, 0, 0, 0]
        for deleted in feasible:
            if deleted.bit_count() != e:
                continue
            old_u = unavailable[deleted]
            for x in range(n):
                nxt = deleted | (1 << x)
                if deleted >> x & 1 or nxt not in feasible:
                    continue
                new_u = unavailable[nxt]
                assert new_u <= old_u
                b_after = len(new_u)
                contact = len(old_u - new_u)
                joint[b_after, contact] += 1
                for k in range(1, 4):
                    currents[k] += comb(b_after + contact, k) - comb(b_after, k)
        activations[str(e)] = {
            "edge_histogram_b_after_contact": [
                {"b_after": b_after, "contact": contact, "multiplicity": multiplicity}
                for (b_after, contact), multiplicity in sorted(joint.items())
            ],
            "J1": currents[1],
            "J2": currents[2],
            "J3": currents[3],
        }
        for k in range(1, 4):
            incoming = sum(
                sum(
                    1
                    for x in range(n)
                    if deleted >> x & 1
                    and deleted ^ (1 << x) in feasible
                )
                * comb(len(unavailable[deleted]), k)
                for deleted in feasible
                if deleted.bit_count() == e + 1
                and k <= len(unavailable[deleted])
            )
            left = (k + 1) * moments[e, k + 1]
            right = (n - e - k) * moments[e, k] - incoming - currents[k]
            assert left == right
            edge_balances.append({
                "base_rank": e,
                "moment_degree": k,
                "left": left,
                "right": right,
                "incoming_weight": incoming,
                "activation_current": currents[k],
            })

    assert sum(basis_five) == comb(n, 5)
    corner_indices = [(4, 0), (3, 1), (2, 2), (1, 3), (1, 2), (2, 1)]
    corner_terms = {}
    for e, k in corner_indices:
        incoming = sum(
            sum(
                1
                for x in range(n)
                if deleted >> x & 1
                and deleted ^ (1 << x) in feasible
            )
            * comb(len(unavailable[deleted]), k)
            for deleted in feasible
            if deleted.bit_count() == e + 1
            and k <= len(unavailable[deleted])
        )
        activation = 0
        for deleted in feasible:
            if deleted.bit_count() != e:
                continue
            for x in range(n):
                nxt = deleted | (1 << x)
                if deleted >> x & 1 or nxt not in feasible:
                    continue
                activation += comb(len(unavailable[deleted]), k) - comb(
                    len(unavailable[nxt]), k
                )
        corner_terms[f"E_{e}_{k}"] = {
            "incoming": incoming,
            "activation": activation,
            "total": incoming + activation,
        }
    return {
        "closed_sets": len(closed),
        "horn_rules": horn_rules,
        "boundary_histograms": boundary_histograms,
        "basis_size_distribution_on_five_subsets": basis_five,
        "boundary_diagonal_e_0_to_4": diagonal,
        "activation_currents_by_base_rank": activations,
        "verified_hasse_edge_balances": edge_balances,
        "five_diagonal_corner_terms": corner_terms,
    }


def render(payload: dict) -> str:
    q = payload["Q"]
    s = payload["S"]
    lines = [
        "# Corank-five canonical-basis fiber obstruction",
        "",
        f"Date: `{payload['date']}`",
        "",
        "Command:",
        "",
        "```text",
        payload["command"],
        "```",
        "",
        "Conventions: right modules over `GF(2)` for the hereditary Dynkin quiver "
        "`0 -> 1, 0 -> 2, 0 -> 3`; FAC uses quotients of direct sums via the "
        "joint trace, and SUB uses the joint-kernel criterion.  The twelve "
        "indecomposables and both Horn systems are regenerated by QPA.",
        "",
        "Both sides have 192 closed sets and the same ordinary profile.  On the "
        "792 five-subsets, the distributions by the size `e` of the unique "
        "maximal feasible deleted subset are:",
        "",
        "| side | e=0 | e=1 | e=2 | e=3 | e=4 | e=5 |",
        "|---|---:|---:|---:|---:|---:|---:|",
        "| Q/FAC | " + " | ".join(map(str, q["basis_size_distribution_on_five_subsets"])) + " |",
        "| S/SUB | " + " | ".join(map(str, s["basis_size_distribution_on_five_subsets"])) + " |",
        "| Q-S | " + " | ".join(map(str, payload["basis_distribution_difference_Q_minus_S"])) + " |",
        "",
        "Thus fixed basis size does not match, although the differences sum to "
        "zero and the feasible `e=5` entries agree.  At the empty base, the "
        "Q activation edges have `(b_after, contact)` histogram "
        f"`{q['activation_currents_by_base_rank']['0']['edge_histogram_b_after_contact']}`, "
        "whereas S has "
        f"`{s['activation_currents_by_base_rank']['0']['edge_histogram_b_after_contact']}`. "
        "Both linear contact totals are 3, but their quadratic charges are "
        f"{q['activation_currents_by_base_rank']['0']['J2']} and "
        f"{s['activation_currents_by_base_rank']['0']['J2']}.",
        "",
        "After eliminating the five-diagonal with the Hasse recurrence and "
        "the known lower coefficients, the six corner deltas "
        "`(E40,E31,E22,E13,E12,E21)` are "
        f"`{list(payload['five_diagonal_corner_delta_Q_minus_S'].values())}`. "
        "Their weighted total is zero, but the death-persistence/incoming and "
        "activation parts are respectively "
        f"`{payload['five_diagonal_corner_component_weighted']['incoming']}` "
        "and "
        f"`{payload['five_diagonal_corner_component_weighted']['activation']}`. "
        "Thus those two sectors must compensate; neither is separately "
        "reversal-invariant.",
        "",
        "This is a first-contact obstruction to basewise Boolean-fiber matching "
        "or a scalar contact law.  It does not challenge OP: hereditary D4 is a "
        "known positive class, and the final `e=5` counts agree.",
    ]
    return "\n".join(lines) + "\n"


def main() -> None:
    with TemporaryDirectory(prefix="c5-basis-horn-") as tmp:
        prefix = Path(tmp) / "d4"
        old_prefix = os.environ.get("OP_PROFILE_DUMP_PREFIX")
        os.environ["OP_PROFILE_DUMP_PREFIX"] = str(prefix)
        try:
            q_profile, s_profile, error = profiles(CASES["D4_hereditary"], want_sub=True)
        finally:
            if old_prefix is None:
                os.environ.pop("OP_PROFILE_DUMP_PREFIX", None)
            else:
                os.environ["OP_PROFILE_DUMP_PREFIX"] = old_prefix
        assert error is None, error
        assert q_profile == s_profile

        sides = {}
        for label, name in (("FAC", "Q"), ("SUB", "S")):
            horn_path = next(Path(tmp).glob(f"d4_{label}_n*.horn"))
            n, rules, certificate = parse_horn(horn_path)
            assert n == 12
            sides[name] = side_data(n, closed_family(n, rules), certificate)

    expected_q = [56, 215, 228, 166, 99, 28]
    expected_s = [56, 175, 240, 192, 101, 28]
    assert sides["Q"]["basis_size_distribution_on_five_subsets"] == expected_q
    assert sides["S"]["basis_size_distribution_on_five_subsets"] == expected_s
    assert sides["Q"]["closed_sets"] == sides["S"]["closed_sets"] == 192
    difference = [q - s for q, s in zip(expected_q, expected_s)]
    assert difference == [0, 40, -12, -26, -2, 0]
    assert sum(difference) == 0
    corner_delta = {
        key: sides["Q"]["five_diagonal_corner_terms"][key]["total"]
        - sides["S"]["five_diagonal_corner_terms"][key]["total"]
        for key in sides["Q"]["five_diagonal_corner_terms"]
    }
    corner_formula = (
        Fraction(corner_delta["E_4_0"])
        + Fraction(corner_delta["E_3_1"], 2)
        + Fraction(corner_delta["E_2_2"], 3)
        + Fraction(corner_delta["E_1_3"], 4)
        - Fraction(n - 4, 12)
        * (corner_delta["E_1_2"] + corner_delta["E_2_1"])
    )
    assert corner_formula == expected_q[5] - expected_s[5] == 0
    component_delta = {}
    component_weighted = {}
    for component in ("incoming", "activation", "total"):
        component_delta[component] = {
            key: sides["Q"]["five_diagonal_corner_terms"][key][component]
            - sides["S"]["five_diagonal_corner_terms"][key][component]
            for key in sides["Q"]["five_diagonal_corner_terms"]
        }
        delta = component_delta[component]
        component_weighted[component] = str(
            Fraction(delta["E_4_0"])
            + Fraction(delta["E_3_1"], 2)
            + Fraction(delta["E_2_2"], 3)
            + Fraction(delta["E_1_3"], 4)
            - Fraction(n - 4, 12) * (delta["E_1_2"] + delta["E_2_1"])
        )
    assert component_weighted == {"incoming": "10", "activation": "-10", "total": "0"}

    payload = {
        "name": "c5_basis_fiber_obstruction",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": "uv run python experiments/op-invariance/c5_basis_fiber_obstruction.py",
        "scope": "hereditary D4 source orientation over GF(2), exact QPA FAC/SUB Horn closures",
        "conventions": (
            "right modules; direct-sum trace for Fac; joint-kernel criterion for Sub; "
            "deleted antimatroid bases; unavailable one-point extensions"
        ),
        "profile": q_profile,
        "Q": sides["Q"],
        "S": sides["S"],
        "basis_distribution_difference_Q_minus_S": difference,
        "five_diagonal_corner_delta_Q_minus_S": corner_delta,
        "five_diagonal_corner_formula": str(corner_formula),
        "five_diagonal_corner_component_delta_Q_minus_S": component_delta,
        "five_diagonal_corner_component_weighted": component_weighted,
    }
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    RESULT_OUT.write_text(render(payload), encoding="utf-8")
    print(json.dumps({
        "Q_basis_five": expected_q,
        "S_basis_five": expected_s,
        "difference": difference,
        "data": str(DATA_OUT.relative_to(ROOT)),
        "result": str(RESULT_OUT.relative_to(ROOT)),
    }, indent=2))


if __name__ == "__main__":
    main()
