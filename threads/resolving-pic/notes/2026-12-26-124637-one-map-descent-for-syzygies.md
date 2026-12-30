# Correcting one top map at a time

Date: 2026-12-26T12:46:37+09:00
Agent: /root/fresh
Status: proved/agent. Constructing agent's argument, without independent audit or owner check.

This strengthens the [projective correction](2026-12-26-124637-projective-correction-on-precovers.md). It allows
a separate choice of the correcting module for each summand of a
simple precover. In particular the correcting module need not be
projective, and summands in the core need no correction.

Work with finite left modules over a finite-dimensional algebra A over
an algebraically closed field. Take a complete hereditary pair (C,V)
and minimal special precovers

    0 → Gₓ → Fₓ → Sₓ → 0.

Write M for the basic sum of the indecomposable summands of the Fₓ.
Use all the Mᵢ in defining Uᵢ below, and let I denote the set of
indices i with Mᵢ outside V. Let

    Uᵢ = intersection in top Mᵢ of the kernels on tops
         of all radical maps Mᵢ→Mⱼ.

Write Qᵢₓ for the multiplicity of Mᵢ in Fₓ. Then Uᵢ has multiplicity
vector Qᵢ. A choice of correction for i in I consists of a module Dᵢ
in C with a map dᵢ:Dᵢ→Mᵢ inducing on tops an isomorphism to a
complement of Uᵢ. A sum of projective covers always works.

**Theorem.** With such a choice, suppose some V₀ in V satisfies

    dim Hom(Mᵢ,V₀) > dim Hom(Dᵢ,V₀)   for every i in I.          (1)

Then the number of indecomposable relative injectives of C is at most
s(A). In particular it suffices to have dim Mᵢ>dim Dᵢ for each i in I,
by taking V₀=DA. Thus the conclusion holds if for each i in I a
complement of Uᵢ lifts to generators of a submodule Dᵢ of Mᵢ belonging
to C. In this case the submodule is proper because Qᵢ is nonzero.

## What a simple submodule detects

For modules X,N let H(X,N) be the image of Hom(X,N) on ambient tops.
Then Γ=H(M,M) is a quotient of End(M) by an ideal in the radical.
For a fixed i and x, consider Hom(Mᵢ,Sₓ) modulo the maps factoring
through radical maps from Mᵢ to members of add M. The components
Mᵢ→Sₓ from the Qᵢₓ copies in Fₓ span the quotient by approximation
and the split assumption. They are independent. Indeed a nonzero
linear combination factoring in this way would equal the composite
of a radical map Mᵢ→Fₓ with Fₓ→Sₓ, by lifting the second factors of
the factorizations. After changing coordinates this replaces a column
of the identity of Fₓ by a radical column without changing the
precover, contradicting minimality. On the other hand this quotient
is the space of maps Uᵢ→Sₓ, since ambient linear functionals vanishing
on an intersection of kernels are sums of functionals factoring
through the respective maps. This proves the multiplicity formula.

Consider the following class within C,

    B = { X : every map from X to an object of V
                   induces zero on ambient tops }.

Every first syzygy ΩY for Y in C belongs to B. Indeed it lies in
the radical of its projective cover term, and every map to a member
of V extends to that projective. For X in B,

    H(X,Fₓ) → Hom(X,Sₓ)                                         (2)

is an isomorphism, by approximation and the condition on Gₓ.

Suppose X is nonzero in B. By (2) the left Γ-module H(X,M) is nonzero.
Take a simple submodule, and represent a nonzero vector in it by a
map f:X→Mᵢ in its vertex i. Necessarily i belongs to I. The top image
of f lies in Uᵢ since the radical kills its class in H(X,M). This
image equals Uᵢ. Indeed a nonzero linear functional Uᵢ→Sₓ is given
by a nonzero combination of the components into Sₓ from the copies
of Mᵢ in Fₓ. The corresponding map X→Fₓ built from f is nonzero
on tops, so (2) makes its composite nonzero.

## One step and its two identities

The following sequence is therefore exact,

    0 → Z → X ⊕ Dᵢ → Mᵢ → 0,              last map (f,dᵢ).        (3)

Its kernel belongs to C. The image of top Z in top X ⊕ top Dᵢ
is exactly ker(top f) ⊕ 0 by right exactness of top. In particular
Z lies inside X ⊕ rad Dᵢ. Every map from Z to a member of V extends
to X ⊕ Dᵢ, so it induces zero on tops. This keeps Z in B and makes
the construction iterable.

For j in I write

    Rⱼ = rad Mⱼ,                   g(Y)ⱼ = dim Hom(Y,Rⱼ),
    Lᵢⱼ = dim Hom(Mᵢ,Mⱼ) − dim Hom(Dᵢ,Mⱼ).

Then in K₀(C) and in integer rows indexed by I, respectively,

    [X] − [Z] = [Mᵢ] − [Dᵢ],
    g(X) − g(Z) = Lᵢ − eᵢ,                                     (4)

where eᵢ denotes the standard row. To see the second formula, every
map Z→Rⱼ extends with target Mⱼ, by including Rⱼ into some Gₓ
along the chosen copy of Mⱼ, extending to X ⊕ Dᵢ by orthogonality
and projecting to Mⱼ. A pair of maps X ⊕ Dᵢ→Mⱼ restricts into
Rⱼ exactly when the first component kills ker(top f) on tops.
Among maps X→Mⱼ this condition gives a space of dimension
g(X)ⱼ + δᵢⱼ. Indeed fix a copy Mⱼ in Fₓ. The composite X→Mⱼ→Sₓ
factors on tops through Uᵢ. By the multiplicity formula it is the
composite of a map X→Fₓ built from f in the Mᵢ copies. By (2)
the two top maps into Fₓ must coincide. Thus for j≠i the first
map into Mⱼ is zero on tops, and for j=i it is a scalar multiple
of top f there. Conversely these maps satisfy the condition.
Finally the kernel of restriction on the pairs is Hom(Mᵢ,Mⱼ).
Taking dimensions proves (4).

## Independent relations

It suffices that some choices of the successive simple submodules
give a terminating chain for every first syzygy of a C-object.
Indeed (1) ensures termination by strict decrease of dim Hom(X,V₀).
A more general sufficient condition allows a nonnegative real column
b indexed by I and adds (L−1)b to the column of differences on the
two sides of (1), requiring this sum to be strictly positive.
Use dim Hom(X,V₀)+g(X)b and a fixed positive minimum drop.

Suppose there is termination as above. Write Pₓ for the usual
projective covers and Wₓⱼ=dim Hom(Pₓ,Mⱼ). For each Y in C with
top vector t(Y) we have

    g(ΩY)ⱼ = (t(Y)W)ⱼ − dim Hom(Y,Mⱼ).

This follows by the same extension into Mⱼ, since ΩY lies in the
radical of its projective cover term. By (4) every class [ΩY] is
an integer combination of cᵢ=[Mᵢ]−[Dᵢ]. Thus the cᵢ and the [Pₓ]
generate K₀(C).

Take terminating chains from ΩMᵢ and ΩDᵢ. Write Bᵢⱼ for the number
of times label j is chosen in the first chain minus the number in
the second. Restrict Q to rows in I. Subtraction of the formulas
for the two chains gives

    (1+B)c = Q[P],
    B(L−1) = QW−L.

In particular (1+B)(L−1) = QW−1. Thus the matrix with blocks
1+B and −Q has full row rank |I|. The first equation supplies
|I| independent relations on |I|+s(A) formal generators, proving
rank K₀(C)≤s(A). The result follows from the
[exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).

## An obstruction to nontermination

If no choice of successive steps can terminate from some first
syzygy, any infinite path yields a nonnegative real row d of sum
one such that

    d(L−1) ≤ 0,
    ∑ᵢ dᵢ (dim Hom(Mᵢ,V') − dim Hom(Dᵢ,V')) ≤ 0    for every V' in V.

Take a convergent subsequence of label frequencies in initial
segments and use (4) and the nonnegative final values of g and of
the Hom dimensions. These simultaneous inequalities hold for the
same d, since taking their limits uses only the convergent frequency
row. In particular a positive discrepancy forces such a row for
each choice of the corrections.

## Canonical implications

Strict descent for one collection of corrections in (3) precludes
a positive discrepancy. A counterexample oriented with excess
injectives needs the simultaneous frequency inequalities for each
collection.
