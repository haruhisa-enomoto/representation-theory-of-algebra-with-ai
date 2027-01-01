# Thread: counterexample to the boundedness conjecture

Status: resolved (finite-pd Boundedness refuted over every field 2026-12-04)
Last updated: 2027-01-01T08:08:55+09:00 by Codex
Claim catalog: CLAIMS.md
Campaign contract: [CAMPAIGN.md](CAMPAIGN.md)
Active state: none. [`ACTIVE.md`](ACTIVE.md) is a historical handoff snapshot that uses pre-2026-10-07 claim numbers.
Question-list overview (ENO-001): [Enomoto questions](../enomoto-questions/LEDGER.md)

[Claim 114](notes/2027-01-01-080843-unbounded-excess-on-a-fixed-quasi-hereditary-cellular-algebra-over-every-field.md) gives an infinite self-orthogonal family with a faithful projective summand on one connected quasi-hereditary cellular algebra over every field. All positive excesses occur on that algebra (proved/agent by Codex /root, no independent audit or owner check).

**Finite-pd Boundedness is refuted over every field (claim 84, proved/agent).** The [rational interval algebra](notes/2026-12-02-212456-finite-interval-counterexample.md) has 3392 simple right modules, global dimension at most 423 and a basic self-orthogonal module with at least 3393 summands. The [field-existence proof](notes/2026-12-02-213437-finite-intervals-in-positive-characteristic.md) includes finite ground fields. The new proof has not been independently audited or owner-checked.
Over ℂ, [claim 113](CLAIMS.md#113-prescribed-excess-with-a-faithful-projective-summand-over-the-complex-numbers) gives exact excess d for every d≥1, with a faithful projective direct summand. [Graded symmetric construction in 00528](../fd-atlas-problem-resolution/notes/2026-12-06-105454-four-hexagon-preprints.md#00528-happels-finite-projective-dimension-summand-bound) · [Unconditional interval unfolding and characteristic-free `C₁₀^{⊗(2+j)}` Boundedness hierarchy (including `𝔽₂(t)` without explicit bar cochains), the singularity comparison](../auslander-reiten-counterexample/notes/2026-12-06-190450-characteristic-free-graded-arc-hierarchy-and-cochain-free-characteristic-two-proof.md)

This also answers the finite-injective-dimension question of Auslander and Reiten (1991), p. 145. See the [classical source statements and tilting consequences](notes/2026-12-02-222126-classical-questions-and-tilting-consequences.md).
Earlier mandates, route diaries and the last
execution handoff are in the
[ledger history](notes/2026-10-07-080614-ledger-history-before-compaction.md).
Former claim numbers are mapped in the
[catalog curation note](notes/2026-10-07-080521-claim-catalog-curation.md).

## Audited external resolution — 7 October 2026

Unrestricted Boundedness is refuted by the symmetric pair A,M: basic(A⊕M) is self-orthogonal and has more summand types than A. See the [audit and field scope](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md); use the opposite algebra for this thread’s right-module convention. The nonprojective summand in that symmetric example has infinite projective dimension.

Unrestricted Boundedness is now refuted over **every field and every nonzero commutative ring** via [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) Theorem C / `PALOMAR-2026-12-24-000158` (`basic(S_k ⊕ M_k)` over the symmetric trivial extension). Earlier witnesses include the Oct 7 `k = F₂(q,H₁,H₂)` audit, fields with an element of infinite multiplicative order ([Oct 9 note](../auslander-reiten-counterexample/notes/2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md)), and unbounded excess on one fixed five-simple characteristic-zero algebra ([`enomoto-questions:29`](../enomoto-questions/CLAIMS.md#29-self-orthogonal-modules-of-unbounded-excess-on-one-fixed-algebra), right modules: the duals `D L_i`). Its non-projective summands have infinite projective dimension.

## Owner direction

- On 2026-10-07 the owner resumed this thread to refute finite-pd
  Boundedness, starting from the abstract realization and Ext-cancellation
  methods of the OpenAI proofs. Construct A,T with pd_A T finite,
  Ext_A^{>0}(T,T)=0 and |T|>n(A), over any field. The
  [campaign contract](CAMPAIGN.md) fixes completion and scope. This replaces
  the September 13 stop for this target and does not resume other threads.
- Last active target (2026-09-13, historical): a complete proof of
  Boundedness for all finite-dimensional algebras in a stated field scope,
  or a certified algebra `A` and basic module `U` with `Ext^{>0}(U,U)=0` and
  `|U|>|A|`. Completion needs a proof, or a canonical computational
  counterexample (note, machine-checkable certificate, small verifier). A
  finite Ext check counts only with a separate all-degree argument.
  Restricted positive results and equivalent reformulations do not complete
  the target.

## Conventions

- Modules are finitely generated right modules, following Enomoto,
  arXiv:2301.13498v2 (exact formulation at TeX lines 999–1001).
- Self-orthogonality of `U=U_1 direct-sum ... direct-sum U_m` includes every
  cross group `Ext^i(U_r,U_s)`, `i>0`. Modules are made basic before counting.
  `|U|` counts indecomposable summands and `|A|=n(A)` counts simples.
- One fixed-algebra witness refutes the universal conjecture. By
  [`homological-implications:19`](../homological-implications/CLAIMS.md#19-boundedness-projinj-and-maximal-self-orthogonal-branch),
  `BC_all -> PIC_all and MSOC_all` (universal, algebra-changing) and
  `BC_R(A) -> ARC_R(A)`. A Boundedness counterexample need not be a
  Proj=Inj witness.
- Presilting, oversized, partial silting and three-term conventions are
  stated at the top of [CLAIMS.md](CLAIMS.md).

## Current theory map

**Finite intervals of graded modules.** For a positively graded algebra R with semisimple degree-zero part, a finite family of graded indecomposables from more than n internal-shift orbits whose ungraded sum is self-orthogonal gives arbitrarily large finite-pd excess over interval algebras of growing length ([general theorem](notes/2026-12-02-212456-finite-interval-counterexample.md)). Over arbitrary fields, [claim 84](CLAIMS.md#84-finite-pd-boundedness-fails-over-every-field) constructs such graded triangular inputs in every characteristic ([field-existence proof](notes/2026-12-02-213437-finite-intervals-in-positive-characteristic.md)).

**Consequences of excess.** Claims 87–89 give unbounded summand-to-simple ratios over each field, faithful examples of bounded module projective dimension at arbitrarily high dominant dimension, and infinite self-extensions over the endomorphism algebra. The derived quotient by the module has no bounded t-structure. [Constructions and proofs](notes/2026-12-02-224542-replication-endomorphism-action-and-rigid-orbits.md).

**Exact and triangulated categories.** The interval produces a hereditary exact category whose bounded derived category has infinite Rouquier dimension, and a quotient admitting neither a bounded t-structure nor a bounded co-t-structure. A related periodic Frobenius category has unbounded ratios of composition lengths (91–92). [Proofs](notes/2026-12-02-234030-exact-arrow-categories-and-periodic-filtrations.md).

**Perpendicular categories.** The full right perpendicular lacks enough relative projectives and the full left perpendicular lacks enough relative injectives. Their Grothendieck ranks are smaller than those of the corresponding resolution categories. [Claim 93](notes/2026-12-03-090022-perpendicular-categories-of-an-oversized-module.md).


**Positive boundaries.** Claim 85 gives Euler-linear independence when pd M≤2 over any finite-dimensional algebra. Claim 86 gives the bound at arbitrary pd for modules annihilated by the square of the radical over a split algebra, and for arbitrary presilting complexes over split radical-square-zero algebras. See the [proofs](notes/2026-12-02-213646-low-projective-dimension-and-two-radical-layers.md).

**Earlier finite-pd constructions.** Claims 75–81 concern coefficient complexes and cyclic inputs. The six-simple model of claim 79 achieves excess and finite projective dimension with a nonzero fifth Ext. Claims 82–83 study finite-pd hulls over the five-simple semibrick host and reduction through its four-simple seed.

**Presilting reduction.** Finite-pd Boundedness is equivalent to the
existence of an oversized presilting complex (claim 1). A finite-pd
nonnegative semiorthogonal sequence longer than the rank is already a
counterexample after spacing shifts (claim 2). An oversized presilting
object has no silting sub-sum, a non-admissible thick closure and a
non-smooth dg endomorphism algebra (claim 3), so silting-discrete algebras
satisfy finite-pd Boundedness. In rank two every summand of an oversized
presilting object is non-completable (claim 6), is a minimal complex of
length at least three, and in the three-term case has isotypic ends of
different types (claims 8, 10). Three-term completion reduces to minimal
elements among two-term silting objects and to limit torsion classes
(claims 7, 9, 11, 12). The exact open rank-two question is whether every
three-term presilting object over a two-simple algebra is partial silting
(claim 11). The module-stalk case of projective dimension two has a
torsion-interval criterion (claim 13); Liu–Zhou's non-completable example
is such a stalk, but over three simples.

**Proved classes and bounds (all proved/agent).** Rank at most two with global
dimension at most two (14); two-simple monomial algebras of finite global
dimension (15); a nonmonomial algebra of global dimension five (16);
projective-dimension-at-most-two modules over the square-zero Kronecker
extensions, including the sixteen rank-two hosts (17); one-point extensions
of symmetric periodic complex algebras and regular quantum-exterior
extensions (19); the quadratic diamond over `GF(4)` (20); finite-pd framing
bounds for projective, regular Kronecker and low-rank hereditary framing
(21–23); triangular semibricks through finite Euler pairings (24–26).
Descent: local coefficient extensions at finite pd (27), dual-number
extensions in full (28), and [unique lifting of finite-pd self-orthogonal families over flat Artinian deformations](notes/2026-12-04-135750-unique-lifting-of-finite-pd-self-orthogonal-modules-over-central-deformations.md) (29). Elsewhere:
Enomoto proves `|U|<=|A|` when `U^perp` has finitely many indecomposables,
so representation-finite algebras satisfy BC; gentle algebras satisfy the
presilting rank bound (Amiot–Plamondon–Schroll, used in 20);
[`proj-inj:9-11`](../proj-inj/CLAIMS.md) give local exclusions; the
parallel [claude campaign](../boundedness-counterexample-claude/LEDGER.md)
proves local finite-pd freeness (`boundedness-counterexample-claude:1`),
strongly connected radical-square-zero algebras
(`boundedness-counterexample-claude:2`), split local `J^3=0` algebras with
`(dim J/J^2)^2<4 dim J^2` (`boundedness-counterexample-claude:13`), and
strong constraints for three-generator radical-cube-zero local algebras
(`boundedness-counterexample-claude:14-17`).

**Obstructions to general proof routes.** A two-simple algebra has a
maximal self-orthogonal simple of infinite projective and injective
dimension; maximality gives neither adjoints nor finite Ext-generators
(30). Self-orthogonality need not specialize under flat degeneration (31).
Faithful full-rank cotilting modules can have nonrigid syzygies (32).
Generator Hom functors cannot rigidify `tau`-fixed modules (33). A stable
twisted syzygy return forces projectivity (34). Quotients of a new-source
projective over a local base are never rigid (35).

**Construction routes.**

- Tensor amplification: claim 36 gives the exact tensor-word criterion and
  two sufficient patterns; exotic End-residues give a third
  (`boundedness-counterexample-claude:7`). Graded ordering theorems close
  every source that admits an ordering potential, in all tensor powers and
  shifts (37, 38, 41). The tree-quiver Hom-cycle source avoids these
  certificates and is bounded only through tensor length three (39); its
  eight-word cyclic families have independent classes (40). All recorded
  `GF(2)` elementary pools (hereditary, Nakayama, coil, Rickard–Schofield,
  diamond, v2, relation-plane) stop exactly at product rank in every
  recorded pair and rank-at-most-four triple product; the v2 pool and two
  relation-plane pools do so at every word length (42, 43).
- Localization and triangular repairs: the nonsplit NRS thickening (44),
  terminal NRS repairs (45) and quantum-pencil categories (46, 47) give no
  witness. The polarized program over symmetric local tensor algebras
  realizes the exact NRS pairing data (49) but excludes common `R->M`
  realizations, projective and radical middles, odd-syzygy middles, natural
  even-operator middles, tensor-probe-annihilated own actions, and colour
  maps through the common quotient (50–57). The connecting bimodule and
  transgression basis remain unconstructed.
- Framing: claims 21–23 close projective, regular Kronecker and low-rank
  hereditary framing of Hom-orthogonal finite-pd restrictions. The matched
  six-module wild framing route is closed: claim 23 forces first self-Ext
  dimension at least 30 on each proposed lift, for any bimodule (see the
  [naturality audit](notes/2026-09-13-183406-natural-first-ext-gates-and-hereditary-framing-exclusion.md)).
  The six old bricks are maximal self-orthogonal with no shifted-module
  partner (48).
- Equivariant lifts need a finite geometric Nakayama orbit and
  invariant-free positive self-Ext; the Schulz and Liu–Schulz families are
  excluded in every characteristic (58–60).
- Geometric phantoms: shifted line bundles never exceed `rank K_0` (61); the
  MXY wall brick's thick closure has no presilting object (62); highest-Hom
  arguments close the projected-point, fixed-curve, generator-cone, torsion,
  pencil, line-chain and exceptional-curve constructions in Mattoo's
  phantom (63–65); surface presilting has a Postnikov criterion with two
  low-rank exclusions (66–68). General mixed shifts and further cones remain
  open. Phantom applications are now pursued in the active
  [phantom-counterexample](../phantom-counterexample/LEDGER.md) thread.
- Finite searches: claims 69–74 record the closed `GF(2)` strata. Every
  certified compatibility graph stops at the rank.

## Durable claims

[CLAIMS.md](CLAIMS.md) records the presilting reduction (1–13), positive classes and descent (14–29), obstructions and constructions (30–68), finite searches (69–74), perfect conversion and semibrick inputs (75–83), the finite-pd refutation and positive boundaries (84–86), its consequences and fixed-pair completion tests (87–105), and the infinite family and its consequences (106–112).

## Current opportunities

The campaign's exact target has a counterexample. The special classes and completion questions in the catalog retain their stated scopes.

## Corrections and durable obstructions

- Interrupted searches are not decisions. The two larger `d5` tensor-square
  searches stopped after claim 39 covered their scopes, and the four-factor
  eight-cycle search stopped before its length-ten decision; neither ended
  with a solver UNSAT.
- The five-dimensional local module once reported in the claude campaign is
  the injective cogenerator `D(Γ)`, which is self-orthogonal for every
  algebra. It is not a new rigidity mechanism.
- The `GF(7)` Hom/Ext profiles and projective head maps for the six
  exceptional modules (former claim 116) are correct, but no coupling makes
  the proposed lifts self-orthogonal (claim 23).
- Mattoo's “co-connective” phantom dg algebra has no negative self-Homs;
  that is not presilting, and by claim 5 such an object cannot work.
- First-degree screening misleads: many `Ext^1`-clean candidates fail in a
  higher degree (claim 72).
- Restriction, rank-compression, gluing and mutation-lattice sweeps found
  no witness and no structural reason for survival. Reopen them only with an
  exact functor that preserves indecomposability and positive Ext vanishing.
  Details are in the curation note (former claims 9, 12, 15, 16, 19).
- Unbalanced square-zero extensions `A_r` and their band cokernels have a
  [periodic obstruction](notes/2026-09-05-131649-periodic-obstruction-for-unbalanced-kronecker-extensions.md);
  the `tau^2(S_0)` candidate in the three-forward host is
  [negative](../../results/boundedness-counterexample/rank2-three-forward-tau2.md).
