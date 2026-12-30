Date: 2026-07-16T06:43:15+09:00
Agent: claude
Type: correction
Campaign: universal-op-algebraically-closed
Strand: auslander-coordinates
Related strands: annihilator-reflexivity, boundary-signed-cancellation, faithful-endpoint

# Audit of the six-note independent chain and the two-kernel platform

## Scope and verdict

This audits the owner-supplied chain
`2026-07-15-06300-chatgpt-independent_new1.md` ... `_new6.md` against the
synchronized ledger, the 2026-07-14 nine-installment audit, and two new
experiments
(`experiments/op-invariance/extreme_point_bivariate_profile.py`,
`experiments/op-invariance/auslander_coordinate_two_kernel_probe.py`).
Note `_new1` is the long-pivot/USO proposal already audited in
`2026-07-15-090607-codex-long-approximation-pivot-independent-audit.md`;
nothing there changes.

The chain does **not** prove OP and says so itself.  Its durable output is a
platform: OP restated as a two-sided homological condition on one Boolean
family of canonical objects over the Auslander algebra, with exact,
checkable defect obstructions.  Two of its proposals are now refuted or
corrected by computation; the surviving open lemmas are sharper than
anything previously in the registry on this face.

Summary of statuses (details below):

1. `proved/agent` after audit: double-annihilator theorem; coordinate
   reflexivity/torsionless reformulation; Boolean support-tau-tilting
   family; second-syzygy dictionary with **corrected handedness**;
   Ext^2-defect vectors; Serre recognition; faithful endpoint lemma;
   Bongartz-kernel = annihilator; hidden-top criterion.  Literature imports
   (Auslander--Smalo criterion, Adachi--Iyama--Reiten Prop 2.2 and the
   torsion correspondence, Crawley-Boevey--Sauter package, morphism-category
   tilting correspondence) remain pointers, not yet exact-source-checked;
   statements depending on them are conditional to that extent.
2. `verified-computationally`: the D4 violation-distribution counterexample
   of `_new2` (exact match of its (3.3) and (3.4)); the dictionary and
   defect atlas on seven controls; the extended failure maps.
3. `refuted`: the graded intertwiner target of `_new6` section 8
   (see `2026-07-16-063238-claude-graded-intertwiner-refutation-and-cover-profile-map.md`);
   any statistic-preserving rigid correspondence (violation counts, cover
   degrees, defect multiplicities) on non-self-opposite controls.
4. `open`: the signed surplus-toggle involution (`_new2` sections 4-5), the
   Boolean square lemma (`_new3` section 7), the coordinate twin/bistability
   lemmas (`_new4` sections 5-7), the marked two-kernel theorem (`_new5`
   section 10), the marked mono-epi normal-form lemma (`_new6` section 9).
   These are the live campaign targets.

## 1. Prior coverage

- The "boundary polynomials" of `_new2` are the faithful strata of claims
  11--12; the subquotient-hull/annihilator reduction that makes boundary
  equality for every algebra equivalent to OP is claims 11--12, as already
  recorded in the raw-USO audit, section 5.
- `E` quotient-closed iff the coordinate ideal is projective on the
  appropriate side is the coordinate dictionary of the audited rows 32/40/66
  package (corner criterion `pd_(eGe)(eG)<=1`, hereditary `E_R` lemmas).
- The single-annihilator exchange maps Phi/Psi of `_new6` section 5 are the
  audited socle-colon/trace-quotient constructions
  (`2026-07-14-195113-...-audit.md`, reusable lemmas; exact trace formula in
  `2026-07-11-2242-preradical-core-hull-trace-obstruction.md`); their
  rank-dropping failure was known.  What is new there is the exact
  double-annihilator Galois statement and the marked rank statistic.
- Torsionless iff `pd<=1` over an Auslander algebra is the audited
  socle-colon lemma (soc detection by projective-injective envelopes).

## 2. Genuinely new content, audited

### 2.1 Double-annihilator theorem (`_new6` Theorem 2.1) — proved/agent

For any additive subcategory `C` of `mod A` (`A` representation-finite),
inside the category of `ind A`-indexed morphism spaces:

    ann_r ann_l [C] = [Fac C],       ann_l ann_r [C] = [Sub C].

Audit: a map `u` out of `Y` kills every map from `C` into `Y` iff it kills
the trace `t_C(Y)`; therefore the right-after-left annihilator at `(X,Y)`
is `{f : Im f <= t_C(Y)}`, which is the ideal of maps factoring through
`Fac C` because `t_C(Y)` is a quotient of a finite sum from `C` and every
`W in Fac C` has `t_C(W)=W`.  The dual proof is symmetric.  Consequently
`C` is quotient-closed iff `[C]` is reflexive for the right-after-left
operator, and dually; with `Gamma = End_A(G)^op` and `I_E = Gamma e_E
Gamma`, OP becomes: coordinate idempotent ideals reflexive on the two sides
have equal Hamming enumerators.  Via the bidual-kernel identity
`ker(ev: B_E -> B_E**) = ann_r ann_l (I_E)/I_E` and the socle-colon lemma,
this is equivalent to the `pd<=1` dictionary; it is an OP-equivalent
reformulation admitted under the owner's addendum for its new tools
(reflexivity, bidual defect), not campaign progress by itself.

### 2.2 Second-syzygy dictionary and defect atlas — proved/agent with a
handedness correction; verified computationally

With the canonical convention `Gamma = End_A(G)^op`, right `Gamma`-modules
are the covariant functors on `add G` (right action by post-composition).
The probe certifies, for every one of the `2^n` subsets `E` on seven
controls (A2, `k[x]/x^2`, linear A3, inward A3, lollipop `r3`, Nakayama A4
`rad^2`, `res7_k2`), in both variances:

- the minimal presentation kernel `Omega^2(B_E)` is projective, with
  multiplicity vector `m(E) = top Omega^2(B_E)` (dimension-count
  certificate — a concrete global-dimension-two check);
- **right (covariant) `K=0` cuts out exactly the submodule-closed subsets;
  left (contravariant) `K=0` exactly the quotient-closed subsets**, both
  anchored by `ind minus {X}` closed iff `X` projective (Q) / injective (S)
  with the QPA projective/injective lists.

So `_new3` (8)-(9) and the dependent handedness in `_new4`/`_new5` are
stated with the two sides interchanged relative to `End(G)^op`; every
imported formula must be flipped as a whole, exactly as the 2026-07-14
convention firewall required for installment 2.  The mathematical content
survives the flip.

The atlas (stored in the JSON certificate) is the first exact table of the
canonical defect vectors.  It shows the chirality concretely: in inward
`A3`, `E = {M_123}` has total defect 2 on the quotient side and 4 on the
submodule side; the (size, total-defect) distributions agree on the
self-opposite controls and differ on inward A3 and lollipop.

### 2.3 Boolean support-tau-tilting family (`_new3` Prop 1) — proved/agent

Every coordinate pair `(B_E, e_E Gamma)` is a basic support-tau-tilting
pair: `Hom(I_E, N)=0` for `N` killed by `I_E` since `I_E` is idempotent,
so `Ext^1(B_E, Fac B_E)=0`, which is tau-rigidity by the Auslander--Smalo
criterion (literature pointer); the summand count is `n`.  OP thus lives on
one Boolean subfamily of the support-tau-tilting fan of `Gamma`, cut out by
the two monicity conditions.

### 2.4 Serre recognition and hidden top (`_new5` Props 1.1, 9.1) —
proved/agent

A support-tau-tilting pair is coordinate iff its torsion class `Fac M` is
Serre; and `Fac M` is Serre iff `Supp M = TopSupp M` (hidden-top defect
`H(M)` empty).  Proofs audited: Serre subcategories are the module
categories of the coordinate quotients, functorially finite torsion classes
determine their pair uniquely (AIR pointer); a simple lies in `Fac M` iff it
occurs in `top M`.

### 2.5 Faithful endpoint lemma (`_new5` Theorem 5.1, Prop 6.1) —
proved/agent

If `(M, e Lambda)` is a basic support-tau-tilting pair with `pd_Lambda M <=
1` and `M` faithful over `bar Lambda = Lambda/Lambda e Lambda`, then
`pd_Lambda bar Lambda <= 1`.  Audit: faithful tau-tilting over `bar Lambda`
is classical tilting (AIR Prop 2.2 pointer), take the tilting coresolution
`0 -> bar Lambda -> M_0 -> M_1 -> 0` and the Ext long exact sequence over
`Lambda`; both outer `Ext^2/Ext^3` terms vanish.  Moreover the Bongartz
approximation kernel is exactly `ann_(bar Lambda) M` (Prop 6.1, elementary,
audited).  This genuinely weakens the endpoint problem: a normalization
need not return to the coordinate regular module, only to a faithful
`pd<=1` module with empty hidden top; the two kernels
`K_pres = Omega^2(M)` and `K_Bong = ker(Bongartz approximation)` plus
`H(M)` are exact acceptance tests for any future construction.

### 2.6 Projective-quotient realization (`_new4`) — conditional

Theorem 1.1 (Fac/Sub become Gen/Cogen saturation inside the tilting-
cotilting module `C` of the projective quotient algebra, using the strong
TTF identity `Gen C cap Cogen C = add C`) and the morphism-category
surplus-free kernel criterion are correct given the imported
Crawley-Boevey--Sauter and morphism-category packages; both imports still
need exact source checks (`L1`).  The coordinate twin and bistability
lemmas remain open; they are not touched by the intertwiner refutation
because their objects carry marked boundary blocks beyond the plain
Boolean cube.

## 3. Corrections and refuted proposals

1. **Handedness** as in 2.2.
2. **Graded intertwiner refuted** (my note
   `2026-07-16-063238-...md`): no invertible grading-commuting `U` with
   `U C_Q = C_S U` exists on inward A3, hereditary D4/D5, lollipop,
   loop-two-exits, the string 2-cycle, or star-tail; lower-cover rank
   invariants differ.  `_new6` section 8 is closed as stated.
3. **No rigid statistic-preserving correspondence**: violation
   distributions (`_new2`), cover-degree profiles, and canonical defect
   multiplicities all separate Q from S exactly on the non-self-opposite
   controls.  Every surviving route must be signed and parity-mixing, as
   `_new2` already concluded from D4 alone; the failure maps now give the
   exact residual polynomials to cancel (e.g. inward A3:
   `B_down_Q - B_down_S = v(1-v)[u^3 - u^4(1-2v) - u^5 v(1-v)]`).

## 4. Live campaign targets after this audit

In decreasing sharpness:

1. **Marked two-kernel theorem** (`_new5` section 10): construct the
   normalization (dualize, rotate boundary, Bongartz/cotorsion normalize,
   minimalize) and prove it preserves `K_pres = 0 = K_Bong` and kills `H`;
   the acceptance tests are now exactly computable, so candidate
   constructions can be machine-checked per control against the stored
   atlas.
2. **Signed surplus-toggle involution** (`_new2` sections 4-5): the balanced
   part is Nakayama transpose of approximation matrices; involutivity of
   the first-surplus toggle is the single open local statement.
3. **Boolean square lemma** (`_new3` section 7) — the same content
   expressed as transpose-compatible minimalization over the Boolean
   diagram of coordinate quotients.
4. The double-annihilator/marked mono-epi normal form (`_new6` section 9)
   as the choice-free packaging of 1-3.

## Reproduction

- `uv run python experiments/op-invariance/extreme_point_bivariate_profile.py`
  -> `data/op-invariance/extreme_point_bivariate_profile.json`,
  `results/op-invariance/extreme_point_bivariate_profile.md`
- `uv run python experiments/op-invariance/auslander_coordinate_two_kernel_probe.py`
  -> `data/op-invariance/auslander_coordinate_two_kernel_probe.json`,
  `results/op-invariance/auslander_coordinate_two_kernel_probe.md`

## Proposed ledger changes

1. Add a claim package "Auslander-coordinate two-kernel platform": the
   audited statements of section 2 at `proved/agent` (with literature
   pointers flagged), the atlas and dictionary verification at
   `verified-computationally` (exact seven-control GF(2) scope), and the
   open lemmas of section 4 as the package's open gates.
2. Add a dead-end/correction package: graded intertwiner refuted;
   handedness flip for the `_new3`--`_new5` formulas; no rigid
   statistic-preserving correspondence (failure maps as evidence).
3. Update the campaign's owner-direction row for the 2026-07-16 relaunch
   (mandate note `2026-07-16-062048-claude-general-op-campaign-relaunch-mandate.md`)
   and point the universal campaign's active route registry at the
   section-4 targets.
