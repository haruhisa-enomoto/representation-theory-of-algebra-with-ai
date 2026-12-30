# Ordinary residual contours normalize by endpoint units

Date: 2026-08-27T08:41:17+09:00
Agent: codex
Status: proved/agent

## Statement

Work in the zero-detecting mild minimal-counterexample setting after Claim 34,
and fix one representative of every ordinary-quiver arrow ray.  Call a
nondeep essential contour **ordinary residual** when it is one of the
two-simple-arm contours of Claim 62, rather than a completed fold or a genuine
bridge.

There are same-arrow-ray changes of the chosen representatives such that the
two paths of every ordinary residual contour have literally equal values in
`A`.  Throughout the construction every ordinary residual path remains
nonzero and in its original ray.

The construction is exact at the level of endpoint units.  It does not merely
remove a leading scalar.  It is characteristic-free, but it is deliberately
not asserted to preserve the already literal singular zero pairs, fold
equations, or bridge equations.

## 1. The one-row unit lift

Write products from left to right.  Let

```text
p=γp',                 q=βq':y→x                         (1.1)
```

be the two simple arms of an ordinary residual contour.  By Claim 67 their
common ray `μ` is bitransit.  Section 1 of Claim 11 therefore says that the
source corner controls every representative of `μ`.  In particular there is
a unit `L∈End_A(y)×`, unique modulo the annihilator of the common ray, such
that

```text
L ε(p)=ε(q).                                               (1.2)
```

Replacing the arrow representative `ε(γ)` by `Lε(γ)` makes `(1.1)` literally
equal.  It is a legal same-ray change of an irreducible representative.  The
fixed-source dual uses a unit on the right of a terminal arrow.

This calculation is valid after any earlier same-ray changes.  Indeed,
Claims 62 and 67 say that each arm is a nondeep bitransit path, and Claim 71
says that arbitrary representative changes transform its value only into

```text
L₀ ε(p) R₀
```

for outside units `L₀,R₀`.  The path therefore never becomes zero or leaves
its ray.  This is the point at which the unit argument is stronger than a
formal additive contour calculation.

## 2. Exact preservation on the residue

Use the finite efficient-tackle elimination order constructed in the proof of
Claim 75.  At one step, let `τ` be the last hook of the chosen efficient
tackle, let `p` be a maximal stable path through it, and put `μ=ray(p)`.
Maximality gives

```text
⟨μ⟩={0,μ}.                                                (2.1)
```

First perform recursively all corrections on the proper residue
`P/⟨μ⟩`.  These are changes of the actual arrow representatives in `A`; the
residue is used only to order the finite corrections and to specify which
contours must already be protected.  Claim 71 ensures that every surviving
ordinary path remains a valid representative of its ray during this
recursion.

If `μ` is not the ray of an ordinary residual contour, no new equation is
required at this step.  Suppose that it is.  Claim 39 gives at most two
interlacing classes over `μ`, so only the following cases occur.

### One class

There is no essential ordinary equation over `μ`.

### Two classes and an invisible hook

If `τ` occurs in no surviving ordinary essential contour, Claim 74 exposes it
as the first arrow on its side of the contour over `μ`.  Apply the source-unit
change `(1.2)` to `τ`.  No protected ordinary contour contains that arrow, so
all previous literal equalities remain unchanged.

### Two classes and a companion hook

Suppose `τ=γ` also occurs in a surviving ordinary contour.  By Claim 74 it is
again an initial arrow there.  There are at most three arrows at its source;
write them

```text
β,                     γ=τ,                     δ.        (2.2)
```

The killed contour ray is `β∨γ` by Claim 73.  The join and replacement
argument of Claims 72--75 gives exactly the two possibilities needed here.

1. The arrow `β` is an efficient replacement invisible on every surviving
   ordinary contour.  Choose a source unit `L` with
   `L ε(q)=ε(p)` and replace `β` by `Lβ`.
2. The companion `δ` is the efficient replacement.  Every surviving ordinary
   contour containing one of `γ,δ` has the other as its opposite initial
   arrow.  Choose `L` as in `(1.2)` and replace both

   ```text
   γ↦Lγ,                     δ↦Lδ.                        (2.3)
   ```

In the first case the correction is absent from every protected equation.  In
the second case a protected equality `ε(γu)=ε(δv)` becomes

```text
L ε(γu)=L ε(δv),                                         (2.4)
```

so it remains literally true.  A contour over the killed ray contains the
selected arrow on just one side, and the chosen unit makes that equality
literal.  Notice that `(2.3)` uses the same unit, not inverse units.  No
commutative linearization is being taken.

The cohook step is the target-unit dual.  These are precisely the local
one- and two-class branches of the finite elimination in Claim 75; the
three-class branch of the general contour-function theorem is absent here by
Claim 39.

## 3. Termination and simultaneous equality

The elimination measure is the finite number of tackle--ray pairs used in
Claim 75.  Killing the maximal ray in `(2.1)` strictly lowers it, and no new
factorization among surviving rays is created.  Hence the recursion
terminates.

At each return step Section 2 makes the current ordinary contour literal
while preserving every ordinary contour made literal in the residue.  At the
end, the two chosen representatives of every ordinary essential contour have
equal values.  Interlacement by common nonzero contexts then gives equality
for every ordinary residual contour representative needed in the
semi-normalization.

All changes are multiplication of ordinary-quiver arrow representatives by
corner units, so every arrow remains in its prescribed irreducible ray.
Claim 71 supplies the stronger pathwise invariant: every ordinary arm remains
nonzero in its prescribed common ray throughout.

## What this theorem does not preserve

An arrow used in `(1.2)` or `(2.3)` may also occur in a singular pair
`fγ=0`.  Replacing `γ` by `Lγ` can make `fLγ` nonzero; compensating with
`f↦fL⁻¹` can in turn affect another contour.  Likewise, the present
elimination is allowed to disturb a completed fold or a genuine bridge.
Therefore the theorem is not yet the semi-normalization theorem required by
Claim 22.

This separates the remaining obstruction exactly: ordinary-contour overlap
itself needs neither a diamond census nor an acyclic selected-port graph.  The
only unresolved compatibility is relative propagation through singular zero
pairs, followed by restoration of the already isolated fold and bridge
blocks.

## Canonical implications

- All ordinary residual contours can be made literally equal simultaneously
  by exact endpoint-unit changes.
- Overlap among ordinary contours is handled by efficient-tackle residue
  elimination; no clean-diamond classification is required.
- The remaining semi-normalization problem is relative to the
  arrow-disjoint singular pairs and the completed fold/bridge subsystem.
