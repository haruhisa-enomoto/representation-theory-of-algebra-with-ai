Date: 2026-07-13 (sequence ID 0930; wall clock ~05:30 JST)
Agent: claude
Type: proof

# Theorem λμ-LOC: λ(N) = μ(N) = 1 for every LOCAL indecomposable, with trace = radical; the Loewy-monotonicity trick

## 1. The theorem

> **Theorem λμ-LOC.** Let `N` be a local indecomposable over any artin
> algebra. Then `μ(N) = 1`, `λ(N) = 1`, and the unique copoint's trace
> is exactly `rad N` (the unique — automatically lazy — maximal
> submodule).

Proof. `μ(N) = 1` is Lemma J1 + Proposition J2-μ (local ⟹ all teams
singleton by Nakayama ⟹ unique copoint), or June's two-liner. `N` local
has the unique maximal `rad N`; it is lazy because Loewy length is
Fac-monotone decreasing (a quotient of `Y^k` has Loewy length at most
`LL(Y)`), and `LL(rad N) = LL(N) − 1 < LL(N)`, so `N ∉ Fac(rad N)` —
hence `λ = 1`. For the trace: every indecomposable summand `Y` of
`rad N` has `LL(Y) ≤ LL(N) − 1`, so `N ∉ Fac(Y)`; since `μ = 1`, the
unique copoint `K̂` contains ALL non-generators, in particular every
summand of `rad N`, giving `rad N ⊆ tr_{K̂}(N)`; and the top-image of
the trace is the zero coatom of `L_N` (local top), so
`tr_{K̂}(N) ⊆ rad N`. Equality. ∎

This is the local stratum of the λ = μ conjecture, proved without
rep-finiteness or algebraic closure (consistent: G₂'s failure module and
the May Jordan example are both NONLOCAL). It also sharpens June's
"simple top ⟹ Fac-prime ⟹ ≤ 1 lazy" to exact equality with the
identification of the lazy maximal.

## 2. What the Loewy trick gives in the nonlocal case

For any `N` and any summand `Y | rad N`: `N ∉ Fac(Y)` (same Loewy
count). So radical summands are always non-generators; the nonlocal gap
is only that a non-generator need not lie in a GIVEN copoint (it lies in
some). Combined with Lemma CC: if `Y | rad N` escapes the copoint `K̂`,
then `tr_Y(N) + tr_{K̂}(N) = N`, forcing the images of `Y` to cover the
top-complement of the coatom `H` — a module `Y` of Loewy length
`< LL(N)` covering top-slots of `N`. Condition (b) (radical absorption)
thus reduces to controlling these "shallow top-covering" maps — the
precise nonlocal residue, now with a Loewy-graded handle.

## Proposed ledger changes

None without owner instruction. If recorded: Theorem λμ-LOC as
`proved/agent` (any artin algebra); the §2 reduction as the nonlocal
frontier formulation.
