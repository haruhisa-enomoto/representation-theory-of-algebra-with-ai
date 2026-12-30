Date: 2026-07-13 (sequence ID 0630; wall clock ~02:25 JST)
Agent: claude
Type: proof

# J2 reformulated: junction roots are the μ ≥ 2 modules — the master lemma meets the trace-top μ-invariant

## 1. Proposition J2-μ (proved)

> **Proposition.** For `W ∈ ind A`, TFAE:
> 1. `W` is NOT a junction root (every minimal jointly-epi team for `W`
>    is a singleton);
> 2. the closed sets avoiding `W` are closed under joins;
> 3. `W` has a UNIQUE copoint, i.e. `μ(W) = 1` in the trace-top sense
>    (`μ(W)` = number of maximal closed sets not containing `W`).

Proof. (1)⟺(2): joins of `W`-avoiding closed sets avoid `W` iff joint
generation from two avoiding classes always reduces to a single
generator, which is exactly "all minimal teams are singletons".
(2)⟺(3): the union of all closed sets avoiding `W` is then itself
closed, i.e. the unique maximal one; conversely with a unique copoint
`K`, any two avoiding sets lie below `K`, so their join does. ∎

Byproduct (proved): if `K` is the unique copoint then `K ∪ {W}` is
closed — any indecomposable quotient `Q ∉ K` of a sum of copies of `W`
would satisfy `Q ∈ Fac W` and `W ∈ Fac Q` (as `Q ∉ K`), forcing
`Q ≅ W` by the mutual-epi rigidity (equal length + surjections).

## 2. The master lemma in μ-form, and its state

> **Conjecture J2 (μ-form).** Every nonlocal indecomposable has
> `μ(W) ≥ 2`. (Lemma J1 = the converse: `μ(W) ≥ 2 ⟹ W` nonlocal.)

So J1 + J2 would give: `μ(W) = 1 ⟺ W local` — a complete module
characterization of the unique-copoint property, and with Lemma SJ +
Theorem UC-CIRC it yields the classification-free CFY proof
(distributive ⟹ no junctions ⟹ all `μ = 1` ⟹ all local). D4-source
certifies the nonlocal highest root has three 2-element teams (μ ≥ 2 ✓)
despite its singleton team `{P₀}`; the support obstruction (`Fac`
cannot grow supports: quotients of `Y^k` vanish where `Y` does) shows
why the mixed covers `(1,1,1,0), (1,0,1,1)` are non-generating — the
proof strategy for J2 is exactly to build a cover of `W` by proper
submodules whose supports/tops are individually too small to generate,
which support-counting makes plausible whenever `top W` is not simple.
This also plugs into trace-top-peck's `L_N`/coatom machinery (their
`μ(N)` IS this `μ`), merging a third thread into the picture.

## Proposed ledger changes

None without owner instruction. If recorded: Proposition J2-μ and the
byproduct as `proved/agent`; Conjecture J2 restated in μ-form as the
master open lemma (implications per note 0610 §3).
