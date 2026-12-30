Date: 2026-07-13 (sequence ID 0210; wall clock 2026-07-12 ~21:20 JST)
Agent: claude
Type: proof

# Theorem R2 proved: the non-local species bound, via the Four-Terms theorem and an essential-socle argument

Closes residue (R2) of the level-3 assembly
(`2026-07-13-0005`, `2026-07-13-0035` §3, `2026-07-13-0155` §3).

## 0. Exact literature input (source-checked)

H. Krause, *On the Four Terms in the Middle Theorem for almost split
sequences* (Benson library `maths-papers/kl/krause_h/on-the-four-terms-
in-the-middle-theorem-for-almost-split-sequences.pdf`; extracted text
`references/derived/text/krause-four-terms.txt`, lines 9–16) states
**Liu's theorem**: for an almost split sequence
`0 → X → ⊕_{i=1}^r Y_i → Z → 0` over an artin algebra with all `Y_i`
indecomposable, if `X` has a projective predecessor and `Z` an injective
successor in the AR quiver, then `r ≤ 4`, and `r = 4` implies ONE `Y_i`
is projective-injective and THE OTHERS ARE NEITHER PROJECTIVE NOR
INJECTIVE. (Krause proves the combinatorial translation-quiver version,
same file lines 52–66; the original count is Bautista–Brenner, extracted
at `references/derived/text/bautista-brenner-four-terms.txt`.) For a
connected representation-finite algebra every indecomposable has a
projective predecessor and an injective successor, so the hypotheses
hold at every almost split sequence.

## 1. Theorem R2

> **Theorem R2.** Let `A` be basic rep-finite over an algebraically
> closed field, `u` a NON-local noninjective indecomposable summand of
> `rad P` (`ℓ := ℓ(top u) ≥ 2`). Then the number of internal chains at
> `(P, u)` is at most `2(ℓ − 1)`.

Proof. Internal targets are summands of the middle `E′(u)` of the almost
split sequence starting at `u`, and `P | E′(u)`; projective summands are
never internal targets (an irreducible epi onto a projective would
split, and projective targets are the pp/bad strata), injective summands
are excluded by definition. By Liu's theorem `E′(u)` has at most 4
summands.

Case `r ≤ 3`: internal ≤ `r − 1 ≤ 2 ≤ 2(ℓ−1)`. ∎ for `ℓ = 2`; for
`ℓ ≥ 3` even `r = 4` gives internal ≤ 3 < 2(ℓ−1). It remains to exclude
internal = 3 when `ℓ = 2`, i.e. the case `r = 4` with all three non-`P`
summands internal.

Suppose `r = 4`. By Liu's theorem one summand is projective-injective
and the others are neither projective nor injective; since `P` is a
projective summand, `P` itself must be the projective-injective one.

*Step 1: `rad P` is indecomposable, so `u = rad P`.* `P` is
indecomposable injective, so `soc P` is simple and ESSENTIAL in `P`
(any nonzero submodule `V` has `soc V ⊆ soc P`, hence meets it). If
`rad P = u ⊕ R′` with both parts nonzero, essentiality puts the simple
`soc P` inside `u` and inside `R′`, i.e. in `u ∩ R′ = 0` — absurd.

*Step 2: contradiction with `ℓ = 2`.* For projective-injective
non-simple `P`, the almost split sequence starting at `rad P` is the
standard one `0 → rad P → rad P/soc P ⊕ P → P/soc P → 0` (ARS). With
`u = rad P` and `r = 4`, the summand `rad P/soc P = u/soc P` must have
THREE indecomposable summands. But `u` is not simple (`ℓ = 2`), so
`soc u = soc P ⊆ rad u` (otherwise the simple socle splits off the top
of the indecomposable `u`, forcing `u` simple), whence
`top(u/soc P) = top u` has length `ℓ = 2` — while a direct sum of three
nonzero modules has top length at least 3. Contradiction. ∎

## 2. Assembly impact

The level-3 assembly (`v ≥ 3`) now rests ONLY on Lemma L (R1's last
piece) and the R3 aggregate booking; R2 is closed. The `Σ_{u nonlocal}
2(ℓ(top u)−1) ≤ 2·slack ≤ slack·(v−1)` arithmetic is unchanged.

## Proposed ledger changes

None without owner instruction. If recorded: Theorem R2 `proved/agent`
(literature inputs exact-source-checked as in §0: Liu's theorem via
Krause; standard proj-injective sequence via ARS).
