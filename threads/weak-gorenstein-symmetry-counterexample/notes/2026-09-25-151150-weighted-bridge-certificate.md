# A weighted bridge certificate for a core with several simple modules

Date: 2026-09-25T15:11:50+09:00
Agent: /root
Status: proved/agent
Scope: Split basic finite-dimensional algebras over any field; novelty not certified.

## Statement

Let C be a split basic finite-dimensional k-algebra with radical J and
primitive idempotents e_1,...,e_t. Let U be a semisimple left C-module
and V a semisimple right C-module, and put

    r_j=dim_k e_j U,       s_j=dim_k V e_j.

Assume r_j,s_j>=1 for every j. Form A=[[C,U],[V,k]] with VU=0 and
with any C-bimodule pairing

    mu: U tensor_k V -> {c in J : Jc=cJ=0}

for UV. Let f denote the new idempotent.

**Certificate.** If s_j>r_j for every j, all semi-Gorenstein-projective
right A-modules are projective, and all Gorenstein-projective A-modules
on both sides are projective. Interchanging r and s gives the opposite
certificate.

**Necessary condition on a witness.** Suppose mu is injective. If a
nonprojective semi-Gorenstein-projective left A-module exists, then
B=C/im(mu) has a nonprojective semi-Gorenstein-projective module W
whose minimal projective Betti vectors beta_i satisfy

    r dot beta_(i+2) = s dot beta_i,       i>=0.          (1)

Here beta_i(j) is the multiplicity of Be_j in degree i. The quotient
condition is necessary, not a sufficient lifting criterion.

## Proof of the certificate

For a left semi-Gorenstein-projective module X, write

    P_i = (direct sum over j of (Ae_j)^(a_i(j)))
          direct-sum (Af)^(b_i)

for its minimal projective resolution. Every old-corner differential
entry lies in J, and the f-to-f block is zero.

The degree-i term of Hom_A(P,Af) is

    (direct sum over j of (e_j U)^(a_i(j)))
       direct-sum k^(b_i).

Only the block from k^(b_(i-1)) to the displayed U part can be
nonzero: JU=0 and VU=0 kill all the other blocks. Positive exactness
therefore gives

    b_i = r dot a_(i+1),                  i>=1.          (2)

Taking f components in the original projective resolution gives
terms

    (direct sum over j of (V e_j)^(a_i(j)))
       direct-sum k^(b_i).

Only the block from k^(b_i) to the V part in degree i-1 can be
nonzero, since VJ=VU=0. Exactness gives

    b_(i+1) = s dot a_i,                  i>=1.          (3)

Thus r dot a_(i+2)=s dot a_i for i>=1.

On the right the same reasoning interchanges r and s. For a right
semi-Gorenstein-projective module, put c_i=s dot a_i. If s_j>r_j
for every j, let theta=max_j(r_j/s_j)<1. The right-hand recurrence
gives

    c_(i+2)=r dot a_i <= theta c_i,        i>=1.

A nonnegative integer sequence cannot contract this way indefinitely
from a positive term. Hence c_i=0 for every i>=1. Since all s_j are
positive, every a_i(j) is zero there; (2) on the right also gives
b_i=0 for i>=1. The module is projective.

The duality and reflexivity of finite Gorenstein-projective modules
now give projectivity on the left as well. This proves the certificate.

## Proof of the quotient condition

As in Section 4 of the
[local-corner note](2026-09-25-145951-unequal-semisimple-bridges.md),
injectivity of mu makes multiplication

    Af tensor_k fA -> AfA

an isomorphism. Thus AfA is projective on both sides, and B=A/AfA
has projective dimension at most one on both sides.

For the left module X above, Ext_A^{>0}(X,B)=0 follows from
0->AfA->A->B->0. The complex B tensor_A P is exact in degrees
at least two, its terms are the sums of Be_j with multiplicities
a_i(j), and its differentials are minimal. Its B-dual is
Hom_A(P,B), exact in positive degrees.

A sufficiently late cokernel therefore gives a semi-Gorenstein-projective
B-module W with a minimal Betti tail equal to the corresponding a_i.
If all such tails were projective, the a_i would eventually vanish;
(2) would then make the original resolution finite. A semi-Gorenstein-
projective module of finite projective dimension is projective, contrary
to the hypothesis. Thus W can be chosen nonprojective. Equations
(2)--(3) give (1) after reindexing its resolution.

## Relation to the local restriction

For one old vertex, (1) becomes beta_(i+2)=(s/r) beta_i. Integrality
then forces s/r to be a positive integer whenever a positive Betti
term occurs. If s>r and a nonprojective left semi-Gorenstein-projective
module exists, mu is necessarily injective, by Section 3 of the
local-corner note.

With several old vertices, (1) is a weighted equality; it does not
assert a fixed rational ratio for any one Betti coordinate. Thus the
integer-ratio obstruction does not carry over to this generalization.
A prospective construction still needs an actual module and pairing
whose lifted resolution and regular dual are exact in every positive
degree. A sequence of vectors satisfying (1) alone is not such a module.

## Canonical implications

- Strengthen the unequal-bridge certificate to cores with several simple
  modules, retaining the sharper local divisibility and injectivity
  restrictions.
- Keep the quotient's weighted Betti condition separate from the unresolved
  lifting problem.
- The selected conjecture remains open and the campaign goal remains active.
