Date: 2026-08-24T12:14:08+09:00
Agent: codex
Type: theory

# Filtered formality and the cycle-or-penny target

## Scope

This note records the first checkpoint in the owner-directed attempt to find a
short conceptual proof of the Bautista--Gabriel--Roiter--Salmeron standardness
and multiplicative-basis theorem.  The immediate target is characteristic
different from two.  The filtered conjugacy and elementary matrix statements
below are proved/agent.  The acyclic correction lemma is a proposed reduction,
not a theorem.

## Literature checkpoint

BGRS is:

R. Bautista, P. Gabriel, A. V. Roiter, L. Salmeron,
*Representation-finite algebras and multiplicative bases*, Invent. Math. 81
(1985), 217--285, DOI 10.1007/BF01389052.

The locally prepared OCR records the characteristic-not-two standardness proof
in Section 2.10 at
`references/derived/text/bgrs-representation-finite-multiplicative-bases-section3.ocr.txt`,
lines 452--512.  It first constructs a semi-normed presentation annihilating
singular paths and non-deep essential contours, then invokes Roiter's `H^2`
vanishing.  The characteristic-two forms and multiplicative basis are in the
Section 9 derivative
`references/derived/text/bgrs-representation-finite-multiplicative-bases-section8.ocr.txt`,
lines 1208--1480, especially Theorems 9.5--9.6 at lines 1365--1480.

For a cleaner later account, Bongartz's survey
arXiv:1301.4088v2 states the main theorem at TeX lines 319--325 and explicitly
separates the published proof into zero-path normalization, non-deep contour
normalization, and scalar cohomology at lines 336--358.  The local correction
formulas and the use of `1/2` for a penny-farthing are at lines 605--614.  Its
characteristic-two form theorem is at lines 750--770.

Bongartz, *On mild contours in ray categories*, arXiv:1201.1434v2, says at TeX
lines 34--37 that the local structure/disjointness theory produces a
semi-multiplicative basis and the global cohomology theorem turns it into a
multiplicative basis.  The later structure and disjointness theorems are at
lines 187--208.  The later proof is conceptually cleaner for the structure
theorem, but its disjointness section still proceeds through local contour
types; see lines 775--785 and 923 onward.

## Filtered conjugacy criterion

Let `B` be a finite filtered `k`-linear category and suppose that, after a
filtered vector-space identification, its multiplication is

```text
m = m_0 + m_1 + m_2 + ...,
```

where `m_r` lowers the chosen finite filtration by `r`.  Assume the object
identities agree with those of `m_0`.

Suppose inductively that `m_1,...,m_(r-1)` vanish.  Taking the degree-`r` part
of associativity gives

```text
d(m_r) = 0,
```

where `d = [m_0,-]` is the Hochschild--Mitchell differential.  If
`m_r = d(h_r)` for a degree-`r` one-cochain, conjugating by the unitriangular
linear map `1+h_r` removes `m_r` without changing lower layers.  The new errors
lie in strictly higher filtration.  Repeating terminates because the filtration
is finite.  The resulting finite product of unitriangular maps is an
isomorphism from `(B,m_0)` to `(B,m)`.

For a distributive category `A` with ray category `P`, choose one vector
`b_rho` in each nonzero ray.  If the ray product `sigma rho` is nonzero, the
leading term of `b_sigma b_rho` lies in that ray; the leading coefficients form
a multiplicative two-cocycle.  After Roiter's scalar vanishing and a scalar
rescaling, multiplication has the triangular form

```text
b_sigma b_rho = b_(sigma rho) + lower,  if sigma rho != 0,
b_sigma b_rho = lower,                  if sigma rho = 0.
```

Thus characteristic-not-two standardness reduces to exactness of the actual
ray-lowering defects at every layer.  This argument does not assert the
vanishing of the full positive part of ordinary Hochschild cohomology.

## Correct reduced correction object

The normalized bar differential on a one-cochain has three terms:

```text
(d h)(sigma,rho)
  = sigma h(rho) - h(sigma rho) + h(sigma) rho.
```

Its raw support has associativity/rebracketing cycles even for a free path
category.  Therefore a raw support cycle cannot be sent directly to a BGRS ray
chain.

The proposed reduction is:

1. choose a preferred irreducible-path factorization of every nonzero ray;
2. use those choices to eliminate alternative rebracketings and the variables
   attached to composite rays;
3. identify proper common-whisker replacements, using the strict ray-depth
   rank to orient the elimination;
4. retain primitive zero products and essential contours as the degree-two
   correction cells.

At a fixed lower-ray layer, an elementary change of an arrow representative is
substituted at every occurrence of that arrow in a primitive relation.  The
resulting integer matrix is the noncommutative Fox derivative of the relation
at that layer.  An occurrence with a distinct context has coefficient `+1` or
`-1`; a repeated occurrence can add coefficients.

## Forest matrix lemma

Let `M` be an integer matrix.  Form the bipartite support graph with one vertex
for each row, one for each column, and an edge for each nonzero entry.  Suppose
this graph is a forest, every row has degree at least two, and each nonzero
entry is `+1` or `-1`.

For a set `S` of row vertices, its incident subforest has at least `2|S|`
edges.  A forest on `S union N(S)` with `c` components has at most
`|S|+|N(S)|-c` edges.  Hence

```text
|N(S)| >= |S|+c >= |S|.
```

Hall's theorem gives a matching saturating all rows.  Keep the matched
columns.  In the resulting square support forest there is only one perfect
matching, since the symmetric difference of two perfect matchings would be a
cycle.  The determinant therefore has one nonzero term, the product of the
matched entries, and is `+1` or `-1`.  This proves the stated split
surjectivity.

This lemma is elementary.  The mathematical content is to construct the
required acyclic matching for the admissible ray correction system.

## The coupled Riedtmann penny block

At the first exceptional layer, use defect coordinates `z,t` defined modulo
the next filtration layer by

```text
alpha beta = z alpha rho beta,
beta alpha = rho^2 + t rho^3.
```

Apply the triangular corrections

```text
alpha' = alpha(1-c rho),
rho'   = rho+d rho^2.
```

Then

```text
z' = z-c,
t' = t-c-2d.
```

Thus the correction matrix from `(c,d)` to the two defects is

```text
[ 1  0 ]
[ 1  2 ],
```

whose determinant is two.  The first row kills the critical zero product;
the second compares the altered contour product with the altered loop square.
This shows why normalizing zero paths and contours as independent correction
graphs hides the characteristic-two mechanism.

For the exact local Riedtmann relations

```text
beta alpha = rho^2,
alpha beta = alpha rho beta,
rho^4 = 0,
```

and with two invertible, put

```text
alpha' = alpha(1-rho),
rho'   = rho-(1/2)rho^2,
beta'  = beta.
```

Then

```text
alpha' beta = 0,
beta alpha' = rho^2-rho^3 = (rho')^2.
```

This is the local standardization.  In characteristic two, a triangular
change `rho -> rho+d rho^2` cannot alter the `rho^3` coefficient of the square;
the first-order change is `2d rho^3`.

## Exact remaining geometric lemma

The desired statement is:

> After preferred-factorization and proper-whisker reduction, the admissible
> ray-lowering correction differential has an acyclic matching with unit
> pivots.  The only unmatched finite pieces are the coupled Riedtmann penny
> blocks above.

The intended proof has two rankings.

- Comparable or nested correction contexts are removed by proper-whisker
  reduction.  Ray morphism depth rises strictly when a proper common whisker
  is added, so this part cannot cycle.
- Incomparable contexts should give the two incomparabilities of a
  `RayChainStep`.  A periodic port cycle would then produce an infinite ray
  chain, contradicting the BGRS finiteness hypothesis.

The repository already contains the relevant local ingredients:

- `rayProperWhiskerPathRank` in
  `CategoryTheory/RayRankedPathInterlacement.lean`;
- `rayTargetIncomparable_occurrencePrefix_initialArrow_of_essential` and its
  source-dual theorem in `CategoryTheory/RayEfficientHookContour.lean`;
- `RayChainStep` and the periodic crown-to-infinite-chain constructions in
  `CategoryTheory/RayInfiniteChain.lean` and
  `CategoryTheory/RayCrownClosedChain.lean`.

What is not proved is the port assembly itself.  A minimal correction cycle
must be converted into endpoints that match from one local incomparability to
the next.  The proposed dichotomy says that an assembly failure either exposes
a proper-whisker reduction or identifies the two ports as the self-folded loop
square of a Riedtmann penny.  A third configuration would refute the proposed
route and must be searched for explicitly.

## Relation with mesh categories

The mesh-category construction does not by itself prove ray standardness.
Bongartz's survey, arXiv:1301.4088v2, TeX lines 1044--1058, states that the old
mesh-defined standard form and the ray linearization `kP` agree.  The
identification of the original category `A` with that common standard form is
the standardness theorem and can fail in characteristic two.  Consequently a
mesh reformulation may reorganize the scalar and descent data, but it does not
remove the local penny obstruction automatically.

## Canonical implications

- The conceptual characteristic-not-two target is now the acyclic correction
  lemma, followed by the proved finite filtered conjugacy criterion and
  Roiter's scalar cohomology vanishing.
- The characteristic-two exception is localized algebraically in a coupled
  determinant-two block, explaining why multiplicative basis and ray
  standardness separate there.
- Future work should operate on the reduced port system, not the raw bar
  support graph and not the full ordinary Hochschild complex.
