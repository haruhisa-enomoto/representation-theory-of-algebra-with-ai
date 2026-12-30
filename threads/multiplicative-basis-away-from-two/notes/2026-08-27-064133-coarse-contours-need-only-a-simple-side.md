# Coarse contour reduction needs only a simple side

Date: 2026-08-27T06:41:33+09:00
Agent: codex
Status: proved/agent

## Statement

Every nondeep essential contour in the mild minimal-counterexample setting
is, up to reversal and interlacement, one of the following:

1. a completed order-two fold;
2. a genuine unramified bridge; or
3. a comparison

   ```text
   u ∼ Gρⁿ,                                               (0.1)
   ```

   where `G` is the full endpoint Hom generator and `u` is a simple path.

In case 3, every nonempty proper segment of `u` is the full generator of its
endpoint Hom-space, and the two sides of `(0.1)` share no arrow.  Thus the
terminal arrow of the simple side occurs exactly once in that row and is a
legal single-occurrence correction port in Claim 41.

This is the full coarse reduction needed for normalization.  It does not
classify the simple-side case as a diamond.

## 1. Choose the canonical endpoint path

Let the contour have common ray `r:a→b`.  By Claim 1, at least one endpoint
controls the full Hom-space.  We may orient the contour so that the target
`b` controls it and `rρ≠0` for the target parameter `ρ`.  Indeed, if the
source is the only controlling endpoint while a target extension is
nonzero, that extension is a positive source layer, so the first source
extension is nonzero as well; dualizing then gives the required orientation.

Let `G:a→b` be the full generator.  Target control gives a unique exponent
`n≥0` with

```text
r=Gρⁿ.                                                    (1.1)
```

Choose a stable path `p` with this ray and endpoint form.  Claim 39 says that
the stable paths with ray `r` have at most two interlacing classes.  The two
contour sides occupy two different classes, so `p` belongs to one of them.
Replacing that side inside its interlacing class reduces the contour to

```text
u ∼ p,                   ray(p)=Gρⁿ.                      (1.2)
```

## 2. A nonsimple other side is a bridge or fold

Suppose `u` is nonsimple.  Claim 55 migrates it to one of the endpoint
forms

```text
λᵐG                    or                    Gρᑫ,         (2.1)
```

with positive displayed exponent.  The second form has the same target
valuation as `(1.1)`, hence `q=n`; it belongs to the class of `p` and would
interlace the two contour sides.  Therefore only the first form can occur.

We have obtained an essential two-endpoint comparison

```text
λᵐG ∼ Gρⁿ.                                               (2.2)
```

If the endpoints are distinct, Claims 51--52 reduce `(2.2)` to a genuine
unramified bridge; every ramified case collapses to a one-object fold.  If
the endpoints coincide, the full generator is the identity and `(2.2)` is
already a pure corner-power contour, hence the order-two fold of Claims
52--53.  These are cases 1 and 2 of the statement.

Consequently every contour not already handled by folds and bridges has a
simple side `u`.

## 3. Proper simple-side segments are full

Assume we are in the remaining simple-side case and let `c:x→y` be a
nonempty proper segment of `u`.  If its ray were below the full generator
`H` of `P(x,y)`, endpoint control would write it as

```text
θˢH                    or                    Hηᵗ          (3.1)
```

with a positive exponent.  Replace `c` by a stable path for `(3.1)` inside
the nonidentity complementary context in `u`.  The new path `u'` remains in
the interlacing class of `u`, has ray `r`, and is nonsimple because the
inserted corner path repeats one endpoint of `c`.

Claim 55 migrates `u'` to a global endpoint form.  A target form is the
class of `Gρⁿ` and contradicts essentiality; a source form produces the
bridge/fold alternative of Section 2.  Both are excluded in the remaining
case.  Thus every proper segment of `u` is full.

Finally, `u` has length at least two.  If it were one arrow, its common ray
would be irreducible, so every stable path with that ray would be the same
arrow and no essential contour would exist.  Every arrow of the simple path
`u` therefore has at least one endpoint which is an internal vertex of
`u`.  If that arrow also occurred in `Gρⁿ`, the same vertex would be
internal there, contrary to the common-cut theorem, Claim 54.  Hence the two
sides share no arrow.  Since a simple path has no repeated arrow, its
terminal arrow occurs exactly once in the two displayed words.  Claim 41 may
correct the row at that target port.

## Canonical implications

- The local structure theorem needed for semi-normalization is the
  fold/bridge/simple-side trichotomy, not the full dumbbell--penny-farthing--
  diamond classification.
- Every residual contour row has an exposed single-occurrence correction
  port.
- What remains is global compatibility among these exposed simple-side
  ports and preservation of the already normalized fold/bridge subsystem.
