# Thread: magnitude of module categories

Status: complete; published as [`arXiv:2610.00413v1`](https://arxiv.org/abs/2610.00413v1) (2026-09-30); no current allocation (Dynkin extremum set aside 2026-10-02)
Active mode: none (Dynkin extremum direction set aside by the owner on 2026-10-02; manuscript submitted and frozen)
Last updated: 2026-12-31T18:03:52+09:00 by Codex
Claim catalog: [`CLAIMS.md`](CLAIMS.md)
Active state: none. [`ACTIVE.md`](ACTIVE.md) is a historical snapshot that uses pre-2026-10-07 claim numbers.
Campaign contract: [`CAMPAIGN.md`](CAMPAIGN.md) (cover-free campaign, paused by the owner on 2026-09-05)

Earlier owner direction, campaign diaries and route history are preserved
verbatim in the
[ledger history note](notes/2026-10-07-075347-ledger-history-before-compaction.md).
Former claim numbers are mapped in the
[claim-catalog curation note](notes/2026-10-07-075347-claim-catalog-curation.md).

## Owner direction

- **Dynkin extremum set aside (2026-10-02).** The owner judged the
  Dynkin-derived extremum direction insufficiently promising and requested
  different work. The whole direction is set aside, including the pendant-arm
  move, the upper bound and the equality classification. Preserve Claims
  46–47, their certificates and the D4 correction; do not deepen them unless
  the owner returns to the topic.
- **Manuscript frozen (2026-10-01).** The owner submitted the
  manuscript to arXiv on
  2026-09-30 (status `on hold` on 2026-10-01). Do not modify it further.
  The latest revision is TeX blob `a4c2b5b788a0f607285e6d14edbd2e4830c7021a`
  (commit `e327fbcf1`, 33 pages); the owner has not confirmed that it is
  byte-identical to the submitted file. Last independent checks: editorial
  review SE-Q PASS and delta reviews to DR-D PASS; two small introduction
  wording fixes after DR-D were not independently reviewed. See the
  writing state.
- **Cover-free proof campaign paused (2026-09-05).** Do not continue it
  without renewed owner direction. The interrupted work is in the
  [paused handoff](notes/2026-09-05-094220-partial-splitting-paused-handoff.md);
  the contract is [`CAMPAIGN.md`](CAMPAIGN.md).
- **Frozen proof F1 (2026-09-10).** Preserve
  [F1](notes/2026-09-10-211227-frozen-research-proof.md) unchanged. Record any
  audit findings or corrections separately, naming the frozen sections.
- **Theory beyond the conjecture (2026-09-04, 2026-09-12).** The owner
  authorized exploration of further phenomena, theorems and conjectures in
  this thread. No strand is a designated owner priority or an exact-resolution
  campaign. There is no current allocation.
- **Standing resources.** Work over an algebraically closed field unless a
  claim says otherwise. Iyama's tau-category papers I–IV are priority
  resources. Enumerate indecomposables by Auslander–Reiten knitting when
  possible, not by a broad length-bounded census.
- **Scope boundary.** Lean formalization belongs to
  `magnitude-conjecture-formalization`.
  Research here gives no manuscript-editing or publication authority.

## Conventions

- `N`, `A` and `E` count the vertices, arrows and meshes of the
  Auslander–Reiten quiver; `E=N-n`, where `n` is the rank (number of simples).
- `sigma(A)=chi(mod A)-rank(A)=2E-A` is the surplus (also written `S(A)`).
- For a nonprojective indecomposable `X`, `alpha(X)` is the number of
  indecomposable middle summands, with multiplicity, of the almost split
  sequence ending at `X`.
- `beta(Lambda)` is the maximum number of nonprojective middle summands in an
  almost split sequence. In finite type, `Lambda` is special biserial exactly
  when `beta(Lambda)<=2`.
- `ell` is the number of Auslander–Reiten arrows ending at projectives.
  Counts use the source paper's unvalued bound-path-algebra conventions;
  Claims 21–24 use the valued conventions over arbitrary fields.

## Current theory map

**Main theorem.** Børve–Horiatakis–Kalck Conjecture A
(arXiv:2607.07555v1, TeX lines 201–207) is proved at `proved/agent`
(Claim 1): for a representation-finite bound path algebra over an
algebraically closed field, `chi(mod Lambda)>=rank`, with equality exactly
for special biserial algebras. An independent agent audit of F1 found no
gap affecting the theorem
([audit](notes/2026-09-10-222631-independent-audit-of-frozen-proof-f1.md)).
The consolidated proof is [`SIMPLIFIED-PROOF.md`](SIMPLIFIED-PROOF.md); a
separate [agent audit](notes/2026-09-19-211636-mathematical-audit-of-simplified-proof.md)
found no substantive gap. A Lean formalization of the graded-interval proof
is recorded in the formalization thread. None of this is owner verification.

**Proof architecture.**

1. Directed primitive deletion (Claims 4–5): `Delta_x=epsilon(Q_x)+c_x-r_x>=0`.
   The intrinsic term comes from a concrete poset-subspace realization of the
   primitive factor; boundary compensation `c>=r` uses Hom–Ext exact
   sequences. Equality forces thinness at the deleted vertex (Claim 5) and,
   for directed algebras, multiplicity-free modules (Claim 6).
2. Globalization: either the deletion-order average on the universal cover
   of the standard form (Claim 7, used by F1), or the graded-interval route
   through degree unfoldings (Claim 42, used by the manuscript and Lean).
   Neither route is fully cover-independent: the standard-form theorem and
   classical biseriality criteria remain imports.
3. Equality: zero surplus forces multiplicity-one supports, hence
   biseriality; the converse uses the weighted upper bound of Claim 2 and
   socle rejection.

The main theorem's route does not depend on Ringel–Vossieck hammock theory;
the general poset theorem (manuscript Theorem B, Claim 43) still imports it
([dependency audit](notes/2026-09-26-114704-ringel-vossieck-dependency-audit.md)).
The left/right beta comparison `beta_R<=2 iff beta_L<=2` has an internal
`proved/agent` proof
([note](notes/2026-09-04-161547-gabriel-beta-comparison-proof.md)).

**General theory extracted from the proof (Claims 41–45).** Serre
subcategories and abelian recollements: almost split restriction along any
Serre inclusion, compensation `c>=r` under separated extension supports,
head/socle functor formulas for `c` and `r`, graded interval asymptotics for
any nonnegative grading, and the magnitude of representation-finite poset
subspace categories. In the directed one-simple case the deletion step reads
`chi(C)>=chi(S)+chi(C/[S])>=chi(S)+chi(C/S)`; general recollement superadditivity now follows from local
monotonicity (Claim 25)
([recollement account](notes/2026-09-22-184134-serre-quotients-and-recollement-picture.md)).

**Exact surplus identities (Claims 2–3, 9–20).** Weighted top/socle and
first-Betti formulas, unit two-sided length equations, port-graph and
arrow-orbit decompositions, the signed Gram form, the Auslander-algebra form
`dim Ext^1(S,S)<=2 dim Ext^2(S,S)`, Schur/Euler pairings for primitive and
one-socle deletion, Fac-shelling curvature, and the terminal mono–epi form
after projective–injective rejection. Thin one-socle quotients are
magnitude-monotone (Claim 19).

**Beyond Conjecture A.**

- Arbitrary fields (Claims 21–24): valued AR count, hereditary formula
  `chi=(h-1)chi(Lambda)`, local/colocal equality. The
  [generalized inequality and equality criterion](notes/2026-12-31-175010-magnitude-by-unfolding-valued-ar-quivers.md)
  hold even with base lengths over commutative Artinian rings (proved/agent).
  Claim 21 uses [irreducibility of almost split components](../fd-atlas-problem-resolution/notes/2026-12-13-081238-tang-no-loop-audit.md#canonical-implications) to exclude loops over arbitrary fields.
- Idempotents and vertex supports (Claims 25–32). Both
  [local monotonicity under corners and recollement superadditivity](notes/2026-12-31-180228-local-monotonicity-under-corners-and-recollement-superadditivity.md)
  hold for every representation-finite algebra over an algebraically closed
  field. The [vertex-support coefficients](notes/2026-12-31-175822-nonnegative-boolean-coefficients-for-magnitude-excess.md)
  of excess are nonnegative in the same generality, giving all mixed
  differences. Finite Galois covers multiply magnitude. The nonstandard
  family of Claim 29 has excess `2(m-1)` supported only on the whole vertex
  set. Augmented magnitude homology realizes the coefficients as Euler
  characteristics.

- Tau-categories (Claims 33–40): strict formula `chi=2N-a-p` with negative
  values possible; triangulated `chi=N-a/2`; monomial Auslander-regular
  equality characterizes Nakayama algebras; the
  [ambient-simple bound](notes/2026-12-31-174814-ambient-simple-bound-for-hereditary-torsionfree-classes.md)
  holds for all finite faithful hereditary torsionfree classes, including
  over representation-infinite algebras (Claim 36). See also the
  Serre-localization defect formula.
- Dynkin-derived classes (set aside): type A has `chi=n` for every
  representative. D4: `chi` is 4 or 5, with 5 exactly for hereditary
  representatives (Claim 46). D5, E6: nonhereditary global-dimension-two
  algebras attain the hereditary values 7 and 11 (Claim 47); a D5
  global-dimension-three representative has `chi=5`. The general D/E upper
  bound and its equality classification are unresolved.
- Large magnitude ([note](notes/2026-10-02-184922-large-magnitude-and-minimal-global-dimension.md)):
  the claim that every global-dimension minimizer maximizes magnitude is
  false (disconnected products, global dimension 2, magnitudes 6 and 7); the
  weak representation-finite version is unresolved. Known bounds include
  `chi<=N-ell<=N`, unboundedness at fixed rank, and the self-injective bound
  `chi/n<=25/4` with equality exactly at stable tree type E8 (an elementary
  corollary of BHK's formula).

**Paused cover-free campaign.** After Drozd–Kirichenko rejection the
inequality reduces to the terminal form of Claim 20,
`E_1-ell-E_3=sum_(alpha=3)(q_X-p_X-1)>=0`. The paused frontier was a joint
leaf-routing (Hall) cut over escape forests, with residues from former
Claims 80–109 (the open local lemma `(NS)` and three-leak exclusions). These
route steps are no longer catalog claims; see the curation note, `CAMPAIGN.md`
and the paused handoff.

## Durable claims

See [`CLAIMS.md`](CLAIMS.md). Claims 1–8 are the main theorem and its proof
components; 9–20 are exact identities and reformulations; 21–45 develop
magnitude beyond the conjecture; 46–47 record the set-aside Dynkin direction.
Claims 25, 31 and 36 are proved/agent by the constructing agent
Codex /root/magnitude, without independent audit or owner check.

## Current opportunities

Nonexhaustive; none is an owner allocation.

- The proposed sharp bound `s(s+1)/2` on the number of nonthin
  indecomposables of a directed algebra of excess `s` (positive-excess note).
- The sharper Serre-localization comparison `chi(F)>=chi(mod e Lambda e)`,
  with equality exactly when localization preserves indecomposables.
  Strict positivity when some indecomposable splits remains unproved.

- Non-strict finite tau-categories with boundary: the kernel functors
  correcting the strict mesh identity are the missing ingredient.
- Magnitude homology: relative maps, the support filtration and Yoneda
  products (Claim 32).
- Ringel–Vossieck independence of the general poset theorem (Claim 43).
- Only on owner return: the Dynkin-derived extremum problem and the
  cover-free proof.

## Corrections and durable obstructions

- Positivity of individual meshes, arrow orbits, port components or
  top-length superlevels is false. Every proof must keep the compensation
  global.
- Strict decrease under primitive deletion at a vertex of dimension at least
  two needs directedness: `k[x]/(x^2)` disproves it in general. Strict
  tau-categories can have negative magnitude, and an arbitrary algebra
  grading does not ensure directed intervals.
- A terminal quotient with no nonsimple projective–injectives need not be
  directed or special biserial: Iyama IV Example XDE(3) stays cyclic with
  `beta=3`
  ([certificate](notes/2026-08-21-083713-iyama-terminal-rejection-obstruction.md)).
  Rejection preserves surplus but need not visibly preserve `beta`.
- Crossing arrows: an opposite-side mesh can contain more than one crossing
  arrow. The correct bijection sends a crossing arrow to the mesh at its
  endpoint outside the deleted support
  (audit).
- The old inference of nonhereditary value-5 D4 single tilts was wrong. All
  20 old records reconcile as 17 with `(chi,gldim)=(5,1)` and three with
  `(4,2)`; no D4 representative has global dimension three
  ([correction](notes/2026-10-02-194042-focused-d4-coverage-and-old-scan-correction.md)).
