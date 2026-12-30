Date: 2026-07-15T09:06:07+09:00
Agent: codex
Type: correction
Campaign: universal-op-algebraically-closed
Strand: active-defect-exchange
Related strands: auslander-coordinates, relative-exact-structures, hall-reformulations

# Independent audit of the long approximation-pivot proposal

## Verdict

The raw proposal
`2026-07-15-08480-chatgpt-independent_new_raw.md` contains a sound and useful
formal core, but it should not be consolidated wholesale as a theorem.  The
following parts pass:

1. after explicitly restricting to the maximal relative exact structure
   `E_P`, the minimal-right-approximation kernel is the exact hereditary test;
2. the one-object pivot `Q_Z=tau^-Z -> L_Z`, with target coordinate
   `Y_Z=tau L_Z`, has the correct handedness;
3. the commutative-diamond example is correct;
4. the two hull inclusions and the resulting quotient-boundary/source and
   submodule-boundary/sink assertions are correct for genuine balanced pivots;
5. the stated componentwise boundary pattern is genuinely sufficient for the
   rank-refined OP count.

Four corrections remain load-bearing:

1. the block definition does not yet guarantee rank preservation;
2. the condition called `reversible` proves hull monotonicity, not the
   existence of an inverse pivot;
3. forward termination and local confluence prove a unique sink, but the raw
   invocation of transpose does not yet prove a unique source;
4. neither the disjoint-block claim nor the Schur-complement discussion proves
   the required categorical local-confluence lemma.

The two claimed computational controls were independently reconstructed over
`GF(2)`.  They pass exactly, and in fact their one-object graphs satisfy literal
unique-source/unique-sink, not merely the weaker boundary pattern.  This is
evidence for the proposal, not a proof of block-pivot completeness or
confluence.

## 1. Scope and proof of the relative-syzygy criterion

Let `P` contain an ambient projective generator and let `E_P` be the **maximal**
relative exact structure whose conflations are the ambient short exact
sequences on which `Hom(P,-)` is exact.  If

```text
p_X:P_X -> X
```

is a minimal right `add P`-approximation, then `p_X` is ambient epic.  For
`K_X=ker p_X`, left exactness and the approximation property give

```text
0 -> Hom(P',K_X) -> Hom(P',P_X) -> Hom(P',X) -> 0
```

for every `P' in add P`.  Thus

```text
0 -> K_X -> P_X -> X -> 0
```

is an `E_P`-conflation directly; no obscure-axiom argument is needed.  Since
`p_X` is the minimal `E_P`-projective cover, the usual first-syzygy criterion
gives

```text
(B,E_P) hereditary
  iff K_X is in add P for every indecomposable X.                 (1.1)
```

This agrees with the independently audited corner criterion

```text
pd_(e Gamma e)(e Gamma) <= 1.
```

For the coordinate structures there is no gap: the established identity
`E_R=E_(P_R)` makes (1.1) valid.  The opening of the raw proposition is only
underqualified: an arbitrary exact structure is not determined merely by
having projective class `add P`, so the assertion that its conflations are
“precisely” the `Hom(P,-)`-exact sequences must be an explicit hypothesis.

## 2. Pivot handedness and the missing block condition

Use the finite-defect convention

```text
Omega = ind B - Inj B,
P_R   = add(Proj B union tau^-R).
```

For `Z in R`, `Q_Z=tau^-Z` is nonprojective.  After it is deleted, the
complement still contains all ambient projectives, so its minimal right
approximation of `Q_Z` is epic.  If the basic kernel support outside the
complement is the single indecomposable `L_Z`, then `L_Z` is nonprojective and
`Y_Z=tau L_Z` is defined and noninjective.  Under the raw condition `Y_Z notin
R`, one indeed has

```text
P_((R-{Z}) union {Y_Z}) = add(overline P union {L_Z}).            (2.1)
```

Thus the one-object definition and its handedness pass.

For a block `Zbold`, distinct new nonprojective supports
`L_1,...,L_r`, with `r=|Zbold|`, ensure that the `tau L_i` are distinct.  They
do **not** ensure that none of them already belongs to the retained coordinate
set.  Rank balance requires the additional condition

```text
{tau L_1,...,tau L_r} intersect (R-Zbold) = empty.                (2.2)
```

Without (2.2), the union defining the target can have cardinality smaller than
`|R|`; hence the claim that a block pivot preserves rank automatically is
false as written.  With (2.2), the formal block exchange is well-defined.

There is also a terminology issue.  The raw condition

```text
Zbold subset Fac(I_(R'))                                         (2.3)
```

does not construct a reverse complementary approximation, identify its
kernel, or show that `R' -> R` is an edge.  It is exactly the extra condition
needed for quotient-hull monotonicity.  Until an inverse-pivot theorem is
proved, `hull-admissible` is a more accurate name than `reversible`.

## 3. The commutative-diamond example

In the QPA oracle order the eleven indecomposables relevant here are

```text
0 M0123, 1 M13, 2 M23, 3 S3,
4 S0,    5 M01, 6 M02, 7 S1, 8 S2, 9 M123, 10 M012.
```

The ambient projectives are `0,1,2,3`, the ambient injectives are `0,4,5,6`,
and

```text
tau(4)=10, tau(10)=9, tau(9)=3.
```

For `R={10}={M012}`, the injective wall is quotient-closed.  The adjacent state
`R={9}={M123}` fails the all-object kernel test: the minimal wall epimorphism
`M012 -> S0` has kernel `S1 direct-sum S2`, neither summand being in its
relative-projective wall.  By contrast, deleting `Q=4=S0` from the first wall
gives

```text
0 -> 9=M123 -> 0=M0123 -> 4=S0 -> 0,
```

so the approximation-kernel pivot has `L=9`, `tau L=3=S3`, and target
`R'={3}`.  Its new wall is submodule-closed.  Thus the advertised long pivot

```text
{M012} -> {S3}
```

and the failure of the intervening AR slide both pass.

## 4. Hull monotonicity and boundary sources/sinks

For a hull-admissible pivot, all common generators are unchanged and every
removed `Z` lies in `Fac(I_(R'))`.  Therefore

```text
Fac(I_R) subset Fac(I_(R')).                                    (4.1)
```

Every new `L_i` is a direct summand of the approximation kernel, and that
kernel embeds in an object of `add P_R`.  Hence

```text
Sub(P_(R')) subset Sub(P_R).                                    (4.2)
```

The proof extends to blocks after imposing (2.2).  If a pivot is reduced, the
associated pair of hull cardinalities is nondecreasing coordinatewise and is
not equal: **at least one**, not necessarily both, coordinates increases
strictly.  Equivalently its sum strictly increases, which is enough for
termination (the graph is finite in any case).

The boundary assertions also pass.  At a quotient boundary,
`Fac(I_R)=I_R`; an incoming hull-admissible pivot would require a removed
noninjective object absent from `R` to lie in `I_R=Inj B union R`, impossible.
At a submodule boundary, an outgoing genuine pivot would require a new kernel
summand in `Sub(P_R)-P_R`, again impossible.  Thus quotient-boundary vertices
are graph sources and submodule-boundary vertices are graph sinks.  This does
not say that every source or sink is a boundary vertex; that is the separate
pivot-completeness problem.

## 5. What the stated USO implication does and does not require

Fix the hull category `B` and the coordinate rank `k`.  If every component of
the rank-preserving graph contains either no boundary vertices, or exactly one
quotient-boundary vertex and exactly one submodule-boundary vertex, then
componentwise counting gives equality of the two boundary coefficients at
rank `k`.  Repeating this for every `k` proves equality of the boundary
polynomials.  In the global subquotient-hull decomposition, the full grading
has the same constant shift on both sides:

```text
|I_R| = (# simple objects of B)+|R|
      = |P_R|.
```

Hence no hidden variable-rank or boundary-size assumption is needed for this
implication; the common shift cancels hull by hull.

The label `USO` is nevertheless stronger than the conjecture as literally
stated.  “Exactly one quotient-admissible source” and “exactly one
submodule-admissible sink” do not exclude additional nonboundary graph sources
or sinks.  The boundary formulation alone suffices for OP.  Literal USO would
add the assertion that there are no other sources or sinks.

## 6. The confluence reduction is only one-sided so far

For the forward rewrite relation, strict hull growth gives termination.
Newman's lemma then turns local confluence into global confluence, so each weak
component has one terminal normal form.  Forward pivot completeness identifies
it with the unique submodule-boundary sink.

This argument does not also produce a unique initial normal form.  A
right-approximation kernel pivot dualizes to a left-approximation cokernel
construction.  To obtain the source statement one still has to prove either

1. that transpose/duality gives an anti-isomorphism from the present graph to
   the appropriate opposite graph and transports every edge and completeness
   hypothesis, or
2. reverse termination, reverse local confluence, and reverse completeness
   directly.

Condition (2.3) is not such a result: it does not make an edge invertible.
Thus the raw sentence “applying transpose gives a unique initial normal form”
is an open lemma, not a consequence of the preceding forward argument.

The proposed two-pivot proof also has two unresolved context effects.

First, even if the old approximation `B_1 -> Q_1` does not use `Q_2` and the
old approximation `B_2 -> Q_2` does not use `Q_1`, insertion of `L_1` can create
new maps `L_1 -> Q_2` which do not factor through `B_2`.  Then `B_2 -> Q_2` is
no longer a right approximation after the first pivot.  Commutation therefore
needs a factorization/orthogonality hypothesis ensuring that both
approximations remain approximations in the enlarged contexts.

Second, minimal approximation maps are generally rectangular module maps, not
invertible diagonal blocks in a fixed matrix.  No categorical identification
has been given under which `A_11^{-1}` exists, the Schur complement represents
the new minimal approximation, its kernel has the required basic balanced
support, and the resulting coordinate is hereditary.  Moreover, because the
graph admits arbitrary block pivots, a critical pair need not consist of two
single-coordinate moves.  The Schur-complement discussion is therefore a
heuristic for a desired lemma, not proof that the linear part of confluence is
automatic.

## 7. Independent computational reconstruction

The permanent checker is
`experiments/op-invariance/long_approximation_pivot_audit.py`.  Run:

```bash
uv run python experiments/op-invariance/long_approximation_pivot_audit.py
```

It independently obtains the QPA module list and morphism oracle, tests every
coordinate for heredity using all minimal right-approximation kernels, computes
the canonical quotient/submodule closures, and constructs only the raw note's
one-object long pivots.  An edge is retained exactly when its target is
hereditary, the removed coordinate lies in the target quotient hull, and at
least one hull inclusion is strict.

The paired artifacts are

```text
data/op-invariance/long_approximation_pivot_audit.json
results/op-invariance/long_approximation_pivot_audit.md.
```

The exact results are:

| case | hereditary | Q/S boundary | edges | components | boundary pattern | literal USO |
|---|---:|---:|---:|---:|---|---|
| asymmetric Nakayama | 11 | 6 / 6 | 4 | 7 | yes | yes |
| commutative diamond | 70 | 24 / 24 | 51 | 25 | yes | yes |

For the Nakayama algebra, six components are boundary-relevant and one has
neither boundary type; the common rank profile is
`q+2q^2+2q^3+q^4`, and the stated three-vertex reduction path is present.  For
the diamond, 24 components are boundary-relevant and one has neither boundary
type; the common profile is
`q+3q^2+5q^3+6q^4+5q^5+3q^6+q^7`, and the edge `{M012}->{S3}` is present.

The scope is exactly these two fixed algebras over `GF(2)`.  This is neither an
arbitrary-field transport result nor a test of block pivots.

## 8. Literature comparison: Lada's mutation theorem does not apply directly

Magdalini Lada, *Mutation of Auslander generators*, arXiv:0906.5288v1, is close
in language but not an exact source for the raw pivot.  Lada works with a
generator-cogenerator `M` and relates ordinary endomorphism-ring dimension to
the `F_M`-relative dimension; see
`references/items/arxiv/0906.5288v1/source/arxiv-source.tex`, lines 132--164.
The mutation section assumes `gldim_(F_M)=1`, an indecomposable summand `N`
which is neither projective nor injective, and an almost split sequence

```text
0 -> N -> E -> tau^-N -> 0
```

whose middle term belongs to `add M`; it then replaces `N` by `tau^-N`; see
lines 189--205 and the criterion at lines 313--332.  The derived-equivalence
statement additionally assumes that both endpoints are Auslander generators;
see lines 335--344.

The present wall `P_R` contains the ambient projectives but need not contain
the ambient injectives, so it need not be a generator-cogenerator.  More
decisively, the long pivot exchanges

```text
Q -> L = ker(right add(P_R-Q)-approximation of Q),
```

not `Q -> tau^-Q`; in the diamond example these modules are visibly different.
Thus Lada's theorem neither supplies the inverse pivot nor proves preservation
of heredity or derived equivalence for this graph.  It remains useful as a
model for the kind of additional almost-split and relative-syzygy hypotheses a
valid mutation theorem may require.

## Proposed ledger changes

Do not consolidate the raw note as a completed unique-source/unique-sink
reduction.  If this package is admitted, record the following separated state:

1. `proved/agent`: the `E_R` approximation-kernel hereditary criterion (already
   subsumed by the audited corner criterion), the formal one-object handedness,
   hull monotonicity, and the boundary source/sink implications, with the block
   disjointness condition (2.2);
2. `verified-computationally`: the two named one-object graphs over `GF(2)` with
   the exact counts and artifacts above;
3. `open`: balanced block-pivot existence/completeness, stability of
   approximations under another pivot, forward local confluence, and the
   transpose/reverse-confluence theorem needed for unique sources;
4. terminology correction: replace `reversible` by `hull-admissible` unless an
   actual inverse-pivot theorem is proved.
