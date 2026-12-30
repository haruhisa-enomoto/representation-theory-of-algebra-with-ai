# Quantum-exterior endomorphism seeds: finite obstruction certificate

Date: 2026-10-12T22:21:45+09:00
Agent: OpenAI coding agent
Status: verified-computationally over Q, for the exact finite scope below.

## Construction and scope

Put

```text
B(a,b)=Q<x,y,z>/(x^2,y^2,z^2,yx+2xy,zx+a xz,zy+b yz),
M=B/wB,                 C=End_B(B direct-sum M).
```

Mark the simple S at the M-summand of the native basic endomorphism algebra.
The screen covers exactly:

1. w=x-y, a=2^r, b=1, for r=-4,...,4;
2. w=x+y+z, a=2^r, b=2^(r-1), for r=-2,...,4.

It computes both right modules over C and right modules over C.opposite().
For each side it checks degrees 1 through 9, stopping at the first positive
self-extension if one occurs. Hom(S,C)=0 in every case. All sixteen modules
M have dimension 4 over an eight-dimensional B. The algebra C has dimension
19, except for the first family's r=0 case, where it has dimension 20.

## Outcome

Neither side of any of the sixteen marked pairs meets the proposed seed
condition: self-Ext zero in every positive degree and regular Ext concentrated
at one degree d>=3.

For the first family the exact finite obstructions are:

| r | First nonzero self-Ext, when found | Nonzero regular-Ext degrees in the completed window |
|---|---|---|
| -4 | 4, dimension 1 | 2, dimension 1 |
| -3 | 3, dimension 1 | 2, dimension 1 |
| -2 | 2, dimension 1 | 2, dimension 1 |
| -1 | 1, dimension 1 | none before stopping |
| 0 | 1, dimension 1 | none before stopping |
| 1 | none through 9 | 2 (dimension 2), 3 (dimension 1) |
| 2 | none through 9 | 2,3,4 (dimension 1 each) |
| 3 | none through 9 | 2,4,5 (dimension 1 each) |
| 4 | none through 9 | 2,5,6 (dimension 1 each) |

Every case in the second family has self-Ext zero through degree 9 and
regular Ext of dimensions 2 in degree 2 and 1 in degree 3, with the other
computed regular degrees zero. The two module sides have the same displayed
profiles. The data retains their separate computations and their regular
Ext contributions to each indecomposable projective.

The finite vanishing windows are not all-degree exceptional-object claims.
The nonzero groups suffice to exclude the specified pure-shift substitution;
other modules or other seed constructions remain open. No ARC algebra is
claimed here.

## Regeneration manifest

From the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/probe_arc_quantum_exterior_seeds.py
```

The self-contained program has no external mathematical input files or random
choices. Output, local and untracked:

```text
data/auslander-reiten-counterexample/arc-quantum-exterior-seeds/certificate.json
```

The completed run used Python QPA (`qpa-rust` 0.2.1), exact rational arithmetic,
and QPA path and row-action conventions. Native routines construct the quotient
algebras, cyclic modules, basic endomorphism algebras, minimal syzygies, and
Ext groups. The endomorphism-algebra routine's incomplete-relations flag must
be false. The output saves each actual C quiver and defining relation list,
all 32 side profiles, engine/Python/platform versions, invocation, source hash,
date, and elapsed time.

Expected checks: 16 seed records, two sides each, dim B=8, dim M=4,
dim End_B(M)=3 except for the unique value 4 above, and
`dim C=16+dim End_B(M)`. Each side must contain either an explicit positive
self-extension or at least two nonzero regular-Ext degrees.
