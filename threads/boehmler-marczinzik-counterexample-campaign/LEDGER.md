# Thread: Böhmler--Marczinzik construction counterexample campaign

Status: parked
Active mode: none (parked by owner 2026-08-11)
Last updated: 2026-08-11T22:56:25+09:00 by codex
Claim catalog: inline
Active state: paused by owner; resume at Loewy-length-four, type-two deformations
Campaign contract: [CAMPAIGN.md](CAMPAIGN.md)

## Owner direction

On 2026-08-11 the owner created this umbrella thread and directed that its aim
be to use ideas from Böhmler--Marczinzik, *Tor and Ext vanishing results for
commutative Artinian rings*, arXiv:2608.09701v1, to construct a counterexample
to a homological conjecture.

The owner clarified that producing additional algebras for conjectures already
known to be false is not the intended terminal result. The target is a
genuinely new, certified counterexample to a sourced named conjecture verified
to be open. The exact resolution standard and scope are in
[`CAMPAIGN.md`](CAMPAIGN.md).

The owner approved the written campaign contract and launched the hunt on
2026-08-11.

## Conventions

- The primary input is Böhmler–Marczinzik, arXiv:2608.09701v1 (Sections 2–3).
- Unless a selected target requires otherwise, algebras are
  finite-dimensional over a field and modules are finitely generated. State
  module sides explicitly.
- “Open” means source-audited as open at the campaign's target-selection date,
  not merely described as a conjecture in an old source.
- “New counterexample” excludes standard transports or numerical variants of
  counterexamples already in the literature.
- Evidence statuses and computational conventions are those of `AGENTS.md`.

## Current theory map

The source thread supplies four pieces of constructional input:

- exact zero divisors giving explicit two-periodic resolutions and total
  positive cross-Tor/cross-Ext vanishing;
- large commutative local algebras whose desired Ext vanishings are enforced
  by sparse quadratic multiplication data;
- sparse presentation matrices producing finite self-Ext rigidity; and
- Frobenius tensor stabilization, which propagates Ext support exactly but
  does not lengthen a vanishing window.

The previous construction exercise generalized these mechanisms and produced
new witness families for Huneke--Sega--Vraciu Conjecture 5.1, numerical GARC,
and Auslander's condition `(AC)`. Those are durable results, but all three
assertions were already known to be false; consequently those families do not
complete this campaign.

The paper's own uniform-window conjectures are the closest initial frontier.
Its examples reach one dual-Ext vanishing and two self-Ext vanishings. The
audited Section 3 presentation is locally rigid inside its fixed-rank locus,
so improving that particular module requires changing the algebra or moving to
a different global presentation component. Moreover, any counterexample to a
uniform existential bound must supply arbitrarily long windows, not merely the
next cutoff.

The first exact target is Marczinzik--Owens' conjecture that a commutative
local algebra with an `n`-cluster tilting module must have `n=1` and be
`K[x]/(x^m)`.  The primary-source statement is arXiv:2505.12915v1, TeX lines
351--353; exact-statement and conceptual searches, the June 2026 journal
version, and current citation records found no resolution as of 2026-08-11.

The two bare generator-cogenerators supplied by the new preprint have now
been closed.  For Section 3, `End_R(R+M)` has dimension 139 and an exact
42-arrow quiver containing 36 loops, so its global dimension is infinite.  For
the Section 2 specialization over `GF(101)`, `End_R(R+DR)` has dimension 193
and Cartan matrix `[[48,48],[49,48]]`, with determinant `-48`, so it too has
infinite global dimension.  Neither direct sum is cluster tilting.

The Section 2 presentation remains 48-dimensional, non-self-injective, and
dual-Ext-vanishing over each of `GF(2),GF(3),GF(5),GF(7),GF(11)`.  Over
`GF(2)`, however, its first higher Auslander--Reiten translate already has
dimension `dim tau_2(DR)=5663`, from exact Betti data
`beta_0(Omega DR)=9`, `beta_1(Omega DR)=126`, and
`dim Hom(Omega DR,R)=47`.  The orbit may still return later, but the target
paper's small orbit-completion calculation is not computationally viable for
this seed.

The exact three-case family of one-dimensional socle quotients is now closed.
Every quotient has Hilbert function `(1,18,27,1)`, hence type at least ten and
`dim Omega(DR)>=423`; quotienting the two-dimensional top socle therefore
makes the dual seed much larger rather than smaller.

Deleting any one of the nine displayed coordinate pairs `(x_i,y_i)` is also
closed.  The quotients have dimensions 25--30 and types 8--13, but every one
has nonzero `Ext^1(DR,R)`, of dimension 768--2288.

The finer exact 18-case single-coordinate deletion stratum is also closed.
Every quotient has Hilbert function `(1,17,s)` with `12<=s<=16`, and every
one has nonzero `Ext^1(DA,A)`, of dimension 2040--3808.  More generally, a
standard-graded commutative local algebra with Hilbert function `(1,e,s)` and
socle equal to its degree-two part satisfies
`dim Ext^1(DA,A)>=s(e(s-2)-1)`.  This explains uniformly why these high-type,
radical-cube-zero compressions cannot retain dual-Ext vanishing.

The owner paused the campaign on 2026-08-11.  On resumption, the next route is
to keep Loewy length four and type two while deforming the quadratic
multiplication tensor; no such deformation search has been launched.

## Durable claims

### 1. The two direct preprint-derived cluster candidates fail

Status: proved/agent

Statement: For the audited Section 3 algebra and module over `GF(2)`,
`End_R(R+M)` has infinite global dimension because its exact basic quiver has
loops.  For the audited Section 2 algebra specialized to `GF(101)`,
`End_R(R+DR)` has infinite global dimension because its Cartan matrix is
`[[48,48],[49,48]]`, of nonunit determinant `-48`.  Consequently the two
displayed generator-cogenerators are not cluster tilting.

Evidence:
- [`target selection and direct candidate obstructions`](notes/2026-08-11-190613-target-selection-and-direct-candidate-obstructions.md)
- [`computation record`](../../results/boehmler-marczinzik-counterexample-campaign/direct-cluster-candidate-obstructions.md)

Dependencies: Böhmler–Marczinzik, arXiv:2608.09701v1, Sections 2–3

### 2. The Section 2 first `tau_2` translate has dimension 5663 over `GF(2)`

Status: verified-computationally

Statement: For the coefficientwise `GF(2)` specialization `R` of the audited
Section 2 presentation, `R` has dimension 48, is local and non-self-injective,
and satisfies `Ext_R^1(DR,R)=0`.  Moreover
`beta_0(Omega DR)=9`, `beta_1(Omega DR)=126`, and
`dim Hom_R(Omega DR,R)=47`, hence
`dim tau_2(DR)=48(126-9)+47=5663`.  In particular
`tau_2(DR)` is not isomorphic to `R`.

Evidence:
- [`small fields and first tau_2 growth`](notes/2026-08-11-195948-section2-small-fields-and-tau2-growth.md)
- [`computation record`](../../results/boehmler-marczinzik-counterexample-campaign/direct-cluster-candidate-obstructions.md)

Dependencies: Böhmler–Marczinzik, arXiv:2608.09701v1, Section 2

### 3. Every `GF(2)` socle-line quotient has type at least ten

Status: proved/agent

Statement: Let `R` be the `GF(2)` Section 2 specialization and let `L` be any
one-dimensional subspace of its two-dimensional socle.  Then `Q=R/L` has
Hilbert function `(1,18,27,1)`, `dim Soc(Q)>=10`, and
`dim Omega_Q(DQ)>=423`.  Consequently none of the three such quotients is a
smaller dual-syzygy seed than `R`, for which `dim Omega_R(DR)=48`.

Evidence:
- [`socle-line quotient type obstruction`](notes/2026-08-11-205618-socle-quotient-type-obstruction.md)

Dependencies: claim 2, Böhmler–Marczinzik, arXiv:2608.09701v1, Section 2

### 4. No coordinate-pair deletion preserves dual-Ext vanishing

Status: verified-computationally

Statement: For every `i=1,...,9`, let `R_i` be the quotient of the `GF(2)`
Section 2 algebra obtained by setting `x_i=y_i=0`.  Then `R_i` is local and
non-self-injective, but `Ext_{R_i}^1(DR_i,R_i)` is nonzero.  In pair order its
dimension is `(1008,1008,2288,1584,768,1008,768,1280,1008)`.

Evidence:
- [`coordinate-pair deletions`](notes/2026-08-11-212300-coordinate-pair-deletions.md)
- [`computation record`](../../results/boehmler-marczinzik-counterexample-campaign/section2-coordinate-pair-deletions.md)

Dependencies: Böhmler–Marczinzik, arXiv:2608.09701v1, Section 2

### 5. High-type short local algebras have nonzero first dual Ext

Status: proved/agent

Statement: Let `A` be a standard-graded commutative local algebra over a
field, with Hilbert function `(1,e,s)` and `Soc(A)=A_2`.  Then
`dim Ext_A^1(DA,A)>=s(e(s-2)-1)`.  In particular, if `e(s-2)>1`, then
`Ext_A^1(DA,A)` is nonzero.

Evidence:
- [`short-local Ext bound and single deletions`](notes/2026-08-11-225319-short-local-ext-bound-and-single-deletions.md)

Dependencies: none

### 6. No single-coordinate deletion preserves dual-Ext vanishing

Status: verified-computationally

Statement: For each of the 18 degree-one generators of the `GF(2)` Section 2
algebra, the quotient obtained by setting that generator to zero is local and
non-self-injective but has nonzero `Ext_A^1(DA,A)`.  In source order, the
dimensions are
`(2856,2040,2856,2856,3808,3808,2856,3808,2431,3315,2856,2431,3315,2040,3315,3808,2431,3315)`.

Evidence:
- [`short-local Ext bound and single deletions`](notes/2026-08-11-225319-short-local-ext-bound-and-single-deletions.md)
- [`computation record`](../../results/boehmler-marczinzik-counterexample-campaign/section2-single-coordinate-deletions.md)

Dependencies: claim 5, Böhmler–Marczinzik, arXiv:2608.09701v1, Section 2

## Current opportunities

- on owner resumption, seek smaller rank-constrained quadratic multiplication
  tensors that retain Loewy length four, type two, and dual-Ext vanishing;
- screen every surviving deformation by exact first-`tau_2` Betti data before
  attempting orbit completion or full endomorphism relations;
- search for additional compatible summands that make the Section 2
  endomorphism Cartan matrix unimodular before spending on full relations;
- test whether exact-zero-divisor, sparse-quadratic, or presentation-rigidity
  constructions can be made window-lengthening rather than merely
  window-preserving; and
- retain the paper's uniform-window conjectures as secondary targets requiring
  genuinely unbounded vanishing windows.

## Corrections and durable obstructions

- A new infinite family for an already-refuted conjecture is not a new
  conjecture counterexample in the sense of this campaign.
- Tensoring with a Frobenius local factor preserves the first nonzero Ext
  degree and therefore cannot itself lengthen either uniform window.
- One example crossing a proposed finite cutoff does not refute a conjecture
  asserting that some larger uniform cutoff exists.
- The local deformation obstruction for the published Section 3 module does
  not rule out different algebras, modules, or global presentation components.
- Vanishing through the degree required by higher Auslander correspondence
  does not by itself make the corresponding generator-cogenerator cluster
  tilting: the Section 3 direct sum fails by loops, while the Section 2 direct
  sum fails by a nonunimodular Cartan matrix.
- A valid small-field specialization can drastically improve engine cost
  without improving the construction: over `GF(2)` the Section 2 first
  `tau_2` translate still jumps from dimension 48 to dimension 5663.
- Quotienting a top socle line in the graded Section 2 algebra forces at least
  nine new degree-two socle dimensions; all three binary quotients have type
  at least ten and first dual syzygy dimension at least 423.
- Killing any complete coordinate pair collapses the Section 2 algebra to
  radical cube zero, raises its type to 8--13, and produces a nonzero first
  dual Ext group of dimension at least 768.
- Killing any single degree-one coordinate also collapses the algebra to
  radical cube zero, raises its type to 12--16, and produces a nonzero first
  dual Ext group of dimension at least 2040.  The general short-local lower
  bound closes further high-type coordinate quotients as a class.
