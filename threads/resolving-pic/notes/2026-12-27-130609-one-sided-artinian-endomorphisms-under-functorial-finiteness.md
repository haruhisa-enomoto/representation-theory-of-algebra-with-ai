# A functorially finite subcategory with a one-sided artinian endomorphism ring

Date: 2026-12-27T13:06:09+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

For any field extension K/k of infinite degree take the category A
of triples (U,V,f) where U is a finite-dimensional K-space, V is a
finite-dimensional k-space and f:U→K⊗ₖV is K-linear. Morphisms are
pairs of linear maps over the respective fields making the square
commute. This is an abelian length category since kernels and
cokernels are componentwise and dim_K U+dimₖ V bounds the length.
Take

    Z=(K,0,0),       Q=(K,k,id),       E=add(Z⊕Q).

Both objects are injective by the natural formulas

    A(X,Z)=Hom_K(U,K),     A(X,Q)=Homₖ(V,k)

for X=(U,V,f). In particular E is extension and summand closed and
has split exact structure. P=Z⊕Q is both an exact projective generator
and an exact injective cogenerator of E.

The subcategory is covariantly finite by the two formulas, using
End(Z)=K and End(Q)=k. It is even cogenerating in A by the same
description. For contravariant finiteness,

    A(Z,X)=ker f,
    A(Q,X)={(u,v)∈U⊕V : f(u)=1⊗v}.

Choose a K-basis of ker f for the Z-component. The maps from Q with
v=0 factor through this component since A(Q,Z)=K. For the remaining
Q-component choose maps lifting a k-basis of the subspace of V on
which 1⊗v belongs to im f. These finitely many maps give a right
E-approximation.

Under composition the endomorphism ring of P is

    [ K  K ]
    [ 0  k ].

Its radical, the upper right K, is infinite dimensional over k as a
right module. Its k-subspaces give strictly descending chains of
right ideals. The radical trace on P is Z, since Q→Z given by
identity on K is an epimorphism in A. In particular the radical
trace can contain a whole summand of P, even with functorial
finiteness and both finite exact generators.

Taking the product with the opposite example gives an endomorphism
ring which is artinian on neither side. This does not disprove the
counting statement, since all boundaries of E agree. The ambient
A has an injective cogenerator but lacks a projective generator:
if U≠0 then (U,V,f) cannot be projective. An extension by (0,k,0)
is given by adjoining to V a copy of k and to f an arbitrary
K-linear map U→K. A splitting would express that map as the
composite of f with the scalar extension of some V→k. Such maps
span a finite-dimensional k-space whereas Hom_K(U,K) does not.
