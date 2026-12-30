# Stratum P-31: the socle part of l(𝔷') is exactly the non-projective socle of E(_A A)

Date: 2026-07-29T10:42:21+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

P-30 frontier item 2 asked: is `Σ_h h(soc J⁰) = 0` (equivalently
`soc(_A A)·𝔷' = 0`) a theorem at `id(_A A) = 2`, `domdim = 0`?
Answer: it is a theorem exactly when `A` has no left
projective-injective — and the general statement is an exact,
id-free computation of `soc(_A A) ∩ l(𝔷')`.

Setting: any f.d. algebra `A`; `J⁰ = E(_A A)`, `ι' : A → J⁰` the
envelope; `𝔷' = tr_{J⁰}(A) = {h(1) : h ∈ Hom_A(J⁰, A)}`;
`l(𝔷') = {x : x𝔷' = 0}`. We identify `A` with `ι'(A) ⊆ J⁰`; then
`x·h(1) = h(x)` for `x ∈ A` (left-linearity, as in claim 37), and
`soc(_A A) = soc(J⁰)` (essential extension: every simple line of
`soc J⁰` meets, hence lies in, `ι'(A)`).

## Lemma II14.0 (reject coordinates)

`l(𝔷') = A ∩ Rej_{J⁰}(A)` where `Rej_{J⁰}(A) = ⋂_{h : J⁰ → A} ker h`.

Proof. `x ∈ l(𝔷')` ⟺ `x·h(1) = 0` for all `h` ⟺ `h(x) = 0` for all
`h`. ∎

## Theorem II14 (socle part of the left trace annihilator)

Decompose `J⁰ = E(_A A) = ⊕_{i=1}^m I_i` into indecomposable
(injective) summands; each `I_i` has simple essential socle. Then

  `soc(_A A) ∩ l(𝔷') = ⊕_{i : I_i not projective} soc(I_i)`.

Proof. (⊇) Let `I_i` be non-projective, `u ∈ soc(I_i)`, `h : J⁰ → A`
arbitrary; claim `h(u) = 0`. If `h(u) ≠ 0` then `u ≠ 0` spans
`S_i = soc(I_i)` (simple), so `ker(h|_{I_i}) ∩ S_i` is a proper
submodule of `S_i`, hence `0`; since `S_i` is essential in `I_i`,
`h|_{I_i}` is injective. Its image is an injective submodule of
`_A A`, hence a direct summand, so `I_i` is isomorphic to a direct
summand of the regular module — projective. Contradiction. Summing
components: every `h` kills `⊕_{non-proj} soc(I_i)`, which lies in
`soc(J⁰) = soc(_A A) ⊆ A`.

(⊆) Let `u ∈ soc(J⁰) ∩ l(𝔷')`, `u = Σ u_i` with `u_i ∈ soc(I_i)`.
Suppose `u_j ≠ 0` with `I_j` projective, i.e. `I_j ≅ Ae_v`
(indecomposable projective). Take `h : J⁰ ↠ I_j ≅ Ae_v ↪ A`
(component projection, isomorphism, inclusion). Then `h(u) = h(u_j)
≠ 0`, contradicting Lemma II14.0. So `u` has components only in
non-projective summands. ∎

## Corollary II14.1 (when the socle-trace product vanishes)

For any f.d. algebra the following are equivalent:

1. `soc(_A A)·𝔷' = 0` (i.e. `soc(_A A) ⊆ l(𝔷')`);
2. no indecomposable summand of `E(_A A)` is projective;
3. `A` has no left projective-injective module;
4. `𝔷' ⊆ rad A` (claim 37's mirror of claim 32(a)).

Proof. (1) ⟺ (2) is Theorem II14. (2) ⟺ (3): a left proj-injective
indecomposable `Ae_v` has simple socle inside `soc(_A A)`, so
`Ae_v = E(soc Ae_v)` is a summand of `E(soc(_A A)) = J⁰`;
conversely a projective summand of `J⁰` is proj-injective.
(3) ⟺ (4) is the claim-37 mirror of claim 32(a) (`e_v ∈ 𝔷'` ⟺
`Ae_v` injective; if no idempotent lies in the ideal `𝔷'`, then
`𝔷' ⊆ rad`). ∎

Right mirror (same proof, right modules): `soc(A_A) ∩ r(𝔷)` equals
the non-projective socle part of `E(A_A)`, and `soc(A_A)·... = 0`
mirrors likewise with right proj-injectives. Not used below.

## Corollary II14.2 (P-30's empirical profiles are theorems)

- `domdim(_A A) ≥ 1` ⟹ every summand of `J⁰` is projective ⟹
  `soc(_A A) ∩ l(𝔷') = 0` (indeed `l(𝔷') = 0` entirely, claim
  37(b)).
- No left proj-injective ⟹ `soc(_A A) ⊆ l(𝔷')` — the whole socle
  passes the `𝔷'`-pin. This is exactly what the P-30 probe saw on
  the 5 domdim-0 anchors (none has a left proj-injective; socle
  dim 4 inside `l(𝔷')` of dim 8–9), and the `l(𝔷') = 0` rows on
  the 4 domdim-2 anchors. The probe data
  (`data/gorenstein-symmetry-proof/fake-lock-probe-id2-gf2-loewy4.json`)
  is a machine consistency check of II14; no new computation
  needed.

## Corollary II14.3 (the 𝔷'-pin IS proj-injective avoidance)

On a GSC counterexample at `id(_A A) = 2`, claim 37(c1)
(`U_S ⊆ l(𝔷') ∩ soc(_A A)`) is equivalent to: `U_S` has zero
component in `soc(I_i)` for every projective indecomposable summand
`I_i ⊆ J⁰` — i.e. the `𝔷'`-pin carries exactly the content of
claim 37(c2) (avoidance of left proj-injective socles) and nothing
more. Consequently:

- On counterexamples WITHOUT left proj-injectives the `𝔷'`-pin is
  vacuous (every socle line passes). By claim 36's phenomenon,
  `domdim = 0` (claim 22) does NOT exclude left proj-injectives, so
  the pin retains bite exactly on the (possible) counterexamples
  that carry one.
- Route (i)'s computable weak pins reduce to: `𝒫₀`-annihilation
  plus proj-injective-socle avoidance. P-30 showed both can be
  vacuous simultaneously on Gorenstein anchors; II14 shows the
  `𝔷'`-half is STRUCTURALLY vacuous whenever no left proj-inj
  exists — the separating content of route (i) must come from
  `𝔞 ∖ 𝔷'` (the defect annihilator beyond the trace) or the
  witness origin. P-30 frontier priority 1 (compute `𝔞` exactly)
  is confirmed as the only live edge of route (i).

## Canonical implications

- Claim 39 (new): Theorem II14 + Corollaries. P-30 frontier item 2
  is closed: `soc(_A A)·𝔷' = 0` is not id- or domdim-governed but
  proj-inj-governed; claim 37(c1) is subsumed by (c2) and should
  not be counted as an independent pin in the attack map.

## Frontier

1. (carried, now sole route-(i) edge) Compute `𝔞 = r-ann(γ²)`
   exactly on the 5 domdim-0 anchors: needs `γ²` as an extension
   class and the End(DA)-action on `Ext²(DA, A)` via chain maps
   lifted along the minimal projective resolution of `DA`.
2. Carried: (C*-per) pressure points (claim 34); (B*) via II3;
   GNC-left at finite id (parked hard open); general-`n`;
   `𝔷 = 0` structure at `id ≥ 3`.
