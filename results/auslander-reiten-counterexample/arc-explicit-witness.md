# An explicit 110-dimensional witness for the rational ARC algebra

Date: 2026-10-10T23:02:03+09:00
Agent: OpenAI coding agent
Status: verified-computationally over Q for the finite matrix and cone certificates; identification and the inherited all-degree ARC assertion are proved/agent, not independently audited or owner-checked

## Result

The [complete witness list](arc-expanded-witness.md) specifies a left module Z
for the [published 7708-dimensional rational algebra](arc-expanded-bound-quiver.md):

```text
vertex order:   L0  L1  L2  L3 | U0 U1 U2 U3
dimensions:    (26, 30, 40, 13 |  0, 0, 0, 1)
total dimension: 110.
```

It gives an ordered basis at every vertex and the exact rational matrix of
every one of the 43 arrows, including all zero matrices. There are **439
nonzero entries**: 434 in the 13 lower-layer matrices and five in the connecting
matrices. All upper-layer matrices vanish. The entire readable list is tracked
in Git; it is not an algorithm for extracting missing coefficients.
The [interactive viewer](arc-counterexample-viewer.html) presents the quiver,
matrices, and relations together; [viewer instructions](arc-counterexample-viewer.md)
explain the controls and offline use.

This is the recorded indecomposable, nonprojective ARC witness, not merely a
module of the same dimension. Under the existing constructing-agent proof,

```text
Ext_Lambda^n(Z, Z direct-sum Lambda) = 0 for every n > 0.
```

The new computations establish the matrices, all defining relations, and the
finite identification below. The unrestricted Ext statement and
indecomposability retain their inherited proved/agent status. No finite Ext
window is substituted for the all-degree argument, and no independent proof
audit or renewed minimization has been undertaken.

This record assumes familiarity with bound-quiver modules, projective modules,
and tensor products. The linked construction owns the complete-resolution proof.

## 1. Conventions and the short part of the action list

The field is Q. Paths multiply in traversal order: a*b means first a and then b.
For an arrow a:s->t, its left action is a map Z_t->Z_s. Public matrices act on
column vectors, so the matrix has dim(Z_s) rows and dim(Z_t) columns, and
A(a*b)=A(a)A(b). Sparse entry indices start at one.

Write e(v,r) for the r-th ordered basis vector at vertex v, and x=e(U3,1).
The five nonzero connecting actions are particularly simple:

```text
b5  x = e(L1,3),
b10 x = e(L2,1),
b11 x = e(L2,8),
b15 x = e(L3,7),
b16 x = e(L3,8).
```

Every other connecting action is zero. The remaining nonzero actions are the
13 lower-layer matrices in the complete list. Vertex idempotents are the
corresponding projections, which finishes the specification of the module.

Python QPA implements this left module as a right module over the opposite
algebra. Its row-action matrices are the transposes of the public matrices,
and each defining path is reversed and supplied with opposite-arrow names.
Certificate maps use native row coordinates and zero-based sparse indices;
these conventions are explicitly distinguished in the JSON file.

## 2. Construction from the actual connecting bimodule

Let R be the 190-dimensional diagonal core, F the materialized
7328-dimensional connecting bimodule, and X the simple at core vertex 3.
The triangular algebra has the form

```text
Lambda = [[R,0],[F,R]].
```

The upper component of the witness is X; in the published order its vector
space lies at U3. Define V=F tensor_R X. At each left vertex i this tensor is

```text
(e_i F e_3) / (e_i F rad(R) e_3).
```

The program constructs the denominator from all incoming right-arrow maps
in the saved homogeneous pieces of F. Native QPA cokernels give these tensor
quotients; the left actions descend through them. Coarsening the finite
homogeneous support yields a checked R-module with

```text
dimvec V = (20,28,32,8),       dim V=88.
```

The saved certificate includes each actual tensor projection and its offset
in the coarsened basis. Verification checks these saved maps, their
surjectivity, and their kernels against the incoming right-arrow images.
It therefore does not depend on regenerating exactly the same quotient bases.

The branch labels in the pre-quotient basic bimodule determine the two maps
V->X, one for each normalized branch H=2,4. Their common corner convention
fixes equal relative normalizations. Native maps check that these give an
epimorphism V->X direct-sum X. Furthermore,

```text
dim_Q Hom_R(X,V)=1.
```

The chosen map v:X->V has branch coordinates (1,-1). In the eight coordinates
of V at vertex 3 it is the column vector (0,0,0,0,0,0,1,-1). It is an actual
module map, not only a stable class.

Let I=R e_3. The checked projective and its socle injection j:X->I satisfy

```text
dimvec I = (6,2,8,6),       dim I=22,
dim_Q Hom_R(X,I)=1.
```

Form the native cokernel

```text
0 -> X --(v,-j)--> V direct-sum I --pi--> N -> 0.
```

The resulting module has dimension vector (26,30,40,13). The induced map
i:V->N is injective, and its cokernel T has dimension vector (6,2,8,5).
The required triangular module is Z=(X,N,i).

For each published connecting arrow, the program takes its saved generator
in F, applies the appropriate tensor projection to V, and then applies i.
Those images give exactly the five columns above and the twelve zero
connecting maps. Thus the module uses the actual published arrow choices,
not a new unidentified generating set for the same bimodule.

## 3. Identification and mathematical scope

The [presentation certificate](arc-explicit-presentation.md) already identifies
its F with the normalized homogeneous instance of the compatible-quotient
construction. The original witness is the cone just used; see
[the witness and exact-dimension record](../../threads/auslander-reiten-counterexample/notes/2026-10-10-085618-exact-algebra-and-module-dimensions.md),
Section 1, and the
[compatible quotient proof](../../threads/auslander-reiten-counterexample/notes/2026-10-09-222659-arc-7708-compatible-quotients.md),
Section 5.

There is no unresolved choice of v here: the computed Hom_R(X,V) is
one-dimensional and the original normalized class is nonzero. Any transported
original representative is therefore a nonzero scalar multiple of our v.
Likewise the socle injection is unique up to scalar. Rescaling the I summand
identifies the resulting cone modules, with the identity on V and its
connecting action. This proves the identification with the recorded witness.

Nonprojectivity also has a short direct certificate. The upper component of
every projective triangular module is R-projective. Here it is the simple X,
which QPA checks is not projective (its projective cover has dimension 22).
Therefore Z is nonprojective.

As a finite consistency check, QPA finds dim_Q Hom_R(T,N)=12. An endomorphism
of Z acts by a scalar on X; subtracting that scalar identity makes its lower
component factor through T=N/i(V). Hence

```text
End_Lambda(Z) = Q direct-sum Hom_R(T,N) as vector spaces,
dim_Q End_Lambda(Z) = 13.
```

This agrees with the existing exact-dimension calculation. It is not by
itself a proof of indecomposability or all-degree Ext vanishing; those follow
from the inherited cone and complete-resolution argument.

## 4. Verification and reproduction

Program:
[`materialize_arc_witness.py`](../../experiments/auslander-reiten-counterexample/materialize_arc_witness.py).
Backend: Python QPA, `qpa-rust` 0.2.0, Python 3.12.11, exact rational arithmetic.
The routine preflight passed. No GAP or finite-field reconstruction was used.

### Check the two tracked lists, without any local data files

From the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/materialize_arc_witness.py --check-list results/auslander-reiten-counterexample/arc-expanded-witness.md
```

This reads the full algebra relation list and the full witness matrix list,
constructs the opposite presentation without a Groebner basis, and asks the
native checked module constructor to verify **all 106 relations**. It passed;
the program-reported calculation time is about 0.02 seconds. This mode checks
that the published matrices define a 110-dimensional module; it does not by
itself identify the module as the ARC witness.

### Regenerate and verify the full cone certificate

First regenerate the connecting-module and presentation inputs according to
[the algebra manifest](arc-explicit-presentation.md) and
[the connecting-module manifest](arc-equivariant-materialization.md). Then:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-reiten-counterexample/materialize_arc_witness.py --output data/auslander-reiten-counterexample/arc-explicit-witness.json --markdown results/auslander-reiten-counterexample/arc-expanded-witness.md
uv run python experiments/auslander-reiten-counterexample/materialize_arc_witness.py --verify data/auslander-reiten-counterexample/arc-explicit-witness.json --markdown results/auslander-reiten-counterexample/arc-expanded-witness.md --verification-output data/auslander-reiten-counterexample/arc-explicit-witness-verification.json
```

Generation passed in about 8.5 seconds. Fresh saved-artifact verification
passed in about 9.7 seconds, with peak resident memory about 4.1 GiB. In
addition to the relations, it checks input hashes, saved tensor projections,
the normalization and module property of v, the socle map j, the exact cone
sequence, its injection V->N, and all connecting-generator images. The saved
N matrices and cone projection are checked as actual module maps; they are
not just compared with a second generated file. The readable list is parsed
and compared to the structured certificate.

Two targeted negative controls also passed: changing the nonzero b15 entry
from 1 to 2 is rejected by the native relation checker; changing one
coefficient of v is rejected as a map not commuting with a core arrow.
These are finite same-engine checks, not an independent all-degree audit.

## 5. Output manifest

The readable matrix list and this explanation are tracked. The following
JSON files remain local and ignored, with regeneration commands above.

| File | Bytes | SHA-256 |
|---|---:|---|
| `results/auslander-reiten-counterexample/arc-expanded-witness.md` | 6280 | `3631e1f3ff3188f965612f7c82d6e8f796d4c3730707a044d599374110b35e61` |
| `data/auslander-reiten-counterexample/arc-explicit-witness.json` | 65782 | `48b7cf82f8b1d84f7c9fcbcceb8ba8335c2b16fa93253debc18089fc644a97e3` |
| `data/auslander-reiten-counterexample/arc-explicit-witness-verification.json` | 1389 | `d3e926a54d5c0e2ef249227325d1eadbb6298a7f949a3e024e7cb9bb2d40139e` |

The inputs, all under `data/auslander-reiten-counterexample/`, are
`arc-diagonal-core-compact.json`, `arc-connecting-quotient.json`,
`arc-basic-connecting-bimodule.json`, `arc-explicit-presentation.json`, and
`arc-explicit-presentation-verification.json`. Their exact hashes are saved
in the witness certificate; immediate construction-source hashes are also
checked. Dates and timings can change JSON hashes on regeneration.

The bounded ARC witness materialization is complete. No algebra, module, or
presentation minimization, Tachikawa materialization, or manuscript revision
is included.
