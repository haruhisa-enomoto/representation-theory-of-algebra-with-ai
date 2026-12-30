# Thread: weak Gorenstein symmetry counterexample

Status: resolved (campaign target resolved at `proved/agent` 2026-10-12)
Active mode: none
Last updated: 2026-10-23T07:59:06+09:00 by Codex (October literature comparison)
Claim catalog: CLAIMS.md
Active state: none
Campaign record: [CAMPAIGN.md](CAMPAIGN.md)

## Manuscript

Draft paper of claims 12--13: `paper/weak-gorenstein-symmetry-counterexample/`,
author the owner. Its state and review gates are in that folder's `WRITING-STATE.md`.

## Paper attribution — 1 October 2026

Li’s arXiv:2608.10049v3 reports weak Gorensteinness under virtual Gorensteinness. That extra hypothesis prevents treating it as a refutation of the recorded one-sided weak-Gorenstein counterexample.

Statement and version comparisons: [gorenstein](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#gorenstein). Proofs were not audited in this update.

Tang's [hexagon:2610.00436v1](https://hexagonmath.org/2610.00436v1)
contains the same 29-dimensional algebra up to opposite at k=Q, α=2:
the core and attachment matrix match, and exchanging the two diagonal
blocks reverses multiplication. The [presentation comparison](../homological-implications/notes/2026-10-23-075749-october-literature-comparisons-and-citation-updates.md#weak-gorenstein-symmetry-and-an-explicit-presentation-match)
records the module-side translation. Its broader field scope and
145-dimensional gendo-symmetric example remain reported, unverified
extensions here. Claims 12–13 retain their September proof provenance;
the citation does not certify novelty or audit either proof.

## Owner direction

On 2026-09-25 the owner approved this target, requested an explicit goal,
and instructed the agent to begin a full-resolution campaign in this existing
thread. The goal was started without a specified token budget. Seek a certified
counterexample, beginning with constructions having interactions in both
directions and nonprojective connecting bimodules. All in-scope methods remain
available, and a full proof would also settle the target. The renewed mandate
and completion conditions are in [`CAMPAIGN.md`](CAMPAIGN.md).

On 2026-09-02 the owner selected the weak Gorenstein symmetry conjecture as a
counterexample target, after the self-orthogonal tau-tilting target was shown
to be FDC-hard for refutation
([`homological-implications:69`](../homological-implications/CLAIMS.md)).
The mandate is in [`CAMPAIGN.md`](CAMPAIGN.md).

The owner parked the campaign on 2026-09-02 and explicitly resumed the
counterexample attack on 2026-09-05. The extension conjecture is excluded
from this session because another agent is attacking it.

## Current position

**The weak Gorenstein symmetry conjecture is refuted at the
`proved/agent` evidence level.** Claim 12 gives an explicit
29-dimensional algebra over `Q` that is right weakly Gorenstein
and is not left weakly Gorenstein. The campaign's mathematical target
has been achieved; the proof has not been independently audited or
owner-checked. The durable thread remains active under its owner direction.

The algebra is the one-point coextension of the fourteen-dimensional
Jorgensen--Sega Frobenius algebra by their fourteen-dimensional module
`N=coker [[v,2x],[y,z]]`. A new Ext-test argument proves that every
semi-Gorenstein-projective right module is projective. A four-dimensional
induced left module has all positive regular Ext zero and is not
Gorenstein-projective. Both regular injective dimensions are infinite,
so ordinary Gorenstein symmetry is unaffected.

The algebra is CM-free on both sides, so it also answers both versions
of Ringel--Zhang's Question 9.2 negatively: CM-finiteness, even
CM-freeness, does not force left weak Gorensteinness. Its little
finitistic dimensions are 1 on the left and 0 on the right; strong
Nakayama and Wakamatsu tilting hold on both sides. The displayed
witness has nonzero first self-Ext, so it supplies no Auslander--Reiten
counterexample. These [consequences](notes/2026-09-25-160727-consequences-of-the-rational-counterexample.md)
have the same `proved/agent` evidence level.

The [full proof](notes/2026-09-25-154736-jorgensen-sega-twenty-nine-dimensional-counterexample.md)
contains the universal right-side argument and the all-degree left-side
resolution. The [finite verification record](../../results/weak-gorenstein-symmetry-counterexample/js29.md)
gives a QPA certificate, reproducible inputs and original GAP/QPA checks.
Finite Ext computations are supplementary evidence, not the vanishing proof.

## Conventions

- Modules are finitely generated left modules unless stated; QPA computations
  use right modules over the opposite algebra.
- `A` is left weakly Gorenstein when every semi-Gorenstein-projective module
  (`Ext_A^{>0}(M,A)=0`) is Gorenstein-projective; right weakly Gorenstein
  means `A^op` is left weakly Gorenstein.
- The `agemo` operator `℧M` is the cokernel of a minimal left
  `add(A)`-approximation of `M` (Ringel--Zhang); `℧=Tr Ω Tr`.
- An injective coresolution `0->M->E^0->E^1->...` with cosyzygies `Σ^j M`
  is ultimately closed at stage `n` when `Σ^n M` is a direct sum of modules
  each isomorphic to a direct summand of some `Σ^i M` with `i<n` (Jans).

## Current theory map

The decisive result is claim 12. Its core module `N` tests projectivity:
`Ext_R^i(Z,N)=0` in all sufficiently large degrees forces `Z` projective.
Three exact sequences from the parameter matrices give a linear upper
bound on the Betti numbers of `Z`. The radical layers `(2,10,2)` of `N`
give an incompatible second-difference inequality unless the resolution
terminates. The triangular construction then certifies the right side.
The left witness comes from the two-dimensional quotient
`R/(t,u,v-x,y-x,z-x)` and an explicitly tensor-exact infinite resolution.

Claim 13 extracts the [general construction method](notes/2026-09-25-161707-construction-method-and-ext-test-attachments.md):
attach a module that tests projectivity by eventual Ext vanishing but
has all positive Tor zero with a nonprojective module. Positive syzygies,
positive finite multiplicities, and projective summands preserve these
conditions. In particular `[[Q,N^r],[0,R]]` gives connected, pairwise
non-Morita-equivalent examples of dimensions `15+14r`, for `r>=1`.
The note also isolates the incompatible Betti-growth bounds that certify
the test property and explains the role change from the failed attachment.

Claims 1--2 give the earlier finite-window mechanism, and claims 3--6
record general coextension criteria and their obstructions. Claims 7--11
close Ringel--Zhang attachment and gluing families and provide the
unequal-bridge certificate. Their hypotheses remain valid; the
counterexample uses a different attachment to the self-injective
Jorgensen--Sega core.

## Review surface

The most consequential proof step is the Ext-test lemma in section 2 of
the counterexample note. Section 1 checks the parameter ranks on both
sides of the exceptional value 1; section 4 supplies all-degree Tor and
regular Ext vanishing. The constructing agent rederived these arguments.
Publication novelty is not certified: the final citation refresh completed
OpenAlex pagination but Semantic Scholar returned HTTP 429.

## Corrections and durable obstructions

- The original claim-3 classification inserted an unjustified
  torsionlessness assumption, and an old stable-syzygy comparison was
  false. The [audit note](notes/2026-09-05-101047-coextension-criteria-audit.md)
  gives the corrected formulas and counterexamples.
- Claim 4 requires ultimate closure of the attachment's resolution.
  Self-injectivity of the core alone does not preserve weak
  Gorensteinness under arbitrary attachments.
- The earlier seventeen-dimensional Jorgensen--Sega construction
  attached the self-dual two-dimensional quotient and failed weak
  Gorensteinness on both sides. Claim 12 attaches the non-self-dual
  fourteen-dimensional module instead.
