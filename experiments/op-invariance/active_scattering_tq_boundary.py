"""Minimal abstract-translation-quiver boundary for active scattering.

This is not an AR quiver counterexample.  It is a six-vertex unvalued
translation quiver satisfying the defining translation-incidence axiom.  Its
active tau-component has one incoming eligible odd sigma-chain and no
outgoing one.  The mesh equations force ``length(u1)+length(u2)=0``, so the
quiver admits no strictly positive mesh-additive function and hence cannot be
the AR quiver of a representation-finite artin algebra.

Run from the repository root:

    bash tools/uv-run python \
      experiments/op-invariance/active_scattering_tq_boundary.py
"""
from __future__ import annotations

from collections import Counter
from datetime import datetime
import json
from pathlib import Path

import sympy as sp

from subcat.op_packet import TranslationQuiver, chain_sigma_orbits


ROOT = Path(__file__).resolve().parents[2]
DATA_OUT = ROOT / "data/op-invariance/active_scattering_tq_boundary.json"
RESULT_OUT = ROOT / "results/op-invariance/active_scattering_tq_boundary.md"

NAMES = ("t0", "t1", "t2", "u0", "u1", "u2")
TAU = {0: 1, 1: 2, 3: 4, 4: 5}
ARROWS = (
    (0, 1), (2, 0), (1, 2),
    (0, 3), (4, 0), (1, 4), (5, 1), (2, 5),
)


def translation_axiom_mismatches() -> list[dict]:
    multiplicity = Counter(ARROWS)
    mismatches = []
    for target, translated in TAU.items():
        for middle in range(len(NAMES)):
            left = multiplicity[middle, target]
            right = multiplicity[translated, middle]
            if left != right:
                mismatches.append({
                    "target": target,
                    "middle": middle,
                    "incoming_multiplicity": left,
                    "rotated_outgoing_multiplicity": right,
                })
    return mismatches


def make_tq() -> TranslationQuiver:
    incoming = {vertex: set() for vertex in range(len(NAMES))}
    for source, target in ARROWS:
        incoming[target].add(source)
    return TranslationQuiver(
        n=len(NAMES),
        incoming=incoming,
        projective={2, 5},
        injective={0, 3},
        tau=dict(TAU),
    )


def mesh_matrix(tq: TranslationQuiver) -> sp.Matrix:
    matrix = sp.zeros(len(TAU), len(NAMES))
    for row, (target, translated) in enumerate(TAU.items()):
        matrix[row, target] += 1
        matrix[row, translated] += 1
        for middle in tq.incoming[target]:
            matrix[row, middle] -= 1
    return matrix


def main() -> None:
    assert not translation_axiom_mismatches()
    tq = make_tq()
    words = sorted(chain_sigma_orbits(tq), key=lambda word: (len(word), word))
    assert words == [[1, 0, 2, 1], [3, 0, 4, 1, 5, 2]]

    # T={t0,t1,t2} is active because t0->tau(t0) and t1->tau(t1).
    active_component = {0, 1, 2}
    active_arrows = [
        [source, target]
        for source, target in ARROWS
        if source in TAU and TAU[source] == target
    ]
    assert active_arrows == [[0, 1], [1, 2]]

    eligible = [word for word in words if (len(word) - 1) >= 5 and (len(word) - 1) % 2]
    assert eligible == [[3, 0, 4, 1, 5, 2]]
    # Its even positions are U and odd positions are T, hence U -> T.
    indegree = 1
    outdegree = 0

    matrix = mesh_matrix(tq)
    functional = sp.Matrix([[0, 0, 0, 0, 1, 1]])
    coefficients = sp.Matrix([[1, 1, 0, 2]])
    assert coefficients * matrix == functional
    # Therefore M*l=0 implies length(u1)+length(u2)=0.

    payload = {
        "name": "active_scattering_tq_boundary",
        "date": datetime.now().astimezone().isoformat(timespec="seconds"),
        "scope": (
            "abstract unvalued finite translation quiver; not claimed AR-realizable"
        ),
        "conventions": (
            "tau maps nonprojective toward projective; a sigma-chain word "
            "[y0,...,yL] has arrows y_(e+1)->y_e and tau(y_e)=y_(e+2); "
            "eligible means odd L>=5"
        ),
        "vertices": [{"id": i, "name": name} for i, name in enumerate(NAMES)],
        "tau": {str(key): value for key, value in TAU.items()},
        "projective": [2, 5],
        "injective": [0, 3],
        "arrows": [list(edge) for edge in ARROWS],
        "translation_axiom_mismatches": translation_axiom_mismatches(),
        "sigma_chain_words": words,
        "active_component": sorted(active_component),
        "active_arrows": active_arrows,
        "eligible_odd_edges": [{
            "word": eligible[0],
            "source_component": [3, 4, 5],
            "target_component": [0, 1, 2],
        }],
        "active_indegree": indegree,
        "active_outdegree": outdegree,
        "mesh_matrix_vertex_order": list(NAMES),
        "mesh_matrix_row_order": [0, 1, 3, 4],
        "mesh_matrix": [list(map(int, matrix.row(i))) for i in range(matrix.rows)],
        "positive_additive_obstruction": {
            "row_combination": [1, 1, 0, 2],
            "resulting_functional": [0, 0, 0, 0, 1, 1],
            "consequence": "length(u1)+length(u2)=0",
        },
        "minimality": (
            "A cross-component eligible word of length at least five has at "
            "least three distinct tau-chain vertices in each parity, so it "
            "requires at least six vertices; this witness has six."
        ),
    }
    DATA_OUT.write_text(json.dumps(payload, indent=2) + "\n")

    matrix_text = "\n".join(
        "[" + " ".join(f"{int(entry):2d}" for entry in matrix.row(row)) + "]"
        for row in range(matrix.rows)
    )
    RESULT_OUT.write_text(f"""# Active-scattering translation-quiver boundary

Date: {payload['date']}

Command:

```bash
bash tools/uv-run python experiments/op-invariance/active_scattering_tq_boundary.py
```

This six-vertex object satisfies the defining unvalued translation axiom
`mult(y->x)=mult(tau x->y)`.  Its sigma-chain words are

```text
[t1,t0,t2,t1]                 (length 3, the active self strand),
[u0,t0,u1,t1,u2,t2]           (length 5, an eligible edge U -> T).
```

Thus the active component `T={{t0,t1,t2}}` has indegree `1` and outdegree
`0`; componentwise scattering is false for abstract translation quivers.

It is not AR-realizable.  In vertex order `(t0,t1,t2,u0,u1,u2)`, the four
mesh equations have coefficient matrix

```text
{matrix_text}
```

The first row plus the second row plus twice the fourth row gives the
functional `(0,0,0,0,1,1)`.  Hence every
mesh-additive vector satisfies `length(u1)+length(u2)=0`, ruling out a
strictly positive composition-length vector.  Six vertices are minimal for
a cross-component eligible odd word, because its two parity rails each
contain at least three distinct vertices.
""")

    print("translation axiom: PASS")
    print("active scattering: indegree=1 outdegree=0")
    print("positive additive obstruction: length(u1)+length(u2)=0")
    print("wrote", DATA_OUT.relative_to(ROOT))
    print("wrote", RESULT_OUT.relative_to(ROOT))


if __name__ == "__main__":
    main()
