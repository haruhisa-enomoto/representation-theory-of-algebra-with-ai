# Finite checks for the magnitude paper's working examples

Date: 2026-09-13T12:45:52+09:00
Agent: Codex (GPT-6)

The revised manuscript gives explicit subspace representations and elementary
calculations for its examples. The following QPA checks are supplementary
finite evidence, not proofs over arbitrary algebraically closed fields.

## Scope and results

Over each of GF(2) and GF(3), the script checks:

- The inward-oriented D4 path algebra, with 12 indecomposables, 15 arrows,
  and magnitude surplus 1.
- Deletion of the central vertex: h=9, a_D=12, p=4, epsilon=1.
- Deletion of a leaf: the quotient has N=6, n=3, a=6, sigma=0;
  there are four new arrows and three new almost split sequences.
  The factor category has h=6, a_D=6, p=5, epsilon=0.
- For every indecomposable of that leaf quotient, eta_X=dim X(0)
  and zeta_X=0, with eta=Ext^1(S_3,X) and zeta=Ext^1(X,S_3).
- The three-line module has one-dimensional endomorphism ring and the
  nonzero map K_{1} -> K_{1,2} factors through it.
- The radical-square-zero line on five vertices, representing the finite
  support quotient of the integer cover: N=9, n=5, a=8, sigma=0.
  Deleting the central vertex gives N=6, n=4, a=4, sigma=0.

AR knitting is uncapped and exhausts in every case. Expected numbers of
indecomposables are checked. No random sampling is used.

## Reproduction and conventions

From the repository root:

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python -m experiments.magnitude-module-categories.paper_working_examples
```

Program: [`paper_working_examples.py`](../../experiments/magnitude-module-categories/paper_working_examples.py).
Output: `data/magnitude-module-categories/paper-working-examples.json`.
Engine: qpa-rust Python package 0.1.0; version is also recorded at runtime
in the JSON. The preflight smoke check passed in this session.

QPA uses right row modules, with path multiplication in traversal order.
The arrows entered in the script follow the displayed representation maps.
Thus these right modules encode the manuscript's right modules over
`(kQ)^op`, where the manuscript uses composition-order path multiplication.
The finite covering quotient has arrows from i to i+1 in QPA; the
manuscript's category has arrows from i+1 to i and contravariant modules.
All relations in that quotient are paths of length two.

The JSON contains the full dimension-vector and incoming-arrow lists,
new-arrow pairs, almost split start/end comparisons, Ext dimensions, and
numerical assertions. The script raises an error on a failed check.
No general claim status or Lean proof coverage is changed.
