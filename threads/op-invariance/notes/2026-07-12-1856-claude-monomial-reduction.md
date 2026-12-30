Date: 2026-07-12 18:56 JST
Agent: claude
Type: proof

# The monomial reduction: corank 4 = two local-degree identities (E0), (E1) plus the cyclic hook law

Claude corank-4 campaign, round 4 continued. Within the `K₄ = W₄ᵗᵒᵗ − D₄ᵗᵒᵗ`
frame (`2026-07-12-1844-claude-unconditional-hook-law.md`), the satellite
counts expand into ten monomials over mesh triples, of which four vanish on
AR quivers by CBHR/Lemma C, and the rest reduce the entire remaining
identity to TWO statements. All monomial values verified on the 16-algebra
battery, both sides (`monomial_table.py`).

Setting: mesh triples `h = (a,u,b)`: `b ∉ P`, `a = τb`, `u ∈ N⁻(b) ∖ P`,
no backarrow `b → u`. "Wall triple": `a ∈ P` (then automatically
`a ∈ P∖I`); "interior triple": `a ∉ P` (then automatically `a ∉ I`:
`a = τb` is noninjective). `A = N⁻(u)`, `B = N⁻(b) = N⁺(a)`.

## 1. Exact satellite formulas (total, no acyclicity)

```text
a ∈ P:  s_Q(h) = |P ∖ (A∪B)| + |(N⁺u ∪ N⁺b) ∖ (P∪A∪B∪{b})|
a ∉ P:  s_Q(h) = |P ∩ N⁻(a) ∖ (A∪B)|
```

(rootedness forces the 4th vertex to be: any projective spectator, or a
nonprojective fed by `u` or `b` — never by `a`, since `N⁺(a) = B` is
excluded — in the wall case; a projective feeder of `a` in the interior
case). Machine-verified: `W₄ᵗᵒᵗ = Σ_h s_Q(h)` reproduces the direct
hook-incidence count on all 16 algebras, both sides.

## 2. Vanishing lemmas (AR quivers over any base; CBHR + Lemma C)

Expanding by inclusion–exclusion: `|P∖(A∪B)| = |P| − |P∩A| − |P∩B| + |P∩A∩B|`
etc., define `q0 = #wall triples`, `q1 = Σ|P|`, `q2 = Σ_{wall}|P∩A|`,
`q3 = Σ_{wall}|P∩B|`, `q4 = Σ_{wall}|P∩A∩B|`, `q5 = Σ_{wall}|fed part|`,
`q6 = Σ_{int}|P∩N⁻a|`, `q7, q8, q9 = Σ_{int}` of the higher intersections.

**Lemma V.** On the AR quiver of a representation-finite artin algebra:
`q4 = q7 = q8 = q9 = 0`.

Proof. `q4`: a projective `s` with `s → u` and `s → b` forms the transitive
triangle `s → u → b` + chord `s → b` — excluded by CBHR (proved/literature,
`2026-07-12-1608-...`). `q7`: `s → a` and `s → u` with the triple's arrow
`a → u` is again a chordal triangle. `q8`: `s ∈ P∩N⁻(a)∩B`; `B = N⁺(a)`,
so `s ⇄ a` is a 2-cycle with `s` projective; by Lemma C (row 33) its other
member `a` is τ-fixed, contradicting `τa ≠ a` (`a = τb` with `b ≠ a`).
`q9 ⊆ q8`. ∎

**Lemma W (backarrow = τ-fixed).** For a mesh pair `u ∈ N⁻(b)`, `a = τb ≠ b`:
the backarrow `b → u` exists iff `τu = u`. (⟸: `N⁻(u) = N⁺(τu) = N⁺(u) ∋ b`
since `u → b`. ⟹: `u ⇄ b` is a 2-cycle; Lemma D gives a τ-fixed member;
`τb = a ∉ {b}` rules out `b`.) Hence triple-admissibility is
`u ∈ N⁻(b) ∖ (P ∪ Fix τ)` — the no-backarrow clause is intrinsic τ-data.

Also `q1 = |P| · q0` and `|P| = |I|` (τ-bijection), so `q1`-balance follows
from `q0`-balance.

## 3. The reduction

On AR quivers: `W₄ᵗᵒᵗ = |P|·q0 − q2 − q3 + q5 + q6`, and with the verified
balances of `K₄`, `D₄ᵗᵒᵗ` (= Lemma T4) this leaves exactly:

> **(E0)** `q0(Γ) = q0(Γ*)`, i.e.
> `Σ_{P ∈ P∖I} |N⁺(P) ∖ (P ∪ Fix τ)| = Σ_{I ∈ I∖P} |N⁻(I) ∖ (I ∪ Fix τ)|`.
>
> **(E1)** `(q5 + q6 − q2 − q3)(Γ) = (q5 + q6 − q2 − q3)(Γ*)`.

Both verified on the battery (`monomial_table.py`; e.g. poset_n5_b:
`−q2−q3+q5+q6 = 12` on both sides with different summand splits `(6,0,10,8)`
vs `(6,1,10,9)` — the monomials genuinely trade). No PROPER sub-combination
of `{q2, q3, q5, q6}` balances (pairwise checks fail on named witnesses), so
(E1) is irreducible in this basis.

(E0) analysis: by Lemma W and the σ-orbit position argument of Lemma T4,
`q0` counts penultimate arrows `(P → u)` of chain σ-orbits with `u ∉ P` and
`u` not τ-fixed; its mirror counts second arrows with the dual conditions.
Chain orbits of length ≥ 2 have exactly one of each; τ-fixed ends correspond
to wall-2-cycles (`{P, u}`, `τu = u`). So (E0) reduces to: #{orbits whose
P-end is a wall-2-cycle} = #{orbits whose I-end is a wall-2-cycle},
equivalently `Σ_{u ∈ Fix τ} |N(u) ∩ (P∖I)| = Σ_{u ∈ Fix τ} |N(u) ∩ (I∖P)|`
(each τ-fixed `u` has `N⁻(u) = N⁺(u) =: N(u)`). A τ-fixed-vertex wall-degree
identity — bounded, next to attack.

## 4. Status ledger for the campaign target

- Hook law, acyclic: PROVED (codex H1 + my J1/J2). Cyclic case: open,
  bounded (all realized cyclic kills carry hooks; Lemma D pins patterns).
- `D₄ᵗᵒᵗ = D₄ᵗᵒᵗ*`: Lemma T4 + (no cyclic doubles — open, bounded).
- `W₄ᵗᵒᵗ = W₄ᵗᵒᵗ*`: ⟸ Lemma V + (E0) + (E1).
- (E0): reduced to the τ-fixed wall-degree identity above.
- (E1): the final substantial wall — four monomials, all explicit
  quadruple-counts (mesh + one satellite arrow with wall pins), Q-vs-S.
  Attack plan: express each as σ-orbit-position statistics of the coupled
  pair (mesh arrow, satellite arrow) and pair boundary terms — the exact
  mechanism that closed T4 and (E0), one arrow deeper.

## Proposed ledger changes

None applied without owner instruction. If recorded: update the corank-4
frontier to "(E0) + (E1) + cyclic hook law + no-cyclic-doubles; Lemma V and
Lemma W proved; monomial basis verified exact on the battery".
