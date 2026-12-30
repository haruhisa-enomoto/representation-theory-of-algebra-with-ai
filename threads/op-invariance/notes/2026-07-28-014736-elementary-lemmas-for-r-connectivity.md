# R-connectivity: three of five elementary lemmas proved

Date: 2026-07-28T01:47:36+09:00
Agent: claude
Thread: op-invariance
Depends on: claim 25 and
`notes/2026-07-28-014011-r-connectivity-reduction-of-consistency.md`.
Scratch: `.research-scratch/op-invariance/zero-hecke-reversal-20260727/`.

## 1. The canonical un-insertion class (proved)

**Lemma 5 (preimage and side irrelevance).**  Let `(u,v)` be a member
of class `T` with a simple `alpha_t in u cap v`.  For any
`U_t`-preimages `w` of `u` and `y` of `v` (both exist by Lemma 3), the
pairs `(w, v)` and `(u, y)` lie in one class: the T1 trade with letter
`t` at base `(w, y)` connects `(w, y.t) = (w, v)` directly to
`(w.t, y) = (u, y)` (readability holds since preimages never contain
`alpha_t`).  Hence the source class of a crossing depends neither on
the preimage choice nor on the side:

```text
D_t(u,v) := class[(w,v)] = class[(u,y)]    (all preimages w, y)
```

Measured on paw: all 1328 fiber-mate source pairs are at T1-distance
exactly 2, through the middle pair `(u, y)` — the mechanism behind the
pure-T1 fiber octagons.  In word terms, if `v = A(b't)` then `D_t` is
the class of the configuration with the cut-adjacent letter `t`
deleted; side-independence says deleting it from either side of the
cut is the same class.

**Empirical class table of elementary comparisons** (paw; diamond in
parentheses): same member+side+letter, different preimage class: 0 (0)
instances — Lemma 5 makes it void; same member+side, different
letters: 512 (330) direct, 88 (88) equal, 0 far; opposite sides: 2364
(1818) equal, 512 (330) direct, 0 far; T1-adjacent members: 5256
(1936) equal, 920 (480) direct, 0 far.  Every elementary comparison is
at R-distance <= 1; the composite chains realize the measured global
bound 2.

## 2. Orthogonal letter exchange (proved)

**Lemma 6a.**  If `alpha_t, alpha_r in u cap v` with
`<alpha_t^vee, alpha_r> = 0`, then `D_t(u,v)` and `D_r(u,v)` have a
common predecessor.

*Proof.*  Both roots are right-descent witnesses of `v`: realize
`v = A(m)` with `m = m_1 t r = m_1 r t` reduced (commuting descents).
Set `zeta = A(m_1)`, `y_t = A(m_1 r)`, `y_r = A(m_1 t)`.  Then
`(u, y_t) in D_t` wait — with `m = m_1 r t`: `U_t(A(m_1 r)) = v`, so
`(u, A(m_1 r)) in D_t`, and `alpha_r in u` blocks the y-side crossing
`(u, zeta) -> (u, U_r(zeta)) = (u, A(m_1 r))`, giving
`class[(u, zeta)] in pred(D_t)`.  Symmetrically
`(u, A(m_1 t)) in D_r` and `(u, zeta) -> (u, A(m_1 t))` by the
t-crossing (`alpha_t in u` blocks), giving
`class[(u, zeta)] in pred(D_r)`.  One class, both predecessors.  QED

The membership `alpha_r in A(m_1 r)`-type checks reduce to suffix
readability of reduced words; the orthogonality enters exactly in
`m_1 t r = m_1 r t` and in `t.alpha_r = alpha_r` keeping simples
simple.

## 3. The two remaining cases

1. **Adjacent letter exchange** (`<alpha_t^vee, alpha_r> = -1`): both
   descents force the dihedral suffix `m = m_1 trt = m_1 rtr`.  The
   canonical predecessors `P_1 = class[(u, A(m_1 t))] in pred(D_t)`
   and `P_2 = class[(u, A(m_1 r))] in pred(D_r)` exist as above, and
   `Q = class[(u, A(m_1))]` is a common predecessor of `P_1` and
   `P_2` (both letters cross from `Q` since `alpha_t, alpha_r in u`).
   What remains is to convert this depth-2 diamond below `T` into an
   R-chain inside `pred(T)`, or to find the direct bridge; on the
   x-side representative the obstruction is the tower
   `alpha_t + alpha_r in w_t cap v` (small by the `-1` recursion, in
   the inversion set by convexity), matching the observed
   adjacent-letter corrections.
2. **Same-letter swap twins / T1 transport:** the census DDL failures
   are crossings with one letter entering a swap-symmetric class at
   the member `(u,v)` and at its swap `(v,u)`; the sources are swap
   images bridged by one mixed in-neighbor.  The general statement to
   prove is the transport lemma: a `t`-crossing's source class, moved
   along a T1-edge with letter `s` inside `T`, stays equal
   (orthogonal `s`) or moves by one R-step (adjacent `s`, tower
   exchange).  Crossing-carrying members of any `T` are T1-connected
   inside `T` on the whole census (0 failures; direct adjacency
   between crossing members fails for 4/4/14/112 targets on
   paw/diamond/C4/bull, so transport must pass through crossing-free
   members).

With these two cases, R-connectivity — and by claim 25 the full
consistency half of O2 — would be proved on every simply laced graph.

## 4. Reproduction

Inline probes in the session transcript: fiber-mate distance
distribution, elementary comparison classification, crossing-member
connectivity inside classes.
