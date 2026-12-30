# Noncritical folds correct with singular-pair compensation

Date: 2026-08-26T03:47:58+09:00
Agent: codex
Status: proved/agent

## Result

Assume `char(k)=2` and start from a global zero-detecting lift.  On every
completed order-two folded carrier write

```text
u=beta u' delta,       delta beta=0,
U=r^2+b r^3,           r^4=0.                           (160.1)
```

If the inserted seam ray `delta rho beta` is zero, change the first cycle
arrow by

```text
beta' = beta-b r beta.                                 (160.2)
```

After compensating the unique partners of any singular pairs incident with
the changed arrows, all zero ray paths still have ordinary product zero and
the noncritical folded returns become literal squares simultaneously.

At a critical seam, no cycle-arrow change is made.  Its return remains

```text
r^2                  or                  r^2+r^3         (160.3)
```

after scalar normalization.  Thus the characteristic-two cubic mark can be
retained at exactly the critical sites without sacrificing global zero
detection.

This result solves zero-path preservation for the folded corrections.  It
does not yet prove compatibility of the compensating external arrow changes
with all diamond contour equalities.

## 1. Local effect at one fold

Claim 38 computes the exact correction matrix.  In characteristic two,
changing `(160.2)` sends

```text
b -> b-b=0,
delta beta -> -b delta r beta.
```

At a noncritical seam `delta rho beta=0`, zero detection identifies
`delta r beta=0`, so the seam stays literally zero and the return becomes
`r^2`.  At a critical seam the same change would make the seam nonzero, so
we do not make it.  The loop change `r->r+c r^2` has coefficient `2c=0` and
cannot alter `b`.  Therefore `(160.3)` is the exact local orbit list; scalar
changes normalize every nonzero `b` to one.

## 2. Prescribed fold changes meet singular pairs sparsely

Distinct completed folded carriers are vertex-disjoint by claims 35 and 42.
Their selected first cycle arrows consequently have disjoint endpoint sets;
in particular, two selected arrows cannot be the two composable arrows of
one singular pair.

The singular-pair theorem behind claim 36 says more: all singular pairs form
an arrow-disjoint matching.  Hence each changed `beta` belongs to at most one
singular pair, and no singular pair contains two prescribed fold changes.

The folded seam itself causes no hidden exception.  At a noncritical site it
is identically zero for every pair of representatives and is not singular;
equation `(160.2)` keeps it zero by Section 1.  The two adjacent products on
the oriented cycle are nonzero.  Thus any singular partner of `beta`, if it
exists, is an external arrow and does not lie on a folded return.

## 3. Compensate the unique partner

For a singular pair with ordinary representatives `f,g` and `fg=0`, changing
one member inside its ray only inserts an automorphism at the middle object
and harmless automorphisms at the two outer objects.  Multiply the unchanged
partner by the inverse middle automorphism.  The adjusted pair still has
product zero and both arrows remain representatives of their original rays.

This is the categorical unit-cancellation lemma compiled as

```text
exists_zeroSecond_for_first
```

in `CriticalFigure16Pairs.lean`; the opposite-category statement handles a
prescribed change in the other position.

Apply this compensation to every singular pair hit by `(160.2)`.  The
matching and Section 2 make all choices independent.  Leave every untouched
singular pair at its old zero representatives.

## 4. Recover global zero detection

Every zero ray path contains a singular length-two factor, by the exact
critical-spine theorem used in claim 36.  After Section 3 every such factor
still has literal ordinary product zero.  Hence every zero ray path remains
zero.  Conversely a nonzero ray path cannot acquire zero ordinary product
under same-ray representative changes, by the ray-product dichotomy.

Thus the corrected lift is again globally zero-detecting.  The fold changes
are simultaneous because their supports are vertex-disjoint, and the
compensations do not alter any folded cycle path.

## Canonical implications

- Noncritical characteristic-two folded returns normalize to ordinary
  squares without an external-zero-path gap.
- Critical folded sites retain exactly the binary cubic mark.
- The remaining characteristic-two compatibility question is narrower:
  compensating arrows may occur in ordinary diamond comparisons, so one must
  either show that those effects are scalar/correctable or solve the combined
  diamond--singular matching system.
