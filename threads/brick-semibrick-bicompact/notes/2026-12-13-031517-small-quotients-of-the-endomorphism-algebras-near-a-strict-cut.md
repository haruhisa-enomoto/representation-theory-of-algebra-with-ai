# Small quotients of the endomorphism algebras near a strict cut

Date: 2026-12-13T03:15:17+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B over an algebraically closed field, separator θ at the strict cut
(t,f), and the [interval limit](2026-12-12-205617-escape-or-stabilization-of-all-interval-simples-at-a-strict-cut.md)
R. Write tX, fX for the torsion radical and the torsion-free quotient.
Use h for the small tilted heart at the cut, and P for its
[ideal of projectively trivial maps](2026-12-13-024816-projectively-trivial-maps-in-the-finite-tilted-heart-and-the-interval-limit.md).

Let g be a nonzero integral weight sufficiently near θ in direction.
Use the rigid complex U_g, M=M_g its cokernel and N=N_g the degree
−1 cohomology of its Nakayama image. The regular and dual regular
tests imply that U_g is a projective resolution and its Nakayama
image a shifted injective coresolution. Write

    Γ = End_B(M) ≅ End_B(N)

using this equivalence, and take the following ideals of Γ,

    I = ker(Γ→End_B(tN)),        J = ker(Γ→End_B(fM)),
    K_g = I ∩ J.

Here K_g is unrelated to the fixed torsion class of the minimum model.
Refer to g as lower if M∈t and upper if N∈f. These include the
full chambers obtained by approaching θ from strictly below and
above coordinatewise, respectively.

## Statements

* The ideal K_g is nilpotent. It acts by zero on both
  Hom(M,W) and Hom(W,N) for every sufficiently long relative
  simple W, with the threshold allowed to depend on g.
* Write g=sθ+e, s>0 and ‖e‖/s→0. Then

      1 ≤ dim Γ/K_g ≤ dim End_B(tN) + dim End_B(fM)
                    = g[fM] − g[tN] = o(s ‖e‖).

  In comparison dim Γ/s² tends to the strictly positive
  θᵀ L_B θ, with L_B the ordinary corner matrix.
* For lower g we have K_g=P(M,M) and Γ/K_g≅End_B(tN).
  For upper g use the dual statement.
* Stabilization for R is equivalent to a uniform bound on the
  nilpotence indices of K_g near θ. In the escape case these
  indices tend to infinity along **every** sequence of lower
  full chambers approaching θ. This also holds on the upper side.

No equidistribution or specified approximation rate is required.
For example take the smallest rational linear subspace containing θ
of dimension d. Along some integral approximants one has

    dim Γ/K_g = o( s^((d−2)/(d−1)) ).

These approximants need not be on one side or in chamber interiors.

## The algebra and its two tests

An idempotent of K_g corresponds to a common summand of the two
resolutions with cokernel M'∈t and translated module N'∈f. Indeed
the torsion pair decomposition commutes with finite direct sums.
Its projective class y then has y[T]≥0 for T∈t and y[V]≤0 for V∈f,
by the two-term pairing. A nonzero summand gives y≠0 by presilting
class uniqueness. A nonzero integral weak separator is impossible
in the minimum model by strictness and local coverage at every such
separator. Thus K_g has no nonzero idempotent. In a finite-dimensional
algebra this puts the ideal in the radical. For example for any
nonnilpotent element a power-polynomial with zero constant term gives
a nonzero idempotent, by primary decomposition.

Every map W→N lands in tN on the long tail since W→fN is zero.
This is the torsion test for a positive label, and follows for a
negative label since any nonzero map into fN is monic. Likewise
M→W factors through fM. This proves the assertions on the actions.

We have Hom(M,N)=0. Thus Hom(tN,N)=End(tN) has dimension −g[tN]
and Hom(M,fM)=End(fM) has dimension g[fM]. Indeed use the pairing

    g[X] = hom(M,X) − hom(X,N)

where hom denotes k-dimension. Here maps from tN to N factor
through tN and Hom(M,tN)=0, and dually for fM. This proves the
finite inequalities. For lower g, Ext¹_B(fN,N)=D Hom(M,fN)=0
by duality on the two resolutions. Thus every map tN→N extends
to N. Also J=Γ. For an endomorphism a of M, precomposition with
a on Hom(M,Y[1]) for Y∈h is dual to postcomposition with the
corresponding endomorphism of N on Hom(Y,N). This Hom is derived
Hom, and every such map factors through H⁰Y and then through tN.
Taking Y=tN proves that the lifting ideal on M is exactly I.
Duality gives the upper assertion.

## The vanishing of the leading terms

Put E(g,w)=dim Hom(U_g,U_w[1]) on integral points and use its
continuous homogeneous extension on the local cone. Let H be the
support function in the [first-order formula](2026-12-12-164738-the-limiting-weights-of-the-two-regular-modules-and-the-tangent-of-shifted-hom.md)
of Claim 89. The strict signs and submodule support formula give

    θ[tN]=E(g,θ),        −θ[fM]=E(θ,g).

Use δ=‖e‖>0 and w=e/δ, passing to a subsequence with w→v.
The first-order formula gives E(g,θ)/δ→H(−v). Also

    −w[tN]/s → H(−v).

Indeed along the line in the second variable consider the convex
functions E(g,θ+z e/s)/δ of real z. On compact sets they tend to
H((z−1)v) by separate homogeneity and the locally uniform tangent
formula. At zero a supporting slope is w[tN]/s, since tN attains
the submodule maximum. The limiting function is affine near zero
with slope −H(−v), so the supporting slopes converge by the two
secant bounds. Consequently

    −g[tN]/(sδ)=−E(g,θ)/δ−w[tN]/s → 0.

Use the opposite argument for g[fM]. Compactness of the unit sphere
removes the subsequence choice. The comparison with dim Γ follows
from the Euler calculation for the resolution with zero self Ext¹
and [strict positivity](2026-12-12-210451-positive-quadratic-values-tending-to-zero-on-the-interval-images.md).

For the example take an integral basis of the lattice of the rational
subspace and scale so that the first coordinate of θ in it is one.
Simultaneously approximate the remaining d−1 coordinates. Indeed among
the first m^(d−1)+1 multiples modulo one, two lie in the same box of
side 1/m. Taking their difference gives denominators s≤m^(d−1)
with ‖e‖=O(1/m) in the original coordinates. The denominators
escape since the ray is irrational, proving the asserted rate.
In the minimum model d≥3 by Claim 6.

## Nilpotence indices

For mixed g, each a∈I still has the following property. For every
Y∈h, every derived morphism M→Y[1] vanishes on precomposition
with a. This is the same Nakayama pairing as above. Each b∈J
has a unique factorization through tM↪M. Consequently any
product b a with b∈J and a∈I, restricted to tM with target tM,
is in P. In fact precompose any tM→Y[1] with the factor M→tM of b
and then apply the property of a. Hence if Pᵐ=0 then K_g^(2m+1)=0,
using the first factor applied to M to land in tM. Claim 103 gives
the bound under stabilization.

Conversely suppose a composite of m maps in P is nonzero in h.
For any sufficiently late lower chamber each of the finitely many
objects in this composite has a cover in h by a finite sum of copies
of M, by the proof of Claim 103. Precompose each arrow with the
cover of its source, then lift it to the cover of its target **in P**.
This uses the epimorphism property on P for each fixed source.
The composite of lifts is nonzero since the first cover is epic.
Its entries are sums of products from K_g=P(M,M). Therefore K_gᵐ
is nonzero in all such chambers. Use Claim 103 in the escape case
and apply the opposite argument to the upper chambers.

There is also a test without writing down the ideals on a sequence
of sufficiently spaced lower chambers. For each fixed lower chamber
generator M_i all maps

    M_i → M_j

are in P for sufficiently late lower j. Indeed any map N_i→N_j
kills tN_i eventually, since tN_i then belongs to Fac M_j. Use
the same duality for maps with different endpoints. Thus for an
arbitrary sequence one can take a subsequence on which every
forward map has this property. In the stationary case every long
enough composite of forward maps is zero there. In the escape case,
for each m and any m+1 sufficiently late members in index order
there are m successive forward maps with nonzero composite. In the
cover argument choose the m+1 covers using these separate members
and take one nonzero product of matrix entries.

## Canonical implications

The distinction of Claims 94 and 103 can be read on finite
endomorphism rings. The estimates control the size of the
quotient but give no uniform index bound or divergence on their own.
