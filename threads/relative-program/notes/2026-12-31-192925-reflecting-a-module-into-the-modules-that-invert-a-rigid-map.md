# Reflecting a module into the modules that invert a rigid map

Date: 2026-12-31T19:29:25+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let h:P → Q be a map of finite projectives over a finite-dimensional
algebra A. Use finite right modules, C=coker h and

    h(X)=Hom(h,X),   J(h)={X | h(X) invertible}.

Suppose h(C) is surjective. This says precisely that h is rigid
as a two-term complex. The following construction will let us
work directly with modules when using the [finite cover in the
missing-end proof](2026-12-31-191903-finitely-many-categories-of-inverted-maps-or-a-descending-chain.md#4-a-finite-cover-near-the-boundary).

**Theorem.** The inclusion of J(h) has a left adjoint L and
a right adjoint. With ℓ ordinary length and η:X → LX the unit,

    ℓ(ker η) + ℓ(coker η) ≤ c (dim ker h(X) + dim coker h(X))       (1)

for a constant c independent of X. The counit has the same
bound with a possibly different constant.

## One pushout followed by a quotient

Let d=dim coker h(X). Choose u:Pᵈ → X whose components represent
a basis of this cokernel and take the pushout

    Pᵈ  ─hᵈ→  Qᵈ
    ↓ u        ↓
    X   ─i──→  Z.

For any Y in J(h), restriction Hom(Z,Y) → Hom(X,Y) is an
isomorphism by the pushout property. Moreover

    coker i = Cᵈ,         ℓ(ker i) ≤ d ℓ(P).

We claim h(Z) is onto. Reduce any map P → Z modulo im i.
The resulting map to Cᵈ extends over h by rigidity. Lift the
extension from Q to Z and subtract its restriction. The remainder
comes from a map P → X by projectivity. Modulo restrictions from Q
this map is a linear combination of the components of u, which
now extend over h by the square.

Take LX to be the quotient of Z by the sum T of the images of
all maps C → Z. Indeed h evaluates surjectively on every quotient
of a sum of C. In particular Ext¹(C,T)=0, so every map C → Z/T
lifts to Z and is zero. Thus h(Z/T) is injective and remains
surjective. Passing to this quotient preserves Hom into J(h),
giving the required reflection.

Put a(X)=dim Hom(Q,X)−dim Hom(P,X), an additive function.
Then

    dim Hom(C,Z) = a(Z) ≤ a(X) + c₀d ≤ dim ker h(X) + c₀d

by the kernel and cokernel bounds for i. Consequently ℓ(T)
is bounded by the right side times ℓ(C). This proves (1).
Dualize modules and projectives to obtain the other adjoint.

In particular J(h) is a finite module category. It is wide
by the snake lemma and L(A) is a projective generator since
Hom(L(A),−) there is the ordinary underlying vector space.

## Transporting a positive bound

Let S=⊕Sᵢ belong to J(h). Suppose there is an additive
function b on its internal composition classes, zero on Sᵢ
and uniformly positive on the internal left Hom-perpendicular
to S. Uniform positivity means bounded below by a positive
constant times length. Use ordinary length as well, since the
internal category has only finitely many simple types.
Assume b extends to the ambient class group over the rationals,
and denote any such extension by b₀.

For every sufficiently large integer m the function

    w = b₀ − m a

still kills the Sᵢ and is uniformly positive on the entire class

    {X | Hom(X,S)=0 and h(X) injective}.                           (2)

Indeed LX is in the internal left perpendicular by adjunction.
In (1) the right side is now c d with d=−a(X). Thus

    b₀(X) ≥ b(LX) − c₁d ≥ ε ℓ(X) − c₂d

for fixed ε>0 and constants independent of X. This proves the
assertion.

## The boundary in the finite cover

Here is how to obtain all the data for (2) using approximations
in the [notation of §4](2026-12-31-191903-finitely-many-categories-of-inverted-maps-or-a-descending-chain.md#4-a-finite-cover-near-the-boundary).
Work over an algebraically closed field. For B the simple
factors on the given face put T=Filt Fac B. It is functorially
finite by induction. Over the opposite algebra use a minimal
projective presentation of the target of a minimal left
approximation of the regular module by the dual of T^⊥.
Take for h its projective dual with degrees reversed.

By [the approximation lemma](2026-12-31-184449-enough-projectives-among-the-maps-inverted-by-a-semibrick.md#2-what-one-approximation-does-to-the-shifted-simples)
h is rigid, the Bᵢ are simple in J(h), and

    {X | h(X) onto} = T.

Indeed injection for the opposite presentation means no maps
from its cokernel, which generates the dual of T^⊥ under
quotients of sums. Thus J(h)=Filt B. For any of its objects
take a filtration by quotients of individual Bᵢ using membership
in T. Evaluation is onto on each quotient, hence bijective by
dimension on the whole filtration. Simplicity gives the claim.
The left perpendicular test h(X) injective just says X in C^⊥.
The class Fac C is a functorially finite torsion class by rigidity.

Because h is rigid, openness of the orbit gives the same tests
on allowing arbitrary maps on repeated terms. Thus a supplies
p in the finite cover. The simple classes of J(h) are independent
in the ordinary lattice, since J(h)[1] is Serre in the length
heart at Fac C. In particular the needed extensions of internal
functions exist.

For b take the index of the minimal presentation of the target
of the internal left approximation by the left perpendicular
to S. Existence is the internal induction conclusion. The Sᵢ
are a semibrick, so the same approximation lemma gives b(Sᵢ)=0.
For an object Y of this perpendicular the index evaluates to
dim Hom(E,Y) with E the target of the approximation, by
surjectivity of evaluation. It is uniformly positive since
E generates under quotients of sums. Apply (2) to obtain w.

## Canonical implications

One pushout and one trace quotient replace the additional tilt
and the size assignment on its simple objects in the boundary
argument. The tilted heart used to read off independence and
the separate rank one argument remain available. The pushout
requires no hereditary hypothesis and makes no assumption
about h being injective.
