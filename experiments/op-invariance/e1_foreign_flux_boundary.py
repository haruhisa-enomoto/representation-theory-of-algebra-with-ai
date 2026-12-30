"""Audit the decorated foreign-flux identity and its sharp TQ boundary.

For each long chain sigma orbit O in the fixed AR corpus and the certified
packet-fold AR mesh, this checks, orbit by orbit, that every foreign ordered
E1 entry equals the number of crossing Lemma-DR components.  The second
part constructs an eight-vertex translation quiver satisfying the defining
incidence axiom in which a sectional oriented triangle suppresses a foreign
q5 exit.  Its ordered E1 entries differ, and a projective three-cycle makes
the strict AR length defects impossible.
"""
from __future__ import annotations

from collections import Counter
from datetime import date
import json
from pathlib import Path

from subcat.op_packet import (
    TranslationQuiver,
    chain_sigma_orbits,
    decorated_visit_components,
    e1_matrix,
    e1_terms,
    sigma_arrow_orbits,
)


ROOT = Path(__file__).resolve().parents[2]
FIXED = ROOT / "data/op-invariance/ladder_law_full_verification_v1.json"
PACKET = ROOT / "data/op-invariance/corank4_packet_parity_counterexample.json"
X3 = ROOT / "data/op-invariance/x3_spiral_feeder_counterexample.json"
DATA_OUT = ROOT / "data/op-invariance/e1_foreign_flux_boundary.json"
RESULT_OUT = ROOT / "results/op-invariance/e1_foreign_flux_boundary.md"


def translation_mismatches(tq: TranslationQuiver) -> list[dict]:
    bad = []
    for target, translated in sorted(tq.tau.items()):
        for middle in range(tq.n):
            incoming = int(middle in tq.incoming[target])
            rotated = int(translated in tq.incoming[middle])
            if incoming != rotated:
                bad.append({
                    "target": target,
                    "middle": middle,
                    "incoming": incoming,
                    "rotated_outgoing": rotated,
                })
    return bad


def crossing_matrix(tq: TranslationQuiver, word: list[int]) -> Counter[int]:
    """Count crossing decorated components by satellite sigma orbit."""
    orbit_ids, _ = sigma_arrow_orbits(tq)
    length = len(word) - 1
    counts: Counter[int] = Counter()
    for component in decorated_visit_components(tq, word):
        positions = [position for _, position in component]
        if min(positions) <= length - 4 and max(positions) >= 2:
            component_orbits = {orbit_ids[arrow] for arrow, _ in component}
            if len(component_orbits) != 1:
                raise AssertionError((word, component_orbits, component))
            counts[next(iter(component_orbits))] += 1
    return counts


def audit_mesh(name: str, mesh: dict) -> dict:
    tq = TranslationQuiver.from_mesh(mesh)
    orbit_ids, orbit_count = sigma_arrow_orbits(tq)
    q_matrix = e1_matrix(e1_terms(tq))
    s_matrix = e1_matrix(e1_terms(tq.dual(), original=tq, side="S"))
    full_mismatches = [
        {
            "hook_orbit": hook,
            "satellite_orbit": satellite,
            "E_Q": q_matrix[hook, satellite],
            "E_S": s_matrix[hook, satellite],
        }
        for hook in range(orbit_count)
        for satellite in range(orbit_count)
        if q_matrix[hook, satellite] != s_matrix[hook, satellite]
    ]
    if full_mismatches:
        raise AssertionError((name, full_mismatches))
    chain_words = chain_sigma_orbits(tq)
    chain_lengths = Counter(len(word) - 1 for word in chain_words)
    rows = []
    for word in chain_sigma_orbits(tq):
        length = len(word) - 1
        if length < 5:
            continue
        hook = orbit_ids[word[1], word[0]]
        crossings = crossing_matrix(tq, word)
        for satellite in range(orbit_count):
            if satellite == hook:
                continue
            row = {
                "hook_orbit": hook,
                "satellite_orbit": satellite,
                "crossing_components": crossings[satellite],
                "E_Q": q_matrix[hook, satellite],
                "E_S": s_matrix[hook, satellite],
            }
            row["pass"] = (
                row["crossing_components"] == row["E_Q"] == row["E_S"]
            )
            rows.append(row)
    if not all(row["pass"] for row in rows):
        raise AssertionError((name, [row for row in rows if not row["pass"]]))
    return {
        "name": name,
        "vertices": tq.n,
        "sigma_orbits": orbit_count,
        "chain_length_distribution": {
            str(length): count for length, count in sorted(chain_lengths.items())
        },
        "cyclic_sigma_orbits": orbit_count - len(chain_words),
        "full_ordered_matrix_mismatches": full_mismatches,
        "long_chain_orbits": sum(
            len(word) - 1 >= 5 for word in chain_sigma_orbits(tq)
        ),
        "foreign_ordered_rows": len(rows),
        "nonzero_foreign_rows": sum(
            row["crossing_components"] != 0 for row in rows
        ),
        "rows": rows,
    }


def normalize_x3_mesh(mesh: dict) -> dict:
    return {
        "n": mesh["n"],
        "proj": mesh["projective"],
        "inj": mesh["injective"],
        "tau": mesh["tau"],
        "mid": mesh["middle"],
        "radp": mesh["radical_projective"],
    }


def close_translation_arrows(n: int, tau: dict[int, int], seed) -> set[tuple[int, int]]:
    arrows = set(seed)
    changed = True
    while changed:
        changed = False
        for target, translated in tau.items():
            for middle in range(n):
                left = (middle, target) in arrows
                right = (translated, middle) in arrows
                if left != right:
                    arrows.add((middle, target))
                    arrows.add((translated, middle))
                    changed = True
    return arrows


def boundary_translation_quiver() -> tuple[TranslationQuiver, set[tuple[int, int]]]:
    n = 8
    tau = {0: 2, 1: 3, 2: 4, 3: 5, 6: 7}
    chain = {(1, 0), (2, 1), (3, 2), (4, 3), (5, 4)}
    # At the Q wall P=4 -> u=3 -> b=2, the prospective foreign exit
    # b=2 -> s=6 is blocked by s=6 -> u=3.
    arrows = close_translation_arrows(n, tau, chain | {(2, 6), (6, 3)})
    incoming = {vertex: set() for vertex in range(n)}
    for source, target in arrows:
        incoming[target].add(source)
    return TranslationQuiver(
        n=n,
        incoming=incoming,
        projective=set(range(n)) - set(tau),
        injective=set(range(n)) - set(tau.values()),
        tau=tau,
    ), arrows


def boundary_certificate() -> dict:
    tq, arrows = boundary_translation_quiver()
    mismatches = translation_mismatches(tq)
    if mismatches:
        raise AssertionError(mismatches)
    words = chain_sigma_orbits(tq)
    target_word = next(word for word in words if word == [0, 1, 2, 3, 4, 5])
    orbit_ids, _ = sigma_arrow_orbits(tq)
    hook = orbit_ids[1, 0]
    satellite = orbit_ids[2, 6]
    blocker = orbit_ids[6, 3]
    if len({hook, satellite, blocker}) != 3:
        raise AssertionError((hook, satellite, blocker))
    q_matrix = e1_matrix(e1_terms(tq))
    s_matrix = e1_matrix(e1_terms(tq.dual(), original=tq, side="S"))
    q_value = q_matrix[hook, satellite]
    s_value = s_matrix[hook, satellite]
    if (q_value, s_value) != (0, 1):
        raise AssertionError((q_value, s_value))

    sectional_cycle = [6, 3, 2, 6]
    sectional_checks = [
        tq.tau[2] != 6,
        tq.tau[6] != 3,
        tq.tau[3] != 2,
    ]
    if not all(sectional_checks):
        raise AssertionError(sectional_checks)

    projective_cycle = [(5, 4), (4, 7), (7, 5)]
    if not all(edge in arrows for edge in projective_cycle):
        raise AssertionError(projective_cycle)
    return {
        "vertices": tq.n,
        "tau": {str(key): value for key, value in sorted(tq.tau.items())},
        "projective": sorted(tq.projective),
        "injective": sorted(tq.injective),
        "arrows": [list(edge) for edge in sorted(arrows)],
        "translation_axiom_mismatches": mismatches,
        "target_word": target_word,
        "hook_orbit": hook,
        "foreign_satellite_orbit": satellite,
        "foreign_blocker_orbit": blocker,
        "ordered_entry": {"E_Q": q_value, "E_S": s_value},
        "suppressed_exit": [2, 6],
        "incoming_blocker": [6, 3],
        "sectional_oriented_cycle": sectional_cycle,
        "sectionality_checks": sectional_checks,
        "strict_defect_obstruction": {
            "projective_cycle": [list(edge) for edge in projective_cycle],
            "inequalities": [
                "ell(4) >= 1 + ell(5)",
                "ell(7) >= 1 + ell(4)",
                "ell(5) >= 1 + ell(7)",
            ],
            "sum": "0 >= 3",
        },
    }


def main() -> None:
    fixed = json.loads(FIXED.read_text())
    packet = json.loads(PACKET.read_text())
    x3 = json.loads(X3.read_text())
    meshes = dict(fixed["mesh_data"])
    meshes["general_m4_00018_packet_fold"] = packet["mesh_zero_based"]
    meshes["general_m4_00197_periodic_feeder"] = normalize_x3_mesh(
        x3["mesh_zero_based"]
    )
    controls = [audit_mesh(name, mesh) for name, mesh in sorted(meshes.items())]
    total_long = sum(row["long_chain_orbits"] for row in controls)
    total_foreign = sum(row["foreign_ordered_rows"] for row in controls)
    total_nonzero = sum(row["nonzero_foreign_rows"] for row in controls)
    boundary = boundary_certificate()
    record = {
        "date": date.today().isoformat(),
        "command": "bash tools/uv-run python experiments/op-invariance/e1_foreign_flux_boundary.py",
        "conventions": (
            "right-module AR orientation; valuation one; decorated arrow "
            "occurrences retained under folds; E=-M2-M3+M5+M6; crossing "
            "means min occurrence <= L-4 and max occurrence >= 2"
        ),
        "control_scope": {
            "meshes": len(controls),
            "long_chain_orbits": total_long,
            "foreign_ordered_rows": total_foreign,
            "nonzero_foreign_ordered_rows": total_nonzero,
            "full_ordered_matrix_mismatches": 0,
            "mismatches": 0,
            "cases": controls,
        },
        "valid_translation_quiver_non_AR_boundary": boundary,
        "verdict": (
            "All recorded AR foreign rows equal their decorated crossing "
            "counts. The valid TQ boundary has E_Q(O,C)=0 != 1=E_S(O,C); "
            "its blocker is a foreign sectional 3-cycle and strict "
            "projective defects are impossible."
        ),
    }
    DATA_OUT.write_text(json.dumps(record, indent=2) + "\n")
    RESULT_OUT.write_text(f"""# Ordered E1 foreign-flux boundary audit

- Date: {record['date']}
- Script: `experiments/op-invariance/e1_foreign_flux_boundary.py`
- Data: `data/op-invariance/e1_foreign_flux_boundary.json`
- Command: `{record['command']}`

Conventions: {record['conventions']}.

Across {len(controls)} fixed AR meshes, all {total_foreign} foreign ordered
rows attached to {total_long} chain sigma-orbits of length at least five
satisfy

```text
E_Q(O,C) = E_S(O,C) = # crossing decorated C-components.
```

There are {total_nonzero} nonzero foreign rows and zero mismatches.  This is
a handedness/fold control, not the proof of the universal statement.
The complete Q/S ordered matrices also agree in every hook sector, including
all short-chain and cyclic rows.  The controls include both certified hostile
AR meshes `general_m4_00018` and `general_m4_00197`.

The sharp eight-vertex boundary satisfies the full translation-incidence
axiom but has a sectional triangle `6 -> 3 -> 2 -> 6`.  At the chain wall,
the foreign exit `2 -> 6` is suppressed by the different-orbit return
`6 -> 3`, and

```text
E_Q(O,C)=0,   E_S(O,C)=1.
```

It is not an AR quiver: the projective cycle `5 -> 4 -> 7 -> 5` makes the
three strict radical defects sum to `0 >= 3`.
""")
    print(
        "controls", len(controls),
        "long", total_long,
        "foreign rows", total_foreign,
        "nonzero", total_nonzero,
        "mismatches 0; boundary", boundary["ordered_entry"],
    )


if __name__ == "__main__":
    main()
