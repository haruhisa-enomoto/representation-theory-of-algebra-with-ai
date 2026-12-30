# Drift-corner swallowing, the coherent funnel closure, and one-sided Pagoda slices

Date: 2026-08-05T12:23:02+09:00
Agent: claude

Status: the swallowing lemma, the coherence dichotomy, and the `t=1` matrix
factorization are `proved/agent`; the full `t`-line outcome classification and
the Pagoda slice growth are `verified-computationally` with exact scope; the
`(2,2)` slice dimension and Groebner basis are `proved/agent` and
machine-confirmed.

All products are in traversal order and all modules are right modules.  The
field is `GF(1009)` for computations; the hand proofs work over any field
with `q != 0, -1`, `q` not a root of unity where stated.

## 1. The drift corner and the swallowing lemma

Let the corner be the quantum exterior algebra
`L_q = k<u,v>/(u^2, v^2, vu - q uv)`, the classical Liu--Schulz drift engine.
Consider any algebra `A` on vertices `x, y` with arrows `a:x->x`, `b:x->y`,
one or more arrows `c_i:y->x`, loops `u,v` at `y`, such that

```text
e_y A e_y = L_q,
e_y A e_x has basis {c_i, u c_i, v c_i, uv c_i}.          (*)
```

For `0 != lambda in k` put `Z_lambda = P_y/(u - lambda v)A`.

**Lemma (drift swallowing).**  Under `(*)`,

```text
ann_{P_y}(u - lambda v) = (u + q lambda v) A,
```

so `Omega(Z_lambda) ~= Z_{-q lambda}`, and every syzygy of `Z_lambda` has
top a single copy of `S_y`.  Hence `Ext^i(Z_lambda, S_x) = 0` for every
`i >= 1`: the `Z`-family never returns to the marked vertex.

*Proof.*  Left multiplication by `u - lambda v` on the basis `(*)` and on
`{e_y, u, v, uv}` kills exactly `u + q lambda v` (since
`(u-lambda v)(u + q lambda v) = q lambda uv - lambda vu = 0`), `uv`, the
combinations `u c_i + q lambda v c_i = (u + q lambda v)c_i`, and `uv c_i`.
These are precisely the elements of the right ideal `(u + q lambda v)A`,
which is generated at `y`.  The bridge columns are swallowed because the
socle elements `uv c_i` and the middle combinations lie in the single
`y`-generated ideal.  QED

The lemma is the exact reason a nonperiodic parameter-drift corner is
promising for the Extension Conjecture: any algebra of this shape whose
marked simple has some syzygy in `add{Z_lambda}` satisfies
`Ext^1(S_x,S_x) != 0` and `Ext^i(S_x,S_x) = 0` for all large `i`.  The
whole difficulty is the handoff.

## 2. Coherence for a single bridge and the closed `t`-line

Take one bridge pair `b, c` and the marked-theta shape

```text
a^2 = bc,   ab = b w,   ca = w' c,   cb = gamma uv,
w = s1 u + s2 v,   w' = t1 u + t2 v.
```

Overlap resolution (Bergman diamonds on `aab`, `caa`, `aaa`) forces:

- `gamma = s1 s2 (1+q)` or `b uv = 0`; and `gamma = t1 t2 (1+q)` or
  `uv c = 0`;
- the coupling relation `b(w - w')c = 0`.

Swallowing needs `uv c != 0`, hence `gamma = t1 t2 (1+q)` exactly.  If
`s1 s2 != t1 t2` then `b uv = 0`; if moreover the transports are fully
asymmetric (for example `w = u`, `w' = u + mu v`), the forced relation
`b v c = 0` makes `bv` a dead end, its syzygy splits off a naked `S_y`,
and the bare column `c` in `rad P_y` returns to `x` at every later stage.
This is a third failure mode beyond P40's periodic/split dichotomy: a
**naked-corner-simple return**.

After scaling normalization the coherent surface with `s1 s2 = t1 t2` is the
one-parameter family

```text
A(t):  w = u + v,   w' = t u + t^{-1} v,   gamma = (1+q) uv,
```

with the forced coupling `buc = t^{-1} bvc`.

**Theorem (closed stratum).**  Over `GF(1009)` with `q = 11` (a primitive
root), for all `1008` values `t in GF(1009)^*`:

- `t = 1`: `dim A = 18` and the second differential
  `d = [[a, b], [-c, -(u+v)]]` satisfies `d^2 = 0` identically (all four
  entries vanish by the relations, the corner entry because
  `(u+v)^2 = (1+q)uv = cb`), so `S_x` is one-periodic from degree one:
  the balanced matrix-factorization failure.
- `t = q^{-1} = 367`: strictly growing Betti numbers.
- all `1006` remaining values: `dim A = 16` and the exact vertex-x Betti
  profile `(1,1,1,0)` repeated through degree 20.  The Peirce dimensions
  give `dim P_x = dim P_y = 8`, and the dimension count
  `7, 9, 7, 1` for the syzygies forces `Omega^4(S_x) ~= S_x`: the minimal
  fourth syzygy is the one-dimensional `x`-socle `k uvc` of `P_y`, so
  `S_x` is exactly `Omega`-periodic of period four.

The generic-`t` failure identifies the precise obstruction: the funnel
narrows onto the `x`-socle `uv c` of `P_y` --- the same element whose
nonvanishing the swallowing lemma requires.  A successful handoff must keep
the syzygy wide enough to avoid the socle while still landing in the
`Z`-family.

Spot checks of the two-bridge matrix-transport extension (`c_1, c_2` with
`c_i a = sum_j T_ij c_j`, `T` a two-by-two matrix of linear forms with
`(T^2)_{12} = (T^2)_{22} = 0`, `(T^2)_{11} = gamma_1`,
`(T^2)_{21} = gamma_2`) produced only the same three outcome classes
(constant returns, period four, growth) on eight structured representatives,
including the lower-triangular and `F_C` families.  This family is **not**
closed; it has a five-parameter solution variety and remains live.

## 3. One-sided noncentral Pagoda slices fail by growth

For Booth's Pagoda NCCR `Lambda` (P37 notation), consider the noncentral
slices

```text
B(n,N) = Lambda/(bs, ta, l^N, m^N),
```

and the `(bs, at)` variant.  These are genuinely outside P37: the slice
ideal is not generated by central elements, though it contains the central
squares (`u^2 = (bs)^2 + s(bs)b` etc.), so `B` is a further noncentral
quotient of the central-squares slice and the relative Shamash argument does
not apply.

For `(n,N) = (2,2)` the Groebner completion closes by hand in about twenty
rules, giving `dim B = 20` with Peirce dimensions `6,4,6,4`; the engine
confirms this and the Betti start `(2,1), (2,3)`.  The kernel element
`(m;0;0)` of the first differential generates `mB` with
`ann_{P_2}(m) = mB`, so `mB` is one-periodic and the vertex-2 simple has
self-extensions in every degree; the total Betti numbers moreover grow
exponentially.  For `(n,N) in {(2,3), (2,4), (3,4)}` and both orientation
variants, the vertex-2 top multiplicities grow past 60 by degree 6 or 7.

The mechanism is sharp: finite-dimensionality forces a power of the marked
loop into the ideal (`y`-nilpotence fails otherwise, and the central element
`y^N = l^N + m^N` reaches both vertices), and a pure-power cutoff at the
marked vertex spawns a periodic or growing socle branch.  Any surviving
Pagoda-style realization must resolve the marked loop only through coupled
relations, with all pure cutoffs at auxiliary vertices.

## 4. The loop shadow and the categorical target

For any finite-dimensional algebra `A` with a loop at `x`, the ordinary
quotient `A/A(1-e_x)A` is a local algebra with nonzero nilpotent radical,
hence of infinite global dimension.  So the smooth-quotient singular
equivalence criteria (Chen; Kalck--Yang) never apply to an Extension
candidate: the loop's shadow `k[a]/(a^s)` always contaminates `D_sg(A)`.

The correct categorical statement of the goal: for `i` beyond the
stabilization degree, `Ext^i(S_x,S_x) = Hom_{D_sg(A)}(S_x, S_x[i])`, so an
Extension counterexample is exactly a finite-dimensional algebra whose
marked simple becomes a nonzero **eventually forward self-orthogonal**
object of the singularity category.  Every periodic singularity category
(all pure KLS folds, all hypersurface-type corners) is therefore useless,
while the stable category of `L_q` with its `Omega`-drift orbits
`Z_lambda -> Z_{-q lambda}` is the model strange category: for `q` of
infinite order, distinct orbit points align in at most one degree.  The
construction problem is to glue the marked vertex so that `S_x` is
attracted into a drift orbit --- the funnel families above fail by
narrowing onto the corner socle, not for a categorical reason.

## 5. Verification

- Program:
  [`verify_drift_funnel_closures.py`](../../../experiments/phantom-counterexample/verify_drift_funnel_closures.py)
- Manifest:
  [`drift-funnel-closures.json`](../../../results/phantom-counterexample/drift-funnel-closures.json)
- Engine: `qpa-rust 0.1.0` Python binding, Python 3.12, right modules,
  traversal-order products, `GF(1009)`, `q = 11`.
- Command:

```text
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/phantom-counterexample/verify_drift_funnel_closures.py
```

## Canonical implications

- Record the swallowing lemma as the reusable positive tool of the
  drift-corner route: the `Z_lambda`-family never returns to the marked
  vertex, uniformly in `lambda`, with no genericity needed in the tail.
- Close the coherent single-bridge quantum-exterior funnel `A(t)` for all
  `t` (three failure modes: balanced matrix factorization, growth at
  `t = q^{-1}`, socle-collapse period four generically).
- Close the one-sided noncentral Pagoda slices `B(n,N)` for the listed
  `(n,N)` in both orientations.
- A viable drift-corner candidate must (i) put every pure-power cutoff at
  auxiliary vertices, (ii) keep `uv c_i != 0` for swallowing, (iii) avoid
  dead-end bridge elements (no forced `b v c = 0`), and (iv) prevent the
  syzygy funnel from narrowing onto the corner `x`-socle.  The two-bridge
  matrix-transport variety and resolution-driven design (solving structure
  constants so that a prescribed syzygy lands in `add{Z_lambda}`) remain
  live.
