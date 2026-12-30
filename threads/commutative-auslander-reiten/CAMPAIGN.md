# Campaign: commutative Noetherian local Auslander–Reiten conjecture

Date: 2026-10-27
Agent: Codex
Status: dormant (full-resolution sprint for commutative Noetherian ARC ended 2026-12-06 09:00 JST; unresolved).

## Owner direction

Owner direction (2026-10-27, after removing the proposed Gorenstein restriction), verbatim:

> Okay good. Then this is a campaign for commutative artinian ring ARC counterexample engineering. Goal is achieved if you find counterexample, or you happenly prove commutative artinian ring satisfies ARC. Set goal by yourself and good luck!

Interpretation (agent): pursue a counterexample over any commutative Artinian ring, with a proof for all such rings also satisfying the goal. Gorensteinness is not required. Field, characteristic, presentation and construction method are free.

Owner direction (2026-10-27, construction strategy), verbatim:

> Just one advice, but obviously you should consider lots of engineering work of ARC counterexample. This is not just "construct the algebra in this one-shot way, similar for module, then show it is counterexample". ARC counterexample is built by something like "choose this algebra, this module, take End, compute Ext, take dg, take End again, take proj resol, take triangular algebra, take tensor products, etc, then finally we can show this is counterexample", and original ARC counterexample has dimension of order maybe 10^35 etc. So maybe your strategy should follow that way, instead of "construct commutative artinian rings of 500 dim and then show it is counterexample".

Interpretation (agent): develop multistage constructions and transfers through modules, endomorphism algebras, dg objects, resolutions, triangular algebras and tensor products as useful. Noncommutative intermediate objects are permitted; the final witness must be commutative Artinian. There is no dimension bound. Small final-algebra enumeration is not the default strategy.

Owner direction (2026-10-27, after the pause), verbatim:

> OK resume

Interpretation (agent): resume this campaign with the construction strategy above.

Owner direction (2026-10-27, goal control):

> User set goal status: "paused".

Interpretation (agent): stop campaign investigation and preserve the checkpoint; the owner separately requested a progress and publication-potential report.

Owner direction (2026-10-27, broadened target and resumed campaign), verbatim:

> Okay good. Then set goal and update campaign for arbitrary noetherian commutative local ring situation and go for it. Do not use subagents from now on.

Interpretation (agent): the current target is ARC for arbitrary commutative Noetherian local rings. Artinianness, Cohen–Macaulayness and Gorensteinness are not imposed. Positive-dimensional constructions and final witnesses are allowed. Continue the multistage engineering approach, with an unrestricted proof as the other successful outcome. Work alone: do not spawn, reactivate, or delegate work to subagents. This supersedes the earlier Artinian target and pause; earlier results retain their stated scope.

Owner direction (2026-10-28, goal control before the morning status request), verbatim:

> User set goal status: "paused".

Interpretation (agent): stop investigation and preserve the current checkpoint. Claim 89 and the exact canonical-induction calculation are committed in `9c30acc2e`; the subsequent multilayer argument is unfinished. No counterexample or universal proof has been obtained. Resume research only on owner instruction.

Owner direction (2026-12-06, sprint and updated collaboration instructions), verbatim:

> Settle ARC for commutative noetherian ring case. Use SPRINT mode, timelimit is 09:00 JST today.

> No, you can use subagents, sorry that was stale instruction.

Interpretation (agent): resume the full commutative Noetherian campaign in sprint mode until 09:00 JST on December 6. Subagents are authorized. For finite modules the unrestricted and local formulations are equivalent by localization of Ext and the local criterion for projectivity.

## Exact target

Produce a commutative Noetherian local ring R and a finitely generated nonfree R-module M such that Ext_R^i(M,M ⊕ R)=0 for every integer i>0, or prove that these vanishings force freeness for every commutative Noetherian local R and every finitely generated M.

A counterexample in any dimension or characteristic suffices. A positive answer restricted to Artinian, Cohen–Macaulay, Gorenstein, complete, equicharacteristic or finite-type rings does not complete the goal. Mixed characteristic and arbitrary Noetherian local rings remain in the universal positive scope. Localization, completion and regular-sequence reductions may be used only with their precise transport guarantees; they do not justify discarding positive-dimensional non-Cohen–Macaulay rings.

The existing target record is CLAIMS.md:1, now at its full local scope. The October 27 literature check and completed forward-citation query are in the initial literature note. No exact settlement was identified.

## Evidence and authority

Require an explicit presentation or checkable construction, proof of Noetherianness, locality and commutativity, a finitely generated nonfree witness, and an all-positive-degree Ext argument. Computational constructions also require the repository certificate and verification program. Finite vanishing windows are diagnostic only.

Use exact QPA backends for finite-dimensional algebra/module calculations; use suitable exact commutative-algebra tools or symbolic proofs for positive-dimensional constructions. Independent audits remain deferred under standing research conventions; preserve constructing-agent provenance and do not claim owner verification. No manuscript editing is assigned. Preserve shared changes and commit scoped durable checkpoints.

## Working direction and return conditions

Seek multistage homological constructions and a rigorous commutative Noetherian local realization. Intermediate noncommutative or dg algebras may carry the desired Ext pattern. Track precisely what a realization must preserve, including all positive self-Ext and regular-target Ext. Use small calculations to test intermediate mechanisms, without imposing a size or Krull-dimension bound on the final ring.

The enlarged search includes positive-dimensional non-Cohen–Macaulay rings, nonnormal modifications, conductor constructions and finite extensions, alongside the previous Artinian routes. These are agent-selected possibilities, not owner-mandated restrictions. The OpenAI small-Cohen–Macaulay construction is available in references/repos/openai-math; its normal final rings satisfy ARC by the recorded normal-ring theorem, so their geometric techniques require a changed realization before they can supply an ARC counterexample.

Current construction boundary: [claims 68, 77 and 78](CLAIMS.md) treat Burch conductors in arbitrary finite free commutative covers, and the indicated powers of regular-sequence conductors in normal, polynomial complete-intersection or Artinian monomial covers. These exclude the Segre I/L constructions and their specified extensions. The reduced-base transfer criterion identifies the covering-algebra localization needed for a changed construction. Claim 63 excludes every finite free commutative action on the fixed transcendental positive-gap module. Claim 79 excludes every tensor coupling B⊗G on arbitrary powers of that module for finite-dimensional commutative G, without grading or matrix-size assumptions. Claim 80 also excludes every coefficient algebra defined over Q, or admitting the stated coefficient-fixing parameter connection, on these pure powers; this includes the previous nonsplit 96-dimensional ring. A new two-direction family avoids that connection obstruction but still requires a changed module action, with multiplicity divisible by twelve for self-orthogonality. Claim 62 now also gives an explicit rational input N(1/6859) with all-degree regular-target vanishing, by a 19-adic induction. Claim 80 does not apply to that fixed rational specialization, reopening exact coupling tests over Q; no successful self-orthogonal action is known. Claim 81 applies to both positive-gap models: a rigid multiplicity module over the fiber forces a coefficient tensor decomposition, so all coefficient self-extensions survive. Further pure-power couplings need a nonrigid multiplicity module. First-order descent still applies without rigidity; for N(1/6859) the multiplicity module must lift freely over B/m_B². Its computed End filtration supplies the next coupling equations, while direct commutativization of End destroys the coefficient input and yields a nonrigid cyclic module. Claim 82 also excludes the unrestricted End-valued JS seed construction itself: three scalar parameter self-extensions persist for arbitrary noncommuting coefficient endomorphisms over any residue-characteristic-zero local base. Mixed or changed coefficient inputs and further acting-algebra constructions remain separate possibilities. The current opportunities in [LEDGER.md](LEDGER.md) account for these results; they do not restrict the owner-authorized target.

Continue through credible in-scope constructions, theoretical reductions and discriminating experiments. Return on exact resolution, an owner dependency, a precise obstruction to meaningful further progress, or clearly diminishing expected value. Keep the goal active on an unresolved checkpoint; do not label a failed route as campaign completion.
