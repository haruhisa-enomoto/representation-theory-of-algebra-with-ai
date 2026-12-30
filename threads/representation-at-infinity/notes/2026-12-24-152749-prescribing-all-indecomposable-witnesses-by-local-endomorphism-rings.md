# Prescribing all indecomposable witnesses by their local endomorphism rings

Date: 2026-12-24T15:27:49+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

A test for a homological conjecture restricted to all bricks
can miss **every** witness. In fact the stable endomorphism
algebras of all indecomposable witnesses can be prescribed.
Here are examples using the
[ordinary prescription](2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md)
and its [symmetric version](2026-12-24-144246-prescribing-the-stable-category-of-eventual-self-orthogonality.md).

## 1. A list of local algebras

Let D₁,…,D_s be any finite nonempty list of nonzero
finite-dimensional local algebras over a field k. Use left
modules. There is a connected symmetric algebra R such that
the indecomposable nonprojectives without positive
self-extensions are precisely

    Ω^j M_i                  (1≤i≤s, j∈ℤ)

with no repetitions. The stable endomorphism ring along
orbit i is D_i, and End_R(M_i)=D_i already before passing
to the stable category. For any two different i there
are no stable maps in any degree between their orbits.
To obtain all projective-free witnesses one may take
direct sums with repetitions using **at most one shift
per i**.

There is a connected ordinary algebra B with the same
description of all indecomposable nonprojective left
Auslander–Reiten witnesses using only j≥0. The modules
of infinite grade are exactly the direct sums of the
M_i at j=0, with the same assertion about their ordinary
endomorphisms. No simple has infinite grade, and there
are no right Auslander–Reiten witnesses. Here a witness
means a nonprojective finite module satisfying

    Extⁿ(M,M⊕regular)=0                      (n≥1).

In particular choose every D_i with nonzero radical.
None of the indicated witnesses can be a brick even
in the stable category, since a nonzero quotient of a
division ring is a division ring. There need not be
any brick of infinite grade either. One can also make
every witness larger than a prescribed integer d by
taking a single local algebra of dimension greater than
d², by the endomorphism dimension bound. In that assertion
the numbers of simples and upper bounds on Loewy length
can remain fixed as d varies: take D₁ local split radical
square zero, varying the number of loops. In the two-vertex
choice in the prescription construction only a loop count,
not the Loewy length or number of vertices, has to grow.
The isolation sink, tensor with the radical square zero
algebra and the final constructions increase the Loewy
length by bounded amounts.

**Proof.** Put C=∏ D_iᵒᵖ and Y=C/rad C, and use the two
cited constructions. In the ordinary case the list up
to projectives is given by nonzero minimal bounded
complexes X of projective C-modules in nonnegative
degrees with no maps to positive shifts. In the symmetric
case any witness lies in the subcategory with data

    X∈per C,          ξ∈D Hom(X,X[−2]),

where D denotes k-duality. Both descriptions respect
the product decomposition of C, including the functional
on the second one. Work on a single factor.

If a minimal complex has terms in [a,b] and nonzero end
terms, for b>a it has a nonzero map to its shift by b−a.
Indeed the projectives are free, so take a matrix from
the first to the last with a unit entry. It is a chain
map of that degree, and all null-homotopies give radical
entries. This excludes the complex in the ordinary
case. For the symmetric case this map still lifts:
the obstruction in (5) of
[the description of the stable maps](2026-12-24-144246-prescribing-the-stable-category-of-eventual-self-orthogonality.md#3-all-stable-objects-with-a0)
is dual to maps to a shift by −(b−a)−2, all zero by
the range of terms. Thus it excludes every functional
on this complex too.

Only stalks remain, and these have no possible nonzero
functional. Each gives just a shift of the lift of a
free module, satisfying the condition by the two
prescription theorems. In the ordinary case free modules
give exactly the modules of infinite grade, and different
nonnegative degrees are different syzygies. Taking the
lifts of the regular modules of the factors gives the
asserted endomorphism rings and completes the proof.

With the universal choice of the isolated simple,
[the limit theorem](2026-12-24-145429-every-module-in-the-exceptional-category-has-nonconvergent-syzygies.md)
applies to **every** one of these symmetric orbits.
Each carries every compact metric homeomorphism in its
forward limits, since its reduction has cohomological
width zero.

## 2. Why the functional can matter when there are two projectives

For comparison let C be the path algebra of m≥1 arrows
1→2 with indecomposable projectives P₁,P₂ and again
Y=C/rad C. In the symmetric construction take

    X=(P₂ ⊗ U) ⊕ (P₁ ⊗ V)[2]

for finite k-spaces U,V. The functional on maps to X[−2]
is precisely the datum of m linear maps V→U: each arrow
gives one generator of Hom(P₂,P₁), and use the trace
pairing of rectangular matrices. These are representations
of the m-arrow Kronecker quiver.

For objects of this form their stable maps in degrees
zero and one are respectively Hom and Ext¹ of the
Kronecker representations, and the positive groups in
degrees ≥2 are zero. Indeed between these complexes
only degrees 0 and −2 are possible. In (5) of the same
description of the stable maps the degree-zero connecting
map therefore computes both groups as its kernel and
cokernel. By the intertwining formula it takes (u,v) to
the m differences u A_i−B_i v up to a common sign, for
the respective lists A_i,B_i. This is the two-term
Kronecker calculation, by the ordinary quiver resolution.
It also respects degree-zero composition by reduction.

Thus every nonzero rigid Kronecker representation here
produces a witness, indecomposable precisely when the
representation is indecomposable. With m=1 and U=V=k
the zero arrow gives a nonzero positive self-extension.
The identity arrow gives an indecomposable witness. The
underlying X, the asymptotic profiles for the universal
choice, and the degrees with nonzero cohomology of the
reduction agree in these two cases.
