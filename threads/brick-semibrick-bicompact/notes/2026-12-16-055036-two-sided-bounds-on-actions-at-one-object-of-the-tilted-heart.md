# Two-sided bounds on actions at one object of the tilted heart

Date: 2026-12-16T05:50:36+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the [simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B→F over algebraically closed k with nonzero strict separator θ,
and use h=f[1]*t. One can start at any fixed stage as base.
Write p(X)=θ[H⁰X]−θ[H⁻¹X] in h. For X∈h put

    l(X) = b_l(H⁻¹(F ⊗ᴸ_B X)),
    r(X) = b_r(H⁻¹((D X)[1] ⊗ᴸ_B F)),

using the [limiting lengths on F-modules](2026-12-12-235028-subobjects-quotients-and-two-lengths-in-the-tilted-heart.md)
on the left and right. On the right use the cut (D f,D t) at −θ.
Take integral g=sθ+e with e≤0, s→∞ and ‖e‖/s→0. Use the
two-term presilting U_g resolving M_g and let Γ_g=End(M_g).
For X∈h let a_g(X) be the dimension of the image of Γ_g acting
by precomposition on Hom_h(M_g,X).

## The bound

With p=p(X), l=l(X), r=r(X), we have

    limsup a_g(X)/s² ≤ (p−l)(p−r) − max(0,p−l−r)²/2.                (1)

In particular the bound is (p²−l²−r²)/2 if l+r≤p.
This uses no escape assumption on the original interval algebras
and no extremality of θ. Applied at X=B[1] or X=D(B_B) the
left side equals θᵀ C θ, where C is the basic Cartan matrix.
It also equals θᵀ C θ if X is a positive label or a shifted
negative label and the base is its largest stage, by
[asymptotic faithfulness](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md#asymptotic-faithfulness-at-one-label).
For B[1] use Hom_h(M_g,B[1])=D N_g with N_g=τM_g and the
identification of endomorphisms by Nakayama duality. For the dual
regular use the ordinary underlying vector spaces. The dimension
of Γ_g is gᵀ C g by the presilting identity.

## A subobject and a quotient

For each stage A set

    q_A = θᵀ L_A θ,

where L_A is the corner matrix of A in B-coordinates. These
numbers tend to zero by [Claim 101](2026-12-13-005445-the-common-limiting-weight-on-the-two-sides-of-the-simple-target.md).
For fixed A and g sufficiently close in direction, the map

    Γ_g → End(A⊗_B U_g)

has rank at most gᵀ L_A g by the presilting and resolution tests.
No surjectivity is needed.

There exist, on a cofinal sequence of stages A, monomorphisms
T_A→X and epimorphisms X→V_A[1] in h such that T_A∈t and V_A∈f
admit A and

    p(T_A)→r,           p(V_A[1])→l.

Indeed the two derived tensors in the definitions of l and r
give finitely presented F-modules and the corresponding units
to their shifts are epic in the large hearts by the linked
subobject theorem. In each F-module take a finite generating
B-submodule V₀ with torsion quotient on the corresponding side
and take V_A=A V₀ on the left, or V₀ A on the right. They exhaust
the F-module with torsion increments, since the successive
increments are quotients of sums of the stage increments.
Their lengths tend to the limiting lengths by cofinality. The
units factor through these stages from some point on and the
factorizations are eventually epic by the
[finite-stage argument](2026-12-12-163603-lengths-of-core-quotients-on-both-sides-of-a-strict-cut.md#the-largest-quotient-and-its-length).
In detail the cokernels form a sequence of epimorphisms starting
at a finitely presented object with zero colimit. Thus some
cokernel is zero. Apply the finite heart duality to the right
system to get the monomorphisms.

For fixed A apply H_g=Hom_h(M_g,−). This preserves the two
short exact sequences with the indicated maps for all sufficiently
near g and has dim H_g(Y)/s→p(Y) for each fixed Y in them by
[the lower generator formula](2026-12-16-041548-dimension-limits-for-images-and-powers-of-the-lifting-ideal.md#images-of-subfunctors).
The same holds for the short exact sequences giving the image of
T_A→V_A[1]. On H_g(T_A) and H_g(V_A[1]) the Γ_g-action factors
through the displayed map of endomorphism algebras, by derived
adjunction. In particular its kernel acts on H_g(X) by maps killing
the subspace H_g(T_A) and with image in the kernel of projection
to H_g(V_A[1]).

## Counting the remaining matrix entries

Write H=H_g(X), U=H_g(T_A), K=ker(H→H_g(V_A[1])) and

    m=dim H,        a=dim U,        d=dim K,        z=dim K/(K∩U).

The space of maps killing U with image in K has dimension (m−a)d
and induces the whole endomorphism space on K/(K∩U). For the
radical of Γ_g the induced maps on that subquotient are strictly
triangular in a common basis. Its contribution inside the kernel
of scalar extension therefore has dimension at most

    (m−a)d − z(z+1)/2.

The semisimple quotient of Γ_g has dimension o(s²).
Indeed the [small quotient bound](2026-12-13-031517-small-quotients-of-the-endomorphism-algebras-near-a-strict-cut.md)
gives a nilpotent ideal of codimension o(s²), and the same proof
applies at any fixed stage using the regular signs and integral
generation by the long labels.

Use z≥max(0,d−a) and add the rank bound gᵀ L_A g for extension
of scalars. First pass to the limit superior in g at fixed A,
then let A grow. The resulting estimate is (1).

## An additional bound using arbitrary small subobjects

Let u_ε(X) be the supremum of the lengths of finite sums in X of
subobjects of p-length at most ε. Let v_ε(X) be the corresponding
supremum for the opposite object, so that one takes the length
of the quotient by a finite intersection of kernels. Write
u,v for their limits as ε decreases to zero. Then

    limsup a_g(X)/s² ≤ (p−u)(p−v) − max(0,p−u−v)²/2.                (2)

Indeed choose finitely many such subobjects and quotients at fixed
ε. Applying H_g preserves the corresponding finite diagram of
sums and intersections eventually by the same exactness argument.
The rank of the action on the sum of subspaces is at most its
dimension times the maximum dimension of the summands. Choose a
basis from the union of the subspaces. Each basis vector can only
move inside one of the chosen small subspaces. Use the dual vector
space argument for the simultaneous quotient. The total normalized
cost is at most 2pε in the limit superior. Apply the same matrix
count on the kernel and take the suprema, then let ε tend to zero.

Thus for any of the objects where the left side equals the positive
Cartan quadratic, neither the subobjects of arbitrarily small
length nor the corresponding quotients can account for its full
length in this sense. This does not give additivity of u or v
across extensions.
