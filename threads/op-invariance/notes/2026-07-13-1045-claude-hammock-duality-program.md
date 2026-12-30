Date: 2026-07-13 10:45 JST
Agent: claude
Type: handoff

# The hammock-duality program: OP as per-simple rule duality on self-dual hammocks (row 17 generalized beyond strings)

Independent OP campaign phase 2 continuation. Companion to the exact
equivalence note (`2026-07-13-1005`). This note records the structural
program that the hammock literature package makes available, with its
proof obligations stated exactly. No claims are marked proved here.

## 1. The factorization observation

Let `A` be rep-finite artin, `K ⊆ ind A`. The Gen/trace criterion says
`M ∈ Fac(add K)` iff `t_K(M) + rad M = M`, i.e. iff the traces cover
`top M`. Decompose `top M` by simples: coverage is the CONJUNCTION over
simples `E` with `[top M : E] ≠ 0` of:

> (Cov_E) the `E`-isotypic part of `top M` is covered by images of maps
> from `add K`.

(Cov_E) involves only `Hom(P_E, −)`-data, i.e. lives inside the hammock
`H_E` = supp `dim Hom(P_E, −)` with its hammock function
`ℓ_E = dim Hom(P_E, −) = dim Hom(−, I_E)` (Brenner's necessity
construction; extraction refs in `2026-07-13-1005`). So the rooted
circuits of `L_Q(A)` factor as per-hammock coverage rules; dually the
circuits of `L_S(A)` are the per-hammock SOCLE-coverage rules on the
SAME hammock family `{H_E}` (one per simple), since `H_E` also equals
supp `dim Hom(−, I_E)`.

Under `A ↦ A^op`, the hammock family maps to itself
(`H_E(A^op) = D(H_E(A))` with source/sink exchanged), and
Ringel–Vossieck Corollary 2 (self-duality: the opposite of a hammock is
a hammock with the SAME function) exchanges exactly the peak-coverage
and socle-coverage rule systems. For string algebras this specializes
to row 17's peak-stem = quotient closure / valley-costem = submodule
closure theorem: string hammocks are thin (RV §10, `H_E ≅ Γ𝔖(S_E)`),
and the multiplicity subtleties below vanish.

**OP is thereby the statement that two Horn-type systems on `ind A`,
with rule families indexed by the same self-dual hammocks, have equal
closed-set profiles.** This is the first formulation in which the
Q-side and S-side data are visibly carried by a common self-dual
object; every prior formulation had the two sides on structurally
unrelated carriers.

## 2. Exact proof obligations (the honest list)

1. **(F) Factorization, stated and proved cleanly.** For multiplicity
   `[top M : E] = 1`, (Cov_E) is a set-coverage (Horn) rule; for
   multiplicities ≥ 2 it is a RANK condition on a subspace arrangement
   (matroid-Horn). Obligation: formalize the rule object (dimension of
   covered subspace vs full `E`-part), and prove the conjunction
   statement from the trace criterion. This is a routine but
   convention-laden lemma; the string case (row 17) is the model.
2. **(R) Combinatorial computability of the rules from `(Γ, ℓ_E)`.**
   The stems available to cover an `E`-peak of `M` are images of maps
   through `H_E`; obligation: express the rule hypergraph from hammock
   data (candidates: RV's `H(E)` radical-layer quiver; the χ-matrices
   of `2026-07-13-1005` give all `dim Hom` layers).
3. **(D) The duality lemma.** Under reversal, the rule system of `H_E`
   for Q maps to the rule system of the reversed hammock for S with the
   SAME function `ℓ_E`. Obligation: exact statement + proof from RV
   Cor. 2 and the `ℓ` symmetry (`dim Hom(P_E,−) = dim Hom(−,I_E)`).
4. **(X) The coupling problem — the real difficulty, stated plainly.**
   Closed-set profiles are NOT per-hammock products: the rules of
   different hammocks share the ground set `ind A` and couple. Row 17's
   history warns exactly here (single-string contraction fibers differ;
   only coupled deletion+contraction sums match; 1815's certified
   sequential no-go). Any per-hammock proof must aggregate over the
   family — the FS-L uncorrelatedness/transfer mechanism (proved for
   the all-L one-generator sector, note `2026-07-13-0345`) is the
   in-house prototype of such an aggregation, with the hammock function
   as the weight. Obligation: a coupling calculus — realistic first
   target: algebras whose hammocks are chains (thin, linear posets),
   where the FS-L transfer applies verbatim.

## 3. Why this is the right organization (evidence)

- Strings: row 17 IS the thin case, and every proved string sector
  (rows 3, 5, 5a, 6) aggregates per-peak data — i.e., per-hammock.
- The corank tower's proved layers localize at walls of hammocks
  (boundary vertices are hammock endpoints).
- The self-duality is exactly the ingredient the "aggregate reversal"
  frontier (row 25 / frontier 9) lacked a carrier for.
- All 3,551 realizable-quiver verifications and every census are
  consistent with it; every synthetic asymmetric specimen VIOLATES
  hammock existence (condition C / H-simple) — i.e., asymmetry only
  ever arises when hammocks are absent.

## Proposed ledger changes

None (handoff/program note). If the owner wants a frontier update:
replace the frontier-9 "general aggregate invariant" wording by the
hammock-duality program with obligations (F), (R), (D), (X) as stated.
