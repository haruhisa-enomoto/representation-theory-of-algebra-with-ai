# Stratum P-11: completability collapse — GSC-direction as one co-t-structure, two triangles at n = 2

Date: 2026-07-24T19:21:41+09:00
Agent: claude

Correction (2026-09-05): Lemma U3's assertion that every perfect complex
becomes a bounded free complex after adding contractibles is false. The
[cotilting repair](2026-09-05-135033-cotilting-repair-and-finite-window-symmetry.md)
supplies the needed direct-summand closure of the decomposition class,
preserving U3's generator reduction and the one-triangle consequence.

Source audited: arXiv:2402.13356 (Angeleri Hugel–Laking–Vitoria–
Zvonareva, "Fishing for complements...", local copy
`references/items/arxiv/2402.13356v2/source/fishing-for-complements-arxiv.tex`,
line numbers below refer to it). Standing notation; in addition
`per(A) := K^b(proj mod-A)` (right modules), `s` = number of
simples, and `σ` = Normal form C = the minimal projective
resolution of `T_R = D(A)_A`, a complex in degrees `[-n, 0]`
(exists since `pd T_R = id(_A A) = n`). Boot note section 3
recorded: `σ` is presilting with exactly `s` pairwise
nonisomorphic indecomposable summands, and
**`σ` silting ⟺ id(A_A) < ∞**. `V_X := {T : Hom(X, T[>0]) = 0}`
(paper's convention, line 327; `V_X` is suspended). `A` denotes
also the stalk complex `A[0]`, the canonical silting object.

## 1. What the paper provides (audited statements)

1. **Small completion theorem** (line 762): a classic presilting
   object `X` in a suitable `T` (k-linear Hom-finite Krull-Schmidt
   qualifies; the precovering hypothesis is automatic there, per
   their remark) admits a silting complement iff there is a
   classic silting `M` with `add M ≥ add X` such that
   `(⊥V, V := V_X ∩ V_M)` is a co-t-structure in `T`.
2. **Bongartz completion** (Proposition, line 906; also DeFe15,
   Wei13, BY): if `X` is two-term with respect to a silting `M`
   (`add M ≥ add X ≥ add M[1]`), a complement always exists.
3. **Presilting co-t-structure** (Proposition `classic to
   special`, line 728): for presilting `X` with `add X`
   precovering, `(U_X, V_X)` is a co-t-structure with coheart
   `add X`.
4. **Order lemma** (Lemma `interm`, line 584): for presilting `X`
   and silting `Y`: `X ≥ Y ⟺ V_Y ⊆ V_X`; and `Y ≥ X ≥ Y[n]` iff
   `X ∈ add Y * add Y[1] * ... * add Y[n]`.
5. **Reference-dependence** (Example `A2`, line 962, extended
   `A_2` quiver): the co-t-condition can hold for one reference
   silting `M` and fail for another; completability is not
   reference-free.
6. Context (introduction): Rickard–Schofield give partial tilting
   modules of pd 2 with no module complement; LZ/JSW/K give
   non-completable classic presilting objects in `per` of
   finite-dimensional algebras. So neither module-level nor
   complex-level completion is free at the 3-term wall — the wall
   is real in the literature, not an artifact of our reduction.

## 2. Position facts

**Lemma U1.** `add A ≥ add σ ≥ add A[n]` (`σ` is intermediate,
`(n+1)`-term with respect to `A`).

Proof. `Hom(A, σ[i]) = H^i(σ) = 0` for `i > 0` (homology of `σ`
is `T_R`, in degree 0). `Hom(σ, A[n][i]) = Ext^{n+i}_A(T_R, A) = 0`
for `i > 0` since `pd T_R = n`. QED

## 3. Theorem U: completability collapse

**Theorem U.** Let `id(_A A) = n ≥ 1`. TFAE:

1. `id(A_A) < ∞` (GSC-direction at `n`);
2. `σ` is silting in `per(A)`;
3. `σ` admits a silting complement: there is `V` with `σ ⊕ V`
   silting in `per(A)`;
4. `V := V_A ∩ V_σ` is the coaisle of a co-t-structure
   `(⊥V, V)` in `per(A)`.

Proof.

(1) ⟺ (2): Normal form C (boot note section 3).

(2) ⟹ (3): take `V = 0`.

(3) ⟹ (2) — **the counting step**: let `W` be the basic version
of `σ ⊕ V`. By Aihara–Iyama (Silting mutation, J. LMS 2012,
section 2), `K_0(per A)` is free on the classes of the
indecomposable summands of any silting object, and
`K_0(per A) ≅ ℤ^s`; so `W` has exactly `s` indecomposable
summands. The `s` pairwise nonisomorphic indecomposables of `σ`
all occur among them (Krull-Schmidt), so they exhaust them:
`add W = add σ`. Silting depends only on the additive closure,
so `σ` is silting.

(2) ⟹ (4): `σ` is silting and `A ≥ σ` (Lemma U1), so the order
lemma (item 4 above, with `X = A` presilting, `Y = σ` silting)
gives `V_σ ⊆ V_A`; hence `V_A ∩ V_σ = V_σ`, which is the coaisle
of the co-t-structure `(U_σ, V_σ)` (item 3; and `⊥V_σ = U_σ`
holds in any co-t-structure with summand-closed aisle). QED

(4) ⟹ (3): the small completion theorem, "if" direction, with
reference silting `M := A`: `A` is classic silting,
`add A ≥ add σ` (Lemma U1), and (4) is exactly its
co-t-condition. So a complement exists. QED

**Remarks.**

- (3) ⟹ (2) says `σ` is *completion-rigid*: any silting
  complement is trivial (`V ∈ add σ`). Completion cannot add
  anything — it can only certify. So the phantom obstruction
  (claim 14: full-rank presilting need not be silting) and the
  completion problem coincide for `σ`: a GSC counterexample at
  `n` is exactly an algebra whose Normal form C is a
  **non-completable presilting object with injective-cogenerator
  homology**. The known non-completable examples (LZ, JSW, K)
  have no such homology — if one did, GSC would already be
  refuted.
- The reference-dependence of Example `A2` dissolves for `σ`:
  Theorem U pins the canonical reference `M = A` as necessary and
  sufficient. No search over reference siltings is needed.
- Consistency: at `n = 0`, `A` selfinjective, `σ = A`, all four
  conditions hold trivially.

**Corollary U2 (P-1 reproved through silting).** At `n = 1`, `σ`
is two-term with respect to `A` (Lemma U1), so the Bongartz
completion proposition gives (3), hence (1): `id(_A A) ≤ 1`
implies `id(A_A) < ∞`. This is an independent second proof of the
P-1 stratum (module-theoretic Bongartz), now through the silting
lens; the two-term case is exactly where the wall is absent.

## 4. Generator reduction: two triangles at n = 2

Write `V := V_A ∩ V_σ` and `U := ⊥V`. Then `V` is suspended,
extension-closed, summand-closed (intersection of two such);
`U` is closed under `[-1]`, extensions, summands, and
`Hom(U, V) = 0` — all formally. The ONLY content of (4) is the
truncation-triangle axiom `per(A) = U * V`.

**Lemma U3.** `per(A) = U * V` holds iff the stalk shifts `A[k]`,
`k = 0, 1, ..., n-1`, admit truncation triangles
`u → A[k] → v → u[1]` with `u ∈ U`, `v ∈ V`.

Proof. Necessity is trivial. Sufficiency:

- `P[k] ∈ V` for every projective `P` and `k ≥ n`: homology of
  `P[k]` sits in degree `-k ≤ 0`, so `P[k] ∈ V_A`; and
  `Hom(σ, P[k][i]) = Ext^{k+i}_A(T_R, P) = 0` for `i > 0` since
  `k + i > n = pd T_R`. Truncation triangle: `0 → P[k] → P[k]`.
- `P[k] ∈ U` for `k ≤ -1`: for `T ∈ V ⊆ V_A`,
  `Hom(P[k], T) = Hom_A(P, H^{-k}(T)) = 0` because `-k > 0` and
  `H^{>0}(T) = 0`. Truncation triangle: `P[k] → P[k] → 0`.
- The class of objects admitting truncation triangles is closed
  under extensions: given `X → E → Y → X[1]` with truncations
  `u_X → X → v_X`, `u_Y → Y → v_Y`, the obstruction to gluing is
  `Hom(u_Y, v_X[1]) = 0`, which holds since `v_X[1] ∈ V` (`V`
  suspended) and `u_Y ∈ U`; a routine octahedron argument then
  produces `u_E → E → v_E` with `u_E ∈ U * U ⊆ U`,
  `v_E ∈ V * V ⊆ V`.
- Every object of `per(A)` is isomorphic in `K^b(proj)` to a
  bounded complex with FREE terms (add contractible complexes
  `cone(id_Q)[j]` to complete each term to a free module;
  contractibles vanish in the homotopy category). The brutal
  filtration of such a complex is a finite iterated extension of
  stalk shifts `A^{r_k}[k]`. Shifts with `k ≤ -1` and `k ≥ n` are
  handled above; the middle range `0 ≤ k ≤ n-1` is the
  hypothesis, and finite direct sums of truncation triangles are
  truncation triangles. QED

**Corollary U4 (the two-triangle form).** GSC at `n = 2` (over
any field) is equivalent to: for every algebra with
`id(_A A) = 2`, the two objects `A` and `A[1]` of `per(A)` admit
truncation triangles with respect to `(⊥V, V)`,
`V = V_A ∩ V_σ = {T : H^{>0}(T) = 0 and Hom_{D^b}(D(A), T[i]) = 0
for all i > 0}`.

First-step data for the `A`-triangle: the stalk `I^0 = I^0(A_A)`
lies in `V` (`I^0 ∈ add D(A)`, and `Ext^{>0}(D(A), D(A)) = 0`),
and `cone(A → I^0) = Z_1[0]`, so the naive first approximation
fails exactly by `Hom(Z_1, T[1]) ≠ 0` for some `T ∈ V`. Iterating
along the coresolution of `A_A` is the BPP13-style averaging
algorithm mentioned by the paper; at the 2-term level it
terminates in one step (Bongartz), and the wall at `n = 2` is its
possible non-termination. This is an open termination problem in
the literature too (their remark after the small completion
theorem).

## 5. Verdict on the audit question

The ledger opportunity asked whether "Fishing for complements"
yields a homology-aware completion lever at the 3-term wall.
Answer: **not a solver, but a reformulation strictly sharper than
Route S**. The import does three things: (i) collapses
completability onto siltingness for `σ` (counting), so the
existence question IS the GSC-direction; (ii) pins the canonical
reference `M = A` and reduces the whole of (4) to `n` truncation
triangles — two concrete triangles at `n = 2`; (iii) reproves
P-1 independently. What it does not do: produce the triangles at
`n = 2` — that is precisely the open termination problem, and by
Example `A2` no formal argument can do it without consuming the
injectivity of the homology (consistent with claim 14).

## 6. Frontier

1. Attack the two triangles at `n = 2` with the case anatomy
   (P-9/P-10): in case (1,1), `I^0` is projective-injective and
   the staircase is fully exact from `j = 0`; run the averaging
   iteration `A → I^0 → I^1 → ...` and measure the obstruction
   `Hom(Z_j, T[1])`, `T ∈ V`, against `pd Z_j = j`.
2. Reference freedom in the OTHER direction: the small completion
   theorem quantifies over silting `M ≥ σ`-position; `M = A` is
   necessary-and-sufficient, but intermediate references
   (irreducible left mutations of `A` toward `σ`, each step
   two-term hence Bongartz-completable) may split the two
   triangles into smaller steps. Whether a mutation chain from
   `A` reaches the `σ`-position is exactly silting
   connectedness — open in general, known for silting-discrete
   algebras (where completability is known anyway, per the
   paper's introduction).
3. Audit the known non-completable presilting examples (LZ, JSW,
   K cited in the introduction) against the campaign's necessary
   conditions (`γ^2 ≠ 0`, `domdim ≤ n-1`, exact staircase): the
   structural feature that separates their homology from an
   injective cogenerator is a candidate for the missing lever.

Dependencies: boot note section 3 (Normal form C); claims 12, 13,
14, 17; arXiv:2402.13356 (audited above); Aihara–Iyama JLMS 2012
(K_0 freeness, literature).
