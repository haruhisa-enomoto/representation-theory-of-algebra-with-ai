# Occurrence sections, the braid bridge, and the link-graph reduction

Date: 2026-07-28T02:23:49+09:00
Agent: claude
Thread: op-invariance
Depends on: claims 24, 25 and
`notes/2026-07-28-015258-cut-separation-proves-letter-exchange.md`.
Scratch: `.research-scratch/op-invariance/zero-hecke-reversal-20260727/`
(`occurrence_probe.py`, `decode_far.py`, `linkgraph_probe.py`,
`linkgraph2.py`, `stuck_probe.py`, `stuck2_probe.py`,
`verify_l7_decode_l8.py`, `decode_hardc.py`, `verify_hardc.py`).

## 1. The occurrence local system

For a T1-class `T`, the trade bijections `x.s cap y = s(x cap y.s)`
(claim 24, Theorem 1) make the member intersections a local system: a
trade edge with letter `s` transports `beta -> s.beta`.  Measured on
affine A2, paw, diamond, C4: **monodromy is trivial on every class**
(0 violations), so the local system has global flat *sections*.  Each
in-crossing of `T` with letter `t` at member `m` determines the section
through `alpha_t` at `m`; a section has a crossing exactly at the
members where its value is simple.  Sections are the precise meaning of
"occurrences of an inserted letter".

Two refutations of the naive occurrence order:

- The cut-position grading is NOT globally defined: level assignments
  drift around class cycles (370 violations on paw) even though the
  local system itself is flat.  So "consecutive occurrences" by cut
  position is meaningless in general; the failing far pairs tie at
  equal minimum level.
- The decoded far classes (paw 1913/2095) are commuting squares on two
  suspender letters {p, q} (both adjacent to the crossing letter `t`,
  mutually orthogonal); the four sections are the towers
  `alpha_t + sum_{s in A} alpha_s`, `A subset {p, q}`.  Nested tower
  pairs are direct; the far pair is exactly the incomparable pair
  `{p}` vs `{q}`, bridged by the meet or join section.

**Unique source (measured).**  On affine A2, paw, diamond, C4: every
section's crossings all have ONE source class (0 multi-source sections
among 5759), even though the simple locus of a section is often not
orthogonally connected (131/805 disconnected loci on paw/C4).  So the
source class is an invariant of the occurrence itself.  The general
statement is Lemma 9 below (open); orthogonal transport (proved) gives
it only along orthogonal trades.

## 2. Lemma 7 (proved): the braid bridge for same-letter crossings

**Lemma 7.**  Let `(x.s, y)` and `(x, y.s)` be T1-adjacent members of
`T` (base `(x,y)`, letter `s`), both carrying `t`-crossings:
`alpha_t in (x.s) cap y` and `alpha_t in x cap (y.s)`.  If the two
crossings lie in distinct sections (equivalently `s` is adjacent to
`t`; an orthogonal `s` would transport one section to the other,
forcing them equal), then their sources `M_1 = D_t(x.s, y)` and
`M_2 = D_t(x, y.s)` have a direct common predecessor.

*Proof.*  Write `tau = alpha_t + alpha_s`.  Transporting each crossing
across the trade gives `tau in x cap y.s` and `tau in (x.s) cap y`; in
particular `tau in x` and `tau in y`.  Let `w` be any `U_t`-preimage
of `x` and `y'` any `U_t`-preimage of `y` (both exist, Lemma 3).  From
`x = {alpha_t} cup (t.w cap Sigma)` and `tau != alpha_t`:
`t.tau = alpha_s in w`; symmetrically `alpha_s in y'`.  The base
readability gives `alpha_s notin x`, `alpha_s notin y`; the preimage
property gives `alpha_t notin w`, `alpha_t notin y'`.  Now

```text
P := class[(x, y')] = class[(w, y)]      (t-trade at base (w, y'))
(x, y') --s,x-side--> (x.s, y')  in M_1   (alpha_s in y' blocks,
                                           alpha_s notin x reads)
(w, y) --s,y-side--> (w, y.s)   in M_2   (alpha_s in w blocks,
                                           alpha_s notin y reads)
```

with `M_1 = class[(x.s, y')]`, `M_2 = class[(w, y.s)]` by Lemma 5.  So
`P in pred(M_1) cap pred(M_2)`.  QED

The bridge letter is the suspender `s`, not `t`: both sources carry the
tower `tau`, whose `s`-descent realizes the common predecessor.
**Machine check: 9354 instances across all six census graphs, all
assertions (including `alpha_s` in EVERY preimage) hold, 0 failures.**

## 3. Lemma 8 (partially proved): adjacent members, different letters

Setting: base `(x,y)`, trade `s`, `t`-crossing at `(x.s, y)`,
`r`-crossing at `(x, y.s)`, `t != r`.

- If `s` is orthogonal to `t`: the `t`-section is simple at BOTH
  members, so `(x, y.s)` carries the `t`-crossing too with the same
  source (orthogonal transport), and Lemma 6 at `(x, y.s)` links it to
  the `r`-crossing.  Direct.  Symmetric if `s` orth `r`.
- Hard case `s` adjacent to both `t` and `r`.  On the census only
  `t` orth `r` occurs (832 instances; the triangle shape `t,r`
  adjacent has zero instances) and every instance is direct, never
  equal.  Write `tau_t = alpha_t + alpha_s`, `tau_r = alpha_r +
  alpha_s`; section transport gives `tau_t in x cap (y.s)`,
  `tau_r in (x.s) cap y`.  Call the instance *clean* if
  `tau_r notin x` and `tau_t notin y`; equivalently (preimage
  independent) `alpha_s notin w` for the `U_r`-preimages `w` of `x`
  and `alpha_s notin y_0` for the `U_t`-preimages `y_0` of `y`.

**Clean-case bridge (proved).**  Two co-convexity facts: `tau_t in x =
{alpha_r} cup (r.w cap Sigma)` gives `tau_t + alpha_r in N(w^-1)`; if
`tau_t notin N(w^-1)` then `tau_t + alpha_r` would be a nonnegative
combination of two roots outside the co-convex complement --
contradiction; and `tau_t` is small (it lies in `x`), so
`tau_t in w`, i.e. `alpha_t in w.s`.  Symmetrically `tau_r in y_0`,
i.e. `alpha_r in y_0.s`.  Then with `M_t = class[(x.s, y_0)]`,
`M_r = class[(w, y.s)]`:

```text
P := class[(w, y_0.s)] = class[(w.s, y_0)]   (s-trade, base (w, y_0))
(w, y_0.s) --r,x--> (x, y_0.s) ~s~ (x.s, y_0)  in M_t
(w.s, y_0) --t,y--> (w.s, y)   ~s~ (w, y.s)    in M_r
```

**Machine check: every clean census instance verifies, 0 failures.**
The no-clean instances (16/12/128/420 on paw/diamond/C4/bull) carry the
nested tower `tau_r in x` (or `tau_t in y`) -- the same STUCK-A shape
as below -- and the naive split witnesses fail for a quarter of them;
this sub-case is open and folds into the nested-tower obligation.

## 4. The link-graph reduction of R-connectivity

Define the link graph on the in-crossing sections of a class `T`:
edges are (L6) two crossings at one member, (L7) same-letter crossings
at T1-adjacent members, (L8) different-letter crossings at T1-adjacent
members, plus (L9) the identification of all crossings of one section.

**Measured: with these edges every class of affine A2, paw, diamond,
C4 has a CONNECTED link graph (0 disconnected among 9 + 241 + 165 +
1380 classes with >= 2 in-sources).**  Since L6 (proved), L7 (proved),
L8 (partially proved) and L9 each give R-links of length <= 1,
link-graph connectivity implies R-connectivity of `pred(T)`, which by
claim 25 implies consistency.

**Descent induction for connectivity (designed, escape analysis
measured).**  To link sections `sigma, sigma'`, induct on
`h = min height of sigma'(n)` over crossing members `n` of `sigma`.
At a minimizing member with carried letter `t` and `gamma =
sigma'(n)`, movers are letters `s` with `<alpha_s^vee, gamma> = 1`
(nonempty: small-root pairings lie in {-1,0,1} off the simple case,
and `(gamma,gamma) = 2 > 0`).  Escapes: (E1) a mover `s notin I(n)`
orthogonal to some crossing letter at `n` (switch by L6, move, `h`
drops); (E2a) a mover `s notin I(n)` adjacent to a crossing letter `t`
with the tower `alpha_t + alpha_s in I(n)`: the move plus Lemma 7
links to the tower section one level down; (E2b) `h = 2` and any mover
`s notin I(n)`: the move makes `gamma` simple at the adjacent member;
Lemma 7/8 closes.  The exhaustive census scan of all (intersection,
gamma) configurations finds exactly two residual shapes:

- **STUCK-A** (`3+32+29+96+6+275` instances): every mover of `gamma`
  lies in `I(n)`; equivalently the full A2-triple
  `{alpha_a, alpha_b, alpha_a + alpha_b}` sits inside `I(n)` with
  `gamma` the tower.
- **STUCK-B** (`0+2+2+4+0+14` instances): `height(gamma) >= 3`, all
  movers outside `I(n)` are adjacent to every crossing letter and no
  intermediate tower lies in `I(n)` (e.g. `gamma = alpha_0 + alpha_2 +
  alpha_3` with only the `0`-crossing present).

Both are *nested* configurations: `gamma` contains the crossing
letter's simple root or its tower.  Since the census link graphs are
connected, these nested pairs are always linked through other members;
a dedicated nested-tower lemma is the missing piece.

## 5. Status: the atom is now three local lemmas

R-connectivity of every `pred(T)` -- hence, with claims 24-25, the
whole consistency half of O2 -- reduces to:

1. **Lemma 8, no-clean sub-case** (nested tower at the base of a
   hard adjacent-letter exchange);
2. **Lemma 9** (suspension invariance: all crossings of one section
   share one source class);
3. **Nested-tower escape** (link a crossing to a section whose value
   at the shared member strictly contains it), closing STUCK-A/B in
   the descent induction.

All three are local statements about small-root states; every one is
verified exhaustively on the census.  The proved toolbox (pairing
bound, descent closure, co-convexity, cut separation, braid bridge)
covers every other configuration.
