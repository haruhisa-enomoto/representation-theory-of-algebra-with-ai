Date: 2026-07-13 10:05 JST
Agent: claude
Type: computation

# The exact combinatorial form of OP: Igusa–Todorov A,B,C,D + Theorem L make OP equivalent to a machine-checkable translation-quiver identity; new hunt modality operational

Independent OP campaign phase 2 (owner goal: (dis)prove OP). Artifacts:
`experiments/op-invariance/it_abcd_battery.py`; literature extractions
(this session's agent) in `references/derived/hammock-axioms/`
(Brenner LNM 1177; Igusa–Todorov J. Algebra 89 ×2; Ringel–Vossieck
Hammocks; all sourced from the Benson library with page-verified key
displays).

## 1. The equivalence

**[IT2] Main Theorem 2.1** (Igusa–Todorov, *A numerical characterization
of finite Auslander–Reiten quivers*, LNM 1177 (1986) 181–198; extraction
`references/derived/hammock-axioms/text/igusa-todorov-numerical-characterization.txt`,
Main Theorem lines 218–233, χ-recursion lines 90–104, condition C
Def. 1.14 lines 191–198, Thm 1.15 lines 199–203): a finite nonempty
valued translation quiver is the AR quiver of a representation-finite
ARTIN algebra iff it satisfies

- **A** χ_m = χ_{m+1} = 0 for some m ≤ 4n−1, where
  χ_0 = id, χ_i = χ_{i−1}D′ − χ_{i−2}C (UNTRUNCATED; τ-term dropped at
  projective columns) — the graded mesh/Euler recursion;
- **B** χ_i(x,y) ≥ 0 for all i, x, y;
- **C** per injective vertex q: a socle vertex s and layer j with
  χ(s,−) supported only at q among injectives, concentrated in the
  single layer j, and minimal among such vertices (weak version, k ≥ j);
- **D** valuations (1,d)/(d,1), d ≤ 3 (multiplicity-free case: automatic).

Implementation note (repair recorded): Def. 1.14 says "positive integer
j", but Thm 1.15's own construction takes j = depth of `soc q ↪ q`,
which is 0 for SIMPLE injectives; the controls force the j ≥ 0 reading
and the battery adopts it.

Combining with **Theorem L** (`2026-07-12-1725`: `R_Q(A;q) = LP(Γ_A;q)`,
every rep-finite artin algebra):

> **OP (for all representation-finite artin algebras, any field)
> ⟺ LP(Γ) = LP(Γ^op) for every finite translation quiver satisfying
> IT-A, B, C, D.**

Both directions are exact: A–D-satisfying quivers are REALIZED by
algebras ([IT2] sufficiency), and every Γ_A satisfies A–D ([IT2]
necessity). This supersedes the strictly-stronger reductions of the
earlier phase-2 notes (TQ-OP, BDB, TQ-OP(HS)) with an equivalence — the
pure-combinatorics statement OP actually is. (H-simple) of
`2026-07-13-0910` is the core of condition C (the socle-vertex clause);
condition B (untruncated positivity of all radical layers) is the part
none of the ad-hoc tiers A0–A7 captured.

## 2. Battery results (validated implementation)

- All 5 real controls ACCEPTED (A3 fork, D4 star, comm square, A3 rad²,
  lollipop — the last exercising oriented cycles, which [IT2] allows and
  Brenner's version does not).
- All 90 committed asymmetric specimens REJECTED — as they must be:
  an accepted asymmetric specimen would BE an OP counterexample (its
  realizing algebra exists). The campaign's synthetic corpus is thereby
  re-certified as realizability-violating.

## 3. New hunt modality (running)

Sweeps over IT-realizable quiver space (`LP_IT=1` filter): every sampled
A–D quiver is the AR quiver of an actual rep-finite artin algebra, so

- any asymmetric hit is a certified **OP counterexample** (modulo
  realizing the algebra explicitly via [IT2]/mesh construction);
- symmetric results are OP verifications for algebras that were never
  constructed — a census of AR-quiver space itself, complementing all
  presentation-based censuses (which this campaign's history shows are
  biased toward monomial/SB-accessible corners).

## 4. Instruments and next steps

1. Scale the realizable sweeps (knitting is a poor sampler for condition
   B; a mesh-positivity-guided generator would raise the hit rate).
2. Prove slices of the equivalence combinatorially: rank-1 symmetry from
   condition C (the socle-vertex bookkeeping — the (HS+) argument of
   `2026-07-13-0910` §4 now inherits exact axioms); Brenner's hammock
   functions (per-projective, ℓ_p = dim Hom(P,−) = dim Hom(−,I_{hp}))
   give the pairing p ↔ hp that a reversal-invariance proof should
   exploit — the hammock is SELF-DUAL under reversal (Ringel–Vossieck
   Cor. 2: H* is again a hammock with the same function), which is the
   first structurally reversal-symmetric object this campaign has had
   at the full-quiver level.
3. The [ITR] exactness (radical-layer sequences of AR sequences) is the
   algebraic engine behind both B and Theorem L's recursion — a proof
   of the equivalence's combinatorial side will likely be an induction
   organized by hammocks (per-simple strata) rather than by coranks.

## Adversarial checklist pass

Exact-source lines for every axiom ✓; implementation repaired against
controls BEFORE any synthetic claim, with the deviation documented ✓;
the equivalence claim cites both directions of [IT2] 2.1 and Theorem L
(proved, re-validated) ✓; no proof of OP claimed; specimens' rejection
is the consistency check, stated as such ✓.

## Proposed ledger changes

If the owner records this: add row "EXACT combinatorial equivalence
(phase-2 endpoint): OP ⟺ ladder-profile reversal-invariance over all
finite translation quivers satisfying Igusa–Todorov A,B,C,D ([IT2] Main
Thm 2.1, exact-source audited + Theorem L). Battery: 5/5 controls
accepted, 90/90 asymmetric specimens rejected. Hammock literature package
extracted to references/derived/hammock-axioms (Brenner (H1)(H2);
IT homological and numerical versions; RV hammock self-duality)."
