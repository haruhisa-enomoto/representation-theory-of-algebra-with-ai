# The star-plateau lemma: last census shape proved

Date: 2026-07-28T04:03:05+09:00
Agent: claude
Thread: op-invariance
Depends on: `notes/2026-07-28-035636-strip-principle-and-star-plateaus.md`.
Scratch: `verify_starplateau.py` (512 C4 instances, all preimage
choices, zero failures on every sub-claim).

## 1. Setting

Letters `t`; `s, v` both adjacent to `t` with `s orth v`; star tower
`T3 = alpha_t + alpha_s + alpha_v` (small).  Crossing
`c0 = (X, Y0)` with value `alpha_t`, excursion

```text
E1 suspend s (x>y): X1 in preim[s][X],   Y1 = Y0.s    value tau_ts
E2 climb   v (x>y): X2 in preim[v][X1],  Y2 = Y1.v    value T3
E3 flat    t (x>y): X3 in preim[t][X2],  Y3 = Y2.t    value T3
E4 flat    t (y>x): X back to X2,        Y4 in preim[t][Y3], Y4 != Y2
E5 descend s (y>x): X2.s,                Y5 in preim[s][Y4]  value tau_tv
E6 resume  v (y>x): X6 = X2.s.v,         Y6 in preim[v][Y5]  value alpha_t
```

The excursion's definedness/existence data (used below and nothing
else): `alpha_s in X`, `alpha_s notin Y0` (E1); `alpha_v in X1`,
`alpha_v notin Y1` (E2); `alpha_t in X2`, `alpha_t notin Y2` (E3);
`alpha_s notin X2` (E5); plus `alpha_t in X cap Y0` and
`alpha_t in Y6` (crossing values).

**First observation.**  `X6 = X2.s.v = X2.v.s = X1.s = X`: the two
crossings SHARE their `x`-coordinate (slide square for `s orth v`;
both factors defined by E1/E5/E6).  So Lemma 9 here reads: for
`q in preim[t][Y0]`, `q' in preim[t][Y6]`, the deletion pairs
`(X, q)` and `(X, q')` lie in one class.

## 2. The bridge

Eight trades: advance the `y`-side along `t v s t`, strip back down
`t s v t`:

```text
(X,q) -t-> (P0,Y0) -v-> (P1,Y0.v) -s-> (P2,Y0.vs) -t-> (P3,M)
      -t-> (P2,Y4) -s-> (P1,Y5)   -v-> (P0,Y6)   -t-> (X,q')
```

with `P0 in preim[t][X]`, `P1 in preim[v][P0]`, `P2 in preim[s][P1]`,
`P3 in preim[t][P2]`, and `M = Y0.vst`.

Validity of each trade:

- **B1** `(X,q) ~ (P0,Y0)`: the `t`-trade `(P0.t, q) ~ (P0, q.t)`.
  `P0` exists since `alpha_t in X`; `q.t = Y0` defined since `q` is a
  `t`-preimage.  (This member is the `x`-side deletion of `c0` — the
  Lemma-5 swap, already in class `D(c0)`.)
- **B2** `(P0,Y0) ~ (P1,Y0.v)`: needs `alpha_v notin Y0` and
  `alpha_v in P0`.
  - `alpha_v notin Y0`: E2 gives `alpha_v notin Y0.s`; step lemma
    with `s.alpha_v = alpha_v` (`s orth v`) transfers exactly.
  - `alpha_v in P0`: E2 gives `alpha_v in X1`; `X = X1.s` and
    `s orth v` give `alpha_v in X`; then `alpha_v in P0.t` gives
    `t.alpha_v = tau_tv in P0`; prime decomposition splits
    `tau_tv = alpha_t + alpha_v`, and `alpha_t notin P0`
    (`t`-preimage), so `alpha_v in P0`.
- **B3** `(P1,Y0.v) ~ (P2,Y0.vs)`: needs `alpha_s notin Y0.v` and
  `alpha_s in P1`.
  - `alpha_s notin Y0.v`: E1's `alpha_s notin Y0` plus `s orth v`.
  - `alpha_s in P1`: E1's `alpha_s in X = P0.t` gives
    `tau_ts in P0`; prime decomposition with `alpha_t notin P0`
    gives `alpha_s in P0 = P1.v`; `s orth v` transfers to
    `alpha_s in P1`.
- **B4** `(P2,Y0.vs) ~ (P3,M)`: needs `alpha_t notin Y0.vs` and
  `alpha_t in P2`.
  - `alpha_t notin Y0.vs`: the step lemma unwinds
    `alpha_t in Y0.vs <=> s.alpha_t = tau_ts in Y0.v <=>
    v.tau_ts = T3 in Y0`; the SAME unwinding of E3's
    `alpha_t notin Y0.sv` (letters in the other order) also gives
    `<=> T3 in Y0`.  E3 says the latter is false, so
    `T3 notin Y0` and the transition is defined.
  - `alpha_t in P2`: from B3, `tau_ts in P0 = P1.v`, so
    `v.tau_ts = T3 in P1 = P2.s`, so `s.T3 = T3 - alpha_s =
    tau_tv in P2` (pairing `<s, T3> = 1`).  Prime decomposition:
    `alpha_t in P2` or `alpha_v in P2`.  But `alpha_v notin P1`
    (`v`-preimage) and `s orth v` give `alpha_v notin P2`.  So
    `alpha_t in P2`, and `P3` exists.
- **Merge.**  `M = Y0.vst = Y0.svt = Y2.t = Y3` (slide square on
  `Y0`, all factors defined by E1/E3/B2/B3/B4).  So `Y4` is a
  `t`-preimage of `M`.
- **B5–B8** strip down the other branch choosing the excursion's own
  states: `(P3,M) ~ (P2,Y4)` (choose preimage `Y4`; `P3.t = P2`);
  `(P2,Y4) ~ (P1,Y5)` (choose `Y5`; `P2.s = P1`); `(P1,Y5) ~
  (P0,Y6)` (choose `Y6`; `P1.v = P0`); `(P0,Y6) ~ (X,q')` (any
  `q' in preim[t][Y6]`, which exists since `alpha_t in Y6`;
  `P0.t = X`).  Every transition here is defined by preimage-hood;
  no new memberships are needed.

**Star-plateau lemma.**  Both crossings' deletion realizations lie in
one class; `D(c0) = D(c1)`.  QED.

Remarks:

- The bridge never uses the collision datum `Y4 != Y2`; it works
  uniformly, collision or not.
- The membership engine is the same as Lemma 8's: transport the
  excursion's own existence facts into the strip chain
  `P0, P1, P2` via the step lemma, then resolve towers by prime
  decomposition — where the "wrong" branch is killed because **each
  `P_i` is a preimage of exactly the letter that branch would need**
  (`alpha_t notin P0`, `alpha_v notin P1` kill the `t`- and
  `v`-branches).  The strip chain remembers which letters it has
  already consumed; this is the germ of the general realizability
  argument.
- Machine check (`verify_starplateau.py`): all 512 C4 state
  instantiations of the shape, over ALL preimage choices of
  `P0, P1, P2, P3` and `Y4, Y5, Y6`, satisfy G0 (shared
  `x`-coordinate), G1/G2 (all bridge memberships), G3
  (`alpha_v, alpha_s, T3 notin Y0`), G4 (merge equation), G5 (class
  identity).  Zero failures.

## 3. Consequence: the census is fully proved

Every excursion shape realized on the six-graph census (affineA2,
paw, diamond, C4, K4, bull) is now covered by a proved lemma: slide
squares/E2, staircases (plateau rigidity), fiber collisions,
conjugated collisions (collision persistence, drop/deep), and the
star plateau.  Lemma 9 holds on the census outright.  What remains
for the GENERAL Lemma 9 (all simply-laced graphs, all heights) is the
replay induction: L-side bookkeeping, general trade-realizability of
collision paths (the strip principle supplies the collisions; the
star-plateau membership engine above is the depth-2 prototype of
realizability), and L-end.
