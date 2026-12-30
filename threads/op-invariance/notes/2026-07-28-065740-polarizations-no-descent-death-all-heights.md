# Polarizations: depth-1 structure, no descent deaths, full opposition

Date: 2026-07-28T06:57:40+09:00
Agent: claude
Thread: op-invariance
Depends on:
`notes/2026-07-28-065309-zigzag-closes-height2-segments-depth-formula.md`.
Scratch: none (pure proofs).

The height-2 zigzag lemmas generalize to ALL heights.  Three theorems,
each one paragraph, reshape residue (i): deaths happen only at climbs,
and at any member where both sides are alive their deletion data are
exact opposites.

## 1. The pair partition and depth 1

For a positive root `gamma`, `Phi_gamma = N(r_gamma) = {gamma} cup
{beta > 0 : <beta, gamma> = 1, gamma - beta > 0}`, and `beta |->
gamma - beta` is a fixed-point-free involution on `Phi_gamma minus
{gamma}` (both members pair `1` with `gamma`; `gamma = 2 beta` is not
a root).  So `Phi_gamma` is `gamma` plus `H - 1` DECOMPOSITION PAIRS
`{beta, gamma - beta}`, where `l(r_gamma) = 2H - 1`.

**Theorem (depth-1 = polarization).**  Let `gamma in N(v)`.  Then
`l(r_gamma v) = l(v) - 1` iff `N(v)` contains EXACTLY ONE member of
each decomposition pair.  *Proof.*  Coclosure of `N(v)` gives at
least one per pair (`beta + (gamma - beta) = gamma in N(v)`), so
`|N(v) cap Phi_gamma| >= H` always, with equality iff exactly one
per pair; the depth formula finishes.  QED

Call the resulting choice function the *polarization* `eps_v` of the
occurrence.  For the one-level-down companion `p = r_gamma z`:
`z^{-1} beta = -p^{-1}(gamma - beta)` shows `N(p) cap Phi_gamma` is
the SAME polarization (with `gamma notin N(p)`), generalizing
"letter(p) = letter(z)".

## 2. Descents never kill

**Theorem.**  A depth-1 held side cannot die at a descent, at any
height.  *Proof.*  The descent strips the held side by `s` with
`<s, gamma> = +1`, so `alpha_s in Phi_gamma` with pair partner
`gamma' = gamma - alpha_s` — and the failure criterion is exactly
`gamma' in N(z)`.  E's own strip datum puts `alpha_s in N(z)`;
exactly-one-per-pair excludes the partner.  QED

With the ride table's free cases (strip-side climbs by closedness,
flats by E's own data, advance-side descents by coclosure), the
zigzag's deaths are confined to CLIMB steps, advanced side, at every
height: the criterion `gamma_new in N(w_pre)`.

## 3. Full opposition at live members

**Theorem.**  Along any segment walk, at every member whose two
occurrences are both at depth 1, the two polarizations are OPPOSITE
on every pair.  *Proof sketch (induction along the walk).*  At the
anchor there are no pairs.  Each step transports pairs bijectively:
a climb by `s` (`s.gamma_old = gamma_new`) maps pairs `{beta,
gamma_old - beta}` to `{s.beta, gamma_new - s.beta}` and CREATES the
pair `{alpha_s, gamma_old}`; a descent kills its own pair `{alpha_s,
gamma_new}` and transports the rest; a flat (`u.gamma = gamma`,
`alpha_u notin Phi_gamma`) transports everything.  Memberships
transport along both coordinates without exceptions (the exceptional
letter `alpha_s` resp. `alpha_u` is never inside the transported
set, by freshness on the strip side and by `alpha_u notin
Phi_gamma`), so opposition of old pairs is preserved.  The new climb
pair is born opposite: the stripped side has `alpha_s` fresh-out and
`gamma_old` in (value-in-deep transported), selecting `gamma_old`;
the advanced side has `alpha_s` fresh-in, and survival of that side
(`gamma_new notin N(w_pre)`) gives `gamma_old notin N(w')`,
selecting `alpha_s`.  QED

This subsumes the height-2 "letters differ" and settles switch-target
compatibility at every height: **at a climb-death member, if the
other side is alive, it is depth-1 with the exactly-opposite
polarization.**

## 4. Death and healing of a deep side

When a climb kills the advanced side, its new pair `{alpha_s,
gamma_old}` is DOUBLE-selected (`alpha_s` fresh, `gamma_old` in by
the failed criterion) — depth 2, the shadow made precise.  The
double pair transports forward like any pair.  A descent sheds its
own pair; if the shed pair IS the transported double pair, the side
heals back to depth 1.  So deep sides resurface exactly at the
descent that "undoes" their failed climb — the fold-back mechanism
behind the same-letter near-loops, now with exact bookkeeping.

## 5. Residue (i) after this note

1. **Switch words at fully-opposite depth-1 members** (the only
   remaining switch obligation, all heights): find a reduced word of
   `r_gamma` whose up/down pattern at `p` (polarization `eps`) is
   complementary to the pattern at `w` (polarization opposite); `2H-1`
   trades.  Height 2: proved (`(c,d,c)`).  Height >= 3: open; the
   candidate first move needs a simple root selected by one side's
   polarization — whether opposite polarizations always admit some
   full shuffle word is a finite combinatorial question per height.
2. **Stuck implies `t' = t`**: a death at a member whose other side
   is deep.  Section-4 bookkeeping is the intended tool: between the
   other side's failed climb and its healing descent, the walk's
   value carries the transported double pair; measured universally,
   completions of stuck subtrees are all same-letter.
3. The same-letter stuck segments then close by the local repertoire
   (measured: loops, orthogonal trades, jump pairs).
