# Cut separation proves the letter-exchange lemma for all distinct letters

Date: 2026-07-28T01:52:58+09:00
Agent: claude
Thread: op-invariance
Depends on: claim 25 and
`notes/2026-07-28-014736-elementary-lemmas-for-r-connectivity.md`.
Scratch: `.research-scratch/op-invariance/zero-hecke-reversal-20260727/`.

## 1. Unified Lemma 6 (proved): letter exchange, any `t != r`

Let `(u,v)` be a member of `T` with simples
`alpha_t, alpha_r in u cap v`, `t != r` (so `m(t,r) in {2,3}` in the
simply laced case).  Then `D_t(u,v)` and `D_r(u,v)` have a direct
common predecessor.

*Proof.*  Both `alpha_t, alpha_r in N(m^-1)` for any element `m`
realizing `u = A(m)`, so the parabolic coset factorization gives
`m = m_1 w_0(t,r)` with the full dihedral suffix.  Choose the reduced
realization ending in `t`: `u = A(a' t)` with `a' = m_1 w_0 t` (the
element `w_0 t` has right descent `r`), and set `w = A(a')`; then
`alpha_r in w` and `alpha_t notin w`.  Symmetrically realize
`v = A(m_2 w_0)` with the reduced word ending in `r`, set
`z = A(m_2 w_0 r)`; then `alpha_t in z` and `alpha_r notin z`.  Now
`P = class[(w, z)]` has two crossings:

```text
(w, z) --t, x-side--> (w.t, z) = (u, z)      alpha_t in z blocks
(w, z) --r, y-side--> (w, z.r) = (w, v)      alpha_r in w blocks
```

`(u, z)` lies in `D_r` because `z` is a `U_r`-preimage of `v` (Lemma 5
preimage independence), and `(w, v)` lies in `D_t` because `w` is a
`U_t`-preimage of `u`.  QED

The point is cut separation: the `t`-deletion is realized on the past
side of the cut and the `r`-deletion on the future side, so they
commute even for adjacent letters — the braid relation is never
applied.  For `t = r` the construction is impossible
(`alpha_t in z setminus w` and `alpha_t in w setminus z` conflict),
and the census confirms the obstruction is real: all 63 naive
common-ancestor failures are same-letter twins.  Measured check on
paw: 100 of 100 adjacent-letter same-member pairs are direct, and the
decoded common predecessor is exactly the predicted
`(A(m_1 w_0 t), A(m_2 w_0 r))` interleaved-suffix pair.

## 2. Orthogonal transport (proved)

If members `m = (x.s, y)` and `m' = (x, y.s)` are T1-adjacent inside
`T` and `m` carries a `t`-crossing with `<alpha_s, alpha_t> = 0`,
`s != t`, then `m'` carries the `t`-crossing too and the source
classes coincide: `D_t(m) = D_t(m')`.

*Proof.*  `alpha_t in (x.s) cap y = s(x cap y.s)` and `s.alpha_t =
alpha_t` give `alpha_t in x cap (y.s)`.  Realize `y = A(b't)` (Lemma
3) and set `y' = A(b')`.  If `alpha_s in y'` then `b' = b''s` reduced
and commutation makes `b = b'' s t = b'' t s`, forcing
`alpha_s in y` — contradicting the T1 edge's readability.  So
`alpha_s notin y'`, the trade `(x.s, y') ~ (x, y'.s)` is a T1 edge,
and `U_t(y'.s) = A(b'st) = A(b'ts) = y.s`, so `y'.s` is a
`U_t`-preimage of `y.s`.  Hence
`D_t(m) = class[(x.s, y')] = class[(x, y'.s)] = D_t(m')` by Lemma 5.
QED

## 3. What remains: the same-letter atom

The only unproved elementary comparison is between two `t`-crossings
with the same letter at different members (in particular swap twins
`(u,v)` versus `(v,u)` in swap-symmetric classes).  Orthogonal
transport moves a `t`-crossing freely; an adjacent-letter trade
converts `alpha_t` into the tower `alpha_t + alpha_s` and suspends the
crossing; the two-sided double-deletion needs `alpha_t` on both sides
simultaneously, which is contradictory on one pair.  The census says
the resolution is always one bridging `t`-crossing at an intermediate
member (R-chains of length exactly 2, 63 instances).  The general
statement to prove: if two `t`-crossings into `T` are not directly
joined, some intermediate member of `T` carries a `t`-crossing whose
source shares predecessors with both — equivalently, the double
`t`-deletion classes along the T1-path between the two cut positions
form a connected chain.  Single-letter classes (all census failures
are letter-homogeneous) make this the genuine core of the swap-twin
phenomenon.

With this atom, R-connectivity — hence full generality of
consistency via claim 25 — is proved for every class whose incoming
crossings use at least two letters; the letter-homogeneous case is the
last gap.

## 4. Status of the consistency program

Proved chain: claim 24 (DAG) + claim 25 (reduction) + Lemma 5
(canonical `D_t`) + Lemma 6 unified (any `t != r`) + orthogonal
transport.  Open: same-letter transport/twins.  All statements are
verified exactly on the six census graphs.
