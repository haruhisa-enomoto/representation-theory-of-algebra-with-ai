Date: 2026-07-12 02:30 JST
Agent: claude
Type: computation

# n=4,5 census: naive SMC-escape law REFUTED; surviving structure

Census over the full 654 (v=4) + 183 (v=5) rep-finite string corpus
(agent-run; scripts experiments/wide-sperner/n4n5_deviant_core_census.py
and n4n5_law3_refutation_check.py; data/results pair
n4n5_deviant_core_census_v1.*; witness re-verified independently through
the applet hom calculator; n=3 control reproduces the verified 370/370).

## Refuted (do not pursue as stated)

- "For every T1-stuck deviant core S, φ(S) or φ⁻¹(S) is simple-free"
  (the verbatim n≥4 lift of the n=3 law SMC-1): FALSE. n=4: 335/549
  violations; n=5: 829/1778 (even among rank-1 fulls: 7/64). Witness:
  case v4 loop algebra (a²=0, dc=0), B = !c*!b*!a*b*!d, dim (2,2,1,1),
  End = k, T1-stuck; both φ(S) and φ⁻¹(S) contain simples. All 1164
  violations dumped with algebra bodies. The n=3 escape mechanism is
  genuinely n=3-special (there, stuck fibers are B₀ singletons and the
  co-semibrick lands in coatoms; at n≥4 both features fail).

## Verified structure (0 violations, same corpus)

- T1-stuck deviant cores EXIST at n≥4: all rank 1 at n=4 (549 = sincere
  full bricks, δ=−1); at n=5 additionally 1714 RANK-2 stuck deviant
  cores (sincere-support pairs, δ=−1/2) — higher-rank stuckness is real
  and any general mechanism must handle it.
- δ(φ(S)) > 0 ALWAYS for stuck deviant S, with the EXACT mirror
  δ(φ(S)) = −δ(S) for every rank-1 stuck core (549 + 64 cases); rank-2:
  δφ ≥ |δ(S)| always. |φ(S)| = n − rk and |φ⁻¹(S)| = 1 in all 2327
  stuck cases. So the SMC bijection remains the canonical DEVIATION-
  MIRROR pairing; what fails at n≥4 is only the coatom-landing form.
- Partner-count formula EXACT at all n: #simple-partners of a non-simple
  brick = n − |top-supp ∪ soc-supp|, 0 mismatches in 10,607 bricks.
  (Proof, all n, two lines — same as the n=3 lemma: {B, S_i} is a
  semibrick iff i ∉ top-supp ∪ soc-supp, since a partner needs
  Hom(B,S_i) = 0 = Hom(S_i,B), and these are exactly top/soc avoidance;
  conversely avoidance gives orthogonality. Record as proved/agent.)
- P2 (support-class rank-multiset symmetry): 0 violations across 6792
  support classes. Doubly-deviant cores (δ ≤ −1) exist (2371, all rank
  1); no δ < −3/2 observed.

## Consequence for the campaign architecture

n=3 route unchanged (its law verified there; kernel E2′ in progress).
For n ≥ 4 the merge theorem must be built on:
  (i) fiberwise SCDs + transverse T1 covers for NON-stuck deviant cores
      (the partner-simple mechanism, now with the exact partner count);
  (ii) for STUCK deviant cores: the SMC deviation-mirror gives the
      numerical pairing, but chain ROUTING must use general transverse
      comparabilities (the mirror's fiber is bigger and not a coatom);
      the demand is |SCD-chain-surplus| many disjoint merge paths per
      mirror pair — a Hall condition on κ-order comparabilities between
      the two fibers' elements, NOT on coatom membership.
Next: extract from the census data, for a sample of stuck mirror pairs
(S, φ(S)), the actual comparability pattern between fiber(S) and
fiber(φ(S)) elements in wide(Λ), and find the routing law.

## Proposed ledger changes

- Dead ends: add "verbatim n≥4 lift of the n=3 SMC escape law (φ(S) or
  φ⁻¹(S) simple-free for stuck deviant cores): REFUTED (this note;
  witness + 1164 violations recorded)".
- New row (proposed): partner-count formula #simple-partners =
  n − |top∪soc-supp|: proved/agent (trivial proof herein) +
  verified-computationally (10,607 bricks).
- Evidence rows: δ-mirror law for stuck cores, P2 at n=4,5:
  verified-computationally (scope as above).
