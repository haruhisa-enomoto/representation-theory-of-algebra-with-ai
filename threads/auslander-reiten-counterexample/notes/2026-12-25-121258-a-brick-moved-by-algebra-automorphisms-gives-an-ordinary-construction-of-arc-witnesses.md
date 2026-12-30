# A brick moved by algebra automorphisms gives an ordinary construction of ARC witnesses

Date: 2026-12-25T12:12:58+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## The input

Let A be any finite-dimensional algebra over a field k of
characteristic zero. Take a finite left module X of finite projective
dimension d with

    End_A X = k,         dim Ext¹_A(X,X) = 1,        Extⁱ_A(X,X)=0  (i>1).

Suppose infinitely many isomorphism classes occur by twisting X
by automorphisms of A. We construct an ordinary finite-dimensional
algebra and a module C such that Ω^{2d+1} C violates Auslander–Reiten.
There is also an ordinary construction of a one-dimensional injective
simple of infinite grade. One can replace the infinite-orbit hypothesis
by a single linear test. Some derivation D of A must act nontrivially
on X in the sense of §1. The two conditions are equivalent here.

For hereditary algebras the input is particularly elementary. Take
a representation with just scalar endomorphisms, of dimension vector
v with Euler square zero, that moves when changing the arrows of
the path algebra by automorphisms. The third syzygy suffices.
Neither the input nor the output needs a transcendental parameter.

Use left modules and twist by precomposing the action. We give
first the short construction for a one-parameter group, including
all path algebras. The last two sections prove the general criterion.

## 1. A first-order movement

Write ρ for the representation on X. For a derivation D the matrices

    ( ρ(a)   ρ(Da) )
    (  0      ρ(a) )

give a self-extension. It is nonzero precisely when there is no
single matrix B with ρ(Da)=[B,ρ(a)] for all a, by changing the
splitting. This is the linear test.

Suppose first D comes from a rational additive or multiplicative
one-parameter group σ of automorphisms. Take the derivative at
the identity. The following two facts suffice.

1. σ(s) commutes with D by the group law.
2. For all but finitely many parameters s the groups
   Extⁱ_A(X,σ(s)X) vanish for every i≥0.

For the second fact take a finite projective resolution of X.
Its Hom complex into the varying target has rational matrices
regular near the identity, using bases near that point. In
detail, projective summands give images of idempotent matrices.
Choose columns that form a basis at the identity. They continue
to be a basis on an open neighborhood by the same nonzero minor
and the complementary idempotent. Cancel all differential entries
which are units at the identity, pivoting one pair at a time.
Only two lines in degrees 0 and 1 remain. The differential
between them vanishes at the identity, and has nonzero derivative.
Indeed modulo the square of the parameter difference this derivative
is the connecting map on the identity of X for the extension
displayed above. For a two-line complex this follows immediately
by lifting the generator and applying the differential. The
connecting map is unchanged by the cancellations. This proves 2
by nonvanishing of a rational function in one variable.

Take an element of infinite order in the parameter group, for
example 1 additively or 2 multiplicatively. A power σ₀ of its
action avoids the finite bad set at **every** nonzero iterate.
Indeed discard all indices up to the largest absolute value of a
nonzero bad index by taking a larger step. Applying the inverse
twist to both arguments now gives

    Ext*_A(σ₀^i X, σ₀^j X) = 0         whenever i≠j.                     (1)

This argument through (1) works in arbitrary characteristic if
we have such a group, a nonzero first derivative on X and an
element of infinite order.

## 2. The hereditary case

For a finite acyclic quiver, with paths multiplied in composition
order, every derivation modulo inner ones is a sum of infinitesimal
changes of single arrows. Indeed with vertex idempotents e_i the
commutator with ∑ D(e_i)e_i agrees with D on the e_i, by applying
the product rule to e_i e_j. After subtraction the value on an
arrow is a linear combination of paths with the same endpoints.
A path other than that arrow cannot use the arrow, by acyclicity.
Consequently every basis change in this list integrates, either
to scaling the arrow or to adding a scalar times a parallel path.
If the linear test holds, one such change works in §1.

For two arrows a,b:1→2 take X=(1,0) on two lines and send
b to b+s a. The representations are (1,s). A map from (1,s)
to (1,t) is given by two scalars c,d with c=d and tc=sd.
The same two equations give the map in the projective Hom
complex, which is square. This proves (1) immediately by using
the integer parameters. The derivative extension changes b
from zero to a nonzero off-diagonal entry, impossible by a
change of splitting. Taking σ₀ at 1 already suffices.

More generally take an acyclic orientation of an unoriented cycle,
allowing two parallel edges. Put lines at all vertices and nonzero
arrows everywhere. The endomorphisms are scalar by connectedness.
There are as many arrows as vertices, hence the Euler square is
zero. Varying one arrow by scaling passes the linear test, since
all other edges force all infinitesimal basis changes to be equal.
One can extend by zero from any such full subquiver. The Hom
complex between representations supported there is unchanged,
by the ordinary projective resolution of a quiver representation.
In particular this applies whenever the underlying multigraph
has a cycle, by taking a shortest one if no two vertices have more
than two parallel edges. With more parallel edges one needs the
Euler square condition on the chosen full subquiver separately.

The distinction for trees is real. On a tree there are only
arrow scalings in the list and these are all inner by changing
the bases at vertices recursively. This input therefore does
not cover the Euclidean trees. For those and other non-Dynkin
trees see the [Serre and trace construction](2026-12-25-115911-a-kronecker-pencil-removes-the-lifting-step-in-characteristic-zero.md).


## 3. A twisted square-zero extension

This is the dynamical step. Write N for A with its usual right
action and left action precomposed by σ₀. Use

    R=A⋉N,        or equivalently     u²=0,    a u=u σ₀(a)

on the right A-basis 1,u. Let M be X with u acting by zero.
This is a circle as in [the ordinary period construction](2026-12-25-121107-changing-the-period-in-a-join-of-two-circles.md#1-statement).
We include the proof so one can see where the orbit enters.

For any A-module Z write FZ=N⊗_A Z and use inflation implicitly.
Then F is the given twist. We have an exact sequence

    0 → FZ → R⊗_A Z → Z → 0.

For Z=F^i X, i≥1, the induced middle term has zero Ext in every
degree including degree zero into M, by (1) and adjunction. Thus
Extⁿ_R(F^i X,M) vanishes by dimension shifting, reducing n until
degree zero. At i=0 it follows that

    Ext*_R(M,M) ≅ Ext*_A(X,X).

Here the isomorphism is restriction, with inverse inflation.

The second test is on the regular module. Put Mᵛ=RHom_R(M,R)
with its right action. The projection π:R→N identifies

    R ≃ Hom_A(R,N),            s ↦ (r ↦ π(rs))

as left R, right A bimodules. Indeed on the two summands it
identifies N with Hom_A(A,N) and A with Hom_A(N,N) by right
multiplication. Hence by coinduction

    Mᵛ restricted to A ≃ RHom_A(X,N).

This gives regular height at most d. Moreover, pairing the dual
with the induced term for Z=F^i X gives

    Mᵛ ⊗ᴸ_R (R⊗_A F^i X) ≃ RHom_A(X,F^{i+1}X) = 0    (i≥0).

The formula uses the finite projective resolution of X. Now
apply Mᵛ ⊗ᴸ_R − to the same short exact sequences. The result
on M agrees with the result on F^i X shifted by [i], for
every i. Its cohomology therefore vanishes above d−i for every
i, proving Mᵛ ⊗ᴸ_R M=0. This is the benefit of twisting. In the
regular calculation the first comparison is with time **one**.

Finally extend D to R by D(u)=0. This is possible because D
commutes with σ₀. The derivation gives a bimodule self-extension
of R, using the matrices of §1 for the left regular action and
the usual right action on both copies. Its tensor with M induces
the required nonzero class by restriction. This proves all
circle hypotheses. Use M twice in [the join with a changed
period](2026-12-25-121107-changing-the-period-in-a-join-of-two-circles.md). Taking h₁=h₂=d≥1 gives h=2d+1.
This proves the claimed ordinary construction for one-parameter
groups.

Over a field of positive characteristic with a unit of infinite
order this same step works for the multiplicative input of §1.
The ordinary changed period itself fails on p-th powers. One
may instead use [the ordinary join](2026-12-13-230745-one-diagram-computes-the-ordinary-and-singular-endomorphism-algebras-of-a-join.md),
[its Hochschild lift](2026-12-14-003519-a-join-has-a-hochschild-lift-exactly-when-at-least-one-sphere-does.md)
and [the two twists](2026-12-16-141306-from-a-hochschild-sphere-to-one-polynomial-generator-by-two-twists.md),
all proved/agent. Indeed (1) of the period proof gives isomorphic
ordinary and singular self-maps on each factor, hence also on
the join with just one positive class of degree three. Its
regular height is bounded by the join dual formula, and the
derivation on R gives the lift needed on one factor. This yields
an ordinary ARC witness. The two twists replace differentiation
by a divided difference.

## 4. From a derivation to a single automorphism in characteristic zero

For completeness neither an algebraic group action nor a choice
of a splitting field is needed in the input. Fix D passing the
test. We produce a rational family g(t) of automorphisms over k,
regular at 0 with g(0)=1 and g'(0)=D. Every g(t) commutes with D.

Work temporarily over a finite Galois splitting field L. The
product of generalized eigenvectors with eigenvalues λ,μ lies
in the generalized eigenspace at λ+μ or is zero, by iterating
the product rule. Thus the semisimple and nilpotent parts D_s,D_n
are commuting derivations, defined over k by Galois invariance.
For D_n use exp(t D_n), a finite polynomial automorphism by
the binomial product rule.

For D_s choose an integral basis b_j of the free abelian group
generated additively by the finitely many eigenvalues. Express
λ=∑ a_j(λ)b_j in this basis. Write G=Gal(L/k), r=|G|. On the
generalized λ-space act by the rational scalar

    ∏_{τ∈G,j} (1+t τ(b_j)/r)^{a_j(τ⁻¹λ)}.

The exponents are additive, so this preserves products. The
scalars transform equivariantly under G and their derivatives
at zero are λ. This gives the desired family for D_s over k.
Multiplying by the nilpotent family gives g. Both actions
commute with D.

Here g need not be a group law. We show nevertheless that one
value σ₀ has (1). In the Hom calculation of §1 vary the entire
automorphism g near the identity, leaving the source X fixed.
All selected pivot blocks remain invertible on an open
neighborhood. The last
one-by-one differential is a rational function f in matrix
entries, defined near the identity, with f(1)=0 and df₁(D)≠0.
One can use ambient rational formulas, since bases and inverses
in the cancellation are computed by minors.

Take a finitely generated ℤ-subalgebra B⊂k containing all
coefficients needed for g and f, the entries of D, and inverses
of the nonzero constant denominators and of df₁(D). There is
an odd prime p and a maximal ideal of B over p. One elementary
justification is to choose a transcendence basis among a finite
set of generators over ℚ. After inverting one nonzero integral
polynomial in the basis the remaining generators are integral
over that localized polynomial ring, by clearing their monic
equations. Choose an odd prime and integer values of the basis
where the inverted polynomial stays nonzero modulo p. A maximal
ideal over this evaluation exists by integrality. Contracting
gives a maximal ideal of B since its residue image is contained
in a finite field.

Localize B at that ideal. The automorphism σ₀=g(p) is defined
and satisfies σ₀=1+pD modulo p². For all m>0,

    σ₀^m = 1 + mp (D+p B_m)

with B_m a matrix over the local ring. Indeed for l≥2 the
binomial coefficient of (σ₀−1)^l after extracting mp leaves
the scalar p^{l−1} binom(m−1,l−1)/l, divisible by p there.
The denominators for all the pivots are units near 1 modulo p.
Thus f(σ₀^m) is mp times a unit by the nonzero first derivative.
It cannot vanish in characteristic zero. For the other direction
use the same argument on σ₀⁻¹=1−pD modulo p². This proves (1),
so §3 applies.

## 5. Why an infinite orbit suffices

We prove the promised equivalence to the linear test. One
direction follows from (1). Suppose now that every D gives a
split extension in §1. We prove finiteness of the orbit. All
the equations testing derivations, commutators and their images
are linear over k, so the assumption continues to hold over an
algebraic closure. Work over that closure for this argument.

Use the affine variety of invertible matrices preserving the
multiplication and identity of A. Write l for the dimension of
the space of derivations. Every irreducible component has
dimension at most l. Indeed at its generic matrix g over the
function field K, each derivation ∂ of K over the ground field
gives a derivation g⁻¹∂(g) of the algebra over K. This assignment
is injective since the entries generate K. The dimension of
field derivations equals the transcendence degree in
characteristic zero, by prescribing the derivatives on a
transcendence basis and differentiating the separable equations
for the remaining generators.

Choose a basis D₁,…,D_l of derivations and form the formal
matrix

    g = exp(t₁D₁) ⋯ exp(t_l D_l).

It is an automorphism over the formal power series ring by
the product rule. Its irreducible closure, defined by all
polynomials vanishing on this formal matrix, is a whole
component. Indeed l entries have independent linear parts
after subtracting their constant terms. They are algebraically
independent by looking at the lowest nonzero homogeneous part
of any proposed relation. Thus the dimension is at least l.
Since each ρ D_i is a commutator with a matrix B_i, the product
of exp(t_i B_i) conjugates the original representation to its
twist. In particular the linear system computing Hom from X
to that twist has a nonzero solution over the fraction field.

The maximal minors testing a zero kernel therefore vanish on
the whole component. At the identity the kernel is just the
scalar line. On a nonempty open subset the same pivot minors
give a basis vector of the kernel whose determinant is nonzero,
as at the identity. Thus the subgroup preserving the isoclass
contains a nonempty open subset of a component, and by removing
the other components a nonempty open subset of the whole group.
Distinct cosets contain disjoint translates of this open set.
There can be only finitely many, since two nonempty opens
meeting the same irreducible component must intersect. This
proves finiteness over the closure.

Finally two twists defined over k which become isomorphic
there are already isomorphic over k. Their Hom space is given
by linear equations over k and the determinant is a nonzero
polynomial on it. The field k is infinite. This proves the
criterion over the original field.
