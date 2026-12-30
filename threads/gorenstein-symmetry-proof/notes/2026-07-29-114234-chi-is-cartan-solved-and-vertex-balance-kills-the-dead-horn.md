# Stratum P-36: chi is Cartan-solved; vertex balance kills the RHom-dead horn

Date: 2026-07-29T11:42:34+09:00
Agent: claude
Thread: gorenstein-symmetry-proof

Closes both P-35 frontier questions with a proof. Setting: claim 42,
`C_{vw} = dim e_v A e_w` the Cartan matrix, `𝟙` the all-ones vector.

## Lemma II18 (Cartan solution of chi)

Let `id(_A A) = n < ∞`.

1. The claim-42(2) system reads `C^T χ = C 𝟙`: its right side
   `r_w = dim e_w A` is the `w`-th row sum of `C`. With
   `det C ≠ 0`: `χ = (C^T)^{-1} C 𝟙 = M 𝟙`, `M = (C^T)^{-1} C` —
   computable from Cartan data alone; `det M = 1`.
2. (Balance criterion) `χ = 𝟙` ⟺ `C 𝟙 = C^T 𝟙` ⟺
   `dim e_w A = dim A e_w` for every `w` ("vertex-balanced").
   Proof: `χ = 𝟙` solves the system iff `C^T 𝟙 = C 𝟙`; uniqueness
   from `det C ≠ 0`. In that case `χ` is the composition-length
   functional, so by claim 42(4) `𝒯 = 0`: SNC-left holds and horn
   (B*) is EMPTY on every vertex-balanced algebra of finite left
   self-injective dimension (det `C ≠ 0`). Consequently a
   (B*)-flavor counterexample must be vertex-UNBALANCED — a new
   instant sieve line. On balanced algebras at `id = 2`, every
   `X ∈ ⊥A` moreover has `dim X* = ℓ(X)`.
3. (Mirror) When also `id(A_A) < ∞`, `C χ' = C^T 𝟙`, so
   `χ' = M^{-1} 𝟙` — on a counterexample `χ'` has no homological
   meaning, only `χ` does.

## Verification (exact scope: all 35 id-2 anchors)

Program:
`experiments/gorenstein-symmetry-proof/verify-cartan-chi-identity-id2-anchors.py`
(exact rational solves; anchors rebuilt through their census code
paths). Asserted per anchor: the stored `χ` equals the Cartan
solution; balance ⟺ `χ = 𝟙`. Data:
`data/gorenstein-symmetry-proof/cartan-chi-identity-id2.json`.

- LL locus (24 anchors, both fields): exactly TWO Cartan matrices
  occur, `[[2,2],[2,4]]` and `[[4,2],[2,2]]`, identical lists over
  GF(2) and GF(3); both are balanced — profile-constancy of
  `χ = (1,1)` is the balance criterion, not Cartan rigidity.
- LT locus (11 anchors, both fields): ONE Cartan matrix,
  `[[5,3],[1,1]]` (det 2), for every anchor — constancy of
  `χ = (3,−7)` is Cartan rigidity here. `M² 𝟙 = −𝟙` verified,
  which proves the observed `χ' = −χ` (P-35 frontier 2 closed:
  `χ = M𝟙 = −M^{-1}𝟙 = −χ'`).

So the id-2 locus of these strata carries THREE Cartan classes
total, field-independent, and `χ` is an invariant of the Cartan
class — both P-35 regularities are now theorems about those three
matrices.

## Canonical implications

- Claim 44 (new): Lemma II18 and the Cartan-class census.
- Sieve upgrade (propagated to the counterexample thread): for any
  future candidate, compute `C`; balanced ⟹ (B*) off the table;
  unbalanced ⟹ `χ = M𝟙` pins the `𝒯`-composition cone.

## Frontier

1. Cartan classes of id-2 loci in wider strata: does finiteness of
   `id` constrain `C` (three classes here; is the list finite per
   quiver class)? Connects to the Cartan-determinant thread's
   territory (`det C = 2, 4, 2` here, all nonzero).
2. Carried: horn kills (A*)/(C*); `𝔞 = 𝔷'` dichotomy; (B*) via II3
   on unbalanced profiles.
