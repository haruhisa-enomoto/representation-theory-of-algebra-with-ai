# Zero-detection package attachment audit

Date: 2026-08-27T10:06:08+09:00
Agent: codex
Status: proved/agent; package attachment audit passed

## Scope and theorem

This note audits Claims 24 and 26--34 as the human replacement for the first
Lean input of the successful characteristic-not-two proof.  The required
package is:

> Let `A` be a basic finite-dimensional representation-finite algebra over an
> algebraically closed field and put `P=ray(A)`.  There is one choice `L` of
> ordinary representatives of the irreducible ray arrows such that, for every
> arrow path `p`,
>
> ```text
> L(p)=0  ⇔  p=0 in P.                                  (0.1)
> ```
>
> For the same choice, the two sides of every deep contour have nonzero
> scalar-multiple values.

The proof is characteristic-independent.  The package is the human analogue
of the formal theorem previously imported as
`exists_zeroDetectingLift_scalar_on_deep_contours`.  It follows the same
global singular-path architecture as BGRS Sections 4.1--4.5 and the Lean
development, but its finite-type contradictions are proved by explicit
source categories and Hom projections.

## 1. Paper-scale proof structure

The ten discovery claims compress to three mathematical lemmas and one short
corollary.

### Lemma A — one singular pair

Let `f:x→y` and `g:y→z` be nonzero morphisms whose ray product is zero but
whose ordinary product depends on the representatives.  Claim 24 proves:

1. `f` is controlled only at its target `y`, and `g` only at its source `y`;
2. if `fg≠0`, the definition of zero ray product and endpoint control give

   ```text
   fg=frg,                 r∈rad End_A(y);
   ```

3. hence `f(1-r)g=0`, and this changes an arrow representative only modulo
   `rad² A`.

Thus one singular pair can be killed by an elementary same-ray unit change.
No transit or classification theorem is involved.

### Lemma B — critical singular paths have length two

Claims 27--32 prove this in four conceptual steps.

1. **Inward transit.**  Claim 28 proves directly that an inward pair `f,g`
   at a corner parameter `t` satisfies

   ```text
   ft²=0  or  t²g=0,            dim_k f End(y)g≤1.       (1.1)
   ```

   If both square-depth arms survived, the outer ray product is either
   nonzero or zero.  The first case gives the five-object four-arm source
   `D`; after killing the outer product by Lemma A, the second gives the
   seven-object one-relation source `E`.  Claim 27 proves both sources
   representation-infinite by orbit-dimension counts.  The return estimates
   in Claim 28 give complete coefficient Hom retractions.
2. **Propagation.**  Claim 29 observes that every cut of a critical path is
   an inward singular pair of its prefix and suffix rays.  A telescoping
   change of representatives gives one nonzero middle-radical sandwich.
   Equation `(1.1)` and stability force the adjacent arrow controls, which
   transport the sandwich to every cut.  All interior arrows are bitransit.
3. **Contraction.**  Claim 30 contracts the bitransit interior to one full
   middle arrow `δ` in a four-object seam

   ```text
   b --α→ c --δ→ d --β→ a.
   ```

   The end composites `αδ` and `δβ` are full.  Failure of fullness would
   leave two square-depth arms for `(1.1)`.  Endpoint control excludes
   factorization of `δ` through either outer endpoint.
4. **One bounded obstruction.**  Claim 31 excludes a first-layer return
   across `δ` by a six-object hereditary source.  Claim 32 then maps the seam
   and its two corner parameters to one eight-object thin category with one
   zero relation.  Its relation variety has dimension `30`, while every
   orbit has dimension at most `29`.  The one-way return estimates and Claim
   31 give the complete exceptional-coefficient list for a Hom retraction.
   This contradicts representation-finiteness.

Therefore every critical singular path has length two.

### Lemma C — distinct singular pairs share no arrow

Claim 33 first uses the inward orientation to rule out an arrow occurring in
opposite positions.  For two pairs with common first arrow, Lemma A chooses
representatives with

```text
αβ=0=αγ.
```

The transit lemma makes the only surviving inserted layers `αtβ` and
`αtγ`; all powers at least two vanish.  Multiplication by `α` then excludes
cross-factorization of `tβ` through `γ` and of `tγ` through `β`.  Two copies
of the outgoing fork joined by `t` form a six-object hereditary source with
equal representation-space and base-change dimensions and orbit dimension
one smaller.  The two cross-factor exclusions and the one-way return
estimates give its coefficient Hom retraction.  Duality treats a common
second arrow.

Thus the singular pairs form a matching.

### Assembly

Every singular path contains a minimal contiguous singular subpath.  It is
critical, hence is a singular adjacent pair by Lemma B.  Lemma C makes all
such pairs arrow-disjoint, and Lemma A kills them independently.  Universally
zero paths remain zero for every choice, while a nonzero ray product has
nonzero value for every choice by Claim 9.  This proves `(0.1)`.

## 2. Audit of the finite-type mechanism

Every representation-infinite source used above has a field-uniform exact
certificate.

| Use | Source | Infinite-type certificate | Ambient attachment |
|---|---|---|---|
| Transit, nonzero outer product | five-object four-arm tree `D` | dimension vector `2` at the center and `1` at four leaves; representation space dimension `8`, orbit dimension at most `7` | explicit coefficient table in Claim 28 |
| Transit, zero outer product | seven-object one-relation source `E` | relation locus dimension `21`, orbit dimension at most `20` | explicit coefficient table in Claim 28 |
| First-layer reverse | six-object two-center tree | dimension `2` at both centers and `1` at four leaves; representation space dimension `12`, orbit dimension at most `11` | four exceptional coefficients in Claim 31 |
| Long critical seam | eight-object one-relation source | relation locus dimension `30`, orbit dimension at most `29` | six exceptional coefficients in Claim 32 |
| Shared singular arrow | six-object two-center fork | dimension `2` at both centers and `1` at four leaves; representation space dimension `12`, orbit dimension at most `11` | six exceptional coefficients in Claim 33 |

For each source, infinitely many fixed-dimension orbits imply infinitely many
indecomposable types by Krull--Schmidt: finite indecomposable type would allow
only finitely many direct-sum multiplicity vectors of that total dimension.
Claim 4 transfers infinite type through the displayed natural Hom retraction.

The protection checks are not an appeal to the word “cleaving.”  They reduce
to endpoint-top coefficient projections.  The only exceptional coefficients
are listed in the proof notes and are killed by one of:

- one-way endpoint radical estimates;
- the transit square-depth conclusion;
- stability of a nonzero ray product;
- cross-factor exclusion for a shared singular arrow; or
- the first-layer reverse exclusion for the four-object seam.

No affine/Dynkin, two-object, or BGRS configuration classification is used.

## 3. Computer-assisted-proof decision

This package does not presently have a finite case-exhaustion bottleneck.  It
uses five fixed source categories, each with one explicit multiplication
table and a short exceptional-coefficient list.  A program could check the
source path tables, dimension arithmetic, and the formal shape of the
coefficient projections.  It could not replace the human steps which make
those projections natural: the port estimates, critical-path propagation,
four-object contraction, and cross-factor exclusions.

Accordingly, a proof-producing exhaustion is not expected to shorten this
package.  The preferred exposition is the three lemmas above, with the five
small tables either inline or in one appendix.  The tables remain suitable
for later Lean or independent certificate checking, but no new computation
is load-bearing here.

This decision is local to zero detection.  Finite exhaustion remains useful
for the genuinely enumerative clean-diamond completion and overlap census.

## 4. Deep contours for the same lift

Let `p,q:x→y` be the two nonzero sides of a deep contour, and use the
zero-detecting lift `L` from `(0.1)`.  If `r` represents a nonidentity
endpoint endoray, deepness says that the corresponding ray product with
`p` is zero.  Zero detection makes the ordinary endpoint product with
`L(p)` literally zero.  Claim 9 gives a basis of the endpoint radicals by
such endoray representatives, so

```text
rad End_A(x) · L(p)=0,
L(p) · rad End_A(y)=0                                  (4.1)
```

in categorical left-to-right notation, with the two displayed sides
interchanged under the ordinary algebra convention.  Thus `L(p)` lies in the
two-sided endpoint socle of `A(x,y)`.  The same holds for `L(q)`.

Claim 1 makes the endpoint subbimodules of `A(x,y)` a chain with
one-dimensional successive layers.  Its nonzero endpoint socle is therefore
one-dimensional.  Both path values are nonzero by `(0.1)`, so

```text
L(p)=c L(q)                 for some c∈k×.              (4.2)
```

This proves deep-contour scalarity for the same simultaneous lift, with no
additional contour structure.

## 5. Attachment verdict

The package supplies exactly the old Claim 3 input and may replace the Lean
terminal theorem in the successful selector.  For final exposition:

- keep the one-pair unit lemma;
- combine Claims 27--32 as one critical-length theorem with named transit and
  contraction sublemmas;
- keep singular-pair disjointness as one theorem;
- state zero detection and deep scalarity together as the corollary; and
- move the five small source tables to one finite-obstruction subsection or
  appendix if that improves flow.

The package remains `proved/agent` until the final independent whole-closure
audit.

## Canonical implications

- Strengthen Claim 34 to include deep-contour scalarity for its same lift.
- Mark the Lean zero-detection/deep-scalar replacement row attachment-audited.
- Proceed next to the closed alternating-chain replacement, since it is used
  both by contour reduction and contour-function exactness.
