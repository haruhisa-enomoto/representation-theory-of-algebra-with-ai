# Stratum P-32: the reachability criterion is not necessary — full-strength fake locks exist

Date: 2026-07-29T11:04:49+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

P-30/P-31 left one live edge on route (i): compute the FULL defect
annihilator `𝔞 = {a : Ext²(DA, A)·a⋆ = 0}` (claim 23), not just its
trace part `𝔷' ⊆ 𝔞` (claim 37), and test whether the full lock
space and the reachability criterion `R = DA` separate
counterexamples from Gorenstein algebras. Answer: they do NOT.
Route (i) is closed.

## Computation (exact scope)

Program:
`experiments/gorenstein-symmetry-proof/compute-defect-annihilator-and-reachability-id2-anchors.py`
(engine: qpa rust port, Python binding, PORT_GIT_COMMIT
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`, GF(2)). Scope: all 9
certified Gorenstein `id = 2` anchors of the GF(2) Loewy-4
two-vertex strata (LL 6, LT 3). Data:
`data/gorenstein-symmetry-proof/defect-annihilator-reachability-id2-gf2-loewy4.json`.

Method, all in `mod-A`: `DA` is built in dual-path coordinates
(dual basis `p*` of the canonical path basis, graded by source
vertex, arrow action `(p*·α)(x) = p*(αx)`) and verified isomorphic
to the sum of the indecomposable injectives; the identification
`End(DA) ≅ A` is realized by `a ↦ a⋆` = transpose of right
multiplication (verified: full rank, `dim End(DA) = dim A`);
`Ext²(DA, A) = Hom(P₂, A)/im(d₂*)` from the projective resolution
of `DA` (`pd DA = 2`, `P₃ = 0` verified); the action of each `a⋆`
on `Ext²` by chain-map lifting (`comparison_lifting_to_projective_resolution`,
both commuting squares asserted per lift); `𝔞` = null space of
`a ↦ (action on Ext²)`; true lock space = `soc(_A A) ∩ l(𝔞)`;
`R = Σ_{f ∈ 𝔞} im f + Σ_{P' ∈ 𝒫₀} tr_{P'}(DA)`. Independent
cross-checks per anchor: per-vertex `Ext²` dims recomputed over
`B = A^op` by the P-30 syzygy-count route (equal on all 9); `𝒫₀`
and `soc` match the P-30 output; `dim 𝔞 ≥ dim 𝔷'` (claim 37).

## Results

| profile | count | `dim Ext²(DA,A)` | `dim 𝔞` | `dim 𝔷'` | true lock | `dim R` (of 10) |
|---|---|---|---|---|---|---|
| LL, domdim 2 | 4 | 2 | 8 | 8 | 0 | 10 = DA |
| LL, domdim 0 | 2 | 9 | 5 | 5 | 4 = full socle | **2 ⊊ DA** |
| LT, domdim 0 | 3 | 7 | 9 | 4 | 0 | 10 = DA |

The two headline (LL, domdim-0) anchors were independently
re-verified Gorenstein: `id(A_A) = id(_A A) = 2` recomputed
directly. On them `top(DA) = S₁⁴` (resp. `S₂⁴`), `top(R) = S₁`
(resp. `S₂`), `top(DA/R) = S₁⁴` (resp. `S₂⁴`); the two anchors are
mirror images across the vertex swap.

## Headline consequences

1. **`R = DA` is strictly sufficient, not necessary** (claim
   23(b)'s converse is refuted): two certified Gorenstein algebras
   have `R ⊊ DA` with a full simple missing from the reachable
   top-quotient. The reachability criterion cannot characterize
   Gorenstein at `id = 2`.
2. **Full-strength fake locks exist**: on those anchors the TRUE
   lock space `soc(_A A) ∩ l(𝔞)` (with `𝒫₀ = ∅`) is the whole
   socle — every socle line satisfies every recorded necessary
   condition of claims 23(c)/24(d)/37. The locked-line data
   carries NO separating power, even at full `𝔞`-strength. Route
   (i) is closed: the only remaining content of the γ²-machinery
   is the witness origin (claim 25's receiver `M ∈ DA^⊥` with
   `Ext¹(Z₁, M) ≠ 0`).
3. **`𝔞 = 𝔷'` happens — and so does `𝔞 ⊋ 𝔷'`**: on the LL
   domdim-0 anchors the trace exhausts the defect annihilator
   (`dim 5 = 5`), and then claims 37/39 force the failure
   structurally: `R = Σ im(z'⋆) = (l(𝔷'))^⊥` has dimension
   `10 − dim l(𝔷') = 2` (matches exactly), and no left
   proj-injective makes the lock space the full socle (claim 39).
   On the LT domdim-0 anchors `𝔞` is a maximal right ideal
   (`dim 9 > 4`) and the part of `𝔞` beyond the trace reaches all
   of `DA`. Both behaviors occur at domdim 0.

## Correction flag: claims 23(c) and 24(d) at multiplicity

The data exposes a wording defect. On the headline anchors `S₁`
occurs in `top(R)` yet `R ⊊ DA`, because `top(DA) = S₁⁴` has
multiplicity: Nakayama gives a PROPER SUBSPACE of `top(DA)`, not a
missing isotype. Corollary Z2's phrasing "S does not occur in
`top(R)`" is valid only when `top(DA)` is multiplicity-free. The
correct general statements, with unchanged proofs:

- (23(c) corrected) every counterexample has `DA/R ≠ 0`, and every
  simple `S ≤ top(DA/R)` has `Ext²(DA, P(S)) ≠ 0` (if
  `P(S) ∈ 𝒫₀`, its trace covers the full `S`-isotypic part of
  `top(DA)`, forcing `S ∉ top(DA/R)`).
- (24(d) corrected) dually `R^⊥ ⊆ _A A` is a nonzero left
  submodule with `R^⊥ = l(𝔞) ∩ ⋂_{P' ∈ 𝒫₀} ann_A(D(P'))` (direct
  computation: `⟨a⋆φ, x⟩ = φ(xa)`), and any socle line
  `U_S ⊆ R^⊥` satisfies all the recorded annihilations. The lock
  space computed here IS `soc(_A A) ∩ R^⊥ = soc(D(DA/R))`.

So the locked-line pins all survive in the quotient form — but by
consequence 2 they are satisfied on Gorenstein algebras too.

## Canonical implications

- Claim 40 (new): results table + consequences 1–3 above,
  verified-computationally on the stated scope.
- Claims 23(c), 24(d): multiplicity correction flag (statement
  form, proofs unchanged); annotate.
- Attack map route (i): CLOSED (no separating power at any
  strength); live routes are (ii) (B*), (iv) (C*), (v) general
  `n`, and the claim-25 witness origin.

## Frontier

1. Witness origin (now the sole content of the γ²-side): a
   counterexample is exactly `id(_A A) = 2` plus an indecomposable
   non-injective `M ∈ DA^⊥` with `Ext¹(Z₁, M) ≠ 0` (claim 25).
   Attack the receiver `M` directly (its `Ā`-module structure,
   claim 26–32 anatomy) instead of the lock.
2. New structure question from the data: what governs
   `𝔞 = 𝔷'` vs `𝔞 ⊋ 𝔷'` at domdim 0? On `𝔞 = 𝔷'` algebras the
   whole claim-23 machinery degenerates to the trace theory
   (claims 37–39). Is `𝔞 = 𝔷'` itself a horn-relevant dichotomy?
3. Carried: (C*-per) pressure points (claim 34); (B*) via II3;
   GNC-left at finite id (parked); `𝔷 = 0` at `id ≥ 3`.
