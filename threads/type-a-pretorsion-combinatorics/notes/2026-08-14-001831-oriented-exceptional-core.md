# The orientation-uniform exceptional core of image-closed root bases

Date: 2026-08-14T00:18:31+09:00
Agent: codex
Type: theorem and certified opening census
Strand: oriented-root-bases

## Summary

Let `Q` be an arbitrary orientation of `A_n`, let `A=kQ` over an arbitrary
field, and define for a finite additive subcategory `C`

```text
excdef_Q(C)=#{(X,Y) in ind(C)^2:
               Hom_A(Y,X)!=0 and Ext_A^1(X,Y)!=0}.              (1)
```

The orientation-uniform categorical core is as follows.

**Theorem A (exceptional supports are image-closed).**  If
`excdef_Q(C)=0`, then `C` is image-closed.  In particular, the additive
support of every exceptional sequence in `mod A` is image-closed.

**Theorem B (zero layer of root bases).**  Let `RB(Q)` be the image-closed
subcategories whose indecomposable classes form a `Z`-basis of `K_0(A)`, and
put

```text
D_Q(q)=sum_(C in RB(Q))q^excdef_Q(C).
```

Then `excdef_Q(C)=0` exactly when `ind(C)` is the support of a complete
exceptional sequence.  Consequently, independently of the orientation,

```text
D_Q(0)={1/(2n+1)}binom(3n,n).                       (2)
```

The first positive layer has a new trichotomy absent from the equioriented
case.  Its unique bad morphism `f:Y->X` is either monic, epic, or neither.
Only the third, *proper-image*, type occurs for an equioriented path.  For an
arbitrary orientation the monic and epic types are usually dominant.

For a proper-image defect, put `K=ker f`, `Z=im f`, `Q=coker f`, and let
`U` be the other indecomposable middle summand in the unique nonsplit
extension of `X` by `Y`.  The same four distinguished repairs as in the
equioriented case survive:

```text
C-X+Q,   C-Y+K,   C-X+U,   C-Y+U                    (3)
```

are complete-exceptional-sequence supports.  The monic and epic defects are
genuine degenerations of this diamond: `Z` is already one of `X,Y`, so (3)
is not their repair calculus.

All new unrestricted assertions are `proved/agent`.  The arbitrary-
orientation strand classification of exceptional collections is
`proved/literature`.  The census stated below is `verified-computationally`
in its exact scope.

## 1. A two-endpoint Hom--Ext lemma

Write interval modules as `M[a,b]`.  For distinct intervals `X=M[a,b]` and
`Y=M[c,d]`, the oriented-overlap rule and the Euler form give

```text
Hom_A(Y,X)!=0 and Ext_A^1(X,Y)!=0
 iff Hom_A(Y,X)!=0, a!=c, and b!=d.                 (4)
```

Indeed, let the overlap have `m` vertices.  Since two distinct type-A
intervals cannot admit maps in both directions,

```text
dim Ext_A^1(X,Y)=-<dim X,dim Y>.
```

The `m-1` arrows internal to the overlap contribute to the Euler form.  At
each unequal support endpoint, the boundary condition permitting `Y->X`
is exactly the condition that supplies one further arrow from the support of
`X` to the support of `Y`.  Thus the Euler value is `-1` when both endpoints
differ and `0` when exactly one endpoint agrees.  This proves (4).

Equivalently, in the Garver--Igusa--Matherne--Ostroff strand model, the bad
pairs (4) are precisely the pairs of strands which intersect nontrivially.
Their pair lemma and exceptional-collection classification are at
`references/items/arxiv/1506.08927/source/GIMO_v2.tex`, lines 292--365.

Formula (4) gives the promised morphism trichotomy.  If the support of `Y`
is properly contained in that of `X`, then `f` is monic; if the reverse
containment holds, it is epic; otherwise `f` has a proper nonzero kernel and
cokernel.  In every case both support endpoints differ.

## 2. Every image circuit exposes a bad pair

We use the oriented source--sink cover theorem (`image-closed:49`) and the
complete circuit factorization of Claim 15.  Let `H` be a rooted image
circuit at an interval `J`.  No nonroot interval maps both to and from `J`,
so `H` splits uniquely and disjointly as

```text
H=H_q disjoint_union H_s,                            (5)
```

where `H_q` is a minimal source cover by maps `B->J` and `H_s` is a minimal
sink cover by maps `J->A`.

We need the following elementary interval-cover observation.

**Cross-cover lemma.**  There are `B in H_q` and `A in H_s` such that the
composite

```text
B -> J -> A                                           (6)
```

is nonzero and the left endpoints of `A,B` differ, as do their right
endpoints.

Here is a direct proof.  Replace the premises by their overlap images in
`J` and order each cover by increasing left endpoint.  An irredundant
source cover has the normal form

```text
[a,j_1], [i_1+1,j_2], ..., [i_(r-1)+1,b],
a<=i_1<j_1<...<i_(r-1)<j_(r-1)<b,
w_(i_t)=R, w_(j_t)=L,                                (7)
```

while an irredundant sink cover has the dual normal form with the alternating
cut word `(LR)^(s-1)`.  These are the normal forms proved in Claim 15.
Scan the two ordered covers from the left endpoint of `J`.  If every
overlapping source/sink pair shared a left or a right endpoint, the common
endpoint must pass successively from one member of each cover to the next.
At the first internal passage, (7) requires the boundary arrow to point into
the source-cover interval, while the dual form requires the same arrow to
point out of the sink-cover interval, a contradiction.  Thus an overlapping
pair with both endpoints different occurs.  The scalar maps in (6) are
nonzero on their common overlap, so their composite is nonzero.

If one cover has one member, the same scan begins at its nonroot boundary
lift.  A singleton source premise can extend past `J` on the left only at an
`L` boundary and on the right only at an `R` boundary; a singleton sink
premise uses the opposite conditions.  Since neither premise is `J`, the two
premises again overlap and differ at both endpoints.  This also handles the
case in which both covers are singletons.  The cross-cover lemma follows.

By (4), the pair supplied by (6) satisfies

```text
Hom_A(B,A)!=0 and Ext_A^1(A,B)!=0.                  (8)
```

Thus every rooted image circuit contains a directed bad pair, with its Hom
direction going from the source-cover side to the sink-cover side.

If a subcategory `C` were not image-closed, choose an outside root `J` and
an inclusion-minimal subset of `ind(C)` which image-generates `J`.  It is a
rooted circuit, so (8) contradicts `excdef_Q(C)=0`.  This proves Theorem A.

## 3. Root bases and complete exceptional supports

Associate the chord `{a-1,b}` to `M[a,b]`, using the indexing of the strand
paper.  The dimension vectors of `n` intervals form a `Z`-basis of `K_0(A)`
exactly when their endpoint graph is a spanning tree.  If such a set has
zero exceptionality defect, Section 1 says that its strands have no
nontrivial intersections.  It is therefore a strand diagram, since its
endpoint graph is a tree.  The arbitrary-orientation strand theorem then
orders it into a complete exceptional sequence.  The converse follows
immediately from the definition of an exceptional sequence.

Theorem A shows at the same time that every such exceptional support is
image-closed.  This proves Theorem B.  Araya's noncrossing-tree enumeration
gives (2); see `references/items/arxiv/0904.2831/source/arxiv-source.tex`,
lines 148--164.

This argument isolates what does and does not depend on the orientation:
the complete exceptional core is fixed, while the positive Hom--Ext layers
measure the additional image-closed root bases allowed by the chosen source
and sink pattern.

## 4. Proper-image repair diamond

Let `C in RB(Q)` have one defect and suppose its bad map `f:Y->X` is neither
monic nor epic.  Up to reflection, its supports have endpoints

```text
X=M[a,c-1],  Y=M[b,d-1],       a<b<c<d.             (9)
```

The boundary arrows which permit `f` and the reverse extension give the
usual exact sequences

```text
0 -> K -> Y -> Z -> 0,
0 -> Z -> X -> Q -> 0,
0 -> Y -> U direct_sum Z -> X -> 0,                 (10)
```

where the five nonzero interval modules correspond to the five sides and
diagonals of the local strand quadrilateral.  Image closure puts `Z` in
`C`.  Since the crossing of the strands of `X,Y` is the unique bad pair,
replacing either diagonal by either adjacent smoothing in (10) leaves a
nonintersecting endpoint tree.  The strand theorem makes each of the four
results in (3) a complete exceptional support.  This proves the
orientation-uniform proper-image repair statement.

For a monic or epic defect one of the two diagonals is already the image.
Thus (10) degenerates and one of `K,Q` vanishes; its natural repair graph is
not the four-valent diamond.  This is the first genuinely new categorical
problem created by a turn in the orientation.

## 5. Closed opening census

The exact program

```text
experiments/type-a-pretorsion-combinatorics/oriented_root_basis_census.py
```

enumerates every labeled spanning tree, applies the field-independent
source--sink cover rule, and evaluates (1) from the interval Euler form.  The
closed scope is every orientation orbit through `A_6`, plus alternating
`A_7`.  The machine-readable and readable records are

```text
data/type-a-pretorsion-combinatorics/oriented_root_basis_census_v1.json
results/type-a-pretorsion-combinatorics/oriented_root_basis_census_v1.md.
```

The zero rows are

```text
1,3,12,55,273,1428,7752,                              (11)
```

for every tested orientation, as proved in Theorem B.  Total root-basis
counts for the equioriented and alternating extremes are

```text
n                         1   2   3    4    5     6      7
equioriented               1   3  13   67  381  2307  14589
alternating                1   3  16  109  873  7688  73017.   (12)
```

The alternating first-defect row, split as `(epic,monic,proper-image)` for
the representative beginning with `R`, is

```text
n=3: (0,4,0),
n=4: (18,18,2),
n=5: (80,178,22),
n=6: (859,859,194),
n=7: (4148,6984,1520).                                (13)
```

Opposition interchanges the monic and epic columns.  The proper-image
repairs (3) were additionally checked for every orientation through `A_6`;
that computation is a regression check for the proof, not a dependency.

The census also detects the precise failure of a naive completed-pair model.
Pairwise closure equals full image closure for both orientations through
`A_3`, but already at the one-turn orientation `RRL` of `A_4` there are five
pairwise-closed spanning trees which fail a ternary source--sink circuit.
At alternating `A_7` there are `14618`.  Higher-arity cover circuits are
therefore indispensable outside the equioriented case.

## Canonical implications

- Promote Theorems A--B and the proper-image repair statement as the first
  arbitrary-orientation root-basis claim.
- Recenter the active program on the monic/epic first-defect calculus and
  orientation-dependent enumeration; retain the alternating family as the
  distinguished maximal higher-circuit case.
- Treat complete exceptional supports as the common orientation-independent
  base stratum of every polynomial `D_Q(q)`.
