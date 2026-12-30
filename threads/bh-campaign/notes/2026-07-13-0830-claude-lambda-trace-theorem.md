Date: 2026-07-13 (sequence ID 0830; wall clock ~04:30 JST)
Agent: claude
Type: proof

# Proposition λ-TRACE: lazy maximals ARE the maximal copoint traces; the λ = μ conjecture becomes "copoint traces are maximal"

Continues notes 0720/0745 and the corrected λμ-scan (λ = μ on all ~100
corpus modules).

## 1. Proposition λ-TRACE (proved)

> **Proposition.** For an indecomposable `N`:
> 1. Every lazy maximal submodule `K` equals the trace `tr_{K̂}(N)` of
>    some copoint `K̂` at `N`;
> 2. conversely, every copoint trace that is a maximal submodule is
>    lazy;
> 3. hence the lazy maximals are EXACTLY the maximal copoint traces,
>    and `λ(N) = #{copoints K̂ : tr_{K̂}(N) is a maximal submodule}`.

Proof. (1) `K` lazy means `N ∉ Fac(add K)`, so `cl(summands K)` avoids
`N` and lies in some copoint `K̂`; then `K ⊆ tr_{K̂}(N) ⊊ N`, and
maximality of `K` forces `K = tr_{K̂}(N)`. (2) A copoint trace has all
summands in the copoint (Lemma TC), so its `Fac`-closure avoids `N`;
if it is maximal it is by definition a lazy maximal. (3) combines both
with the injectivity argument of note 0720. ∎

Consequently:

> **Conjecture λ = μ ⟺ every copoint trace of every indecomposable is
> a MAXIMAL submodule** (over the field scope of the scan; the
> G₂-module is exactly a failure of trace-maximality over a non-closed
> field — its unique copoint's trace sits strictly deep).

## 2. Lemma CC (co-covering; proved)

> **Lemma.** Let `K̂` be a copoint at `N` with trace `V = tr_{K̂}(N)`.
> Then for EVERY indecomposable `X ∉ K̂ ∪ {N}`: `tr_X(N) + V = N`.

Proof. By maximality of `K̂`, `cl(K̂ ∪ {X}) ∋ N`, so there is a joint
epi `X^a ⊕ Y ↠ N` with `Y ∈ add K̂`; the image of the `Y`-part lies in
`V` and the image of the `X`-part in `tr_X(N)`. ∎

So modulo the trace `V`, every single outside module generates the
quotient `N/V` (through maps factoring via `N`). The remaining gap for
trace-maximality: rule out `N/V` non-simple, i.e. exclude that some
maximal `K ⊋ V` exists — such a `K` necessarily has a summand outside
`K̂` (else `K ⊆ V`), which is where Lemma CC bites but does not yet
close (maps `X → N/V` need not factor through `N`). Case split staged:
`N/V` with non-simple top vs local `N/V`.

## Proposed ledger changes

None without owner instruction. If recorded: Proposition λ-TRACE and
Lemma CC as `proved/agent`; the conjecture restated as trace-maximality
(§1); G₂ reclassified as a trace-depth phenomenon.
