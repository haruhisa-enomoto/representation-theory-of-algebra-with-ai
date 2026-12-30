# The (-1)-CY Frobenius structure of a loop-simple's Tate algebra; trace route

Date: 2026-08-07T23:20:49+09:00
Agent: claude

`A` symmetric over `k` (elementary), `S` simple nonprojective.  Write
`E = E(S) = ⊕_{i∈ℤ} \widehat{Ext}^i(S,S)` for the complete (Tate)
Ext-algebra under Yoneda composition.

## Structure theorem (proved/agent, from standard CY folklore)

For symmetric `A` the Serre functor of `stmod A` is `τ[1] = Ω²Ω^{-1} =
Ω = [-1]`: the stable category is `(-1)`-Calabi--Yau.  Consequently the
Serre pairing is composition into degree `-1` followed by a canonical
trace, and for every object `X` the graded algebra
`⊕_i \underline{Hom}(X, X[i])` is GRADED FROBENIUS with its form in
degree `-1`: `⟨α, β⟩ = tr(αβ)`, nondegenerate and associative.

For `X = S`:

- `E_0 = \underline{End}(S) = k` (the only projective-factoring
  endomorphism would run socle-to-top inside `P(S)`, which is zero),
  so `E` is GRADED LOCAL;
- nondegeneracy against `E_0` forces `dim E_{-1} = 1` and
  `soc E = E_{-1}`;
- `dim E_i = dim E_{-1-i}` for all `i` — the window symmetry of round
  30 upgraded to a perfect pairing internal to the ring `E`;
- the degree `-2` component is `\underline{Hom}(S, τS)`, and the AR
  formula `Ext¹(S,S) ≅ D\underline{Hom}(S, τS)` is exactly the Tate
  pairing `E_1 × E_{-2} → E_{-1} = k` — the classical AR duality IS
  the CY-form in these degrees.

## Loop-completion fact (proved/agent)

If `Ext¹(S,S) ≠ 0`, every nonzero loop class `ε ∈ E_1` admits
`β ∈ E_{-2} = \underline{Hom}(S, τS)` with `εβ ≠ 0` in `E_{-1}`
(nondegeneracy).  Concretely: a self-extension of `S` always composes
NONTRIVIALLY with a suitable stable map `S → τS`.  Any exclusion proof
can therefore work with the composite `εβ`, a canonical nonzero
element of the one-dimensional `E_{-1}`.

## Invisibility check (durable, negative)

The abstract constraint set — finite-dimensional graded-local Frobenius
algebra, socle in degree `-1`, unit in degree 0, a degree-1 element —
is satisfiable: `k[ε,β]/(ε², β², ...)` with `deg ε = 1, deg β = -2`,
`εβ = ω` realizes it.  So the CY-Frobenius formalism ALONE cannot
exclude an EC-counterexample, exactly parallel to the round-12/19
invisibility theorems on the GBC side.  The exclusion must use how `S`
sits in `A` (the quiver loop as a ring element), not the formal
structure of `E`.

## The trace route (queued, promising)

ILP's proof of SNL is a Hattori--Stallings trace argument: for
`pd S < ∞`, multiplication by the loop element `x ∈ e_vAe_v` induces a
chain endomorphism of a finite resolution whose HS-trace is both zero
(nilpotency) and a nonzero Euler multiplicity — contradiction.  The
EC-analogue over symmetric algebras: `S` eventually rigid has a
COMPLETE resolution on which `x`-multiplication acts; symmetric
algebras carry Külshammer--Linckelmann-type transfer/trace maps for
such stable endomorphisms.  Target lemma for next round: a
well-defined "Tate--HS trace" for chain endomorphisms of complete
resolutions of eventually-rigid modules, with (i) nilpotent ⟹ trace
zero, (ii) trace computes a window-Euler characteristic that the loop
forces nonzero.  This would exclude the four-point window and prove EC
for symmetric algebras — the campaign's sharpest currently-plausible
theorem shape.

## Canonical implications

- Ledger: round 32; the symmetric-stratum counterexample now carries a
  full graded-Frobenius anatomy; formal invisibility recorded; the
  Tate--HS trace is the active route.
