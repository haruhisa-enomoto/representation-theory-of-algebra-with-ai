# Direct-sum solid parts: pairwise fibers and their limits

Date: 2026-10-03T15:30:36+09:00
Agent: Codex
Status: proved/agent elementary exposition of existing torsion-part facts.
The binary formula was already recorded here on 2026-09-05.
No novelty claim, independent audit, computation, or new classification.

## 1. Exact general statement

Let A be any finite-dimensional algebra over any field, let r>=1 be
finite, and fix an actual decomposition M=direct_sum_i M_i. Then

    Sol(M) ~= { (U_i) in product_i Sol(M_i) :
                Hom_A(U_i,M_j/U_j)=0 for every i,j },

ordered coordinatewise. The inverse maps are intersection with the summands
and taking their direct sum. For prescribed U_i in Sol(M_i), put

    F_i=[T(U_i), ^perp_0(M_i/U_i)] in tors A.

The following are equivalent: one torsion class realizes every prescribed
cut; all the cross-Hom groups vanish; every pair of the F_i intersects;
the total intersection of the F_i is nonempty. When nonempty it equals

    [ join_i T(U_i), intersect_i ^perp_0(M_i/U_i) ]
      = [ T(direct_sum_i U_i), ^perp_0(direct_sum_i (M_i/U_i)) ].

Both endpoints realize the tuple. The torsion classes realizing different
pairs may initially differ: pairwise intersection still gives one global
class. There is no higher-order obstruction for these prescribed cuts.

### Proof

A solid U<=M is invariant under every endomorphism of M, since the
composite U->M->M/U vanishes. The summand projections therefore give
U=direct_sum_i(U intersect M_i). Conversely,

    Hom_A(direct_sum_i U_i, direct_sum_j M_j/U_j)
      = direct_sum_(i,j) Hom_A(U_i,M_j/U_j).

This proves the poset description, including its diagonal conditions.

In any complete lattice, nonempty closed intervals [a_i,b_i] have a
nonempty total intersection iff a_i<=b_j for all ordered pairs i,j;
their intersection is then [join_i a_i, meet_i b_i].
Pairwise intersections give exactly those inequalities. Apply this to
the standard fixed-object interval fibers and use

    T(U_i)<= ^perp_0(M_j/U_j) iff Hom_A(U_i,M_j/U_j)=0.

The perpendicular on the left is a torsion class, so the equivalence
extends Hom vanishing from its generator to its torsion closure.

Every coordinate projection Sol(M)->Sol(M_i) is surjective: realize
any U_i by a torsion class and evaluate it on the other summands.
This is a subdirect product of POSETS; it need not be a sublattice
of the product when the individual posets are lattices.

## 2. Existing records and exact literature

The binary formula is literally equation (5), Section 4, lines 155--168
of the [2026-09-05 direct-sum note](2026-09-05-104755-direct-sums-and-the-factorial-reduction.md).
The finite-family statement and interval intersection proof above are
elementary repackagings. No specialized Helly theorem is needed.

Primary sources (paths relative to references/items/arxiv/<version>):

- Pavon, *Torsion-simple objects in abelian categories*,
  [2312.04384v1](https://arxiv.org/abs/2312.04384v1),
  source/torsion-simple.tex 434--461 and 562--585: the fixed-object
  Hom criterion and endomorphism invariance.
- Pavon, *Detecting derived equivalences with the CHZ criterion*,
  [2509.12983v2](https://arxiv.org/abs/2509.12983v2),
  source/2026-03-06_DetectingDerivedEquivalencesWithTheCHZCriterion.tex,
  Section 1.3, lines 347--366: fixed-object interval fibers.
- Enomoto [2609.10217v2](https://arxiv.org/abs/2609.10217v2),
  source/main.tex, Proposition 2.3, lines 361--395:
  their explicit endpoints.

These passages were checked in this session's preceding source comparisons.
No lattice-quotient or intrinsic latticehood theorem is attributed to them.

## 3. The same two component chains can give M3 or a nonlattice

In both following examples Sol(X) and Sol(Y) are three-element chains.
The tables record exactly which pairs pass the cross-Hom test.

### Known M3 realization

For two nonisomorphic nonsplit extensions X,Y of S by T with S!=T:

| U_X / U_Y | 0 | T_Y | Y |
| --- | --- | --- | --- |
| 0 | yes | no | yes |
| T_X | no | yes | no |
| X | yes | no | yes |

See the [complete general proof and Ringel attribution](2026-10-03-152004-m3-solid-lattice-from-two-distinct-extensions.md).
Hom(X,Y)=Hom(Y,X)=0, but maps involving their socles or top quotients
exclude the four mixed choices. The resulting five-element order is M3.

Fixing U_X=X leaves the allowed choices 0,Y on the second component,
while excluding the intermediate T_Y. Thus permitted component cuts
can be NONCONVEX in Sol(Y), despite the interval fibers upstairs in
tors A. This prevents using those fibers as mere lower/upper bounds
on the component choices.

### Existing nonhereditary bound-algebra obstruction

Take A=k(1 -a-> 2 -b-> 3)/(ab), X=P1=[1,2], Y=P2=[2,3].
Both factors are projective, and A is nonhereditary. Put R_X=S2,R_Y=S3.

| U_X / U_Y | 0 | R_Y | Y |
| --- | --- | --- | --- |
| 0 | yes | yes | no |
| R_X | yes | no | yes |
| X | yes | yes | yes |

Hom(Y,X) is nonzero (top S2 to socle S2), excluding (0,Y).
The other forbidden pair (R_X,R_Y) maps to the remaining S2 quotient.
The remaining entries follow from the distinct simple top/socle types.
The two allowed lower bounds (R_X,0),(0,R_Y) and upper bounds
(X,R_Y),(R_X,Y) force any solid join or meet to equal (R_X,R_Y),
which is forbidden. Hence this seven-element solid poset is not a lattice.

This reuses the [existing cut proof](2026-10-03-110524-hereditary-a3-obstruction-and-the-failed-cut-extension.md);
its modules factor through the bound algebra here, and their submodules
and Hom spaces are unchanged. It is not a new example search or a
hereditary argument. Factor-poset shapes alone lose the essential data.

## 4. Useful structural consequence: additive multiplicities do not matter

If N belongs to add(M), restriction is an order isomorphism

    Sol(M direct-sum N) -> Sol(M).

Torsion radicals preserve finite direct sums and summands. Thus equality,
or inclusion, of t_T(M) and t_S(M) implies the same on each summand of
every finite power of M, in particular on N. This makes the value on N
uniquely determined by the value on M and makes the inverse monotone.

Equivalently, in a sum of copies of fixed indecomposable types, the
cross-Hom conditions between isomorphic copies force their prescribed
cuts to agree: under a fixed identification each vanishing gives one
of the two containments. Positive multiplicities disappear from the
compatible-tuple description. In particular,

    add(M)=add(N) implies Sol(M)~=Sol(N).

The earlier [torsion-part note](2026-09-03-090503-torsion-part-theory.md),
Section 1, already explicitly states Sol(M^n)~=Sol(M), and the
direct-sum filtration records also use add-invariance. This is a
useful consequence, not a new result.

For the original question, adding copies of an existing type cannot
repair a failed join or change latticehood. Only genuinely different
additive types and their submodule-to-quotient interactions can change
the assembled order. This concerns natural direct sums and does not
recommend artificial completion.

## 5. Assessment and stopping point

Pairwise data completely determines feasibility of a prescribed tuple,
but it does not ensure that permitted upper/lower tuples supply joins
and meets. No local-to-global latticehood test based only on the
two-summand lattices is proved here. Likewise the tuple assertion does
not cover choosing entire filtrations on several summands: relative
orders of their brick labels may form cycles, as the September
direct-sum note, Sections 1 and 3, already explains.

As a general lattice criterion, the formula alone is just a finite
encoding of the original Hom test: it requires all factor solid cuts
and all cross-Hom data. The nonconvex row in the M3 table shows why
the interval language does not provide monotone closure operations
on component cuts. It is useful organization, but not the structural
necessary-and-sufficient explanation the owner seeks.

Retain additive invariance and the distinction between interval fibers
and nonconvex component choices. Stop here rather than start a condition
hierarchy, finite-poset census, or decomposition campaign.

## Canonical implications

Attach the general cut statement to the existing direct-sum Claim 6
and September proof, rather than create a duplicate claim. Add the
consequence and limitation to the general overview. Do not upgrade
the evidence of earlier examples.
