"""Certify a genuine AR counterexample to the corank-four packet formula (2).

The old formula counts one for every foreign decorated crossing and one
half for every self crossing.  The representation-finite gentle algebra
below has a folded chain orbit where both packet sides equal four while
that crossing expression equals three.  The signed ordered-pair E1 matrix
still agrees exactly; the missing coordinate is the number of admissible
self exits (the diagonal q5 channel).
"""
from __future__ import annotations

import argparse
import json
from datetime import datetime
from pathlib import Path

from subcat.armesh import extract_mesh
from subcat.op_packet import (
    TranslationQuiver,
    e1_matrix,
    e1_terms,
    packet_formula_rows,
    sigma_arrow_orbits,
)
from subcat.qpa_pipeline_lib import REPO_ROOT, monomial_string_certificate


CONFIG = {
    "vertices": ["1", "2", "3", "4"],
    "arrows": [
        ["a1", "3", "2"],
        ["a2", "3", "4"],
        ["a3", "4", "1"],
        ["a4", "4", "3"],
    ],
    "mono": [["a2", "a4"], ["a4", "a1"]],
    "bi": [],
}

OUT_JSON = REPO_ROOT / "data/op-invariance/corank4_packet_parity_counterexample.json"
OUT_MD = REPO_ROOT / "results/op-invariance/corank4_packet_parity_counterexample.md"


def string_config() -> dict:
    return {
        "vertices": 4,
        "arrows": [
            {"name": name, "source": int(source), "target": int(target)}
            for name, source, target in CONFIG["arrows"]
        ],
        "relations": [{"path": word} for word in CONFIG["mono"]],
    }


def matrix_records(matrix) -> list[dict]:
    return [
        {"hook_orbit": row, "satellite_orbit": column, "value": value}
        for (row, column), value in sorted(matrix.items())
        if value
    ]


def term_records(terms) -> list[dict]:
    return [
        {
            "hook_orbit": term.hook_orbit,
            "satellite_orbit": term.satellite_orbit,
            "kind": term.kind,
            "sign": term.sign,
            "mesh": list(term.mesh),
            "satellite": term.satellite,
            "satellite_edge": list(term.satellite_edge),
        }
        for term in terms
    ]


def render(payload: dict) -> str:
    row = payload["counterexample_row"]
    return f"""# Counterexample to packet formula (2)

Date: `{payload['date']}`

Command: `{payload['command']}`

The algebra is the representation-finite gentle algebra
`general_m4_00018` from the old census, used here only as a hostile test:

```text
3 -a1-> 2,   3 -a2-> 4 -a3-> 1,   4 -a4-> 3,
a2 a4 = a4 a1 = 0.
```

The no-band string certificate is field-independent and gives exactly
{payload['string_certificate']['string_module_count']} indecomposables.
QPA over `GF(2)` reconstructs the full AR mesh.

Its folded chain sigma-orbit has occurrence word

```text
{row['word']}
```

and the exact values are

```text
Q packet = {row['q_packet']},   S packet = {row['s_packet']},
foreign crossings = {row['foreign_crossings']},
self crossings = {row['self_crossings']},
old formula RHS = {row['old_formula_rhs']}.
```

Thus formula (2) predicts `3` but the genuine packet is `4=4`.
The missing unit is the self-exit excess:

```text
q5_diag(Q) = {row['q_self_exits']},
q5_diag(S) = {row['s_self_exits']},
corrected RHS = foreign + self/2 + q5_diag - 1 = 4.
```

The complete signed ordered-pair E1 matrices nevertheless agree entrywise
(`{payload['matrix_difference_count']}` mismatches).  On the bad orbit the
diagonal entry is `3=3` and its one off-diagonal entry is `1=1`, whose row
sum is the correct packet value `4`.  Therefore the refutation kills only
the uncorrected crossing formula, not the ordered-pair matrix route or
`W4tot` balance.
"""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--timeout", type=int, default=580)
    args = parser.parse_args()

    certificate = monomial_string_certificate(string_config())
    assert certificate["representation_finite_by_string_no_band"]
    assert certificate["string_module_count"] == 16

    mesh = extract_mesh(CONFIG, timeout=args.timeout)
    if mesh is None:
        raise RuntimeError("QPA capped on a certified representation-finite case")
    assert mesh["n"] == 16
    tq = TranslationQuiver.from_mesh(mesh)
    q_terms = e1_terms(tq)
    s_terms = e1_terms(tq.dual(), original=tq, side="S")
    q_matrix = e1_matrix(q_terms)
    s_matrix = e1_matrix(s_terms)
    differences = {
        key: [q_matrix[key], s_matrix[key]]
        for key in q_matrix.keys() | s_matrix.keys()
        if q_matrix[key] != s_matrix[key]
    }
    assert not differences

    rows = packet_formula_rows(tq)
    bad_rows = [row for row in rows if row["q_packet"] != row["old_formula_rhs"]]
    assert len(bad_rows) == 1
    bad = bad_rows[0]
    assert bad["word"] == [8, 5, 12, 9, 15, 14, 8, 11, 12, 2, 15]
    assert (bad["q_packet"], bad["s_packet"]) == (4, 4)
    assert (bad["foreign_crossings"], bad["self_crossings"]) == (1, 4)
    assert bad["old_formula_rhs"] == 3
    assert (bad["q_self_exits"], bad["s_self_exits"]) == (2, 2)
    assert (bad["q_corrected_rhs"], bad["s_corrected_rhs"]) == (4, 4)

    orbit_ids, orbit_count = sigma_arrow_orbits(tq)
    bad_orbit = bad["orbit"]
    row_q = {column: q_matrix[bad_orbit, column] for column in range(orbit_count)
             if q_matrix[bad_orbit, column]}
    row_s = {column: s_matrix[bad_orbit, column] for column in range(orbit_count)
             if s_matrix[bad_orbit, column]}
    assert row_q == row_s == {bad_orbit: 3, 3: 1}

    payload = {
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "command": "bash tools/uv-run python experiments/op-invariance/corank4_packet_parity_counterexample.py",
        "field": "GF(2) for the AR mesh; no-band finite-type certificate is field-independent",
        "statement_refuted": (
            "For every L>=5 chain sigma-orbit, packet Q=packet S="
            "#foreign crossing DR components + (1/2)#self crossing DR components."
        ),
        "source_case": "general_m4_00018",
        "config": CONFIG,
        "string_certificate": certificate,
        "mesh_zero_based": mesh,
        "sigma_arrow_orbits": {
            str(orbit): [list(edge) for edge, value in sorted(orbit_ids.items())
                         if value == orbit]
            for orbit in range(orbit_count)
        },
        "packet_rows": rows,
        "counterexample_row": bad,
        "q_e1_terms": term_records(q_terms),
        "s_e1_terms_in_original_coordinates": term_records(s_terms),
        "q_e1_matrix": matrix_records(q_matrix),
        "s_e1_matrix": matrix_records(s_matrix),
        "matrix_difference_count": len(differences),
        "bad_orbit_q_row": row_q,
        "bad_orbit_s_row": row_s,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n")
    OUT_MD.write_text(render(payload))
    print(
        "CERTIFIED n=16 packet=4/4 old_formula=3 "
        "self_exits=2/2 E1_matrix_differences=0"
    )
    print("WROTE", OUT_JSON)
    print("WROTE", OUT_MD)


if __name__ == "__main__":
    main()
