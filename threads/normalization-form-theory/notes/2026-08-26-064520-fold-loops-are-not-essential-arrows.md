# Fold loops are not essential arrows

Date: 2026-08-26T06:45:20+09:00
Agent: codex
Status: proved/agent

## Proposition 170

Let `r:b→b` be the base loop of a completed order-two folded carrier in
`P=ray(A)`.  Then `r` is not an essential arrow: there is no essential
contour of the form

```text
(w,ru)                    or                    (w,ur)    (170.1)
```

in which `r` occurs exactly once on the displayed side.

Claim 64 proves this for nondeep essential contours.  The point here is to
close the deep case using the independently proved isolation law of claim 69.

## 1. The looped side cannot leave the carrier

By duality it is enough to consider an essential contour `(w,ru)`.  Its
initial object is `b`; write `y` for its terminal object.  Since `ru≠0`, the
dual crossing law of claim 66 implies that `y` lies on the folded carrier:
if `y` were outside, then `rP(b,y)=0`.

Every prefix of the path `ru` is nonzero.  If `u` first left the carrier and
reached an outside object `z`, that prefix would give a nonzero product in
`rP(b,z)`, again contradicting claim 66.  Thus `u` is entirely supported on
the folded carrier.

## 2. The parallel side cannot leave the carrier

Suppose that the parallel nonzero path `w:b→y` meets an outside object `z`.
Its prefix gives `P(b,z)≠0` and its suffix gives `P(z,y)≠0`.

If `y` is a nonbase carrier vertex, the dual lateral law in claim 69 says
that `P(b,z)≠0` forces `P(z,y)=0`, a contradiction.

It remains to exclude `y=b`.  We first record the small base-to-base
corollary of claim 69:

```text
z outside the carrier  ⇒  not(P(b,z)≠0 and P(z,b)≠0).   (170.2)
```

Indeed, if both Hom spaces were nonzero, claim 69 would kill `P(x,z)` and
`P(z,x)` for every nonbase carrier vertex `x`.  In the relative corner on
`{b,x,z}`, the full paths in the two remaining Hom spaces must therefore be
relative arrows `c:b→z` and `g:z→b`.  Together with `r,e,l`, their separated
graph is affine `D̃₅`: the vertices `b⁺` and `b⁻` are adjacent trivalent
vertices, with two leaves at each.  Its radical-square-zero quotient is
representation-infinite, contradicting representation-finiteness of the
corner.  This proves `(170.2)`.

When `y=b`, the prefix and suffix of `w` through `z` contradict `(170.2)`.
Thus `w`, like `ru`, is entirely contained in the folded support.

## 3. The only primitive comparison on the support

The completed folded support has the loop `r`, the oriented cycle

```text
U=beta u' delta,
```

and the single primitive nonzero path comparison

```text
U=r².                                                    (170.3)
```

All other equal nonzero support paths are obtained by a proper left or right
whisker of `(170.3)`; the seam relation is zero and creates no nonzero
contour in `P`.  Therefore the only essential contour contained in this
support is the unwhiskered fold contour `(U,r²)` itself.  On its loop side,
`r` occurs twice.

Both paths of `(170.1)` have just been confined to the support, so their
essential contour must be `(U,r²)`.  This contradicts the assumption that
`r` occurs exactly once.  The terminal-loop case is dual, and Proposition
170 follows.

## Canonical implications

- Strengthen claim 64 from nondeep contours to all essential contours.
- In Roiter's scalar-holonomy construction, every correction may be supported
  on essential arrows and therefore can be chosen to fix all marked fold
  loops.
- A scalar correction on the ray category will consequently preserve the
  extra marked seam comparisons in `P_Y`.
