# Finite verification of the six-dimensional Finitistic Auslander counterexample

Date: 2026-09-10T20:52:57+09:00
Agent: /root; independent QPA program and initial certificate by /root/fresh_arc_route
Status: verified-computationally over GF(17), exactly the four cases below

The [symbolic proof](../../threads/homological-implications/notes/2026-09-10-205257-finitistic-auslander-counterexample.md)
establishes the unrestricted counterexample. This finite computation checks
its presentation, minimal syzygies and Ext formulas independently through
the source-faithful Rust QPA Python binding.

## Inputs, conventions and exact scope

The algebra has basis 1,a,b,c,w0,w1 and only radical products
ac=ba=w0, bc=ca=w1. It has dimension six. Mathematical left A-modules
are encoded as right A^op-modules, with QPA paths in traversal order and
row-vector arrow actions. The opposite relations are aa,ba,bb,bc,cc,
ca-ab,cb-ac and all cubic paths. The module M_t has radical actions
ae=t f, be=f+t g, ce=g; its other action rows are zero. The fixed target
L has actions a=-J, b=J, c=0, where J sends the first basis vector to
the second and kills the second.

For each pair (h,t), every minimal syzygy from degree zero through h+2
was computed and tested for isomorphism with M_(t^(2^q)). All have
dimension three, and every projective cover used has dimension six.
The table records positive Ext dimensions in consecutive degrees 1,...,h+2.

| h | t in GF(17) | order of t | Ext dimensions to L | Ext dimensions to A |
|---|---|---|---|---|
| 1 | 16 | 2 | 1,0,0 | 2,2,2 |
| 2 | 4 | 4 | 1,1,0,0 | 2,2,2,2 |
| 3 | 2 | 8 | 0,1,1,0,0 | 2,2,2,2,2 |
| 4 | 3 | 16 | 0,0,1,1,0,0 | 2,2,2,2,2,2 |

All assertions and the certificate comparison passed. The algebra/module
operations, projective covers, kernels, isomorphism tests and Ext computations
are performed by QPA. Python supplies inputs, iterates syzygies and checks
outputs; it does not implement those algebra algorithms.

## Manifest and verification

- Engine: qpa-rust Python bindings 0.1.0.
- Python: 3.12.11; coefficient field GF(17).
- Run date: 2026-09-10T20:49:51.446994+09:00.
- Program: [verify_fac_squaring_gf17.py](../../experiments/homological-implications/verify_fac_squaring_gf17.py).
- Independent initial certificate: `data/homological-implications/fac-squaring/independent-gf17.json`.
- Regenerated and compared certificate: `data/homological-implications/fac-squaring/verified-gf17.json`.
- Source-review artifact: `data/homological-implications/fac-squaring/wei-forward-citations.json`;
  its invocation and coverage are in the [source audit](../../threads/homological-implications/notes/2026-09-10-205257-finitistic-auslander-source-and-proof-audits.md).

The data files are local and untracked. The following commands from the
repository root reproduce all finite mathematical checks; no search is run:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/homological-implications/verify_fac_squaring_gf17.py --certificate data/homological-implications/fac-squaring/independent-gf17.json --out data/homological-implications/fac-squaring/verified-gf17.json
```

The preflight passed its GF(5) truncated-algebra smoke computation. If the
saved independent certificate is unavailable, omit `--certificate`; the
program still checks every stated invariant and generates a new JSON file.
The comparison checks mathematical inputs and outputs without requiring a
particular engine revision or timestamp. The theorem for arbitrary h and
every characteristic other than two is the separate symbolic proof.
