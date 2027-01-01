# Finite type of higher rigid approximation categories in a bounded number of extension layers

Date: 2027-01-01T02:45:15+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## Result

Let A be a finite-dimensional algebra over any field, n≥2, and
R an additive summand-closed subcategory of finite right modules.
Assume that

    Extⁱ_A(R,R)=0            for 1≤i≤n−1,

and assume **either** that R is covariantly finite **or** that
it is contravariantly finite. Write D=Dᵇ(mod A).

**Theorem.** For each T in D, there are only finitely many
indecomposables in R that belong to ⟨T⟩_n in D. Here one uses
arbitrary shifts of T, finite sums and summands in the first
layer, and takes one more extension by that first layer at
each step up to n, again allowing summands.

This generalizes the [two-layer theorem](../../auslander-questions/notes/2026-11-26-021337-rigid-summands-of-two-step-extensions.md)
of auslander-questions:72 and removes the need for one of its
approximation hypotheses. The proof below works by forcing n
successive maps to vanish on maps from the prescribed layers.
The point is that the list of tests needed for the next map can
be worked out in advance using approximations on just one side.

**Corollary.** Suppose mod A has an n-cluster tilting subcategory.
Then the following are equivalent.

1. Some such subcategory has a finite additive generator.
2. Every such subcategory has a finite additive generator.
3. Every subcategory R as in the theorem is of finite type.
4. There exists T in D with mod A ⊂ ⟨T⟩_n.
5. The extension dimension of mod A is at most n−1.
6. The representation dimension of A is at most n+1.

In particular if Iyama's question has a negative answer for
this A,n, the extension dimension and the Rouquier dimension
of D are both at least n and the representation dimension is
at least n+2. A separate stable version holds for periodic
self-injective algebras below. The relative generation condition
in 4 only asks about stalks.

## The finite list of approximations

We work first in any triangulated category 𝒟. Write U*V for
the class of objects M in triangles U₀→M→V₀→U₀[1] with terms in
U,V. It is associative by the octahedral axiom. Suppose R⊂𝒟
is additive, summand-closed, covariantly finite, and satisfies

    Hom_𝒟(R,R[i])=0           for 1≤i≤n−1.

Fix objects E₁,…,E_n. Write add E for finite sums and summands
of E. We will construct a finite list from R, with sum P, such
that every X∈R occurring as a summand of an object in

    (add E₁)*(add E₂)*⋯*(add E_n)                            (1)

belongs to add P. Summands taken along the way can be moved to
the end by adding split triangles on complementary summands.

For an object M and integer r≥0 put the following entries on
a list. Choose a left R-approximation and complete it to a triangle

    M →ᵃ T_M →ᵇ C_M → M[1].

Put T_M on the list. For r>0 include also the lists for
(M[1],r−1) and (C_M,r−1). Thus all lists are finite.
Use the combined list for

    (E_{i+1}[−i],i),               0≤i≤n−1,

and denote its sum by P. This takes at most
∑_{i=0}^{n−1}(2^{i+1}−1) left approximations. There is no
dependence on X or on multiplicities or connecting morphisms
in (1).

For X∈R set K₀=X and choose triangles

    K_{i+1} →ᵘⁱ P_i →ᵖⁱ K_i →ᵍⁱ K_{i+1}[1],      0≤i≤n−1,

where p_i is a right add P-approximation. We use here the
existence of these latter approximations by one finite object,
which is automatic in our applications by Hom-finiteness over k.
In the general triangulated assertion assume the same existence.
The superscripts on the arrows indicate indices.

For any included list for (M,i) we claim

    g_i Hom(M,K_i)=0.                                         (2)

For i=0 this holds since X∈R, so every map M→X factors through
T_M, hence through p₀. Suppose i>0 and f:M→K_i. Write

    u_{i−1} f = t a,                  t:T_M→P_{i−1}

by the left approximation. Since p_{i−1} t a=0 there is
h:C_M→K_{i−1} with p_{i−1} t=h b. By the inductive assertion for
(C_M,i−1), g_{i−1}h=0, so h=p_{i−1}h′. Replacing t by t−h′b
keeps t a unchanged and makes p_{i−1} t zero. Thus t=u_{i−1}s
for some s:T_M→K_i. Now f−s a factors through g_{i−1}[−1] by
exactness. This difference vanishes by the inductive assertion
for (M[1],i−1). Hence f factors through T_M, so g_i f=0 by
the right approximation. This proves (2).

In particular g_i[i] kills maps from add E_{i+1}. Therefore
the product

    X →ᵍ⁰ K₁[1] → K₂[2] → ⋯ → K_n[n]                          (3)

kills every map from an object of (1). Indeed on the first
triangle in the extension product, composing with the first map
kills the first layer, so the composite factors through an object
in the product of the remaining layers. Repeat. If X is a summand,
apply this to the retraction and precompose with the inclusion.
Thus (3) is zero.

On the other hand, for 1≤i≤n−1 the map g_i[i] induces an
injection on Hom(X,−), since Hom(X,P_i[i])=0. Hence g₀=0, so
p₀ is a retraction. This proves X∈add P. For a contravariantly
finite R apply the argument in the opposite category with the
opposite suspension and the layers reversed.

## Arbitrarily shifted layers in the bounded derived category

Return to R in mod A. A left approximation property there gives
the same property for R as stalks in D. Indeed take a bounded
above resolution by finite projectives of an object of D. Any
chain map from that resolution to a stalk factors through the
degree-zero cokernel of the differential into degree zero.
Thus every derived map factors through the canonical map into
this fixed finite module, which has a left R-approximation.
The right-hand version uses a bounded below injective resolution.
We can consequently use the preceding result for any fixed
finite set of shifts.

We show that a finite set of shifts suffices for stalk summands
of ⟨T⟩_n, extending the shift argument of the linked two-layer
note. Shift T initially so its cohomology lies in [0,w], w≥0.
A shift T[−b] will be given the interval [b,b+w].
By adding split triangles we can use layers consisting of
sums of actual shifts. We use the standard vanishing
Hom(D^{≤l},D^{≥l+1})=0.

Suppose X is a stalk summand. In the first layer remove all
terms with b+w<0. Indeed they form a bottom term U in an
expression U→Y→Y′→U[1] for the original iterated extension Y,
and Hom(U,X)=0. The retraction from Y to X thus factors through
Y′, making X still a summand there. Proceed from first to last
layer, removing from layer i all terms with

    b < −w−(i−1)(w+1).

Such a term for i>1 has its upper endpoint strictly below the
lower endpoint of any surviving earlier term shifted by [1].
Thus the extension attaching it above the preceding layer splits,
and it can be moved down across that layer. Repeat to move it
all the way to the bottom and remove it as above. This use of
adjacent layers is justified by associativity of *. Removing
a direct summand of a layer starts by writing that split layer
as the extension of the desired pieces in the desired order.

Dually work backwards, removing from layer i terms with

    b > (n−i)(w+1).

They can be moved up past all surviving later layers by the
same vanishing, since their lower endpoints shifted by [1]
exceed the upper endpoints of these later terms. For such a
term W at the top one has Hom(X,W)=0, so the inclusion of X
lifts to the preceding extension. Again X stays a summand.

We are left with a finite range of shifts in each layer, uniform
in X. Apply (1) with the sums of these shifts. By Krull–Schmidt,
add P has finitely many indecomposable classes. This proves the
theorem.

## Consequences for cluster tilting

Assume an n-cluster tilting subcategory exists. Such a subcategory
is functorially finite and equals each of its perpendiculars for
Ext in degrees 1 through n−1. We give the implications of the
corollary.

Condition 4 implies 3 by the theorem, and 3 implies 2, which
implies 1 by the existence hypothesis. Condition 5 implies 4
since a short exact sequence gives a triangle. We use extension
dimension ≤n−1 to mean that every finite module is a summand of
an n-layer extension with all layers in add E for a fixed finite E.

Suppose 1 holds, with subcategory add G. It contains the
projectives and injectives. Every finite module M has a resolution

    0 → G_{n−1} → ⋯ → G₁ → G₀ → M → 0,        G_i∈add G,        (4)

which remains exact after Hom(G,−). Indeed take right approximations
successively, which are epimorphisms. The first kernel is orthogonal
to G in degree one on applying Hom(G,−). Each subsequent kernel
gains one degree of orthogonality up to n−1, by the approximation
property and dimension shifting. The last kernel belongs to add G.

Put B=End_A G and H=Hom_A(G,−). A projective presentation of any
finite B-module is given by a map HG′→HG″ with G′,G″∈add G,
induced by some map G′→G″. Its kernel is HM for the ordinary
kernel M. The H-image of (4) therefore gives global dimension
at most n+1 for B. Since G is a generator-cogenerator, this
proves 6.

Conversely suppose 6, and use a finite generator-cogenerator G
with global dimension of End_A G at most n+1. We can arrange
that A is an actual summand by replacing G by a finite multiple
if necessary. For each M an injective copresentation gives

    0 → HM → HI₀ → HI₁

with the latter two objects projective over B. Thus HM has
projective dimension at most n−1 by dimension shifting. Apply
the exact functor of multiplication by the idempotent for A
to such a resolution. This sends HM to M and finite projectives
to objects in add G, giving a resolution (4), without assuming
that G is cluster tilting. These arguments also hold in the
semisimple case regardless of the convention for representation
dimension.

To see 5 from such resolutions, write ΣU for the cokernel of
an injective envelope. From any exact sequence 0→Z→G′→M→0,
pushing out into the injective envelope I of Z gives

    0 → G′ → M⊕I → ΣZ → 0.

Moreover a short exact sequence 0→U→V→W→0 gives one of the form

    0 → ΣU → ΣV⊕J → ΣW → 0

with J injective, by embedding the original sequence into the
split sequence of the two injective envelopes of its ends
and their sum. The middle embedding is monic by exactness,
and its target contains a copy of the injective envelope of V
as a summand containing V. Thus Σ preserves the extension-layer
construction up to summands. Iterating the pushout along (4)
shows that M is a summand of an n-layer extension with layers
in add G, add ΣG,…,add Σ^{n−1}G in order. This proves 5 and
completes the equivalences.

For self-injective A one can also apply (1) directly to the
stable module category. Approximations descend to the quotient
and positive Ext computes maps into positive shifts there. Thus
if a **periodic** stable object T generates the stable category
in at most n layers allowing all shifts, every R as in the
theorem is finite. Indeed the shifts of T use only finitely
many isomorphism types. There are only finitely many ordinary
indecomposable projectives to restore, and nonprojective
indecomposables retain their isomorphism classes and
indecomposability under passage to the stable category.
In particular, if every finite module has finite stable period
and an n-cluster tilting subcategory exists, its finite type is
equivalent also to stable Rouquier dimension at most n−1.
The reverse implication needed here from finite type to the
dimension bound follows from (4) in the stable category.
