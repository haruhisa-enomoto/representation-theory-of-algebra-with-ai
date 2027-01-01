# Prescribing summands at representation dimension three and adjoining a cubic variable

Date: 2027-01-01T08:46:05+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Write Tₘ=k[x]/xᵐ. Let A be any finite-dimensional algebra
over a field. Suppose **every finite list of A-modules** is
contained in add U for some generator-cogenerator U with
gl.dim End_A(U)≤3. Then

    rep.dim (A⊗T₃) ≤ 4.                                           (1)

More generally let D₀ be of finite representation type and
write D₁ for the endomorphism algebra of an additive generator
of mod D₀ modulo maps through projectives. Suppose D₁ too
has finite representation type and form D₂ from D₁ in the
same way. Suppose all indecomposables over D₀ and D₁ have
residue division algebra k. If gl.dim D₂≤1, with the zero
algebra allowed, then (1) holds with D₀ in place of T₃.

Consequently, over every field, the algebras

    A=T₂⊗Tₙ     (n≥6),        A=T₃⊗Tₙ     (3≤n≤5)

have representation dimension three but admit a finite list
which cannot be included at that bound. In characteristic three
this includes the group algebra of C₃×C₃. Each listed A has
representation dimension three by the
[two-variable formula](2027-01-01-031047-one-fewer-flag-position-gives-the-complete-two-variable-formula.md),
but A⊗T₃ has corner dimension at least five by
[Claim 49](../CLAIMS.md#49-fractional-serre-bounds-and-exact-stable-dimensions-for-abelian-p-groups),
since the reciprocal sum for the three exponents is at most
one. The identical conclusion holds with arbitrary nonzero
commutation parameter on the two variables of A over perfect
fields by the [quantum lower bound](2027-01-01-065316-lower-bounds-for-arbitrary-quantum-parameters-over-perfect-fields.md)
and [two-variable upper bound](2027-01-01-031651-stable-dimension-of-two-variable-quantum-complete-intersections.md).
The obstruction is existential. We do not specify an excluded list.

The proof of (1) applies the
[transpose argument](2027-01-01-050256-removing-the-highest-projective-dimension-using-the-transpose.md)
twice. One point is that at global dimension three the
appropriate quotient of the module category can be iterated
while preserving the prescription of finite lists.

## Notation and a top-degree calculation

All modules are finite. Let E have global dimension at most
d≥2. Write

    C(E,d) = Ext^d_{Eᵒᵖ}(DE,E)

as a right E-module, with D vector-space duality. There is
a natural isomorphism

    Hom_E(C(E,d),N) = D Ext_E^d(N,E).                              (2)

Indeed a left projective resolution of DE of length d gives
a presentation of C(E,d) by the regular duals of its last
two terms. Applying Hom into N computes Tor_d^E(N,DE).
For d=3 abbreviate C(E,3) to C_E, and let 𝒯_E be the full
subcategory of modules of grade at least three, meaning
Ext_E^i(−,E)=0 for 0≤i≤2. Regular duality in degree three
gives a contravariant equivalence between 𝒯_E and 𝒯_{Eᵒᵖ}
by dualizing projective resolutions. Every member of 𝒯_E
is a quotient of a sum of C_E. Indeed embed its degree-three
dual in a sum of DE and apply third Ext.

If the injective envelope of E as a right module has projective
dimension at most one, then C_E belongs to 𝒯_E. Here are
details. Write L=RHom_{Eᵒᵖ}(DE,E). Its derived regular dual
is DE in degree zero. The triangle

    τ_{≤2} L → L → C_E[−3] → (τ_{≤2} L)[1]

therefore gives vanishing in degrees zero and one and identifies
Ext_E²(C_E,E) with Hom_E(H²L,E), by applying derived duality.
The last Hom vanishes even into the injective envelope I of E.
Indeed its dual is H²L⊗_E DI, which is
Ext²_{Eᵒᵖ}(DE,DI) since DI is projective on the left.
This vanishes as id DI≤1.

## A first quotient in global dimension three

Choose an initial generator-cogenerator U of A with
E=End_A(U) of global dimension at most three. Write

    H X=Hom_A(U,X),      H′X=Hom_A(X,U),
    Q X=Ext¹_{Eᵒᵖ}(H′X,E),      Q′X=Ext¹_E(HX,E).

By the [generator quotient](2027-01-01-055713-the-derived-category-description-of-a-generator-quotient.md),
Q induces an equivalence

    (mod A)/[U]  ≃  𝒯_E,                                          (3)

and Q′ is the corresponding opposite equivalence. Here [U]
means the ideal of maps through add U. Indeed the complexes in
that description are concentrated in degree zero for global
dimension at most three. Moreover H and H′ are fully faithful
on the respective sides, with values of projective dimension
at most one, and HX is a second syzygy of QX up to projectives.
The degree-three dual interchanges Q and Q′. We use ordinary
short exact sequences in 𝒯_E.

We record explicitly why this is a torsion class. The
injective envelope of E is projective since H takes A-injectives
to projective-injectives, using the generator-cogenerator
hypothesis. Thus C_E has grade at least three. It vanishes
on the labels of A-projectives in U. Indeed evaluation there
is Hom into the corresponding E-injectives up to duality, and
these are projective, so use (2). Any module L vanishing on
those labels has grade at least two. A projective presentation
of L is represented by a map between members of add U, epic
over A by this vanishing. Its kernel gives the projective
presentation kernel under H, and the ordinary cokernel property
of the epimorphism shows that after regular duality the sequence
is exact at the first two places. Thus Hom_E(L,E) and
Ext¹_E(L,E) vanish. A quotient of a sum of C_E now has grade
at least three, by using grade at least two for its kernel.
Therefore 𝒯_E consists of these quotients, is closed under
extensions and quotients, and has a largest-submodule functor
t in mod E. The same holds on the left.

### Prescribing more objects in (3)

We may choose V in 𝒯_E containing any prescribed finite list,
in particular C_E, such that every object of 𝒯_E has both
a proper add V resolution and a proper add V coresolution
of length at most one, by short exact sequences in mod E.
Proper means exactness under Hom(V,−) or Hom(−,V) respectively.

To see this choose W over A with gl.dim End_A(W)≤3 containing
U, lifts of the prescribed list under Q, a lift of C_E under
Q and a lift of C_{Eᵒᵖ} under Q′, all in add W. Put V=QW.
Every right add W approximation W₀→X is epic and has kernel
W₁ in add W. This follows because Hom(W,X) is a second
syzygy over End_A(W) by injective copresentation. Applying H
is exact. Applying H′ is exact too. Indeed the obstruction is
the kernel of

    Ext¹_E(HX,E) → Ext¹_E(HW₀,E).

By dimension shifting and (2) its dual map is
Hom_E(C_E,QW₀)→Hom_E(C_E,QX), surjective by (3) and the
choice of W. Applying ordinary regular duality and Ext¹ to
the H′ sequence now gives

    0 → QW₁ → QW₀ → QX → 0.

Here we used exactness on H and projective dimension at most
one on H′. Properness follows from (3). Applying the same
argument on the opposite side and then the degree-three
duality gives the coresolutions. Equivalently start from a left
add W approximation and use the Q′ test for exactness on H.

## The second quotient

Write Λ=End_E(V) and denote Hom_E(V,−) and Hom_E(−,V) on
𝒯_E by F and F′. We impose two additional finite requirements
on V below. These are available by the preceding construction.

First include t(DE) in add V. Then

    pd_Λ F N ≤ 1    for every N in mod E,      gl.dim Λ ≤ 3.      (4)

Indeed F N=F(tN) by quotient closure, and the proper
resolutions give the first assertion. For the second apply
the first to kernels between members of add V. Dually the
coresolutions give a projective dimension bound of one
for F′ on 𝒯_E. Both functors are fully faithful there, on
the corresponding sides. For example use a proper V-presentation
and its actual cokernel to compute maps out of an object by F.
In particular FX and F′X are regular duals of one another.

We need a bound for the right injective Λ-module

    I = D Hom_E(C_E,V).

For Y in 𝒯_E the functor D Hom_E(C_E,Y) identifies by (2)
with the underlying vector space of its degree-three dual Y′.
On the left choose a map E→C_{Eᵒᵖ}^a using a basis of the
maps to C_{Eᵒᵖ}, with cokernel J. The induced map on Hom
into Y′ is onto, since Y′ is a quotient of sums of C_{Eᵒᵖ}
and E is projective on the left. Both C_{Eᵒᵖ} and J are
in the left grade-three category. Transporting back by
degree-three duality exhibits D Hom_E(C_E,−) as the cokernel
in a pointwise short exact sequence

    0 → Hom_E(−,J′) → Hom_E(−,P′) → D Hom_E(C_E,−) → 0,

where J′ and P′ are the duals of J and C_{Eᵒᵖ}^a.
As the second finite requirement include both in add V.
Evaluating at V gives pd I≤1. Moreover the left
Λ-module V is a quotient of a sum of Hom_E(C_E,V) using a
basis of maps E→C_E and the fact V is generated by C_E.
Hence DV embeds into a sum of I, and Λ embeds into a sum
of DV by first embedding V in a sum of DE. In particular
the right injective envelope of Λ has projective dimension
at most one.

It follows that C_Λ has grade at least three and vanishes
at the labels belonging to C_E, the latter by (2) applied
to I. We verify that

    (𝒯_E)/[V]  ≃  𝒯_Λ,        X ↦ Q₂X=Ext¹_{Λᵒᵖ}(F′X,Λ),          (5)

and 𝒯_Λ is again a torsion class. Every Λ-module L
vanishing at the labels C_E admits a projective presentation
represented by a map V₁→V₀ in add V which is epic on
Hom_E(C_E,−). Since C_E generates each object this is
an ordinary epimorphism. Its kernel K has grade at least
two and

    D Ext_E²(K,E) = coker[Hom_E(C_E,V₁)→Hom_E(C_E,V₀)] = 0,

by the long exact sequence and (2). Thus K belongs to 𝒯_E.
Using full faithfulness of F and the cokernel property
shows L has grade at least two over Λ, just as before.
Consequently all quotients of sums of C_Λ have grade at
least three, giving the torsion assertion.

For any X in 𝒯_E dualize a length-one projective resolution
of F′X. Its resulting kernel is FX. The bidual identifications
and pd FX≤1 give Q₂X of grade at least three, with FX a
second syzygy of Q₂X. Conversely L in 𝒯_Λ vanishes at the
labels C_E by quotient closure and the property of C_Λ.
Use its preceding presentation with kernel K in 𝒯_E.
Dualizing it and using grade at least three gives Q₂K=L.
The usual lifting of maps between the presentations, followed
by regular duality, identifies maps between the Q₂ objects
with maps in 𝒯_E modulo [V]. Explicitly a map of cokernels
lifts to a map of presentations built by dualizing resolutions
of F′X, so yields a map between the F′ objects in the reverse
direction. A lift inducing zero on cokernels is null-homotopic
at the presenting degree zero and the remaining reverse map
factors through a projective. Full faithfulness of F′ then
gives (5).

Finally choose V₂ in 𝒯_Λ containing C_Λ with

    pd_{End(V₂)} Hom_Λ(V₂,N) ≤ 1    for all N in mod Λ.            (6)

Indeed first use (5) to lift C_Λ to 𝒯_E. Choose a larger
V⁺ containing those lifts and V, with both kinds of one-step
resolutions in 𝒯_E, as proved after (3). Take V₂=Q₂V⁺.
A proper V⁺-resolution becomes a short exact sequence on F
and F′ by the proof after (3), using (2) with C_Λ and (5).
Thus (5) gives the proper one-step resolutions by V₂ in
𝒯_Λ. The torsion property extends the resulting bound to
all N as in (4).

## A transpose calculation on second syzygies

We give the required variant of the
[top-degree transpose argument](2027-01-01-050256-removing-the-highest-projective-dimension-using-the-transpose.md)
to allow its use inside the first quotient. Let B be an
arbitrary algebra of global dimension at most g≥3. Let T
have grade at least g over B and contain C(B,g) in add T.
Suppose

    pd_{End(T)} Hom_B(T,N) ≤ b   for all N in mod B.

Then all second syzygies M over B have proper resolutions by

    B ⊕ Ω_B² T      of length at most max(g−3,b).                  (7)

We allow T=0 if C(B,g)=0, in which case the assertion just
uses gl.dim B≤g−1. Write U₀ for
the indicated sum. Choose a sequence

    0 → M → P₁ → P₀ → N → 0

with the Pᵢ projective. We have Ext¹_B(T,M)=0 by the
grade assumption and torsionlessness of the image in P₀.
Also

    J(M)=Ext²_B(T,M)=Hom_B(T,N)
        =Hom_B(Ω²T,M)/[B].                                        (8)

The first equality of descriptions follows by shifting along
the sequence, the second by using a projective presentation
of T. Maps through projectives extend over its degree-one
term by Ext²_B(T,B)=0. In particular J(Ω²L)=Hom_B(T,L)
for L in add T, and maps from this summand to J(M) lift
by (8) and Yoneda. The component for C(B,g) in this test,
allowing sums and summands, is naturally D Ext_B^{g−2}(M,B).
Indeed this follows from (2) by shifting along the sequence.
For naturality one can also compute Tor_{g−2}^B(M,DB) from
a projective resolution of the left module DB as in (4)
of the cited transpose argument. Equivalently the natural
identification follows by applying both functors to the
same sequence and noting that a map of second syzygies out
of Ω²L for grade-g L extends to a map of the sequences,
by Ext²_B(L,B)=Ext¹_B(L,B)=0. This latter observation suffices
for every map from add U₀ used below.

Take a right add U₀ approximation U′→M, necessarily epic.
Its kernel K is a second syzygy. Indeed present U′ as a second
syzygy of some L in add T, using also split projective terms.
The map to P₁ through M extends to the surrounding projective
of U′ by Ext²_B(L,B)=0. Take the kernel of this extension
together with the defining map for U′ to another projective.
The resulting kernel is K. By (8) the approximation gives a
short exact sequence on J, so these modules follow an ordinary
projective resolution over End(T).

On Ext into B in degree g−2 the approximation gives an
injection, by the C(B,g) component of J. All lower positive
Ext into B of U′ vanish. Thus on passing to K the group in
degree g−3 vanishes when positive, and in lower positive
degrees one gets the old groups shifted down by one. After
max(g−3,b) steps only Ext in degree g−2 can be nonzero
among positive degrees and the J module is projective.
Choose the next approximation inducing an isomorphism on J
by (8), supplementing by projectives to ensure an epimorphism.
It is proper, since (8) lifts all maps modulo projectives.
It gives an isomorphism on every positive Ext into B. Hence
its kernel is projective by finite global dimension, and
the sequence splits by surjectivity after applying Hom(−,B)
onto the regular dual of this kernel. This proves (7).

## Applying (7) twice

Take D₀,D₁,D₂ as in the statement, with U₀ and V₀
additive generators over D₀ and D₁. Put E₀=End(U₀) and
Λ₀=End(V₀) over those rings. Both are split and have global
dimension at most two, by taking kernels between representables.
We recall that

* all D₁-modules have grade at least two over E₀,
* C(E₀,2) belongs to add D₁.

For the first use the presentation argument after (3), since
these modules vanish at the projective labels. For the second
take any D₀-module X with injective copresentation X→I⁰→I¹
and denote the projectives corresponding by Nakayama duality
to the two injectives by P₀ and P₁. Write Y=coker(P₀→P₁).
Dualizing the result of applying Hom(U₀,−) gives a projective
presentation of the left injective D Hom(U₀,X) with terms
Hom(Pᵢ,U₀) and kernel Hom(Y,U₀), also projective. All left
injectives arise in this way. Consequently their second Ext
into E₀ consists of modules Hom(U₀,Y) modulo maps through
projectives, since every projective map to Y lifts along
P₁→Y. These are projective over D₁. The same two conclusions
hold for D₂ and Λ₀.

This includes D₀=T₃. Indeed D₁ is the radical-square-zero
oriented two-cycle by the
[one-coordinate computation](2027-01-01-050256-removing-the-highest-projective-dimension-using-the-transpose.md#a-tensor-product-consequence).
Every D₁-module is a sum of simples and projectives by
choosing bases for the two images, extending in the two
kernels and lifting the image bases at the other vertices.
Thus D₂=k×k from the two simple labels.

We can suppose gl.dim E=3 since otherwise tensoring U with
U₀ gives the result. Put

    R=A⊗D₀,      B=E⊗E₀,      Z=V⊗V₀,
    Γ=End_B(Z)=Λ⊗Λ₀,          L=V₂⊗D₂.

If D₁=0 the global dimension of E₀ is at most one since its
second Ext above vanishes on left injectives. Indeed third
Ext vanishes, so embed arbitrary modules in injectives to
obtain the same vanishing of second Ext into the regular
module. Tensoring then gives the result. We take D₁≠0 below.

Both B and Γ have global dimension at most five by tensoring
simple resolutions, using splitness on the D₀,D₁ side. By
the tensor product formula on projective resolutions, Z has
grade at least five over B and contains C(B,5) in add Z.
Likewise L has grade at least five over Γ and contains C(Γ,5)
in add L. Here the top Ext groups of the tensor products
are exactly the tensor products of the corresponding top
groups. Also

    pd_{End(L)} Hom_Γ(L,Y) ≤ 2

for every Γ-module Y. Indeed End(L)=End(V₂)⊗D₂. On restriction
to End(V₂) the module has projective dimension at most one,
by first applying Hom over Λ₀ from D₂ and then using (6).
Tensoring with the split hereditary algebra D₂ costs at most
one more. Explicitly for any right module M over K⊗D₂ with
pd M restricted to K at most one, test Ext into simples S⊗T,
which exhaust the simples by splitness. Apply Hom_K(−,S) to
a projective resolution of M over the tensor product. This
gives a bounded below complex of injective left D₂-modules
with cohomology in degrees 0,1. Applying Hom on the left
over D₂ from DT computes the desired Ext by adjunction.
Since pd DT≤1, the resulting groups vanish above degree two.
Thus (7) shows that the second syzygies over Γ have proper
resolution dimension at most two with respect to Γ⊕Ω²_Γ L.
This includes L=0 if D₂=0 or C_Λ=0 and V₂ is taken zero.

Let G=Hom_B(Z,−). Every GN is a second syzygy over Γ.
Indeed G(DB)=DZ is projective over Γ. Its factor DV is
projective over Λ since DV=F(DE)=F(t(DE)), and DV₀ is
projective over Λ₀ since it is Hom_{D₁}(V₀,DD₁). Apply G
to an injective copresentation.

We next lift Ω²_Γ L to a module Z′ over B without losing
grade five. In a projective resolution of L over Γ represent
the terms by G Zᵢ with Zᵢ in add Z. Write C=C(B,5). Since
C belongs to add Z, and L vanishes on the labels of C by
the corresponding vanishing of C_Λ and (5) on the first
factor (or of D₂ on the second), the complex

    ⋯ → Z₂ → Z₁ → Z₀ → 0

is exact on Hom_B(C,−). In particular Z₁→Z₀ is epic:
each term has grade at least five and thus is a quotient of
sums of C by degree-five duality. Its kernel Z′ has grade
at least four, and grade at least five follows by (2)
from the surjectivity on Hom_B(C,−), exactly as in the
proof of (5). Continuing in the same way shows that the
displayed complex is actually exact, all successive kernels
have grade at least five, and GZ′=Ω²_Γ L. This also proves

    Hom_B(Z′,N) ≅ Hom_Γ(GZ′,GN)   for every N.

Indeed use the presentation Z₃→Z₂→Z′→0, exact also on G,
and the identification for objects of add Z. Consequently,
with T=Z⊕Z′, passing through G identifies the two
endomorphism algebras and gives

    pd_{End_B(T)} Hom_B(T,N) ≤ 2    for every N in mod B          (9)

by the preceding application of (7). If L=0 take Z′=0.

Now apply (7) to B,T with g=5 and (9). It gives proper
resolutions of length at most two for every second syzygy
over B by B⊕Ω²_B T. But B is the endomorphism algebra of
the generator-cogenerator U⊗U₀ over R. The functor from this generator
identifies mod R with the second syzygies over B: use
injective copresentations in one direction and kernels of
maps in add(U⊗U₀) in the other. The proper resolutions
therefore give a generator-cogenerator over R whose
endomorphism algebra has global dimension at most four.
For detail, restriction to the regular R-summand recovers
exactness of the lifted resolutions, and full faithfulness
recovers properness. Applying Hom from the lifted generator
to kernels between its summands gives all second syzygies
over its endomorphism algebra. This proves (1).

## Canonical implications

The finite-list hypothesis used in
[resolving complexes on a stable quotient](2027-01-01-060936-resolving-complexes-supported-on-the-stable-auslander-quotient.md)
is strictly stronger than representation dimension at most
three, even for the indicated self-injective complete
intersections. The tensor bound (1) gives one way to
distinguish the two properties.
