# The nondeep normalization selector is certified away from two

Date: 2026-08-26T14:35:23+09:00
Agent: codex
Status: proved/agent; fresh clean-boundary import and computation audit

## Result

Let `k` be algebraically closed, let `A` be a basic finite-dimensional
representation-finite `k`-algebra, and put `P=ray(A)`.  Start with the
zero-detecting arrow lift of Claim 3.  Then every nondeep essential contour,
after proper contextual interlacement, is supported on exactly one of the
following three reduced carriers.

1. **Fold.**  One object `x` has a primitive loop `r`, and the other side is
   a simple oriented cycle `u` based at `x`, with

   ```text
   u=r²,                 seam=0,                 r³≠0, r⁴=0.       (S.1)
   ```

   The cycle has no chord or nonbase loop.  Distinct fold supports are
   vertex-disjoint.
2. **Bridge.**  There are primitive endpoint loops and one bitransit arrow

   ```text
   r_x ↻ x ─b→ y ↺ r_y,              r_x b=b r_y.                  (S.2)
   ```

   The directed bridge-incidence graph is a disjoint union of finite paths,
   and each such path contains at most one fold base.
3. **Diamond.**  On four distinct objects the complete category is

   ```text
   t ─a→ v ─b→ x,        t ─g→ w ─d→ x,
   x ─λ→ v ─κ→ t,

   λκ=0,                 ab=gd,                 bλ=κa.              (S.3)
   ```

   It has the explicit 21-path normal basis.  Every diamond has a private
   bitransit correction pair; an arrow-overlap component contains at most
   two diamonds.

This is a structural selector, not a statement about an abstract correction
cokernel.  It selects literal quiver arrows and literal legal same-ray
changes.

If `char(k)≠2`, these selected changes can be made simultaneously so that

```text
ordinary path value is zero  ⇔  its ray product is zero,             (S.4)

and the two values of every nondeep contour are scalar multiples.    (S.5)
```

More precisely, first correct the diamonds on private bitransit arrows, then
normalize every fold by changing only its base loop, and finally propagate
the loop choices along the bridge paths.  This theorem is the hard
semi-normalization step.  It does not use contour cohomology and does not yet
remove the remaining nonzero scalar multiples.

All path products in this note are written from left to right.

## 1. Public inputs and the zero-preservation lemma

Claims 3 and 4 give, respectively, one lift satisfying `(S.4)` and the three
coarse endpoint alternatives: simple side, two endpoint ports, or one-object
power.  Claims 11--13 give the local order-two repeated-port calculation and
the endpoint transport calculus.  Claim 6 excludes closed alternating ray
chains.

We also freshly admit the following local lemma, whose proof is independent
of the normalization theorem.

**Bitransit stability.**  If a zero-detecting lift is changed only on
bitransit quiver arrows by same-ray endpoint units, it remains zero-detecting.

Indeed, every representative-dependent zero path contains a singular
length-two factor, while neither member of a singular pair is bitransit.
The selected zero factor is therefore unchanged.  Representative-independent
zero paths remain zero, and ray-product dichotomy prevents a nonzero ray path
from acquiring zero value.  This is the checked declaration

```text
CriticalFigure16Quotient.BGRSRayArrowLift.
  pathMap_eq_zero_iff_rayPathMap_eq_zero_of_
    representationFinite_changed_only_on_bitransit
```

in `NonDeepContourCorrection.lean:316--331`.  The historical declaration
name is not a source dependency: its proof uses the reconstructed singular-
pair matching theorem and no carrier or basis conclusion.  The terminal
axiom audit reports only `propext`, `Classical.choice`, and `Quot.sound`.

The local Roiter sandwich lemma used below was also freshly audited.  If
`f:X→Y` prohibits cotransit and `g:Y→Z` prohibits transit, then

```text
f rad(End Y)²=0  or  rad(End Y)²g=0,
dim_k f End(Y)g≤1.                                      (1.1)
```

Its formal proof reconstructs the affine Figure-13 occurrence and the
one-dimensional endpoint-socle deduction.  It imports no BGRS conclusion.

## 2. The fold selector

The one-object alternative first contracts, by endpoint transport, to a
primitive corner-power comparison.  Claim 11 proves that representation
finiteness forces exponent two and gives the zero seam and the nilpotence
window in `(S.1)`.

The remaining support assertions follow in three finite steps.

### 2.1 Simple noiseless cycle

If the competing cycle were nonsimple, the endpoint migration of Claim 4
would properly interlace it with the repeated parameter path, contrary to
essentiality.  Every proper cycle segment must be the full generator of its
endpoint Hom-space: otherwise replacing it by a full generator times a
positive endpoint power again creates the forbidden interlacement.  A chord
would then either be below a full segment or equal it, contradicting
irreducibility unless it is the displayed cycle arrow.  A loop at a nonbase
cycle vertex and the base corner loop produce a two-periodic alternating ray
chain, excluded by Claim 6.  Hence the cycle is simple and noiseless away
from its base.

### 2.2 The parameter is the base loop

First prove the common-cut lemma.  At a common internal cut of two sides,
the full prefix prohibits transit and the full suffix prohibits cotransit;
endpoint control reduces the comparison, without losing the cut, to

```text
ρ^i g                    versus                    gτ^j,        i,j>0,
```

with `g` the full Hom generator.  A ramified bridge is already the fold
case.  In the unramified case, factor a purported interior point
`g=αβ`.  Essentiality makes `α` prohibit transit and `β` prohibit
cotransit.  After quotienting by the depth-two bridge ray one has

```text
α rad(z,z) β=0.                                           (2.1)
```

The eight occurrence objects then form affine `D̃₇`; the complete Hom
retraction is forced by cancellation on four linear arms, with `(2.1)` the
only middle condition.  This contradicts finite type.  Thus an unramified
full generator has no interior object, and hence a nondeep essential contour
has no common internal cut.

Now suppose the fold parameter leaves its base through `z`.  Cut the simple
cycle at a nonbase vertex `y`.  Fullness and the common-cut lemma leave in the
three-object relative quiver exactly four arms

```text
y ⇄ x ⇄ z
```

and no loop at `x`.  There are only four possible extra relative arrows: a
loop at either leaf or one cross-arrow in either direction.  The exact
sixteen-case separated-graph census leaves the bare four-arm, one leaf loop,
or one cross-arrow.

- A leaf loop either violates noiselessness or creates a second fold whose
  seam is the nonzero original parameter.
- In the crossed case, quotient by the nonbase corner radical.  The needed
  assertion that this ideal has zero base-corner component is the exact local
  corollary of items 14 and 14 bis in the independent Bongartz--Gabriel list
  of maximal representation-finite algebras with two simples.  The surviving
  morphism satisfies `h=d^nγ=d^(n+p-1)h`; nilpotence gives `h=0`, whereas a
  surviving context sends it to `r³≠0`.
- The bare case has the exact monomial quotient

  ```text
  (βμ)²=λα=αλ=αβμλ=0,
  ```

  with a cleaving affine-`D̃₆` occurrence.

All cases contradict finite type.  Thus the parameter is the unique base
loop.

### 2.3 Disjointness

Two folds with one base produce the separated affine `D̃₅` graph.  If folds
with distinct bases shared an internal cycle vertex, their four full cycle
segments remain relative arrows: a factorization through the other base
would make an interlaced competing cycle carry a forbidden nonbase loop.
Together with the two base loops the separated graph is affine `Ã₅`.
Therefore fold supports are vertex-disjoint.

## 3. The bridge selector

Endpoint transport puts a two-port comparison into the primitive form
`ρ^qg=gσ`.  If `q>1`, Claim 11 contracts it to the fold just handled;
therefore every genuine bridge has `q=1` and `g` is bitransit.

The `D̃₇` argument in Section 2 proves that `g` is one quiver arrow and that
there is no reverse Hom.  If an endpoint parameter left its base, the
common-cut lemma keeps the opposite parameter a relative loop.  Cancellation
shows that the diagonal path through the new vertex is the full bitransit
generator.  Quotienting by the next bridge ray produces a cleaving affine
`Ẽ₆` occurrence.  Hence both endpoint parameters are primitive quiver
loops and `(S.2)` is the complete support.

Two bridges with a common source or common target give a cleaving affine
`D̃₄` occurrence after one next-layer quotient.  A directed bridge cycle has
radical-square-zero separated graph `Ã_(2n-1)`.  Thus every vertex has
in-degree and out-degree at most one and every component is a directed path.
If one such path contained two fold bases, one fold arm at each endpoint
would give a separated tree with two trivalent vertices, hence a non-Dynkin
tree.  Therefore each bridge path has at most one fold anchor.

## 4. The diamond selector

Suppose the simple-side alternative has distinct endpoints.  If the other
side is not simple, endpoint migration writes it `gρ^m`, `m≥1`, at its
controlling endpoint.  The corner parameter either remains a relative loop
or factors through the source.  These are exhaustive by the common-cut
lemma.  The two cases contain, respectively, cleaving affine `D̃₄` and
`D̃₅` occurrences.  Hence both sides are simple and internally disjoint.

For one four-object cross-section, the local Roiter lemma `(1.1)` first
forces the common value to be bitransit.  If the target parameter is not a
loop, endpoint valuation forces a first return arrow.  A complete five-entry
factor table forces either the second return or one crossed return.  The
crossed alternative closes four forbidden alternating chains and then has
an integral Hom retraction from an isotropic source.  The second return is
therefore present and irreducible; the two returns compose to zero, since a
nonzero composite would give affine `D̃₄`.

At this point the relative quiver has the six arrows in `(S.3)`.  Exact
separated-Cartan testing leaves six possible supplementary arrows and no
compatible pair.  The two loops and the arrow back from target to source are
excluded by first-parameter valuation or closed ray chains; either cross
arrow raises the first descendant order.  Thus no supplementary arrow
exists.  The three relations in `(S.3)` have a terminating four-rule monic
completion with 21 normal paths.  Its deepest path `ω=abλb` spans the unique
minimal two-sided ideal.  Since `ω` survives in the original category, the
full map from this presentation is injective.  This proves the exact clean
diamond, and the two long-arm affine residues exclude any longer sequence
of cross-sections.

Finally, any two arrow-sharing exact diamonds determine a partial
identification of their four role sets.  Fullness of `(S.3)` forces the two
induced quivers to agree on common vertices, so the finite search space is
exactly the 18 such partial identifications.  Seven have Dynkin separated
graph: one identical copy, two common-endpoint copies, and four copies
sharing one bitransit pair.  Distinct diamonds cannot share endpoints:
their two unused length-two arms would form a third nondeep essential
diamond, whose required reverse arrows vanish in the original 21-path
categories.  No third diamond extends a remaining one-pair overlap.
Therefore each diamond has a private bitransit pair.

## 5. Simultaneous legal correction

First correct every diamond on one arrow from its private bitransit pair.
In `(S.3)`, with `q=bλ=κa`, changing `a` to `a+h aq` changes the main
comparison by an arbitrary multiple of `abλb` and leaves the second relation
fixed because `q²=0`.  The selected arrows are pairwise distinct, so all
diamond corrections commute.  Bitransit stability preserves `(S.4)`.

Now assume `2≠0`.  On a fold the lifted cycle return is

```text
U=A r²+B r³,                 A≠0.
```

Choose `a²=A` and put `r'=ar+(B/(2a))r²`.  Because `r⁴=0`, one has
`(r')²=U` exactly.  Fold supports are disjoint, so these loop changes
commute and preserve `(S.4)`.

On a bridge path, retain the already normalized fold loop if there is one;
otherwise choose an arbitrary root loop.  Propagate its representative
forward and backward along the bitransit endpoint-ring isomorphisms.  The
one-anchor theorem makes this consistent and makes every equality `(S.2)`
literal.  Only bitransit loops change, so `(S.4)` remains true.  No diamond
is disturbed because the complete diamond `(S.3)` has no quiver loop at any
of its four vertices.

The three endpoint alternatives exhaust the reduced nondeep contours.
For an unreduced contour, induct on the total length of proper contextual
interlacements: the inner comparison is strictly shorter and already
scalar, and the unchanged outer context transports its scalar equality.
This proves `(S.5)`.

## 6. Exact finite certificates and their completeness bridges

The repository `qpa` preflight passed immediately before this audit.  Its
source-faithful Python binding used the Rust port at
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`; QPA checks below are over
`GF(5)` and are only presentation-dimension cross-checks.  All Cartan,
normal-form, occurrence, and Hom-retraction calculations are integral.

The following deterministic certificates were freshly rerun successfully:

```text
affine_fork_cleaving_table.py
three_point_base_loop_shapes.py
unramified_bridge_affine_d7.py
unramified_bridge_endpoint_loop_affine_e6.py
unramified_bridge_incidence_paths.py
simple_side_long_arm_obstructions.py
simple_side_power_obstructions.py
simple_side_bitransit_obstructions.py
simple_side_first_return_obstruction.py
simple_side_second_return_dichotomy.py
simple_side_crossed_return_obstruction.py
simple_side_zero_return_obstruction.py
simple_diamond_completion.py
simple_diamond_overlap_census.py
```

All live under `experiments/normalization-form-theory/` and run with
`uv run python`.  The load-bearing outputs are:

- the complete 16-case fold-base census and affine `D̃₆`, `D̃₅`, `Ã₅`
  retractions;
- the affine `D̃₇` retraction for all 125 displayed cutoff triples, affine
  `Ẽ₆` for all 36 cutoff pairs, and the exact bridge-incidence graphs;
- integral retractions for every simple-side residue, the 21-path diamond
  normal form and unique minimal ideal; and
- all 18 diamond identifications, the seven Dynkin survivors, and absence of
  a three-diamond extension.

These finite computations do not infer an unbounded assertion by sampling.
The human reductions above bound the fold and overlap searches exactly;
linear-arm cancellation proves stabilization for arbitrary nilpotence
lengths; and the bridge-path and two-anchor conclusions are proved by the
displayed general graph shapes.  Thus each computation has a stated finite
search space and a human exhaustedness bridge.

## 7. Clean-boundary audit

The exploratory thread was read only as a collection of proof documents.
The detailed local arguments freshly audited for this theorem are:

- `folded-cycle-has-no-internal-quiver-noise`,
  `unramified-bridges-have-no-interior`,
  `the-folded-corner-parameter-is-a-loop`, and the corrected completion and
  disjointness audit;
- the two bridge-support notes and the anchored-propagation note; and
- the simple-side power, return, crossed-return, clean-diamond, overlap, and
  simultaneous-correction notes.

No old integrated theorem or old Claim 59 is an input.  No BGRS
multiplicative-basis, contour classification, carrier, disjointness, or
standardness conclusion is an input.  BGRS terminology was used only to
recognize the local questions.  The sole classification input is the local
two-simple corollary of K. Bongartz and P. Gabriel, *Covering spaces in
representation-theory*, published page 373, items 14 and 14 bis; the page
image was visually checked against the prepared derivative.  It does not
imply any part of the global target.

## Canonical implications

- Replace the failed abstract carrier Claims 18--19, in characteristic not
  two, by one literal normalization selector with explicit legal columns.
- The difficult step is semi-normalization; scalar contour exactness has not
  been used here.
- The same structural selector remains available in characteristic two.
  Only the critical fold correction and its global marked replacement remain.
