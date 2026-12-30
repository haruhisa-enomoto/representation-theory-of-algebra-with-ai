# Thread: conjectures around bricks

Status: active
Active mode: owner-resumed directed investigation of general brick no-gap; brick-finiteness work is in brick-semibrick-bicompact; Asai is in asai-bicompact
Last updated: 2026-12-23T16:16:30+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none
Status map: [STATUS.md](STATUS.md); source guide: [SOURCES.md](SOURCES.md); Mousavand inventory: [MOUSAVAND-QUESTIONS.md](MOUSAVAND-QUESTIONS.md)
Campaign mandates: [current brick-BT network mandate](../brick-semibrick-bicompact/NETWORK-CAMPAIGN-2026-11-10.md), [earlier brick-BT network](NONSTABLE-CAMPAIGN.md), [no-gap](BRICK-NO-GAP-CAMPAIGN.md), [broader brick pool](CAMPAIGN.md); [shared union record](../auslander-reiten-smalo-book-problems/UNION-CAMPAIGN.md)
Related: [Enomoto question crosswalk](../enomoto-questions/LEDGER.md)
History: [former ledger](notes/2026-10-07-075737-ledger-history-before-compaction.md); [catalog curation and renumbering](notes/2026-10-07-075737-claim-catalog-curation.md)

## Scope

This thread is the overview of conjectures and questions about bricks over
finite-dimensional algebras: their exact statements, sources, current
status and owning records, and the checked literature anchors (first brick
Brauer--Thrall, tau-rigid-brick finiteness, stable BT for Jacobian
algebras, the E-infinite theorem). It owns the results on brick questions
outside the brick Brauer--Thrall implication network: Mousavand's
rigid-semibrick and no-gap questions, Sentieri's wide-generation question,
Wang's one-point extension conjecture, brick-directed geometry, brick
deformation in families, semibrick-pair completion, wide and torsion
lattice combinatorics, configuration spaces and other refuted brick
questions. Brick-finiteness network proofs (second brick BT, Enomoto,
Demonet, rigidity, finite-size uniqueness, all-wide and generic bricks) belong to
[brick-semibrick-bicompact](../brick-semibrick-bicompact/LEDGER.md); Asai and
bicompact-heart proofs belong to [asai-bicompact](../asai-bicompact/LEDGER.md).

## Owner direction

- October 18: the owner requested a further attack beyond biserial algebras,
  ideally on all representation-finite algebras, and explicitly directed
  ordinary research without persistent harness goals. General no-gap
  investigation is resumed; no new program or manuscript editing is authorized.
  The [continuation](notes/2026-10-18-084202-brick-finite-special-biserial-accessibility-and-general-descent.md)
  extends accessibility to brick-finite special-biserial algebras and their
  central-radical extensions (Claim 52), but leaves the general target open.
  The owner's separate [independent audit](notes/2026-10-18-084938-brick-finite-special-biserial-independent-audit.md)
  accepted this extension and its examples; it did not audit the computational
  continuation. The theorem remains `proved/agent`, not owner-checked.
- The [no-gap mandate](BRICK-NO-GAP-CAMPAIGN.md) records the earlier pause and class-specific resumption. The [network mandate](../brick-semibrick-bicompact/NETWORK-CAMPAIGN-2026-11-10.md) records the subsequent directions for the separate implication questions.
- October 4: the owner asked that Mousavand's further conjectures and open
  problems be recorded; they are in [MOUSAVAND-QUESTIONS.md](MOUSAVAND-QUESTIONS.md).
- September 28: the owner redirected the resumed campaign to the brick-BT
  implication network ([mandate](NONSTABLE-CAMPAIGN.md#september-28-pivot-to-the-brick-bt-implication-network));
  its allocation at that stage was finite-size semibrick uniqueness. That
  mandate file stays here; the work and claims are in brick-semibrick-bicompact.
- The recorded brick-related pool remains selectable in the owner's union
  campaign ([UNION-PROGRAM.md](../auslander-reiten-smalo-book-problems/UNION-PROGRAM.md)).
  Its exclusions persist, including the owner's exclusion of specific
  problems about bricks over preprojective algebras. Before allocating a
  target, read its owning ledger and the
  [settled-conjecture index](../paper-conjecture-resolutions/SETTLED-CONJECTURES.md).
- September 11: the owner authorized a directed investigation of
  h-log-concavity and gamma positivity for tau-tilting finite algebras.
  Both general questions are open (Claim 35 records the proved part).
- Independent audits of agent results remain deferred, as in standing research conventions,
  except where explicitly requested, including the biserial audit above.

Paper attribution (October 1): Mousavand--Paquette's E-infinite theorem is
the restricted result in Claim 5; Nasr-Isfahani's v3 leaves the semibrick
conjecture open, so the withdrawn v1 proof must not be reimported. See the
[attribution note](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#brick-finiteness-partial-theorem-and-a-revised-claim).

## Conventions

A brick is a nonzero module with division endomorphism ring. Unless a
generic brick is mentioned, modules are finite-dimensional over a
finite-dimensional algebra. A semibrick is a set of bricks with zero Hom in
both directions between distinct members. Brick-finite (finitely many brick
classes) is equivalent to tau-tilting finite. The geometric brick BT
statements use an algebraically closed field; Enomoto's and Asai's original
questions allow arbitrary fields, and partial results keep their own field
scopes. Each claim keeps its source's module side; for opposite-side
statements replace the algebra by its opposite rather than dualizing a fixed
torsion class. The shared transport conventions apply.

## Spread-directed posets

[Claim 60](notes/2026-12-23-122202-spread-directedness-on-comparable-pairs.md) answers Mousavand’s question on connected spreads, including infinite posets. The graph test on comparable pairs yields an explicit cycle of modules on failure. Among grids, chains and two-row ladders pass, while a three-by-three grid and a three-dimensional cube fail.

## Special biserial counts

[Claim 61](notes/2026-12-23-155016-counting-the-two-minimal-infinite-types-of-special-biserial-algebras.md) answers all three of Mousavand’s counting questions over arbitrary fields. Among the minimal representation-infinite classes, the τ-tilting finite count has factorial growth while the τ-tilting infinite count is asymptotic to n² 2^n/32. The [node gluing formula](notes/2026-12-23-155016-counting-node-gluings-of-cycles-barbells-and-wind-wheels.md) counts symmetries and explains the difference.

## Generic bricks and families

[Claim 62](notes/2026-12-23-160106-rational-brick-tameness-from-generic-bricks-and-two-incidence-tests.md) tests rational brick-tameness by generic bricks with curve function fields and their simultaneous occurrence at two different parameters as submodules and quotients. The second test is needed even for an algebra with just one generic brick ([Claim 63](notes/2026-12-23-160106-one-rational-generic-brick-and-an-elliptic-family-in-dimension-four.md)). For tame algebras the [count per dimension](notes/2026-12-23-160106-counting-brick-families-and-generic-bricks-for-tame-algebras.md) equals the corresponding generic-brick count. A uniform bound of one allows arbitrarily large finite totals. Whether a bounded profile can have infinite support in the tame case remains open here.

[Claim 66](notes/2026-12-23-161105-at-most-one-generic-brick-for-a-tame-minimal-brick-infinite-algebra.md) answers Mousavand–Paquette’s question on tame minimal brick-infinite algebras. There is at most one generic brick. The [Cartan cone](notes/2026-12-23-161105-the-cartan-form-and-homogeneous-brick-families.md) detects existence and determines the possible vector. The result gives a uniform explicit bound on the least length supporting a family for any tame algebra admitting one. The unrestricted minimality question remains open.

## Current theory map

The [Brick Lodge inventory](MOUSAVAND-QUESTIONS.md#the-eight-brick-lodge-conjectures) gives the numbered equivalences, the weaker rigid-brick question, and Sentieri’s separate local brick-finiteness question. The latter is settled in finite rank, including module categories of finite-dimensional algebras; its infinite-rank converse is open. The [status map](STATUS.md) records the broader questions and their exact hypotheses.

The [claim catalog](CLAIMS.md) groups the results owned here by question: literature anchors and deformation in families; rigid semibricks and wide generation; brick-directed geometry and one-point extensions; semibrick-pair completion, lattices and configuration spaces; and brick dimension no-gap. For the implication from brick-infinitude to a missing rational ray, use the [network ledger](../brick-semibrick-bicompact/LEDGER.md). For bicompact torsion pairs use the [Asai ledger](../asai-bicompact/LEDGER.md).

The [elliptic brick family](CLAIMS.md#58-an-elliptic-family-refutes-ringels-brick-tame-dichotomy) refutes Ringel’s rational brick-tame versus strictly wild dichotomy over every algebraically closed field of characteristic zero. The same algebra is stably tame, giving a negative answer to the four-way tameness question (Claim 59).

## Current opportunities

The owner resumed general no-gap for basic representation-finite algebras. Accessibility holds for brick-finite special-biserial algebras and their central-radical extensions. In general a finite-type brick can lack a brick simple cut, and a brick-finite algebra can have spectrum {1,2,3,5}. A descent argument must still produce a brick of the preceding dimension. The [no-gap investigation](BRICK-NO-GAP-CAMPAIGN.md) records the available reductions, the exact finite tests and the remaining deformation question.

For rigid semibricks, the existence example and its homological consequences are in Claims 8 and 9. [Claim 67](notes/2026-12-23-161630-an-infinite-rigid-semibrick-over-a-brick-tame-wild-algebra.md) refutes the necessity of strict wildness even under pairwise Ext¹ vanishing. Ordinary wildness remains open. For the further questions on geometry, Wang's extensions, and configuration equality, start with the [status map](STATUS.md) and the relevant section of the catalog.

## Corrections and durable obstructions

- Nasr-Isfahani's withdrawn v1 proof of Enomoto must not be reimported
  ([withdrawn-proof correction](../brick-semibrick-bicompact/notes/2026-08-10-103543-withdrawn-proof-and-transfer-gap.md)).
- Existing answers excluded from new selection: Enomoto--Sakai's
  projective-finiteness question (answered by Claim 9), finite torsion
  Hasse regularity (Sentieri), and Enomoto's factorial-Schubert
  Conjecture A.8 ([literature closure](notes/2026-09-06-183002-existing-factorial-schubert-closure.md));
  see the [source correction](notes/2026-09-11-132410-existing-answers-to-projective-and-hasse-questions.md).
- Allocation 55 (cokernel lifting, Claim 43) is proved/agent, but its
  eligibility as a resolution of the recorded pool is disputed.
- Historical allocation and resolution tallies belong to the shared union
  record, not to this ledger.
