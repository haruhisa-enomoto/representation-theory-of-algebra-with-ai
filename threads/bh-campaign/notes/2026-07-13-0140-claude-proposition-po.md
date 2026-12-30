Date: 2026-07-13 (sequence ID 0140; wall clock 2026-07-12 ~22:30 JST)
Agent: claude
Type: proof

# Proposition PO: the middle of an AR sequence ending at a local module is a quotient of τm ⊕ P(top m) — the new tool for Lemma L

## 1. The proposition

> **Proposition PO.** Let `m` be local nonprojective with top `S_j`,
> projective cover `q : P_j ↠ m`, and AR sequence
> `0 → τm → M → m → 0` (`M` the middle). Then there is an exact sequence
>
> ```text
> 0 → Ω(m) → τm ⊕ P_j → M → 0,   Ω(m) = ker q.
> ```
>
> In particular `top(M)` is a quotient of `top(τm) ⊕ S_j`, so
> `ℓ(top M) ≤ ℓ(top τm) + 1`, and summand-wise
> `Σ_{X | M} ℓ(top X) ≤ ℓ(top τm) + 1`.

Proof. Form the pullback `X = {(w, p) ∈ M × P_j : f(w) = q(p)}` of the
AR epi `f : M ↠ m` along `q`. The projection `X → P_j` is epi with kernel
`ker f = τm`; since `P_j` is projective the sequence
`0 → τm → X → P_j → 0` splits, so `X ≅ τm ⊕ P_j`. The other projection
`X → M`, `(w,p) ↦ w`, is epi because `q` is epi (`f⁻¹(im q) = M`), and
its kernel is `{(0,p) : q(p) = 0} ≅ Ω(m)`. The top statement is right
exactness of `− ⊗ top`; the summand-wise form is additivity of top. ∎

(The dual argument — pushout along `v′ ↪ I(soc v′)` for colocal `v′` —
gives the dual statement; both are elementary but I found no repo or ARS
occurrence of this middle-term bound in this form.)

## 2. Consequences for Lemma L (both-epi at local u)

In the both-epi configuration the chain target `m` IS local (quotient of
local `u`), so PO applies to its AR sequence `0 → τm → u ⊕ E₂ → m → 0`:

```text
ℓ(top u) + ℓ(top E₂) ≤ ℓ(top τm) + 1.
```

With `u` local (`ℓ(top u) = 1`) and `E₂ ≠ 0` (forced by both-epi):
`ℓ(top τm) ≥ ℓ(top E₂) ≥ 1`, and every summand of the middle is
constrained through `top(τm)`. Moreover `g : τm ↠ u` epi gives
`S_j | top(τm)` (`top u = S_j`), and the earlier socle-budget (note 0125)
bounds the mono-component summands. What remains for Lemma L is a
multiplicity argument pinning `top(τm)` against the quotient sequence —
the first finite, concrete calculation for the next session; PO also
directly attacks the ℓ = 2 Bautista–Brenner corner (it bounds middles of
AR sequences ending at local modules by quiver data of `τm`).

## Proposed ledger changes

None without owner instruction. If recorded: Proposition PO as
`proved/agent` (new structural lemma; prior-coverage grep of the ARS OCR
and repo notes found no statement of this form — flag for a literature
double-check alongside the Krause item).
