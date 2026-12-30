# Characteristic-two carrier corrections are triangular

Date: 2026-08-26T03:57:24+09:00
Agent: codex
Status: proved/agent

## Propositions 161--162

In characteristic two, the zero-preserving folded correction of claim 60,
the simultaneous diamond correction of claim 58, and the bridge propagation
of claims 44--45 can be performed in that order without feedback.

More precisely, begin with the global zero-detecting lift. Correct every
noncritical fold, compensate its incident singular pair, and retain the
binary cubic mark on each critical fold. Apply claim 58 to the resulting
zero-detecting lift, choosing a forward arrow from a private bidirected pair
of every diamond. None of these selected arrows is a folded-cycle arrow, so
the diamond correction leaves every folded return unchanged. Finally keep
the loop at a folded bridge anchor fixed and propagate loop representatives
along its bridge path; an unanchored bridge path is propagated from an
arbitrary root. This leaves both folds and diamonds unchanged.

Consequently there is one arrow lift for which simultaneously:

1. ordinary zero paths are exactly the zero ray paths;
2. every diamond contour is scalar;
3. every unramified bridge equality is literal;
4. every noncritical folded return is `r^2`; and
5. every critical folded return is, after scalar normalization, either
   `r^2` or `r^2+r^3`.

This solves the global carrier-compatibility problem. It does not yet turn
the marked local products into a multiplicative basis or prove scalar
holonomy for the marked base category.

## 1. Diamond correction arrows cannot be folded-cycle arrows

Write the exact diamond of claim 55 as

```text
t --a--> y --b--> x,          t --g--> z --d--> x,
x --lambda--> y --kappa--> t.                              (161.1)
```

Claim 58 chooses `a` or `b` from a private bidirected pair. Thus the reverse
quiver arrow between the same two endpoints is also present: `kappa` reverses
`a`, and `lambda` reverses `b`.

Suppose one selected arrow lay on a completed folded cycle. Both its
endpoints would be vertices of that folded carrier. Claim 34 says that the
only quiver arrows between distinct support vertices are the displayed
oriented-cycle arrows. Since the reverse diamond arrow is also present, the
folded cycle would have length two. Its support would then consist of those
two endpoints, one of which is the folded base and hence carries the
primitive quiver loop `r`. But claim 55 says that the full quiver on the
four diamond vertices has exactly the six arrows in `(161.1)`, and in
particular no quiver loop. This contradiction proves

```text
every private diamond correction arrow is outside every folded cycle.     (161.2)
```

The argument deliberately proves only what normalization needs. A diamond
may a priori meet a folded cycle along part of its one-way plain arm `g,d`;
no correction in claim 58 uses those arrows.

## 2. Fold correction followed by diamond correction

Apply claim 60 first. Each compensating singular partner is external to the
fold whose first cycle arrow was changed. It cannot lie on another folded
cycle, because it shares an endpoint with the first carrier while distinct
folded carriers are vertex-disjoint. Hence the prescribed fold returns are
already fixed after the compensation stage.

The result is again a global zero-detecting lift. Claim 58 is therefore
applicable without any extra hypothesis: it changes one private bitransit
arrow per diamond and makes every diamond contour scalar while preserving
every zero path. By `(161.2)` none of these changes occurs in a folded
cycle product. Thus it cannot change a cubic fold coefficient or a folded
seam. The two stages are triangular rather than simultaneous.

Notice that a compensating arrow may itself occur in a diamond. This causes
no difficulty. Claim 58 starts from the already compensated lift and clears
the resulting diamond comparison. Its later changes are bitransit, whereas
singular-pair arrows are not bitransit, so they do not reopen the compensated
zero products.

## 3. Marked folds anchor bridge propagation

The incidence graph of unramified bridges is a disjoint union of directed
paths by claim 44. Claim 45's characteristic-free structural argument says
that one such path contains at most one folded base. A nonbase folded vertex
cannot lie on a bridge path, because every bridge vertex carries a quiver
loop and claim 34 forbids such a loop at a nonbase folded vertex.

For a bridge component with a folded base, keep its already chosen loop
representative fixed. Transport it forward and backward through the
bitransit bridge arrows. With at most one anchor there is no compatibility
equation. For an unanchored component choose any root loop and propagate.
Exactly as in claim 44, only bitransit quiver loops change, so zero detection
is preserved.

No diamond vertex carries a quiver loop by claim 55. Hence this final stage
changes no diamond arrow and no diamond comparison. It also changes no
folded base loop, so all unmarked and marked fold returns remain as fixed in
Section 2.

## Canonical implications

- Fold, diamond, and bridge normalization is globally compatible in
  characteristic two.
- The remaining problem is no longer an arrow-correction incidence problem.
  It is the intrinsic construction of the marked base category and removal
  of its scalar multiplication cocycle.
