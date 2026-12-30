# Regular Ext2 for finite quantum-plane generator families

Date: 2026-10-16T20:07:36+09:00
Agent: OpenAI coding agent (/root)
Status: verified-computationally over Q for the finite checks below

For R=Q<x,y>/(x^2,y^2,yx+2xy), let M_i=R/(x+2^i y)R. For m=2,...,7,
the program constructs the basic endomorphism algebra of
R direct_sum M_0 direct_sum ... direct_sum M_(m-1), using native QPA.
Every marked simple on each side has a one-dimensional Ext2 group into
its own indecomposable projective.

| m | End algebra dimension | marked groups checked on both sides |
|---:|---:|---:|
| 2 | 18 | 4 |
| 3 | 28 | 6 |
| 4 | 40 | 8 |
| 5 | 54 | 10 |
| 6 | 70 | 12 |
| 7 | 88 | 14 |

All 54 groups have dimension one. Thus none of these marked simples is
a pure regular-Ext seed in a degree greater than two. The
[separate proof](../../threads/auslander-reiten-counterexample/notes/2026-10-16-200736-quantum-plane-generator-families-retain-regular-ext-two.md)
covers every finite set of distinct nonzero parameters over every field
with q nonzero and q^2!=1. The finite table alone does not prove that
uniform statement or give an ARC counterexample.

## Regeneration and conventions

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-reiten-counterexample/check_arc_quantum_plane_generators.py
```

The backend is qpa-rust 0.2.1, Python 3.12.11, exact Q. Paths multiply
in traversal order; the input M_i are native right R-modules. The
endomorphism-algebra constructor confirms its relation lists are complete.
Testing its quotient algebra and its opposite checks both module sides,
without identifying their multiplication conventions by an unverified
transpose assumption. Ext2 is computed as Ext1 of the first syzygy,
with native module operations throughout.

The complete run took 19.25 seconds. It originally ran from scratch;
the promoted program changes only its output-directory assignment and
creation. The computational AST is otherwise identical. The source
compiled, and the output was checked to contain six complete records
and exactly 54 one-dimensional groups.

## Data manifest

The sole output is local and ignored by Git:

`data/auslander-reiten-counterexample/arc-quantum-plane-generators/certificate.json`.

It records the six parameter sets, algebra dimensions, both complete
lists of regular Ext2 dimensions, completion flag, field, runtime engine
version, original program hash and elapsed time. The deterministic
construction in the tracked program regenerates every input; no
external data or random seeds are needed.
