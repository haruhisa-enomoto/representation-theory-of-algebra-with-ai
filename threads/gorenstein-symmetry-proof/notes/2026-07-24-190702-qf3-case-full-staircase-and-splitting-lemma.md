# Stratum P-10: the QF-3 case — full staircase, splitting lemma, m = 3 forces domdim 0

Date: 2026-07-24T19:07:02+09:00
Agent: claude

Standing notation as before. Case (1,1) = counterexample at
`id(_A A) = n = 2` with `domdim(A) = 1` (P-9). `Z_j` = cosyzygies of
`A_A`, so `Z_j = D(Y_j)`, `pd Z_j = id Y_j`.

## 1. An unconditional splitting lemma

**Lemma S1.** For any artin algebra `A` (any `n`): if `Ω D(A)` is
injective — equivalently, if the first cosyzygy `Z_1` of `A_A` is
projective — then `A` is selfinjective.

Proof. `Z_1 = D(Ω D(A))` (P-6 dictionary: the coresolution of `A_A`
is `D` of the projective resolution of `_A D(A)`), so `Ω D(A)`
injective iff `Z_1` projective. Then `0 -> A -> I^0 -> Z_1 -> 0`
splits, so `A_A` is a summand of the injective `I^0`, hence
injective. QED

Consequence: on any non-selfinjective algebra, `id(Ω D(A)) >= 1` and
`pd Z_1 >= 1`.

## 2. Case (1,1): the staircase extends to the top

**Theorem S2.** Let `A` be a counterexample at `n = 2` with
`domdim(A) = 1` (case (1,1)). Then:

1. `id(Ω Q) = 1` and `pd Z_1 = 1` exactly; consequently
   `m = id(Ω^2 Q) = 2`, and `id(Ω^j Q) = j` for **all** `j >= 0`
   (full exact staircase), `pd Z_j = j` for all `j >= 0`.
2. Writing `E^0 -> E^1` for the minimal injective coresolution of
   `Ω Q`: `P_0 ≅ E(Ω Q) ⊕ E'` and `Q ≅ E^1 ⊕ E'` for a
   projective-injective `E'`, and `E(Ω Q) = P(E^1)` — the injective
   envelope of `Ω Q` is the projective cover of the complementary
   part of the cogenerator.

Proof. (1) `domdim >= 1` makes `I^0` projective, and `I^0 = D(P_0)`
makes `P_0 = P(Q)` projective-injective. Then
`0 -> ΩQ -> P_0 -> Q -> 0` is an injective coresolution of `ΩQ`
(both `P_0` and `Q` injective), so `id(ΩQ) <= 1`; Lemma S1 rules out
`id(ΩQ) = 0` (`A` is not selfinjective, having `id = 2 ≠ 0`). So
`id(ΩQ) = 1`. Then `id(Ω^2 Q) <= max(id P_1, id ΩQ + 1) = 2`, so
`m = 2` (claim 13 forces `m >= 2` on a counterexample), and the
exact staircase (claim 13, `m = n` case) gives `id(Ω^j Q) = j` for
`j >= 2`; `j = 0, 1` were just computed. Dualize for `Z_j`.

(2) `0 -> ΩQ -> P_0 -> Q -> 0` and the minimal coresolution
`0 -> ΩQ -> E(ΩQ) -> E^1 -> 0` are two injective coresolutions of
the same module; the minimal one splits off: `P_0 ≅ E(ΩQ) ⊕ E'`,
`Q ≅ E^1 ⊕ E'` with `E'` injective, and `E' | P_0` makes `E'`
projective-injective. Covers: `P_0 = P(Q) = P(E^1) ⊕ P(E')` and
`P(E') = E'` (projective), so `E(ΩQ) = P(E^1)`. QED

**Corollary S3 (the m = 3 flavor is a domdim-0 phenomenon).** Any
algebra with `id(_A A) = 2` and `id(Ω^2 D(A)) = 3` (the claim-12
live signature) has `domdim(A) = 0`, i.e. `E(A_A)` and `E(_A A)`
are both nonprojective.

Proof. Such an algebra is a counterexample (claim 12), so P-9 puts
it in case (0,0) or (1,1); case (1,1) forces `m = 2` by Theorem
S2(1). QED

## 3. Bookkeeping identities in case (1,1)

Every indecomposable injective left module occurs exactly once in
`Q = E^1 ⊕ E'`. The `E'`-part is projective-injective; the
`E^1`-part is the cokernel of the minimal coresolution of `ΩQ`.
Since `domdim = 1` exactly, `P_1 = P(ΩQ)` is not injective
(Theorem R: else the right window holds at length 2), and some
indecomposable summand of `P_1` has `id = 2` (P-9). The two-sided
picture: `A ⊆ I^0 = D(P_0)` with `I^0` projective-injective
faithful (QF-3), `I^1 = D(P_1)` with `pd I^1 = 2` exactly.

## 4. Frontier

Case (1,1) is now a tightly constrained configuration: full exact
staircase from `j = 0`, the `E'`/`E^1` splitting of the
cogenerator, `E(ΩQ) = P(E^1)`, `P_1` noninjective with an `id = 2`
summand. Next lever candidates: (i) iterate the S2(2) comparison at
the next level (`Ω^2 Q ⊆ P_1`, coker `ΩQ` of `id = 1`) to force
`P_1`-structure against noninjectivity; (ii) Nakayama-permutation
bookkeeping on `E'` (proj-inj part) to bound which simples can
support `E^1`, then collide with the witness simples `W` (claim
16). Case (0,0) (`domdim = 0`, includes all `m = 3` candidates by
S3) still has no completion-type lever; it inherits only the
claim-16 anatomy.

Dependencies: claims 12, 13, 16, 17; Lemma S1, Theorem S2,
Corollary S3 proved inline.
