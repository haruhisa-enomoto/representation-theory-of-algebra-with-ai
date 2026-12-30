# Projective presentations of left exact functors on an exact category

Date: 2026-12-27T11:52:59+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let E be an idempotent complete Hom-finite exact category over a
commutative Artin ring k, with a finite exact projective generator P.
All categories are essentially small. Put 𝓟=add P. Use the category
A=mod 𝓟 of finitely presented contravariant functors on the
**projectives**, equivalently finite left modules over End(P)ᵒᵖ.
For each X in E write

    h_X = E(−,X),      J X = h_X|𝓟,      L_M(X) = A(J X,M)  (M∈A).

Thus J is exact by the definition of projective. The functor L_M is
left exact on E. It is the right Kan extension of M from 𝓟.
In particular

    L_{J Y} = h_Y,             L_M(P′) = M(P′) for P′∈𝓟.        (1)

For the first identity take a deflation P₀→X and a deflation from
P₁ onto its kernel, with P₀,P₁ projective. Both sides at X are
the kernel of E(P₀,Y)→E(P₁,Y). We use projective evaluations alone
and need no closure properties of an image in a module category.

Assume L_M is finitely presented for every M. This holds when E is
a dualizing k-variety. Indeed take an injective copresentation of M
in A. Its terms are D E(P′,−)|𝓟 for P′ projective, where D is Artin
duality. Applying L sends these terms to D E(P′,−) by evaluation
and preserves the kernel. Dualizingness makes the terms finitely
presented and their kernel finitely presented.

## Presentations with exact kernel

For every M there exists an object U and an objectwise exact sequence

    0 → K → h_U → L_M → 0                                      (2)

with K exact on E. In fact any right minimal epimorphism from a
representable works. Such a choice exists by Krull–Schmidt and
Fitting decomposition, starting from a finite presentation.

Write a∈L_M(U) for the element giving the epimorphism. To prove
exactness of K it suffices to extend any map f:X→U with L_M(f)a=0
along any inflation X→Y, still killing a. Form the pushout U→W
with Y→W. The pair (a,0) lifts to w∈L_M(W) since X→U⊕Y→W
is a conflation, with the appropriate sign. Lift w to W→U by the
epimorphism in (2). The restriction to U preserves a, hence is
invertible by minimality. Normalize by its inverse. The restriction
to Y now gives the required extension. Left exactness of K follows
from that of the two other terms.

## The exact category of presentations

Let D have objects (U,M,a) as in (2), writing a:J U→M by Yoneda.
Maps are commuting squares. Use componentwise conflations. Then

    q:D→A,       (U,M,a) ↦ M

is full, essentially surjective and induces isomorphisms on Ext¹.
Its kernel ideal is exact contravariantly in the first variable.
The functor (U,M,a)↦U is exact, and (2) gives an exact functor
from D to the objectwise exact category of exact contravariant
functors on E by taking K.

Here are the details. For a presentation (V,N,b) and X in E there
is a canonical isomorphism

    Ext¹_E(X,V) → Ext¹_A(J X,N)                               (3)

given by applying J and pushing out along b. Take a conflation
X′→P₀→X with P₀ projective. Compute the two Ext groups as cokernels
of the two horizontal maps in

    E(P₀,V) → E(X′,V)
       ↓          ↓
    L_N(P₀) → L_N(X′).

The vertical maps are surjective and the induced map on their
kernels is surjective by exactness of K for this presentation.
This proves (3).

The comma category of all arrows J U→M has the componentwise exact
structure. Indeed pushouts of inflations and pullbacks of deflations
are formed on the two components, since an exact additive functor
preserves these squares by their conflation description. The other
axioms follow componentwise. Our objects are closed under summands
and extensions. For the latter take compatible rows

    V → W → U,         N → H → M

with presentations at the ends. Given t:J X→H, lift the composite
to M to x:X→U by (2). The obstruction to lifting x through W lies
in Ext¹_E(X,V). Under (3) it goes to zero because t exists. Thus x
lifts to W and one can correct the map to H by lifting the residual
map J X→N through V. This gives (2) in the middle. Taking t=0
shows the resulting sequence of kernels is surjective at the right
end. Left exactness of that sequence is immediate. The middle kernel
is therefore exact by objectwise extension closure. This also proves
the asserted exactness on kernels. Idempotents split componentwise.

Fullness follows by lifting J U→M→N through (2) at U. The kernel
of this map on morphisms is K_{(V,N,b)}(U), exact contravariantly
in the source as required. To realize an extension of M by N,
pull it back along a and use (3) with X=U. The equality of classes
gives the map of extensions, hence by extension closure an extension
in D. Finally if the row in A splits, (3) shows that the row in E
splits. Correct a section in E to respect a chosen section in A
by lifting the difference J U→N through V. This proves injectivity
on Ext¹.

## A functorial presentation

Everything so far holds over a commutative Artin ring. If k is a
field and End(P) is split, apply the [lifting theorem](2026-12-27-115108-lifting-exact-functors-through-a-full-exact-functor.md)
to q and the identity of A, using the equivalence with finite modules
over End(P)ᵒᵖ. We obtain an exact k-linear functor C:A→E and
natural presentations

    0 → K_M → h_{C M} → L_M → 0,                               (4)

where K_M(X) is exact separately in M and contravariantly in X.
The choices for simple M can be prescribed. No closure theorem or
approximation theorem for resolving subcategories enters here.
