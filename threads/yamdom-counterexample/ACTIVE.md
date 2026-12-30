Date: 2026-10-07T08:56:15+09:00
Agent: /root

# Active Yamagata counterexample campaign (archived)

Status: archived — target `YamDom_k` refuted over every field (`hexagon:2612.03817v1`, `PALOMAR-2026-12-24-000158`); retained as historical handoff.

## Target and standing answer

The owner resumed the full refutation campaign on September 25 (now resolved; no goal is active). Find one field and a fixed number of simple
modules with provably unbounded dominant dimension; see `CAMPAIGN.md`.
The former two-simple-core record hunt does not restrict the mandate.
The stated Yamagata target is now refuted by the [audited external infinite-dominant-dimension witness](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md). The construction routes below are retained as the prior campaign handoff. The current reliable bounds include d_k(2)>=4
and, from the new attachment, d_k(3)>=6 over every field. The corresponding
two-simple self-injective core now supports a module with phi=5.

[Claim 3](CLAIMS.md) supplies the local characteristic-two input family,
with exact Ext profile [0,0,2,2] repeated. [Claim 2](CLAIMS.md) gives the
pure-power cyclic-cover bound phi<=2r-1, and claim 4 rules out cyclic
tensor-permutation amplification of the local family.

## Current construction route

The symmetric attachment in [claim 5](CLAIMS.md) is the current lead.
It produces a two-simple symmetric core with a two-dimensional module C
whose exact Ext profile is [0,0,0,0,2,2] repeated. The smallest core has
dimension 24 and works over every field. End_B(B+C) has three simples,
dimension 30, and dominant dimension six. This exceeds the former
rank-two-core phi=3 record; it does not improve the two-simple
endomorphism-algebra record four.

Over characteristic two, attaching to claim 3 gives core dimensions
(a+2)(a+3)+4 for every even a>=2, with C always two-dimensional and of
period six. QPA checks a=2,4,6,8 over GF(2), plus the base over Q, GF(3),
and GF(5), through degree twelve and by a sixth-syzygy isomorphism.
The all-field and all-parameter assertions have a separate proof.

The useful mechanism is a symmetric four-block algebra with old corner R,
cross modules Rf and fR, and new corner k[z,t]/(z^2,t^2). The module is
the quotient k[z,t]/(z^2,t^2,t), supported at the new vertex. Its minimal
resolution uses the old projective four times between the new-projective
terms. This lengthens rigidity by two while adding one core vertex.
The challenge is to increase this length at a fixed number of vertices.

The attachment is now identified with the reduced mirror-reflective
construction of Chen--Fang--Xi, arXiv:2211.08037v2; see
the source comparison and exact vertex cost.
Its standard iteration has n+1 core simples at step n, so it cannot
settle the fixed-count goal by itself. The explicit six-periodic profile
was proved directly and is not being claimed as a new general operation.

The proposed parity compression is now closed for its natural endpoint
module. [Claim 6](CLAIMS.md) proves that the symmetric trace quotient has
two simples but phi(C)=2 for every odd chain length m>=3. Crossed pairs
of edge arrows become zero quadratic relations, creating second self-Ext.
Scratch checks at m=3,5,7 gave dimensions 12,40,84 for Ext^2; those exact
dimensions are not asserted as a universal formula. At m=3, retaining the
separate loops gave Ext^1 dimension one. All nine other phases of the
original module's ten-periodic orbit had nonzero first self-Ext after
either version of that merger.

A different local symmetric input comes from the quadratic dual of S in
Goetz--Kirkman--Moore--Vashaw, arXiv:2410.08959v1. Over each of GF(5) and
GF(17), eight explicit eight-dimensional cyclic quotients of this
16-dimensional algebra have profile [0,0,2,2] repeated. Their
degree-preserving third extension is nonzero, so ordinary tensor products
and graded Zhang twists cannot raise their first self-Ext beyond three.
The [note and finite verifier](notes/2026-09-25-192712-quadratic-copoint-rigidity-and-twist-obstruction.md)
record this additional construction and its obstruction. The source works
in characteristic zero; our finite-field assertions are checked separately.

## Completed construction probes

A plain loop subdivision failed already in self-Ext degree two. Attaching
alpha*beta=f without the new loop z gives a 23-dimensional algebra with
an extra socle at the new vertex; it is not self-injective and its dual
module has nonzero first Ext to the regular module. The added z action
repairs symmetry without collapsing the four-step vanishing window.
A probe of the ordinary trivial extension of that 23-dimensional algebra
hit the explicit 3 GiB address-space guard; it is an incomplete computation,
not a negative mathematical result. No process from it remains live.

The previously checked nonmonomial fractional-CY graph chart is now closed:
all 65,536 GF(2) presentations were processed. Of these, 9,296 are infinite,
50,748 fail the necessary Cartan test, and all 5,492 Cartan survivors have
Hom(DLambda,Lambda)!=0. The
[exact scope and regeneration command](../../results/yamdom-counterexample/rank2-fcy-deformation-chart.md)
exclude this chart for a global-dimension-at-most-four twisted 7/3-CY base.
No assertion is made about other relation-space charts.

The attachment and deformation probes are in
`.research-scratch/yamdom-counterexample/2026-09-25-fcy/`.
The attachment proof and its finite verifier are durable.
Compression and co-point probes are in
`.research-scratch/yamdom-counterexample/2026-09-25-compression/`.

Additional exact scratch scopes in that directory are now finished:

- Over GF(2), all 56 nonzero homogeneous right-uniform elements of the
  24-dimensional base attachment were tested via their principal right
  ideals. Two generate projectives; the other outcomes are phi=1 in
  42 cases, phi=2 in six, and phi=5 in six. This is a census of those
  elements, with possible isomorphic duplicates, not of all cyclic modules.
- Cyclic sums of the rigid two-loop trace functional on three, four,
  and five loop pairs, with either value of the pure fifth-power term,
  had nonzero first self-Ext on each loop-generated ideal. The two-loop
  calibration recovers the known phi=3 modules.
- The degree-five GF(2) cyclic functionals invariant under a->b->c->a
  and annihilating (a+b)^2,(b+c)^2,(c+a)^2 form a four-dimensional
  space. Of its fifteen nonzero functionals, one has embedding dimension
  one and was skipped. The remaining fourteen have embedding dimension
  three; all three loop-generated ideals had nonzero first self-Ext.
  Imposing all six
  alternating cubic zero relations leaves zero functional space in
  degrees five and seven.
- For the proposed cycle a,bc,b,ca,c,ab, all 63 compatible invariant
  degree-five functionals had phi=1 on the tested linear ideals. In
  degree seven, the trace space has dimension 24. All 2,324 sums of at
  most three orbit functionals were processed. The necessary Hilbert
  identity h_3=2*h_2-4 rejected 2,321; the three survivors had phi=1.
  This identity comes from H_A=(1+t+t^2)H_M for an exact rank-one
  resolution with alternating differential weights one and two.

These later probes are scratch evidence, not new catalog claims. No
process remains active. Larger support sizes, other resolutions, and
noncyclic modules remain untested.

## Earlier cyclic-functional probes

The entire scratch run is in
`.research-scratch/yamdom-counterexample/2026-09-25-resume/`.
Its search outputs are exploratory records, not promoted universal bounds.
The two durable finite verifiers and their data manifests are linked from
the proofs of claims 2 and 3.

Completed exploratory scopes include:

- All 255 nonzero degree-five binary cyclic functionals over GF(2).
  The 252 with two-dimensional degree-one part were tested on every
  homogeneous principal generator in degrees one through four. Only
  three presentations reached phi=3; all others had phi=1. The three
  remaining functionals give a one-generator truncated polynomial algebra.
- The 252 two-generator degree-five algebras were also tested on linear
  generators over GF(4), GF(8), and GF(16), using coefficients of exact
  degrees two, three, and four. Three additional GF(2) presentations
  expose rigid modules over GF(4); they still have phi=3. No higher value
  occurred. `extension-degree5.jsonl` records all 756 field/case cells.
- A deterministic sample of 256 degree-seven cyclic functionals, and
  all 31 degree-seven and 1023 degree-nine nonzero functionals whose
  cyclic words contain no adjacent y's, were screened on canonical
  homogeneous generators and sums of two of them. The sample and the
  degree-seven cell had no rigid candidate. The degree-nine cell yielded
  the a=4 member that led to claim 3, with phi=3.
- All 63 nonzero degree-seven cyclic functionals invariant under
  x -> y, y -> x+y were checked on the x and y principal ideals over
  GF(2); none was rigid. Extension-field tests of this cell and the
  degree-seven square-zero cell are complete: all 279 field/case cells
  over GF(4), GF(8), and GF(16) had nonzero first self-Ext. For the later
  degree-seven cases one Frobenius-orbit representative was evaluated;
  Galois conjugacy covers the other coefficients.
- Over GF(3), all projective classes of nonzero cyclic functionals fixed
  by x -> x+y, y -> y were checked in degrees five, six, and seven:
  13, 364, and 1093 functional classes, respectively. In each degree one
  class has embedding dimension one and was skipped; the other 12, 363,
  and 1092 algebras had nonzero first self-Ext on both tested ideals xA
  and yA. The automorphism identifies the remaining GF(3) linear ideals
  with xA. No timeout or computation error remained.
  The outputs are `unipotent3-{5,6,7}.jsonl`.
- A later GF(3) probe imposed y^2=0 and at most three y's in the
  supporting cyclic words. All invariant projective classes under
  x->x+y were processed in degrees 8,9,10: 13,121,364 respectively.
  One class in each degree has embedding dimension one; all other
  495 algebras had nonzero first self-Ext on xA and yA. The automorphism
  covers the other GF(3) linear principal ideals. These are exploratory
  scratch records, not a promoted general obstruction.
- Twisted-functional pilots over GF(7), with Nakayama action of order
  three on the projective line, were tested in degrees ten, eleven,
  and thirteen. The tested linear ideals had nonzero first self-Ext.
  This is a small list of potentials, not an exclusion of that route.

The rational Jorgensen--Sega defect module im B(1), from the previous
weak-Gorenstein construction, has dimension 13 and self-Ext^1 dimension
9. The sampled generic rank-14 modules also have nonzero first self-Ext.
Thus these modules do not directly transfer the previous counterexample.

## Current obstruction and next discriminators

All recorded jobs have completed. The exact campaign goal remains active
and unresolved. No owner decision or external access is required.

1. Any replacement for parity compression must address the new second
   extensions proved in claim 6. Retaining the same endpoint module and
   merely increasing the chain length cannot work. Other modules or
   deformations are not excluded by that proof.
2. Explore modules or deformations over the new two-simple symmetric cores;
   they provide a concrete family with a longer rigidity window than the
   previously tested cores. Keep self-injectivity and actual initial Ext
   vanishing in the checks.
3. A different local core with a longer rigid annihilator cycle remains
   a direct route to the fixed-count target. Check degree-preserving
   self-Ext before proposing a graded twist: the quadratic co-point input
   has an unavoidable third class. The obstruction in claim 4 still
   applies to the original local family, and the three-phase cyclic-
   functional probes above did not produce a rigid linear ideal.

## Other established frontier

The prior [parked frontier](notes/2026-08-07-203857-rank-two-hunt-parked-frontier.md)
retains the exact historical scopes and three alternative routes: nonsplit
B2/G2 higher-representation species, the remaining two-orbit zigzag folds,
and nonmonomial two-simple global-dimension-four bases passing
Hom(DLambda,Lambda)=0 before a fractional-Calabi--Yau construction.
The main ledger records the representation-finite, hereditary-trivial-
extension, and ordinary graded-cover obstructions. Those are mathematical
boundaries at their stated scopes, not owner exclusions of other methods.
