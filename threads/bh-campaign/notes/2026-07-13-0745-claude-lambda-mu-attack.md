Date: 2026-07-13 (sequence ID 0745; wall clock ~03:45 JST)
Agent: claude
Type: proof

# The λ–μ lower-bound question: trace-in-copoint lemma, covering identity, and the decisive λμ-scan design

Attack on the frontier question of note 0720: does μ(N) ≥ 2 force
λ(N) ≥ 2 (⟹ the June lazy-maximal conjecture)?

## 1. Two proved pieces

> **Lemma TC (trace in copoint).** For any closed class `C` avoiding
> `N`, the trace `V = tr_C(N)` is a proper submodule ALL of whose
> indecomposable summands lie in `C` (it is a quotient of a sum of
> `C`-modules). In particular `V ∈ add C`.

> **Lemma CV (covering).** If `K̂₁ ≠ K̂₂` are copoints at `N`, their
> traces satisfy `tr_{K̂₁}(N) + tr_{K̂₂}(N) = N` (the join contains `N`,
> so a jointly-epi pair exists and its images lie in the traces). ∎

Consequences: if a copoint's trace is a MAXIMAL submodule, that trace is
itself a lazy maximal (Lemma TC + closedness); hence

```text
λ(N) ≥ #{copoints K̂ at N : tr_{K̂}(N) is maximal in N},
```

complementing λ(N) ≤ μ(N) (note 0720). The G₂-module (μ = 1, λ = 0)
shows traces can sit strictly below every... i.e. trace-maximality can
fail; whether it can fail at BOTH copoints of a junction root
(producing μ ≥ 2, λ ≤ 1 and refuting the conjecture) is exactly the
open point — Lemma CV says the two traces jointly cover `N`, so at
least one has codimension-in-`N` concentrated oddly; a length count
gives `len V₁ + len V₂ ≥ len N + len(V₁ ∩ V₂)`, not enough alone.

## 2. The decisive experiment (next session)

λ and μ are both mechanically computable over GF(2):
- μ(N): from the Horn closed family (done tonight for 8 algebras);
- λ(N): maximal submodules = preimages of hyperplanes of `top N`
  (finitely many over F₂), and `K` is lazy iff `tr_K(N) ≠ N`, one QPA
  hom-image computation per pair (trace absorbs powers, so a single
  trace test decides `N ∈ Fac(K)`).

Scan plan: all indecomposables over the 20-algebra corpus + the June
witnesses (algebra B, the loop algebra C, Kronecker truncations, the
G₂-form over F₂ if expressible); test `λ ≤ 1 ⟹ μ = 1` (the conjecture's
contrapositive), `λ ≥ 2 ⟺ μ ≥ 2` (the observed pattern on all four
known junction roots), and collect the trace-maximality statistics that
§1 shows control the lower bound. Any violation is a counterexample to
the June lazy-maximal conjecture; none strengthens it toward a proof
via the §1 lemmas.

## Proposed ledger changes

None without owner instruction. If recorded: Lemmas TC and CV
`proved/agent`; the λ-lower-bound display as their corollary; the scan
design as the frontier's next action.
