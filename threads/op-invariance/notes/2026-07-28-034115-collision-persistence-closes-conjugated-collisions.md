# Collision persistence closes the conjugated-collision case of Lemma 9

Date: 2026-07-28T03:41:15+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-033115-slide-squares-and-excursion-reduction.md`.
Scratch: `.research-scratch/op-invariance/zero-hecke-reversal-20260727/`
(`verify_dichotomy.py`, `probe_delta.py`, `probe_f3fail.py`).

## 1. Three smallness facts (proved from the dominance criterion)

Simply-laced, all roots normalized to norm 2; Brink--Howlett dominance
criterion: for distinct positive roots, `beta dom gamma <=> (beta,
gamma) >= 2`; small = dominates nothing.  Dominance satisfies: if
`beta dom gamma` and `w.beta, w.gamma > 0` then `w.beta dom w.gamma`
(re-quantification).  For `gamma` small, `a = <alpha_u^v, gamma>`:

- **B1 (up-steps of pairing -1 stay small).**  `a = -1`: suppose
  `eta = gamma + alpha_u` dominates `delta != eta`.  If
  `u.delta > 0`, apply `u`: `gamma dom u.delta`, contradicting
  `gamma` small (`u.delta = gamma` would mean `delta = eta`).  If
  `u.delta < 0` then `delta = alpha_u` and `(eta, alpha_u) = -1 + 2 =
  1 < 2`.  So `eta` is small.
- **B2 (steps of pairing <= -2 leave Sigma).**  `a <= -2`:
  `(u.gamma, alpha_u) = -(gamma, alpha_u) = -a >= 2`, so `u.gamma`
  dominates `alpha_u`: not small.
- **B3 (down-steps stay small).**  `a = 1`, `gamma != alpha_u`: same
  argument as B1 with `eta = gamma - alpha_u`; the `delta = alpha_u`
  branch gives `(eta, alpha_u) = 1 - 2 = -1 < 2`.

**Corollary (the -2 block).**  A section value `gamma` can never be
traded by a letter `u` with `<alpha_u^v, gamma> <= -2`: the transport
bijection would put the non-small `u.gamma` into a state.  In
particular K4-type graphs (every pair adjacent) admit no excursion
above height 2, and no excursion anywhere makes a pairing-(-2) jump.

## 2. The collision persistence theorem

**Theorem.**  Simply-laced; letters `s` adjacent to `v`; states
`Bh != Bt` with `Bh.v = Bt.v`, both `s`-transitions defined.  Then all
later transitions below are defined and

```text
either   Bh.s.v  = Bt.s.v        (drop)
or       Bh.s.v.s = Bt.s.v.s     (deep).
```

Proof.  Write `F_u(X) = u.X cap Sigma`, so `X.u = {alpha_u} cup
F_u(X)`.  Definedness: `alpha_v notin Bh` (its `v`-transition exists),
`alpha_s notin Bh` (given), so prime decomposition gives `tau_vs =
alpha_v + alpha_s notin Bh`, i.e. `alpha_v notin Bh.s`; and `alpha_s
in Bh.s.v <=> alpha_v in Bh` fails; same for `Bt`.

Let `Delta = Bh xor Bt`.  From `F_v(Bh) = F_v(Bt)`: every `beta in
Delta` has `v.beta notin Sigma`, hence `a = <alpha_v^v, beta> <= -2`
(B1/B3: steps of pairing >= -1 stay small).  The `sv`-images of the
common part agree, the constants `alpha_v, tau_vs` agree and never
collide with orbit images (`vs.beta = alpha_v` or `tau_vs` forces
`beta < 0`), so `Bh.s.v xor Bt.s.v = {vs.beta : beta in Delta,
s.beta in Sigma, vs.beta in Sigma}`.  Case `b = <alpha_s^v, beta>`:

- `b = 0`: `s.beta = beta`, `vs.beta = v.beta notin Sigma` (B2).
- `b <= -1`: `s.beta in Sigma` needs `b = -1` (B2); then
  `<alpha_v^v, s.beta> = a - 1 <= -3`, so `vs.beta notin Sigma` (B2).
- `b = 1`: `s.beta = beta - alpha_s in Sigma` (B3);
  `<alpha_v^v, s.beta> = a + 1`, in `Sigma` only if `a = -2` (B1/B2).

So drop fails only through roots with `(a, b) = (-2, 1)`, discrepancy
`eta = beta - alpha_s + alpha_v`.  For those, `<alpha_s^v, eta> =
1 - 2 - 1 = -2`, so `s.eta notin Sigma` (B2): every discrepancy dies
in the next `s`-filter, and no new ones appear.  Deep holds.  QED

Census: 356 genuine conjugated-collision instances on five graphs
(paw 36, C4 320, others 0): drop 24, deep 332, failures 0.  The
discrepancy-root tally realizes exactly the predicted types
`(-2, 0)` (inert) and `(-2, 1)` (deep).

## 3. Lemma 9: the conjugated-collision case closes

Shape (up to the x/y mirror): crossing `M0 = (A, B)`, value `alpha_t`;
edges `(s, y>x), (v, x>y), (v, y>x), (s, x>y)` with `s` adj `t`,
`v` adj `s`, `v` orth `t`; `y`-side collision `Bh != Bt`,
`Bh.v = Bt.v`; `B = Bh.s`, endpoint `M1 = (A', B')`, `B' = Bt.s`.

Memberships, all forced: `alpha_s notin A` (base), `tau_vs in A` (the
`v`-preimage of `A.s` exists), hence `alpha_v in A` (prime
decomposition) and `alpha_s in Ac` for EVERY `Ac in preim_v[A]`
(`tau_vs = v.alpha_s in v.Ac`); `alpha_v notin B, B'` (else
`tau_vs in Bh` resp. `Bt`, killed by prime decomposition since
`alpha_s, alpha_v notin Bh, Bt`); `alpha_s notin B.v` (else
`alpha_v in Bh`).

Route.  Fix `Ac in preim_v[A]`.  The orthogonal `v`-trades
`(A, B) ~ (Ac, B.v)` and `(A, B') ~ (Ac, B'.v)` connect `M0` and
`(A, B')` to crossings with values `alpha_t` (`v` orth `t`).  By the
theorem applied to `(Bh, Bt)`:

- **drop** (`B.v = B'.v`): the two moved crossings are the SAME
  member `(Ac, B.v)`; sources equal by orthogonal transport twice.
- **deep** (`(B.v).s = (B'.v).s`): `(Ac, B.v)` and `(Ac, B'.v)` are
  joined by a one-step `s`-suspension through `(P, (B.v).s)`,
  `P in preim_s[Ac]` — readable by the memberships above — and the
  one-step suspension lemma gives equal sources.

Finally `M1 = (A', B')` vs `(A, B')`: both are `s`-trade partners of
`N' = (A.s, Bt)`, so they are two crossings adjacent to one suspended
member: the one-step suspension lemma applies again.  A degenerate
collision (`Bh = Bt`) is itself a one-step suspension.  In every case
`D(M0) = D(M1)`.  QED

## 4. Lemma 9 ledger

Closed: orthogonal transport, one-step suspensions, height-2 fiber
collisions, flat excursions (slide theorem), staircases (slide +
split), conjugated collisions (this note).  By the -2 block and the
height-2 move classification (pairing +1 letters resume, 0 letters
are orthogonal, -1 letters climb, -2 blocked), every excursion whose
interior stays at height 2 is flat, hence closed.  The single
remaining obligation for Lemma 9 is the completeness induction for
interiors reaching height >= 3 on general graphs: the census (max
height 3, all four graphs; K4 capped at height 2 by the -2 block)
shows the proved shapes exhaust heights <= 3; general towers need the
plateau-reduction induction (climb/flat/descend taxonomy, in-support
flat letters being the only non-sliding moves).
