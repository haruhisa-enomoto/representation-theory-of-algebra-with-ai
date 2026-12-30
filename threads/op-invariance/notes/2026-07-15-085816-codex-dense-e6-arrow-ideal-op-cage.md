Date: 2026-07-15T08:58:16+09:00
Agent: codex
Type: computation
Campaign: universal-op-algebraically-closed
Strand: counterexample-hunt
Related strands: cluster-tilted-finite-type, realization-aware-search, radical-layer-one-ideals

# Dense cluster-tilted E6 singleton/pair arrow-ideal OP cage

## Outcome

The complete radical-layer-one generator-rank-at-most-two sector on the
certified dense E6 core contains no graded-OP or weak-OP counterexample.

Use the mutation-`[1,3,2]` cluster-tilted E6 presentation from
`2026-07-15-083510-codex-dense-e6-multisocle-op-cage.md`:

```text
a:0->4, b:0->5, c:1->2, d:2->0, e:2->3,
f:3->1, g:3->5, h:4->2, i:5->2,

hd=id=ef=ce=ie=da=0,
ah=bi, fc=gi, db=eg.
```

For every singleton arrow and every unordered pair of arrows, form the
two-sided ideal they generate.  There are

```text
9 + binom(9,2) = 45
```

input generating sets.  Exact normal-path ideal closure shows that they give
45 distinct ideals—there are no deduplication collisions.  For every one,

```text
R_Q(A/I;q)=R_S(A/I;q)=R_Q((A/I)^op;q)
```

coefficientwise over `GF(2)`, and the equality transports to
`overline{GF(2)}`.  Hence all 45 weak comparisons agree as well.  Only four
quotient profiles are palindromic; the other 41 triple equalities are not
explained by self-reciprocity.

No candidate mismatch occurred, so no counterexample trio was triggered.

## Exact ideal sector and deduplication

The 20-dimensional baseline has normal basis consisting of six idempotents,
the nine arrows, and the five higher classes

```text
bi=ah, cd, eg=db, gi=fc, he.
```

The principal arrow ideals have the following bases:

| arrow | basis of `AaA` |
|---|---|
| `a` | `a,bi` |
| `b` | `b,bi,eg` |
| `c` | `c,cd,gi` |
| `d` | `d,cd,eg` |
| `e` | `e,eg,he` |
| `f` | `f,gi` |
| `g` | `g,eg,gi` |
| `h` | `h,bi,he` |
| `i` | `i,bi,gi` |

For a pair, the ideal basis is the union of the two displayed bases.  Every
input retains its generating arrow or arrows as unique length-one basis
elements, so distinct singleton/pair generating sets cannot collide.  The 45
ideal dimensions are distributed as

```text
dimension 2: 2 ideals,     dimension 3: 7,
dimension 4: 7,            dimension 5: 22,
dimension 6: 7.
```

The quotient algebras therefore have dimensions `14..18`.  Their
indecomposable counts range from `17` to `32`, and their common closed-set
totals range from `3456` to `69120`.  The JSON stores the complete three
profiles and annihilator list for every ideal.

## Permanent certificate

The paired package is

```text
experiments/op-invariance/cluster_e6_arrow_ideal_cage.py
data/op-invariance/cluster_e6_arrow_ideal_cage.json
results/op-invariance/cluster_e6_arrow_ideal_cage.md
```

with exact command

```text
uv run python experiments/op-invariance/cluster_e6_arrow_ideal_cage.py
```

The recorded summary is

```text
input singleton/pair sets: 45
distinct ideals:           45
completed cases:           45
graded OP matches:         45
weak OP matches:           45
counterexamples:            0
palindromic profiles:       4
```

## Exact baseline reuse

The computation avoids 45 redundant indecomposable enumerations while retaining
an exact module-category certificate.

1. QPA enumerates the 36 baseline indecomposables once and records the action
   rank of every one of the nine arrows on every module.
2. For an arrow set `T`, a baseline module is an `A/(T)`-module exactly when
   each arrow in `T` acts by zero.  Since an indecomposable quotient-algebra
   module remains indecomposable after restriction to `A`, this joint
   annihilator list is the complete quotient indecomposable list.
3. QPA computes all baseline Hom-image matrices.  For Fac, the script forms
   the inclusion-minimal source subsets whose total Hom image spans a target;
   for Sub it forms the inclusion-minimal target subsets whose Hom kernels have
   zero intersection.  These are the direct-sum-safe Horn implications used by
   the permanent profiler.
4. Restricting to the joint annihilator subcategory is exact at the Horn level.
   Indeed, any annihilator-only source set spanning a target contains an
   inclusion-minimal spanning subset, which is still annihilator-only; the
   converse is immediate.  The same argument applies to an inclusion-minimal
   zero joint-kernel subset.  Thus filtering the baseline Horn premises gives
   precisely Fac/Sub closure in `mod(A/I)`, not an approximation.
5. The opposite baseline presentation is independently enumerated and its Fac
   Horn system computed separately.  Since all baseline dimension vectors are
   distinct, dimension vector identifies the dual indecomposable uniquely.
   The original annihilator set is transported under this matching, and its
   induced opposite Fac profile agrees with the direct Sub profile in every
   case.

As an implementation audit, the quotients by

```text
(c),     (b,h),     (c,g)
```

were also rebuilt from scratch as bound-quiver algebras in QPA.  Their freshly
enumerated Q, S, and opposite-Q profiles agree coefficientwise with the three
profiles induced from the baseline Hom oracle.  The singleton tests a
three-dimensional arrow ideal; the two pair tests have overlapping higher-path
ideal bases and therefore exercise the union/deduplication logic.

## Algebraically closed characteristic-two transport

The field and realization argument is the same independently checked one used
in `2026-07-15-083510-codex-dense-e6-multisocle-op-cage.md`.  The literature
source is Buan--Marsh--Reiten, *Cluster-tilted algebras of finite representation
type*, arXiv:`math/0509198v2`, local TeX
`references/items/arxiv/math-0509198v2/source/arxiv-source.tex`: lines 239--244
for the algebraically closed convention, 272--299 for the E6 indecomposable
count `36`, 319--354 for mutation/finite type, and 1246--1261 for the normalized
shortest-path presentation.

All 36 `GF(2)` baseline modules have distinct dimension vectors and

```text
dim_GF(2)(End(M)/rad End(M))=1,
```

so they are absolutely indecomposable and exhaust the base-changed E6 algebra
over `K=overline{GF(2)}`.  An arrow acts by zero after scalar extension exactly
when its matrix over `GF(2)` is zero.  Hence every joint arrow-annihilator list
also exhausts the corresponding quotient over `K`.  Hom commutes with scalar
extension, and the image-span/joint-kernel ranks used by Fac/Sub do not change.
All 45 triple profile equalities therefore transport exactly to `K`.

## Boundary

This is a fixed negative cage, not a cluster-tilted class theorem.  It exhausts
exactly the distinct ideals generated by one arrow or one unordered pair of
arrows on this one dense E6 core.  It does not include three or more arrow
generators, mixed arrow-socle ideals, another mutation core, odd characteristic,
or E7/E8.

Together with the preceding 26-ideal radical-socle cage, the result shows that
both deep relation ideals and every first-radical-layer generator set of size at
most two preserve OP on this asymmetric dense core.  Any later search on this
core must leave one of those exact boundaries; no further search is launched in
this wave.

Correctness status:

- all 45 induced Q/S/opposite profiles and their arrow-annihilator lists are
  `verified-computationally` over `GF(2)`;
- the exact Horn-restriction argument, ideal deduplication, and base-change
  transport are `proved/agent`;
- three representative induced computations are independently checked by
  fresh QPA quotient runs;
- graded OP and weak OP remain open.

## Proposed ledger changes

- Add an R1 negative-cage checkpoint: on the dense asymmetric mutation-`[1,3,2]`
  cluster-tilted E6 core, all 45 distinct ideals generated by one arrow or one
  unordered arrow pair satisfy graded and weak OP over
  `overline{GF(2)}`.
- Record the exact scope and method: 45 input sets, 45 distinct ideals, quotient
  indecomposable counts `17..32`, four palindromic profiles, exact restriction
  of the once-computed baseline Fac/Sub/opposite Horn oracles, and three fresh
  QPA quotient audits.
- Mark the singleton/pair arrow sector exhausted for this core.  Do not infer a
  theorem for larger arrow sets, mixed ideals, other cores, or other
  characteristics.
