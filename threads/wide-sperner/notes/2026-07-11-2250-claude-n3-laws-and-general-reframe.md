Date: 2026-07-11 22:50 JST
Agent: claude
Type: proof

# n=3 structural laws (proved + scale-verified) and the T1-stuck reframe

Continues `2026-07-11-2140-claude-chain-profile-framework.md`. Corrections
to that note's §3.2/3.3 conjecture ladder included below (its C1/C2 as
stated are FALSE; the corrected laws are stronger where it matters).

## 1. Definition corrections (important)

- "Full brick" (n=3 package) = non-simple brick with NO SIMPLE PARTNER.
  Since a brick's top- and socle-supports are disjoint (a shared simple
  gives a nonzero non-invertible endo M ↠ S ↪ M), at n=3 they cover ≥ 2
  vertices, so: PROVED (trivially): every non-simple brick has AT MOST ONE
  simple partner (μ well-defined — D1/Theorem-1 μ-uniqueness), and
  B is full ⟺ top-supp(B) ∪ soc-supp(B) = {1,2,3}.
- HERMIT (= brick with no partner at all) is a proper subclass of full:
  a full brick may have non-simple partners, and then it belongs to a deep
  pair (H1, trivial). Hermits are sincere; fulls are sincere.
- #deep coatoms = #full bricks: PROVED given rank symmetry w_1 = w_2
  (atoms = 3 + #nonsimple; coatoms = 3 + #mixed + #deep; #mixed =
  #non-full-nonsimple by μ-uniqueness).

## 2. Scale-verified laws (231 rep-finite string algebras, 3 simples;
##    370 fulls, 316 hermits; scripts hermit_pattern_study{,2}.py;
##    data/wide-sperner/hermit_pattern_study_v{1,2}.json)

- L1: udeg(hermit atom) = 2 — EXACTLY two coatoms contain a given hermit,
  in all 316 cases. Homes can be: two mixed; mixed + deep; both types
  occur; a mixed home need NOT be a 2-step peel (142 hermits have a
  non-peel mixed home — kills naive C1/C2 of the previous note).
- L2: μ-uniqueness: no non-simple brick with 2+ simple partners (0/231
  cases) — now proved (§1), test retained as regression.
- L3: #deep = #full in all 231 — now proved (§1).
- L4 (displacement rigidity): from the canonical partial matching
  (simples→Serre SDR, non-full B→μ(B)), EVERY full brick augments at
  alternating length 1 or 3, never more: non-hermit fulls take a deep
  directly (their pair-homes); hermits take a mixed home μ(B), displacing
  B, which lands on a free deep coatom immediately. Histogram over all
  370 fulls: {1: 54, 3: 316}. Perfect matching in all 231 cases.
- L5 (n ≥ 4): ZERO hermits across 654 four-vertex + 183 five-vertex
  rep-finite string algebras. Explanation (proved, trivial): a non-sincere
  brick always has the outside simples as partners; a hermit must have
  top∪soc support = ALL vertices, increasingly restrictive as n grows —
  but NOT impossible in principle; do not assume emptiness.

## 3. The T1-stuck reframe (uniform over n; the general merge mechanism)

In the chain-profile framework the deviant cores (fiber deviation
δ(W) = rk W − |supp W|/2 < 0) are what must be merged upward. At n=3:
- deviant cores of rank 1 = sincere bricks (fiber B_0 at rank 1);
- a sincere NON-full brick B has its unique simple partner S_v with
  v ∈ supp(B) (sincerity) — so the T1 cover Filt(B) ⋖ μ(B) = Filt(B)∨S_v
  is TRANSVERSE (S_v is not free) and merges the deviant pair
  (Filt B, μ(B)) at mirrored deviations ∓1/2 in one cover step;
- FULL bricks are exactly the T1-STUCK deviant cores: no compatible
  simple exists at all (supported or not) ... precisely: no simple is
  Hom-orthogonal; they need deep coatoms via pair-membership (non-hermit
  fulls) or displacement/filtration (hermits). The open Hall condition
  (= Confinement) lives ONLY here.

General n: a deviant core W is T1-merged if some simple S is compatible
with the semibrick S(W) (then W ⋖ W∨S is transverse when S is supported,
recentering by 1/2... the bookkeeping per support class F is governed by
P2); the T1-STUCK deviant cores (no compatible simple: top∪soc-support of
the SEMIBRICK covering everything, suitably generalized) are the Hall
content at every n. At n=3 T1-stuck = full bricks. The campaign's core
proof obligation is the ESCAPE-HALL THEOREM for T1-stuck deviant cores.

## 4. Sharpened matching assembly (n=3), and what remains

Canonical partial matching (all proved): simples → Serre via the fixed SDR
(the simples×Serre incidence is a 6-cycle, PM exists); non-full non-simple
B → μ(B), injective. Remaining: fulls × deeps, equinumerous (§1).
Sufficient restricted escape graph (empirically exact, L4):
  M ~ D  iff  M ∈ D  or  ∃ mixed home μ(B) of M with B ∈ D,
with the via-bricks B pairwise distinct and distinct from ... (3-layer
injectivity). OPEN (the n=3 kernel): Hall for this structure. Empirical
support: perfect in 231/231 string cases; general rep-finite pending the
QPA non-SB sweep (running).

## 5. Status vs the old program

This supersedes the naive conjecture ladder of the 2140 note §3.3. It is
strictly sharper than the recorded Confinement formulation: the escape
graph is depth-≤3 (L4), the stuck set is characterized (top∪soc-covering),
and μ-uniqueness/#deep=#full are now proved statements rather than
package-internal claims. Inputs still to re-verify independently before
assembly: rank symmetry (owner-affirmed known), the matching criterion ⟺
(row 8), P1/P2 (rows 5–6).

## Proposed ledger changes

- Row 30 area (n=3 package): add — μ-uniqueness and #deep = #full now
  have self-contained proofs (this note §1), independent of the archived
  package; "full ⟺ top∪soc-support covers all vertices" recorded.
- New evidence row (proposed): laws L1–L5 verified-computationally
  (scope: the 231-case v=3 + 837-case v=4,5 rep-finite string corpus of
  sb_zoo_sweep_v1; two data files as above).
- No open/proved status changes; the n=3 kernel (escape-Hall) remains
  open.
