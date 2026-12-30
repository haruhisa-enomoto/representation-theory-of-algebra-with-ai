# Campaign: weak Gorenstein symmetry counterexample

Status: resolved (2026-09-25, `proved/agent`; renewed by owner on 2026-09-25)

## September 25 mandate

The owner approved the selection of weak Gorenstein symmetry, requested an
explicit goal, and instructed the agent to begin the campaign in this existing
thread. The goal was started with no specified token budget. Seek an explicit
counterexample first; a full proof also settles the selected conjecture.
Start from the audited certificate and the existing construction obstructions,
and investigate interactions in both directions between vertices with
nonprojective connecting bimodules. This is an initial route, not a restriction
on methods or permission to replace the conjecture by a special case.

Literature research, scratch theory, exact QPA computation, and durable research
checkpoints are authorized. Manuscript editing and changing the selected target
are outside this mandate. Return on exact resolution, a genuine owner dependency,
or a precise obstruction with clearly diminishing expected value after credible
in-scope routes have been pursued. Partial results do not complete the goal.

## September 25 outcome

The mathematical target is resolved by the counterexample in
[claim 12](CLAIMS.md#12-a-twenty-nine-dimensional-rational-counterexample-to-weak-gorenstein-symmetry),
at `proved/agent` evidence level. The 29-dimensional rational algebra is
right weakly Gorenstein and not left weakly Gorenstein. The
[proof](notes/2026-09-25-154736-jorgensen-sega-twenty-nine-dimensional-counterexample.md)
and [finite certificate record](../../results/weak-gorenstein-symmetry-counterexample/js29.md)
meet the stated resolution standard. The proof is not owner-checked or
independently proof-audited; publication novelty is not certified.
This records the campaign outcome without closing the owner-directed thread.

## Exact target

Refute the weak Gorenstein symmetry conjecture `WGSC_all`
([`homological-implications:29`](../homological-implications/CLAIMS.md)):
exhibit an Artin algebra `A` that is left weakly Gorenstein but not right
weakly Gorenstein, or right weakly Gorenstein but not left weakly
Gorenstein.  Here `A` is left weakly Gorenstein when every finitely
generated left `A`-module `M` with `Ext_A^i(M,A)=0` for all `i>0` is
Gorenstein-projective, and right weakly Gorenstein when `A^op` is left
weakly Gorenstein. The owner resumed this exact target on 2026-09-05 and excluded
work on the extension conjecture, which another agent is attacking.
The question is the third item in Marczinzik's Open Questions
(arXiv:1608.04212v2, TeX line 1042), restated by Ringel--Zhang
(arXiv:1808.01809v4, section 9.3) and listed as open in Gao--Lu--Zhang
(arXiv:2505.12637v1, Question 5).

## Scope and exclusions

Any field and any construction is permitted.  Computations use the Python
QPA binding; finite-field witnesses are acceptable because the conjecture is
stated for all Artin algebras.  A witness with finite left or right self-injective dimension
would also refute Gorenstein symmetry and is not expected; the campaign
targets algebras with both self-injective dimensions infinite.

## Resolution standard

A certified witness: an explicit algebra, a proof of weak Gorensteinness on
one side, and a module with all positive regular Ext zero that is not
Gorenstein-projective on the other. The audited ultimately closed injective
coresolution and finite Ext window provide one sufficient certificate;
other complete proofs are permitted. A computational witness additionally
requires a machine-readable certificate, a verification program, and a concise
mathematical note. Bounded Ext vanishing alone never certifies a witness.
A proof of `WGSC_all` would also resolve the target but is not the campaign's
direction.

## Return conditions

Return on a certified witness, on a proof that the finite-certificate
mechanism cannot separate the two sides in every considered family, or on
clearly diminishing expected value.
