# FL1-orbit addendum: strict alternation (charge one) and the B-corner unification

Date: 2026-07-11
Time: 14:50 JST
Agent: claude
Type: computation

Addendum to `2026-07-11-1443-claude-fl1-orbit-balance.md` (same session, owner
route (a)).

## Alternation form (verified 16/16)

The in-transit charge `c_i` = (#Q-killers at positions <= i) − (#S-killers at
positions <= i) along each linear tau-orbit satisfies `c_i ∈ {0,1}` for EVERY
orbit of all sixteen algebras (for cyclic orbits: some rotation achieves this;
computed from the two paired JSON certificates). Equivalently:

**FL1-orbit (alternation form).** Along every tau-orbit, killer positions
strictly alternate `Q, S, Q, S, ...` starting with `Q` (a position that is
both a Q- and S-killer counts as an `S`-absorption immediately followed by a
new `Q`-emission). Each orbit carries at most ONE unit of kill charge at a
time — a single defect lineage per orbit.

Witness of tightness: D4's orbit `P0 -> [2111] -> I0` attains charge 1.

## The B-corner unification (proved)

**Lemma B1.** Let `B = B_Q = Γ/ΓiΓ` be the costable boundary algebra and
`t` the idempotent of the tau-shifts of the nonprojective injectives. For
S-outsiders `x', y`:
`x' S-kills y  ⟺  e_{τy} B e_{τx'} B t = e_{τy} B t`.
Proof: by the Auslander one-vertex separation form (opening memo, thread
ledger row 8), `x' S-kills y ⟺ e_y B_S e_{x'} B_S i = e_y B_S i` in
`B_S = Γ/ΓpΓ`. The AR translate is an equivalence
`τ: \underline{mod} A -> \overline{mod} A` (ARS IV), hence induces an algebra
isomorphism `B_S ≅ B` matching `e_z ↦ e_{τz}` on nonprojective coordinates
and carrying the `i`-column (nonprojective injective coordinates) to the
`t`-column; equivalences preserve surjectivity of corner compositions. ∎

Consequences:
- BOTH kill structures live in the single algebra `B`: Q-kills are
  separations of `(p-row, −)` corners (defect `pBe_y = D(y)`, L1), S-kills
  are separations of `(−, t-column)` corners — at the position shifted ONE
  tau-step left. This PROVES the observed shift-by-one ladder alignment and
  places the two marker systems at the two boundary regions of each orbit:
  `p` at the projective ends, `t = τ(inj∖proj)` one step before the injective
  ends.
- The alternation form becomes an internal statement about `B`: along each
  tau-orbit, `(p,−)`-separators and `(−,t)`-separators interleave with unit
  charge. The missing master lemma ("single charge": an outstanding unabsorbed
  Q-charge blocks new pure-Q emissions and is conserved until an S-absorption)
  is now a statement about two-sided ideal generation in one algebra.

## Proposed ledger changes

- Strengthen the proposed FL1-orbit row: record the ALTERNATION form (charge
  <= 1) as the verified statement (strictly implies ballot dominance), same
  16-algebra GF(2) scope.
- Add Lemma B1 (proved/agent) to the session-lemma row.
- Frontier T2 rewrite: "single-charge conservation lemma in B" is the exact
  remaining local statement; T1 (endpoint duel) is its boundary case.
