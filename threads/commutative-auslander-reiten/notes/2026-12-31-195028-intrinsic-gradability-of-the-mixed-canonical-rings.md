# The 58-dimensional mixed canonical rings and intrinsic gradability

Date: 2026-12-31T19:50:28+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent, using the previously certified polar, Jacobian and
gauge ranks and cubic table cited below. No independent audit or owner check.

Work over any field k of characteristic two. Use the
[mixed canonical family](2026-10-27-130220-mixed-canonical-extensions.md)
of the Böhmler–Marczinzik algebra, with quartic functional fixed at
λ=F∘∂/∂x₁ and arbitrary cubic parameter η. Write R for the pure ring,
and R(η) for the ring with multiplication perturbed by the weight-one
cocycle μ_η. The following conditions are equivalent.

1. The class of μ_η vanishes in HH²(R,R).
2. R(η) is isomorphic to R as a k-algebra.
3. R(η) has a nontrivial integer grading as a k-algebra.

In particular all nonzero classes in the
[286-dimensional image](../../../results/commutative-auslander-reiten/mixed-canonical-gauge.md)
give intrinsically ungradable rings. This includes every nonzero multiple
of the recorded functional extracting the coefficient of x₁²x₂. The
conclusion persists over all extension fields. The dimension counts
classes of cocycles modulo coboundaries and need not count isomorphism
classes of total rings. No all-module ARC conclusion is drawn here.

## An intrinsic filtration and a complete isomorphism test

The weighted pieces of R have dimensions (1,14,28,14,1). On the same
vector space with the deformed multiplication let L_i be the sum of
pieces of weights ≥i. Then L₁=m is the maximal ideal and L_i L_j⊆L_{i+j}.
Indeed the new product has only the original term and a correction
of weight one higher. The associated graded ring is R. Write
V=R₁, U=R₂, and identify R₄ with k. Multiplication gives perfect
pairings V×R₃ and U×U since R is graded Gorenstein. The fourfold
product on V is λ. Its first polar has rank fourteen by the
[quartic certificate](../../../results/commutative-auslander-reiten/quartic-canonical-extensions.md).
Consequently V³ spans R₃ under multiplication. These facts give
intrinsically

    L₄=m⁴,      L₃=m³,      L₂=Ann(m³).

In fact fourfold products are unchanged, triple products span modulo
L₄, and the last equality follows from the perfect pairing with R₃.
All isomorphisms therefore preserve this filtration.

If R(η) is isomorphic to R, compose the isomorphism with the inverse
of its associated graded isomorphism, a graded automorphism of R.
The new map has associated graded the identity. Its component raising
weight by one now expresses μ_η as a Hochschild coboundary by the
weight-one part of multiplicativity. This argument works for a single
fiber without assuming any formal trivialization. Even an abstract
ring isomorphism from R would give a k-algebra isomorphism. Indeed
R has a basis with multiplication constants in the prime field. Its
images under the ring isomorphism form a k-basis by the induced
semilinear isomorphism on the filtration quotients. The k-linear map
on this basis preserves the multiplication.

Conversely suppose the class is zero. A map from R(η) to R of the
form 1+h with h raising weight by one then satisfies multiplicativity
through weight one by the coboundary equation. Take h(1)=0.
The sole possible further discrepancy on positive-weight inputs is
a symmetric bilinear form V×V→R₄. A correction raising weight by
two changes this form by

    (x,y) ↦ b(xy)+x a(y)+y a(x),

with b:U→R₄ and a:V→R₃ arbitrary. The elements x_i² of U are
independent. Indeed their images in A₂ in the original socle quotient
are independent since a combination of squares in the relation
space would have zero quadratic Jacobian, whose restriction to the
91 relations has full rank by the
[gauge certificate](../../../results/commutative-auslander-reiten/mixed-canonical-gauge.md).
Thus b corrects every diagonal entry. The remaining alternating form
is a bilinear form plus its transpose, using its strict upper triangle.
The perfect pairing V×R₃ implements this correction by a. No higher
discrepancy is possible by weights, so the resulting triangular map
is an isomorphism. This proves the equivalence of 1 and 2.

## A constraint on all gradings of the associated graded ring

A grading on R(η) makes each L_i homogeneous, as follows either by
the intrinsic formulas or by extending to an infinite field and
using the scaling action of the grading. It induces a second grading
on R preserving the original weighted pieces. We show that on R_i
this second grading necessarily has the single degree ic for an
integer c.

Let F(x,y,z) be the trilinear cubic socle product on V from A, and
l=x₁*. From the directional derivative description in
[Claim 18](2026-10-27-122659-canonical-kernel-extensions-and-quartic-covers.md)
we have

    λ(x,y,z,t)=l(x)F(y,z,t)+l(y)F(x,z,t)
                 +l(z)F(x,y,t)+l(t)F(x,y,z).

The functionals F(x_i,x_i,−) form a basis of V* by independence of
the squares in A₂ and the perfect pairing of A₁ and A₂. Consequently
the span of λ(x,x,−,−) is l∧V*. This subspace determines the line
kl intrinsically. It consists of forms divisible by l, and a covector
wedges to zero with all these forms exactly when it is a multiple
of l. It follows that W=ker l is homogeneous under the second grading.
Choose a homogeneous X with l(X)=1. Denote its degree by a and that
of R₄ by b. For y,z,t in W we have

    λ(X,y,z,t)=F(y,z,t),       λ(X,X,X,y)=F(X,X,y).

Hence F restricted to W is homogeneous of total input degree b−a,
and the functional F(X,X,−) on W is supported in degree b−3a.

We need the following small feature of this particular cubic.
The common annihilator in V of F(y,y,−) for y∈W is the line kv where

    v=x₆+x₇+x₉+x₁₄ ∈ W.

Moreover F(x₁,x₁,v)=1 and the alternating form F(v,−,−) on W has
rank at least four. Here are the substitutions from the
[recorded cubic table](../../../results/commutative-auslander-reiten/quartic-canonical-extensions.md)
to check these facts directly. The four digits at (i,j) are
F(x_i,x_j,x_s) for s=6,7,9,14 in order. In the local certificate
the path labels are the variable indices plus one.

    (i,i), i=1,…,7      0111  1001  0110  1111  1010  0101  0101
    (i,i), i=8,…,14     0110  0000  1010  1001  0000  1100  0101
    (2,4) (2,6) (2,8) (4,6) (4,8) (6,8)
     0001  0111  0000  1010  0010  0110

The first two rows sum within each block to δ_{i1}. The basis of
square functionals proves the assertion about the annihilator. The
last row gives the upper entries 1,1,0,0,1,0 of an alternating
four by four submatrix of determinant one. In particular
F(X,X,v)=1 for every such X.

For the cubic restricted to W, any linear endomorphism d of W with

    F(dy,z,t)+F(y,dz,t)+F(y,z,dt)=0

is zero. Putting z=y shows d(W)⊆kv. Thus d=vθ for a covector θ,
and the equation says θ∧F(v,−,−)=0 on W. A nonzero θ would make
the alternating form divisible by θ, of rank at most two.

It follows that the second grading on W has just one degree c.
Indeed suppose that distinct degrees occur. Subtract the smallest
degree from all degrees on W and divide by the largest power of two
dividing all the differences. The rescaled degrees include both
parities. Every nonzero cubic entry on homogeneous vectors still has
the same total rescaled degree, say N. Define d to act on a component
of rescaled degree j by j−N in k. The preceding identity holds since
N−3N=0 in k, whereas d is nonzero by the two parities. This is a
contradiction.

Now b−a=3c and b−3a=c by the two nonzero forms on W above. These
are equalities of integers, giving a=c and b=4c. Thus V has degree
c and R₃ degree 3c. The products of pairs from V have dimension 27
in U by the [radical layers](../../../results/commutative-auslander-reiten/canonical-cover-modules.md)
and the formula L₃=m³. They have degree 2c. The perfect pairing
U×U→R₄ forces the remaining dimension to have degree 2c as well.
A different degree would require an equally large complementary
degree, also different from 2c.

## Conclusion

If c=0, the grading on all the filtration quotients is trivial and
therefore so is the original grading on R(η). If c≠0, the degrees ic
are distinct. Taking the homogeneous piece of degree ic in L_i
splits each quotient by L_{i+1}. These splittings are multiplicative
since the degrees add. They identify R(η) with R, proving 3 implies
2. The reverse implication is immediate from the original grading
of R. All arguments and the cited finite ranks persist under scalar
extension in characteristic two.
