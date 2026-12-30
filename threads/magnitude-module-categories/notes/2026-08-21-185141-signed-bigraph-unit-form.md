# The signed separated Gram form

Date: 2026-08-21T18:51:41+09:00
Agent: Codex (GPT-5)

## Result

Let `A` be a basic representation-finite bound path algebra over an
algebraically closed field.  Let `Gamma` be its Auslander--Reiten quiver, with
`N` vertices, `A_1` arrows, `E=N-n` meshes, and `n=rank(A)`.  The two-sided
unit system of Claim 2 has a symmetric signed-graph form which simultaneously
contains the separated AR graph, translation, and the composition-length
vector.

Index rows and columns of the mesh matrix `K` by the indecomposable modules,
with the convention

```text
K=I-B+T,
B_(X,Y)=number of AR arrows X->Y,
T_(X,Y)=1 if X=tau(Y), and 0 otherwise.
```

If `d_X=length_A(X)` and `p,i` are the projective and injective indicator
vectors, Claim 2 gives

```text
K d=i,                         K^T d=p.                 (1)
```

Define the symmetric integral matrix

```text
             [ I       K-I   ]
L_big =      [               ].                        (2)
             [ K^T-I    I    ]
```

It is the Gram matrix of the following signed bipartite incidence pattern.

- There are vertices `L_X,R_X` for every indecomposable `X`.
- Every AR arrow `X->Y` is a solid incidence `L_X--R_Y`, contributing `-1`
  in each of the two symmetric off-diagonal positions.
- Every nonprojective `Y` supplies a dotted edge
  `L_(tau Y)--R_Y`, contributing `+1` in each of those positions.

For `q(x)=x^T L_big x`, every basis vector has value one, so `q` is a unit
quadratic form.  There is nevertheless a normalization point: one incidence
above contributes cross coefficient `+/-2` to `q`.  In the standard unit-form
bigraph convention, which draws one line for each unit of the cross
coefficient, every incidence above is therefore represented by two parallel
lines.  Calling (2) a signed separated Gram form avoids confusing one matrix
entry with one standard bigraph line.

Thus the solid subgraph is the full separated AR graph and the dotted edges
form a matching on all vertices except `L_I` for injective `I` and `R_P` for
projective `P`.  There are `2n` unmatched boundary vertices.

Put

```text
D=(d,d)^T,       u=(1,1)^T,       b=(i,p)^T.
```

Then (1) is exactly

```text
L_big D=b.                                             (3)
```

In particular the positive integral vector `D` has unit defect at every
unmatched boundary vertex and zero defect elsewhere.  For the associated
bilinear form `<x,y>=x^T L_big y` and quadratic form `q(x)=<x,x>`, one has

```text
<u,D>=2n,                                               (4)
q(u)=2(N-A_1+E)=2 chi(A-mod).                           (5)
```

Consequently the magnitude conjecture is equivalent to the single signed
Gram-form inequality

```text
q(u)>=<u,D>.                                            (6)
```

Equivalently, for the nonnegative integral vector `z=D-u`,

```text
chi(A-mod)-n = -1/2 <u,z>,                              (7)
```

so the missing assertion is `<u,z><=0`.  This is not a generic inequality
for arbitrary signed Gram forms: any proof has to use the translation-star
pairing and the finite-AR hammock/realizability conditions.

## Relation to the separated-graph reduction

The solid graph alone has `2N` vertices and `A_1` edges.  Its ordinary graph
Euler characteristic is therefore

```text
2N-A_1=2n+(2E-A_1).
```

Adding the `E` dotted matching edges with the opposite sign changes this
ordinary Euler count into half of (5).  Thus (2)--(7) retain exactly the
cycle correction which was absent from a forest-only argument.  They also
explain why the universal-cover route naturally leads to root forms:
Brenner's hammock restrictions to simple cuts are Weyl roots, while `L_big`
is the global signed form whose solid and dotted edges record the two terms
of the mesh operator.

No positivity theorem located so far applies directly to (6).  Standard
weak positivity of a Tits form would only control `q(z)`; the required
comparison is the mixed pairing `<u,z>`.  Therefore this reduction does not
resolve the conjecture by itself.

## Necessary-condition synthesis

The existing ignored program

```text
.research-scratch/magnitude-module-categories/z3-orbit-compressed.py
```

enumerates canonical decompositions of the translation into finite path and
cycle orbits, imposes translation incidence, and asks for a positive integral
two-sided unit vector.  It was run with

```text
uv run python .research-scratch/magnitude-module-categories/z3-orbit-compressed.py \
  --max-vertices 15 --max-rank 7 --target negative --include-cycles \
  --timeout-ms 10000
```

and interrupted after the complete size-12 batch.  Through 12 vertices it
tested 893 canonical orbit decompositions: 891 were proved unsatisfiable and
two timed out; none produced a negative-surplus solution.  Sizes at most 11
were complete with no timeout.  These constraints are necessary but weaker
than Iyama's full artinian/strict and Nakayama-pair realization conditions, so
the search is only a bounded counterexample diagnostic.

## Literature locators

- Brenner, *A combinatorial characterisation of finite Auslander--Reiten
  quivers*, reusable extraction
  `references/derived/text/brenner-combinatorial-characterisation-finite-ar-quivers.txt`:
  the hammock condition is on published pages 28--29, and hammock restrictions
  are Weyl roots on published pages 32--33.
- Igusa--Todorov, *A numerical characterization of finite
  Auslander--Reiten quivers*, reusable extraction
  `references/derived/text/igusa-todorov-numerical-characterization-finite-ar-quivers.txt`:
  the two matrix recurrences are on published pages 183--184 and Conditions
  A--D begin on published pages 183--185.
- Iyama IV, Theorem XDD, gives the finite module-category realization
  criterion in
  `references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 898--960.

## Canonical implications

- Record (2)--(7) as an exact reformulation of the campaign target.
- Add signed-Gram-form positivity, constrained by finite-AR hammocks and the
  translation matching, as a live proof route.
- Do not promote the bounded synthesis to evidence of full nonexistence.
