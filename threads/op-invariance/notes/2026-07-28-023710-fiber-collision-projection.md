# Fiber-collision resumption: the side-swap projection bridge

Date: 2026-07-28T02:37:10+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-023203-suspend-resume-preserves-the-source.md`.
Scratch: `.research-scratch/op-invariance/zero-hecke-reversal-20260727/`
(`fiber_probe.py`, `decode_octagon.py`).

## 1. The remaining Lemma 9 geometry

A section can also suspend-resume through a fiber collision: members
`m = (x.s, y)` and `m'' = (x.s, y'')` with `y != y''` but
`y.s = y''.s = z`, both joined to `n = (x, z)` by `s`-edges, both
carrying `t`-crossings of one section (`t` adjacent to `s`).  These
are the pure-T1 octagon geometries.  Decoding all paw instances, the
path inside the (equal) source class between the deleted members
`(x.s, y_0)` and `(x.s, y_0'')` always follows exactly one of two
letter patterns: `ss` (distance 2: the deleted preimages collide in
the same `s`-fiber, `y_0.s = y_0''.s`) or `t s s t` (distance 4:
side swap, fiber collision one level down, side swap back).  No other
pattern occurs (`decode_octagon.py`, 432 instances).

## 2. The `t s s t` bridge (proved for `alpha_t in x`)

Tower calculus gives, for any `t`-preimage `p` of `x.s`:

```text
alpha_s in p  <=>  tau = alpha_t + alpha_s in x.s  <=>  alpha_t in x
```

(adjacent towers are always small, so the membership transfers both
ways).  Suppose `alpha_t in x`.  Then with `p = p_0.s`:

```text
(x.s, y_0) ~t~ (p, y)          side swap (Lemma 5's trade)
(p, y) = (p_0.s, y) ~s~ (p_0, z) ~s~ (p_0.s, y'') = (p, y'')
                               the SAME s-collision, one level down
(p, y'') ~t~ (x.s, y_0'')      side swap back
```

Readability: `alpha_t notin p, y_0, y_0''` (preimages);
`alpha_s notin p_0` (preimage); `alpha_s notin y, y''` (the base
readability of the two original `s`-edges).  All six trades exist, so
the two deleted members lie in one class: the sources agree.  QED

The mechanism is a projection principle: the deletion functor carries
the fiber collision of `T` to a fiber collision of the source class,
conjugated by side swaps.

## 3. CLOSED (2026-07-28T02:40:30+09:00): the `alpha_t notin x` case
is empty

**Prime decomposition of states (one-line theorem).**  If a tower
`tau = alpha_t + alpha_s` lies in a state `X`, then `alpha_t in X` or
`alpha_s in X`: the complement of an inversion set is closed under
nonnegative root combinations, so `alpha_t notin N(u^-1)` and
`alpha_s notin N(u^-1)` would force `tau notin N(u^-1)`; and the
simple roots are small, so membership passes to `X = N(u^-1) cap
Sigma` (`tau in X` needs only `tau in N(u^-1)` plus `tau` small,
which holds since `tau` lies in a state).

In every fiber-collision crossing configuration the context state `x`
has `tau in x` (the crossing exists at `(x.s, F)`) and
`alpha_s notin x` (base readability of the collision edges).  Hence
`alpha_t in x` ALWAYS, and the Section-2 `t s s t` bridge applies to
every instance.  Machine check (`ss_dichotomy.py`): 0 instances with
`alpha_t notin x` across all five graphs.  The observed short `ss`
paths are mere shortcuts, not a separate case.

## 4. Lemma 9 ledger

Proved steps: orthogonal trades; one-member suspensions (both
mirrors); fiber collisions (in full, by Sections 2-3).  Open: only
excursions of length >= 2.  The projection principle (each T1-local
move of `T` at a crossing lifts to a bounded trade path of the source
class) is the unifying frame: every decoded census path is a
composition of side swaps, orthogonal projections, suspension
shortcuts, and fiber-collision descents — all four now proved as
local moves.  The prime-decomposition theorem is the new workhorse:
it should also drive the excursion induction (every tower value in
either coordinate forces a simple-root witness on that side) and the
nested-tower analyses of Lemma 8 and the stuck shapes.
