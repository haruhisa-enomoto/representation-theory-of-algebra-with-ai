# The conceptual normalization and characteristic-two form theorem

Date: 2026-08-26T07:34:23+09:00
Agent: codex
Status: proved/agent; complete resolution of the approved campaign target,
not yet owner-checked

## Theorem 175

Let `k` be an algebraically closed field and let `A` be a basic connected
finite-dimensional representation-finite `k`-algebra.  Regard `A` as a
locally based category and put

```text
P=ray(A).
```

Then the following hold.

1. `A` has a normed multiplicative basis `B`: it contains all identities,
   gives a basis of every `A(x,y)`, and the product of two composable basis
   elements is zero or a basis element.  Moreover

   ```text
   B∩radⁿ A(x,y)
   ```

   is a basis of `radⁿ A(x,y)` for every `n,x,y`.  Equivalently, `A` has a
   quiver presentation whose defining relations are zero paths and
   differences of parallel paths.

2. If `char(k)≠2`, then

   ```text
   A≅kP.
   ```

3. Suppose `char(k)=2`.  There is an intrinsic finite set `R(P)` of critical
   completed order-two folds.  For every subset `Y⊆R(P)` there is an
   associative marked base category `P_Y` such that

   ```text
   ray(kP_Y)=P,
   ```

   and `kP_Y` is representation-finite.  Every representation-finite marked
   form of `P` is equivalent to one and only one `(kP_Y,id_P)`.  The empty
   subset gives the standard form `kP`.  After forgetting the marking,

   ```text
   kP_Y≅kP_Z    iff    φ(Y)=Z for some φ∈Aut(P).
   ```

Thus the marked forms are the full power set of `R(P)`, and the unmarked
isomorphism classes are its `Aut(P)`-orbits.  Every one of these forms has
the normed basis in part 1.

The theorem is proved below from the common defect theory developed in this
thread.  No normed-basis, contour-classification, standardness, form, or
representation-type preservation theorem of BGRS is used as an input.

## 1. The local object which survives

The exceptional local object can be stated before the proof.  A completed
order-two fold consists of an oriented simple cycle with base `b`, a unique
quiver loop `r:b→b`, and a cycle return

```text
U=βu'δ=r²,             δβ=0,
r³≠0,                    r⁴=0.                         (175.1)
```

Here `β` and `δ` are the first and last cycle arrows and paths are
multiplied from left to right.  The site is **critical** when the inserted
seam ray

```text
s=δrβ                                                   (175.2)
```

is nonzero.  This condition uses only composition in `P`, so the set of all
such sites is intrinsic; it is `R(P)`.

For `Y⊆R(P)`, the category `P_Y` has the same objects and morphisms as `P`.
Every product is the ray product except that, at a member of `Y`, the one
zero seam is replaced by

```text
δβ=δrβ.                                               (175.3)
```

The rest of the proof explains why `(175.1)` is the only surviving defect,
why all such defects coexist, and why `(175.3)` is the complete
characteristic-two information.

## 2. Why a multiplication defect is a contour defect

Representation-finiteness first gives a strong one-dimensional order
structure.  The endpoint pieces of two-sided ideals form chains, and the
values of the associated finitely spaced modules are uniserial.  One may
therefore choose a reduced action basis: every radical generator acts by a
partial injection and composition respects the endpoint chains.

Lift the algebra one minimal socle layer at a time.  At one layer, every
failure of the chosen ray representatives to multiply normally is one
linear functional on the binary relation kernel.  Associativity says that
this functional is a normalized action cocycle.  After quotienting by the
ternary associativity boundaries, its genuine coordinates are exactly the
primitive path relations

```text
I/(Q⁺I+IQ⁺).                                           (175.4)
```

This removes a major source of artificial case analysis: different cuts of
one path and outer whiskers are not independent defects.

The path-fibre graph of two parallel nonzero paths now measures the
remaining obstruction.  Its first homology is nonzero exactly for an
essential contour.  Endpoint-chain cancellation pushes every internal
self-intersection to an endpoint and gives each morphism one source and one
target port.  Consequently a support-minimal conflict is binary.  This is
the conceptual reduction

```text
arbitrary representative defect
  ⇒ primitive relation class
  ⇒ essential contour
  ⇒ two endpoint ports.                                (175.5)
```

At the same time, a zero-detecting lift can be chosen globally: every path
which is intrinsically zero evaluates to zero, and all deep comparisons are
already scalar.  Thus the remaining work concerns nondeep essential
contours only.

The exact results behind this reduction are claims 1--6, 13, 16--21,
28--29, and 36.

## 3. The three permitted carriers

The two-port reduction has three endpoint shapes.

### 3.1 Equal endpoints: the fold

If both ports return to one object, endpoint cancellation turns the
repeated input into a single corner power.  A recognized bicycle of order
at least three has an explicit representation-infinite quotient, so only a
square can survive.  The mixed affine-`D̃₄` seam test then forces

```text
δβ=0,                  r³≠0,                  r⁴=0.
```

The competing path is a noiseless simple cycle.  A three-object corner
argument forces its parameter to be the unique quiver loop at its base and
excludes every other arrow among the carrier vertices.  Distinct completed
folds have disjoint vertex sets.  This proves the complete local model
`(175.1)` without assuming a penny-farthing theorem.

### 3.2 Two endpoint powers: the bridge

If the two ports have different endpoints but one common bitransit value,
the ramified case collapses to the fold just described.  In the unramified
case the support is exactly

```text
σ↻y ─α→ x↺τ,
```

with one loop at each endpoint and one full bridge arrow.  Such bridges
form consistently oriented finite paths: a branch or a directed cycle would
give a forbidden alternating ideal-layer configuration.  Their coefficients
can therefore be normalized by propagation along the path.

### 3.3 Distinct simple sides: the diamond

If neither side is a power, both sides become internally disjoint simple
paths.  Exact long-arm obstructions force both arms to have length two.  The
whole carrier is the four-object clean diamond with two plain arms and one
bidirected return spine; its three defining relations are exact.  A complete
overlap census shows that two different diamonds either do not share a
correction arrow or share one bidirected pair while each retains a private
pair.  The apparent whole-spine overlap would itself create a new essential
diamond and contradict the zero Hom-spaces of the old ones.  Hence all
diamonds can be corrected simultaneously through private bitransit arrows.

This gives the exhaustive carrier statement

```text
nondeep essential contour
  = order-two fold, loop--arrow--loop bridge, or clean diamond. (175.6)
```

Claims 30--35, 40--45, and 46--58 prove these assertions.  The technical
negative branches are certified by small affine cleaving categories,
positive null-vector dimension counts, or explicit uniform indecomposable
modules; Section 9 records the audit boundary.

## 4. Simultaneous normalization and the number `2`

The carriers in `(175.6)` are designed to separate the three correction
mechanisms.

- Diamond corrections use only private bidirected arrows and preserve all
  zero paths.
- Bridge corrections use only endpoint loops and propagate along directed
  paths.
- Fold corrections use the private base loop and one first-cycle arrow.

A diamond vertex has no quiver loop.  A bridge path has at most one folded
base.  Completed folds are vertex-disjoint.  Correct diamonds first and
then propagate loops, or in characteristic two correct folds and their zero
pairs first and re-correct diamonds afterward.  These triangular orders
prove simultaneous compatibility; no global system of unrelated scalar
equations remains.

The entire characteristic issue is visible in one two-variable calculation.
At a completed fold, a zero-detecting lift has

```text
U=r²+b r³,                  δβ=0.                      (175.7)
```

Changing same-ray representatives by

```text
r↦r+c r²,                  β↦β+d rβ
```

changes the cubic-return and seam coordinates by

```text
b↦b+d-2c,                  0↦d(δrβ).                (175.8)
```

If `δrβ=0`, the variable `d` clears `b` and its unique incident zero
pair can be compensated.  If `δrβ≠0`, preserving the zero seam forces
`d=0`; only the gauge `b↦b-2c` remains.  Therefore:

- when `2` is invertible, every fold coefficient clears;
- in characteristic two, a critical fold retains exactly the alternatives
  `b=0` and `b=1` after scalar normalization.

This is why the residue is both order two and characteristic two.  It is not
an artifact of the chosen contour vocabulary.

Claims 38--39 and 58--62 prove the local matrix and the global triangular
assembly.

## 5. Standardness when `char(k)≠2`

Assume `2` is invertible.  Apply the zero-detecting lift, correct all
diamonds, normalize all fold returns, and propagate along every bridge path.
By `(175.6)`, every nondeep essential comparison is now literal.  Proper
interlacements are handled by induction on their inner context, while deep
comparisons are scalar automatically.  This produces a semi-normed basis
whose base category is the ray category `P` itself.

The remaining structure constants form a multiplicative contour function.
The independently proved Roiter correction theorem says that every such
function on this finite ray category is an arrow coboundary.  Rescale the
basis by that arrow function.  Every nonzero product is then literally its
selected ray-basis element, so

```text
A≅kP.                                                    (175.9)
```

Because one generator was chosen triangularly in each ray layer, rescaling
does not change the radical filtration.  This proves both standardness and
the normed basis in characteristic different from two.  The complete proof
is Proposition 159, recorded as claim 59.

## 6. Characteristic two: move the cubic term to a mark

Now let `char(k)=2`.  Noncritical folds, diamonds, and bridges still normalize
by the triangular procedure.  At a critical site with cubic coefficient one,
change the first cycle arrow by

```text
β*=β+rβ.                                                (175.10)
```

Using `(175.1)` gives exactly

```text
U*=r²,                    δβ*=δrβ*.                 (175.11)
```

Thus the obstruction is moved from the cubic return to the seam law
`(175.3)`.  Every marked seam rewrite inserts one radical loop.  Repeated
rewriting therefore raises radical degree and must terminate.  A path ends
either at zero or at a stable path representing one ray of `P`.  Choosing
one terminal stable path in each ray fibre gives a semi-normed basis and a
base category `P_Y`.

The construction initially inherits associativity from the given algebra.
For an arbitrary subset `Y`, associativity is still intrinsic.  Distinct
folds are vertex-disjoint, and the only mixed triple products are killed by
the full isolation laws

```text
P(z,b)r=0,                    rP(b,z)=0,
P(z,b)≠0 ⇒ P(x,z)=0,        P(b,z)≠0 ⇒ P(z,x)=0,       (175.12)
```

where `x` is a nonbase fold vertex and `z` lies outside the carrier.  Hence
the local stem products patch for every `Y`, and rayification restores `P`.

Claims 63, 66, 69, and 72 prove these assertions.

## 7. The scalar defect also clears in characteristic two

The semi-normed basis gives a scalar `2`-cocycle on `P_Y`.  Its path
comparisons are generated by the ordinary comparisons of `P` and one seam
comparison `(175.3)` at each marked site.

First weight the private loop `r` at each mark so that the seam comparison
has scalar one.  Restrict the corrected cocycle to `P`.  The Roiter
correction on `P` can be supported on essential arrows.  The fold loop `r`
is not essential: for nondeep contours this follows from the carrier
classification, while for deep contours `(175.12)` confines both sides to
the completed fold, where the only primitive comparison is `U=r²` and the
loop occurs twice.  Therefore the Roiter correction can fix every marked
loop and cannot recreate a seam scalar.

The cocycle is now trivial on both sets of generating comparisons, hence on
all of `P_Y`.  It is a coboundary.  Rescaling produces a normed basis and

```text
A≅kP_Y.                                                  (175.13)
```

This proves Aim I in characteristic two as well.  Claims 64--71 give the
full isolation and protected-loop proof.

## 8. Completeness, uniqueness, and finite representation type

For a marked form `(B,i)`, define `Y(B,i)` by the intrinsic test: a critical
site lies in `Y(B,i)` exactly when the product of its two seam-arrow rays is
nonzero in `B`.  Equation `(175.13)` identifies `(B,i)` with
`(kP_Y,id_P)`.  In `P_Y`, equation `(175.3)` recovers `Y` itself, proving
uniqueness.  The empty set has no changed product and is exactly `P`, so it
gives the standard form.  An unmarked isomorphism induces an automorphism of
the ray category and therefore sends `Y` to `Z`; conversely such an
automorphism linearizes.  This proves the orbit statement.

It remains to know that every abstract choice is representation-finite.
Toggle one mark and put `ω=r³`.  The isolation laws `(175.12)` and the local
relations make `kω` a two-sided simple ideal annihilated by the radical.
After quotienting by it, the triangular arrow change

```text
δ↦δ+δr                                               (175.14)
```

identifies the marked and unmarked algebras.  Every base-to-base context of
the changed seam is confined to the carrier by `(175.12)` and contains two
complete returns, hence vanishes by `r⁴=0`.  The two presentations therefore
have the same exceptional projective row.

The maximal-path extension lemma now compares `Ext¹(-,S)` over the common
quotient, where `S=kω`.  Classifying modules as extensions of a quotient
module by their `S`-trace gives a dimension-vector-preserving bijection on
indecomposables.  Thus toggling one mark preserves representation type.
The given algebra supplies one representation-finite `kP_{Y_0}`; toggling
the finite symmetric difference from `Y_0` to any `Y` proves that every
`kP_Y` is representation-finite.

Claims 73--74 contain the complete invariant and this independent
socle-comparison proof.  The latter replaces the classical neighborhood
classification and exceptional-projective/injective case split.

## 9. Evidence and dependency audit

The proof is a hybrid human/computer proof at a small number of explicitly
bounded local exclusions.  The human reductions prove that an arbitrary
minimal defect reaches one of those finite local models.  Exact programs
then check affine Cartan type, path survival, Hom-bifunctor retractions,
normal forms, or integral commutants as appropriate.  The main certified
local boundaries are:

- higher bicycles and the mixed seam fork (claims 19 and 32);
- folded-support completion and the unramified bridge obstructions
  (claims 40 and 42);
- the two long-arm diamond residues, clean-diamond normal form, and complete
  overlap census (claims 47 and 55--57);
- the deep external fold quotient and its explicit characteristic-free
  indecomposable (claim 65); and
- the two direct and one lateral fold-isolation occurrence categories
  (claims 68--69).

Every exact command, field convention, dimension vector, normal form, and
expected output is linked from the corresponding claim in
[`CLAIMS.md`](../CLAIMS.md).  The certificates are integral where a result is
asserted uniformly in the characteristic.  The one finite two-simple
classification used inside folded-support completion is separately filtered
against the Bongartz--Gabriel list; it is not a BGRS input.

The load-bearing external general results are limited to independently
audited ideal-chain and finitely-spaced-module theorems, Roiter's transit and
contour-correction results, standard elementary radical/transpose theory,
and Bongartz's smaller-length theorem where an explicit local module is
converted into a finite-type contradiction.  The general extension-orbit
idea of Bautista--Salmerón is reproved in the specialization used in claim
74.  No later standardization theorem is invoked.

Iyama's `τ`-category reconstruction is compatible with the picture but is
not load-bearing.  It reconstructs the completely graded Auslander corner
for the filtration `e(rad Γ)ⁿe`; that filtration need not be the ordinary
Loewy filtration of `A`, and a mesh equivalence does not split the filtered
multiplication.  The present proof therefore uses the AR mesh only as an
explanatory graded skeleton, not as a substitute for normalization.

The dependency closure of claims 59, 71--74 is acyclic and contains no claim
from the parked `bgrs-standardness` thread.  Claim 33, the Iyama mesh result,
is not in that closure.

## 10. Ordinary algebras and the campaign checklist

For a nonbasic algebra Morita equivalent to the basic algebra `B`, write a
projective generator as

```text
G=⊕_i(e_iB)^{n_i}.
```

Then `End_B(G)` is a block matrix algebra with entries copied from the
spaces `e_iBe_j`.  Decorate each rectangular matrix unit by the categorical
normed basis element in that entry.  Products are zero or the corresponding
decorated matrix unit, and the radical filtration is entrywise.  Connected
blocks are combined by disjoint union.  This proves the ordinary-algebra
form of Aim I without treating multiplicative-basis existence as an
unexplained Morita invariant.

The campaign's six explanatory obligations are now visible in one chain:

```text
representative defect
  ⇒ primitive action cocycle
  ⇒ essential two-port contour
  ⇒ fold / bridge / diamond
  ⇒ simultaneous triangular correction
  ⇒ the local gauge b↦b+d-2c
  ⇒ no residue, except a critical order-two mark in characteristic two.
```

Parts 5, 7, and 10 give the normed basis and radical-layer compatibility;
part 5 gives characteristic-not-two standardness; and parts 1, 6, and 8 give
the intrinsic characteristic-two form theorem, all realizations,
representation-finiteness, uniqueness, the empty standard choice, and
automorphism orbits.  This discharges Aim I, Aim IIa, and Aim IIb at the
bounded algebra scope of the approved campaign.

## Canonical implications

- Admit Theorem 175 as the integrated campaign resolution at
  `proved/agent` status.
- The full-resolution campaign is mathematically complete; the surrounding
  theory-development thread remains available for owner audit, exposition
  compression, or extensions beyond the bounded representation-finite
  scope.
- No claim of owner checking or publication readiness is made.
