# Computation: the symmetric tensor-square seed fails selforthogonality

Date: 2026-10-09T10:58:49+09:00
Agent: /root
Status: verified-computationally, through degree three

## Question and scope

Can the 55-dimensional algebra (C⊗C)^{S_2} replace the 100-dimensional
B=C⊗C in the current Tachikawa II construction? The ff-simple fails the
required exceptional-simple condition: its third self-extension space is
one-dimensional.

Only the presentation, Cartan matrix and minimal projective-resolution prefix
through degree three are certified. No assertion about all higher Ext groups
or the injective dimension is made.

## Conventions and encoding

Work over Q with traversal-order paths and QPA right modules. The seed C has
vertices e,f, arrows x:e→e, u:e→f, t:f→e, and relations

    x²=0,  utu=3xu,  tut=6tx.

Let the nontrivial element of S_2 interchange the two ordinary tensor factors.
For each unordered pair of C-basis vectors, take its tensor if the entries
coincide and the sum of its two tensors otherwise. These 55 invariant vectors
form the basis used for the multiplication table.

The vertices of the invariant algebra are ee=e⊗e, m=e⊗f+f⊗e, ff=f⊗f.
Writing v odot w=v⊗w+w⊗v for distinct basis vectors, the seven arrows are

| Arrow | Direction | Image |
|---|---|---|
| a | ee→ee | e odot x |
| u | ee→m | e odot u |
| t | m→ee | e odot t |
| b | m→m | f odot x |
| v | m→ff | f odot u |
| w | ff→m | f odot t |
| c | m→m | e odot (tu) |

The certificate's 96 relations give a finite, redundant presentation. The
program builds a path basis by exact QPA linear solves, expresses its arrow
extensions in that basis, and verifies that the quotient has dimension 55.
The images span the full invariant algebra, so this dimension check proves
that the presentation gives the stated invariant algebra.

## Implementation

Program: [check_symmetric_square_seed_obstruction.py](../../experiments/auslander-reiten-counterexample/check_symmetric_square_seed_obstruction.py).
Backend: Python QPA, distribution `qpa-rust` 0.1.0; Python 3.12.11.
All scalar calculations are exact over Q; no finite-field specialization or
GAP computation is used. Tensor-product and orbit-sum coefficient formulas are
formed in Python from QPA products in C. QPA performs products in the resulting
structure-constants algebra, coefficient solves, quotient operations and
minimal resolutions.

Exact deterministic command:

```bash
uv run python experiments/auslander-reiten-counterexample/check_symmetric_square_seed_obstruction.py --output data/auslander-reiten-counterexample/symmetric-square-seed-obstruction.json
```

## Output and result

Local, untracked artifact:
`data/auslander-reiten-counterexample/symmetric-square-seed-obstruction.json`.
It records the invariant basis, generator images, path basis, rational
relations, Cartan matrix, resolution prefix and versions. The regeneration
command takes under a second on this session's machine.

The Cartan matrix is

    [[10,8,3], [8,12,4], [3,4,3]].

The ff-simple's minimal projectives through degree three are

    P_ff, P_m, P_m², P_m³⊕P_ff,

of dimensions 10,24,48,82. Applying Hom(−,S_ff) to this minimal resolution
has zero differentials, so the self-Ext dimensions in degrees 0,1,2,3 are

    (1,0,0,1).

Thus this algebra cannot replace the exceptional seed while retaining that
hypothesis of the current construction. This is not a claim that the
invariant algebra cannot participate in any different construction.
