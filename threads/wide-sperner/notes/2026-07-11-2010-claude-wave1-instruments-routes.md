Date: 2026-07-11 20:10 JST
Agent: claude
Type: computation

# Campaign wave 1: instruments, validations, literature synthesis, route registry

Campaign per mandate note `2026-07-11-1905-claude-campaign-mandate.md` (target:
MAIN CONJECTURE row 31, prove or disprove strongly Sperner/Peck for wide(Λ),
all τ-tilting finite Λ; owner scope ruling: computations may restrict to
rep-finite over any convenient field; exchange-rule excluded).

## 1. Instruments built (lib, tested, committed 9155322)

- `lib/python/subcat/sperner.py`: exact Greene–Kleitman d_k (max union of k
  antichains) two independent ways — (a) min-cost flow on the cover DAG with
  take/skip vertex splitting (Frank-1980-style; no transitive closure
  materialized), returning the dual disjoint-chain certificate; (b) width of
  P × C_k via Hopcroft–Karp + König, returning an explicit optimal k-family
  split into k antichains (the refutation-certificate form). Plus brute force
  for tiny posets, Whitney/gradedness, `strongly_sperner_report`. Tests:
  the two algorithms + brute force agree on 40 seeded random posets × k=1..3;
  exact values on chains/Booleans/antichains; an engineered Sperner-failure
  yields a verified antichain certificate.
- `lib/python/subcat/shard_orders.py`: weak orders (A2–A4, B2–B4, D4, H3, H4,
  F4; builders adapted from archived `shard_general2.py`) and shard orders
  built via the OWNER'S κ-order description [Enomoto arXiv:2201.00595,
  local: references/items/arxiv/2201.00595v1/source/paper.tex L1324, L442,
  L1670]: x ≤_κ y ⟺ x ≤ y and κ̄(x) ≥ κ̄(y), κ̄(x) = ⋀ per-cover
  max{y ≥ lo, y ⊉ x}. No join-irreducible labels needed (owner's
  simplification, conversation 2026-07-11). Bitset cover construction scales
  to H4. Also the paper's categorical formula recorded for proof use:
  κ̄(T(S)) = ^⊥S — comparability in wide(Λ) is a PAIR of torsion-class
  containments: W ⊑ W' ⟺ T(S(W)) ⊆ T(S(W')) and ^⊥S(W) ⊇ ^⊥S(W').

## 2. Validations (verified-computationally, this session)

- κ-order = label-based core-label-set order on A2, A3, B3, D4 (owner's
  theorem instantiated; also validates the per-cover κ̄ formula). D4
  κ-order cover count 694 = archived `shard_cover_edges` (independent
  pipeline, pre-reset).
- Ψ(D₄) — the NMP-killer (row 3) — exact saturation: d_k = 102, 146, 190,
  191, 192 = cumulative sorted Whitney of (1,44,102,44,1); every value
  cross-checked by the independent product/matching algorithm. Consistent
  with the known SBD (row 4). The instrument sees past the dead NMP
  condition.
- Controls Ψ(B₃), Ψ(H₃), Ψ(B₄), Ψ(F₄): all exactly saturated (forced by
  row 4 SBDs). `results/wide-sperner/shard_strong_sperner_controls.md` +
  paired JSON. NC(4) sanity: d_k = 6,12,13,14.
- Every headline d_k value carries a SELF-CONTAINED dual certificate: an
  explicit disjoint chain family re-verified against the order bitsets
  (upper bound), with rank levels giving the lower bound — the verdict does
  not trust the flow implementation.

## 3. Running

- Ψ(H₄) (14400 elements) exact strong-Sperner verdict — launched in
  background (`experiments/wide-sperner/shard_strong_sperner.py --groups H4`).
  SBD there is UNDECIDED (row 4, ILP timeout) and the literature sweep found
  NO published result; either verdict is new. H₄ is historically where
  uniform methods die (Stanley 1980 could not settle H₄ parabolic Bruhat
  quotients — literature item below).

## 4. Literature synthesis (agent sweep, sources filed in references/)

Key items with local paths; all statuses literature-reported unless noted:

- The conjecture is OPEN in print; only public statement is the owner's
  Questions page. Nothing 2020–2026 on Sperner for shard/CLO/torsion/wide
  posets. Ψ(W) beyond type A: open (Petersen 1108.5761 = type A SBD only,
  explicitly leaves B/D "hopes"). NC(W): strongly Sperner for ALL
  well-generated complex reflection groups (Mühle, J. Algebr. Comb. 45
  (2017), arXiv:1509.06942; local source) — but exceptional types INCLUDING
  H₄ are computer-verified only, and SCD for NC(H₄) = G₃₀ explicitly not
  established there.
- **Griggs 1977** (SIAM J. Appl. Math. 32): NMP + rank-symmetric + unimodal
  ⇒ SCD. Dead as uniform route (Ψ(D₄) fails NMP, row 3) — consistent with
  ledger dead-end.
- **HKL spanning-subposet lemma** (Harper–Kim–Livesay arXiv:1902.08334,
  hkl.tex L136–144, local): a spanning subposet with the same rank function
  that is rank-unimodal + strongly Sperner forces the ambient poset strongly
  Sperner. The n=3 matching criterion (row 8) is an instance of this
  pattern. NEW LEAD MECHANISM for general n (route R1′ below).
- **PSS product theorems** (Proctor–Saks–Sturtevant, Discrete Math. 30
  (1980), Benson original + extraction): Peck × Peck = Peck; strongly
  Sperner alone does NOT survive products (their §8 counterexamples). Since
  wide(Λ₁ × Λ₂) = wide(Λ₁) × wide(Λ₂), the conjecture reduces to CONNECTED
  algebras, and morally must be proved in Peck form.
- **Proctor sl₂ characterization** (SIAM J. Alg. Disc. Meth. 3 (1982)):
  Peck ⟺ sl₂ rep with order-raising E and rank weight spaces. **Gaetz–Gao**
  (Proc. AMS 148 (2020), arXiv:1811.05501): combinatorial sl₂ proves the
  WEAK ORDER on S_n strongly Sperner — the closest living technology, on the
  same ground set as Ψ(S_n). Model for R2.
- **Stanley quotient theorem** (Order 1 (1984), local): unitary Peck / G ⇒
  Peck; plain Peck quotients can fail Sperner (his 6-element (3,3) example).
- **Greene–Kleitman** (JCTA 20 (1976)) + **Frank 1980** (JCTB 29): duality
  and the min-cost-flow algorithm — the checker's correctness citations.
- Canonical rank-symmetric+unimodal non-strongly-Sperner posets are CHEAP
  (PSS Fig. 2; Stanley's (3,3) quotient) — only the lattice structure of
  tors Λ can carry a proof; failures need no pathology. Sharpens the refute
  arm's plausibility.

## 5. Route registry (updated; mechanism-grouped)

- **R1′ SPANNING SUBPOSET / matching transversal (new lead).** Build inside
  wide(Λ) a spanning subposet from the P1 core fibration (Boolean fibers)
  plus explicitly constructed transverse comparabilities (κ-order pair-of-
  containments form above), engineered to be unimodal + strongly Sperner;
  HKL lemma finishes. Generalizes the n=3 matching criterion. First
  contact: reverse-engineer, on Ψ(D₄) and the out-fork witness, WHICH
  transverse edges a GK-optimal chain family actually uses across
  off-center fibers (data now available from the dual certificates).
- **R2 sl₂ / Gaetz–Gao model.** Combinatorial sl₂ on wide(Λ) with raising
  supported on κ-order covers; P2 palindromicity of c_F as the numerical
  shadow. Guard: raw BB gauge dead (row 7). Study GG's weak-order operator
  first; their ground set = ours for preprojective type A.
- **R3 SBD by new mechanism** (rest-fixed CJR moves, row 29): low priority;
  anything reducing to exchange-rule surgery stops (owner exclusion).
- **R4 fibration/interval induction.** Lower intervals [0,W] ≅ wide(C_W)
  (Jasso/Buan–Hanson; already thread-standard via Prop B, row 23) — upper
  intervals falsified (W2, row 24). Combine with product reduction
  (connected Λ only) and idempotent-quotient restriction system (S3).
- **R5 REFUTE sweep.** (a) applet SB zoos n=4–6 (server now running;
  NOTE: the pure-Python "FDB Applet" package found under fd-check/ is the
  BANNED fork — not used); (b) QPA arm for non-SB rep-finite needs a new
  brick/semibrick layer (gap identified by tooling recon; qpa_pipeline_lib
  emits indecomposables/homs via AR-knitting, GF(2) convention); (c) shard
  orders: H₄ running. Heuristic from the face-poset obstruction (status §4):
  hunt algebras with MANY sincere ("full") bricks vs few sincere middle
  wides — d_1 ≥ #fulls + #{middle wides containing no full brick}.
- **R6 literature**: done for wave 1; standing watch only.

## 6. Statement-level observations recorded for proof work

- (From dossier) The order on wide(Λ) is INCLUSION (status doc L13–14);
  P1 fibration: W ↦ (core, free-simple subset), fiber = induced Boolean
  B_{n−|supp core|} on ranks [rk core, rk core + n − |supp core|]; nonzero
  cores have |supp| ≥ rk + 1. Fiber center deviation δ = rk − |supp|/2;
  P2 = deviations pair off ±j within each support class F.
- Naive fiber-wise SCDs overcount chains exactly when a fiber is off-center
  (middle binomial > the binomial at the global middle) — the recentering
  gap that any chain/matching mechanism must close with transverse edges.
- κ̄(T(S)) = ^⊥S makes transverse comparability testable by two Hom-vanishing
  conditions; this is the algebraic handle for constructing R1′ edges.

## Proposed ledger changes

- Row 3 (Ψ(D₄) NMP failure): add evidence line — κ-order reconstruction
  (this session) reproduces 192 elements, Whitney (1,44,102,44,1), 694 CLO
  covers; exact d_k saturation verified (this note §2), status
  verified-computationally (scope: full 192-element poset, two independent
  d_k algorithms).
- New row (proposed): "Ψ(B₃), Ψ(H₃), Ψ(D₄), Ψ(B₄), Ψ(F₄) are strongly
  Sperner (exact Greene–Kleitman d_k saturation; self-contained chain
  certificates)" — verified-computationally; consistent with (and implied
  by) row 4's SBDs; recorded as independent verification through a second
  method. Evidence: results/wide-sperner/shard_strong_sperner_controls.md.
- Ψ(H₄) row pending the background run.
- No status changes to any proved/open row.
