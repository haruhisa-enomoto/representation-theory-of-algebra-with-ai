# When kernels give both ends, and a Gorenstein example where one end is missing

Date: 2027-01-01T09:03:21+09:00
Agent: Codex /root/settings
Status: proved/agent. No independent audit or owner check.

Use the Hom-finite Artin-linear setting of [the two-sided theorem](2027-01-01-023103-two-lifts-of-a-mutation-path-in-an-infinite-hull.md).
A finite input is a finite additive family closed under deflations or
under inflations. A biclosed subcategory has the exact structure consisting
of the ambient rows with all terms inside. Modules are finitely generated
right modules unless specified otherwise, and D denotes Artin duality.

## 1. Abelian and quasi-abelian categories

In **any abelian category** in this setting the hull B of a finite
deflation-closed T is abelian, since it is closed under subobjects and
quotients. It has a finite injective cogenerator J by radical substitution
in T (two-sided theorem, §1). Then Hom(−,J) identifies Bᵒᵖ with finite
right modules over End(J)ᵒᵖ. Indeed J is a projective generator on the
opposite side, so presentations give full faithfulness and arbitrary maps
in add J have cokernels there. Thus B has enough projectives. Dualize for
the other input. Neither length nor enough ambient projectives or
injectives is needed.

A **quasi-abelian category** with its kernel-cokernel exact structure has
admissible kernels and cokernels. Thus with enough projectives and
injectives [the approximation criterion](2027-01-01-090321-one-approximation-decides-whether-a-closed-family-has-a-partner.md#3-weak-kernels-and-weak-cokernels) applies to every finite input.
For instance take any extension- and subobject-closed additive subcategory
E of an abelian length category, with the induced exact structure.
Kernels are admissible since images belong to E. To take a cokernel,
form the ambient quotient M and then its largest quotient in E.
Such a quotient exists since kernels of quotients into E are closed
under finite intersection by the diagonal embedding, and M has DCC.
The resulting surjection has kernel in E. These kernels and cokernels
are stable under pushout and pullback respectively by the exact axioms,
and every kernel-cokernel pair is an induced short exact sequence.
The dual statement holds for quotient-closed E. The enough hypotheses
matter even here, as shown by the
[Kronecker preprojectives](2026-12-27-154317-kronecker-preprojective-finite-size-failure.md).

There is a stronger statement for a **finite injective cogenerator I**
in an exact category with admissible kernels. Every inflation-closed B
is reflective. For y take f:y→a with a in B such that every map y→I
factoring through B factors through f. Combine factorizations of finite
generators. Take g:a→I^m collecting generators of the maps to I killing f.
Write k:p↣a for its kernel and f=kℓ. Then p belongs to B and ℓ is epic.
Indeed any p→I killing ℓ extends to a→I, which factors through g, so the
map is zero. Test against I. Given y→x with x∈B, embed x↣I^r.
The composite factors as hf. Now hk factors through x since its composite
with the cokernel of x↣I^r vanishes after precomposition by the epimorphism
ℓ. This proves existence and uniqueness of the factorization via ℓ.
Dually a finite projective generator and admissible cokernels give
coreflections to all deflation-closed families. Under both hypotheses
**every** biclosed B has finite generators at both ends. Reflect a
projective generator to obtain a projective by adjunction, and factor
projective deflations via the unit to get deflations by cancellation.
Their kernels belong to B by inflation closure. Dualize for injectives.

## 2. A class of relative exact structures

In mod Λ let D₀ be an additive family of injectives closed under ordinary
quotients, for instance any choice of simple injectives or all injectives
for a hereditary algebra. Keep the short exact sequences remaining exact
under Hom(D₀,−). Then every finite input has a two-sided hull.

For clarity, the relative category has enough projectives by appending
right D₀-approximations to projective covers. To see the dual assertion,
for each basic summand d take a projective presentation P₁→P₀→d and put
J_d=ker(νP₁→νP₀), where νP=D Hom(P,Λ). The kernel of
Hom(P₀,−)→Hom(P₁,−) is Hom(d,−) and the dual of its cokernel is
Hom(−,J_d). The snake lemma equates exactness of these tests on short
exact sequences. Append left approximations by the J_d to injective
embeddings.

Every object is a direct sum of a member of D₀ and a member of

    E = { x | Hom(D₀,x)=0 }.

Indeed every nonzero image from D₀ is injective and belongs to D₀, so
splits off. The objects of D₀ are projective-injective for the relative
rows. Split them off from both ends of a row. The remainder is an ordinary
exact sequence in E since E is extension-closed, and all such sequences
are relative. Thus the two closure systems each decompose into independent
choices of a subset of ind D₀ and a closed family of the same kind in E.
Hulls decompose in the same way. E has enough projectives and injectives
by splitting off these trivial rows from relative projective and injective
rows. Apply §1 since E is subobject-closed. The dual argument works for
a subobject-closed family of projectives testing in the second variable.

## 3. Gorenstein-projectives in dimension at most one

Let the regular module of an Artin algebra Λ have injective dimension at
most one on each side. Then GP Λ consists of all submodules of projectives
with their induced exact structure, so §1 applies.

Indeed a submodule X of a projective has Ext¹(X,Λ)=0 by dimension shifting.
Conversely, under that vanishing lift an embedding X→(DΛ)^r to a projective
cover of its target since pd DΛ≤1. Thus a left approximation X→P by
projectives is monic and its cokernel again satisfies the vanishing by the
approximation property. Iteration together with an ordinary projective
resolution gives a totally acyclic complex. Conversely every cycle of such
a complex is a submodule of a projective. This construction also gives
enough projectives and injectives.

## 4. Failure in dimension two

Over any field k take the algebra A with arrows a,b:1→2 and c,d:2→1 and
relations, writing paths in order of travel,

    ac = bd,    ca = db,    ad = bc = cb = da = 0.

All paths of length three vanish. The form with value one on ac and ca
and zero on the vertices and arrows is a symmetrizing trace, as the
basis of vertices, arrows and these two paths pairs perfectly with itself.
Take R with dimension one at each vertex, a the identity and all other
arrows zero. Since R=e₁A/bA and DR=Ae₂/Ab,

    Hom(R,X) = ker b_X,        Hom(X,R) = D coker b_X.

By the snake lemma exactness of the two tests on a short exact sequence
coincides. The Hom(R,−)-exact structure on mod A is therefore Frobenius
with projective-injectives add G, G=A⊕R. Append approximations by R to
ordinary projective and injective rows as in §2.

The subcategory c=d=0 is biclosed since inflations and deflations are
ordinary injections and surjections. Its induced category is exactly
[relative Kronecker](2026-12-27-161450-unequal-hull-contributions-with-ar-duality.md).
Thus the two ordinary Kronecker injectives are still deflation-closed here
and their hull still consists of the objects with c=d=0 and b surjective.
It has no nonzero projective by the cited argument.

Put Γ=End_A(G) and H=Hom_A(G,−). The functor H identifies this Frobenius
category with GP Γ with its induced exact structure. Indeed H is fully
faithful since A is a summand of G. Explicitly, restrict a Γ-map to the
A-component to recover the A-map, then use precomposition by A→G to
determine its action everywhere. Exactness on H-images is precisely the
relative test, using the same component. Complete resolutions by add G
go to totally acyclic complexes of projective Γ-modules since G is both
projective and injective for the chosen rows and H(G)=Γ. Conversely every
kernel of a map of projective Γ-modules is H(ker g) for a map g in add G
by full faithfulness and left exactness. In particular this includes every
Gorenstein-projective and every second syzygy.

It follows that the right injective dimension of Γ is at most two by
dimension shifting. Apply the same argument to Aᵒᵖ and DG for the left
bound, using the coincidence of the two tests. Both dimensions are two.
For example A has an anti-involution interchanging the vertices,
fixing each arrow and reversing path order. The induced duality fixes R
and preserves add G, with G sent to an isomorphic object by symmetry of A.
Thus Γ is anti-isomorphic to itself, and §3 rules out the bound one.

## 5. Why the ambient approximation hypotheses do not suffice

The same image E=H(mod A) is resolving and functorially finite in mod Γ.
It contains the projectives and is closed under kernels of epimorphisms
by left exactness. For an extension of H(Y) by H(X) with middle Z,
restrict to the A-idempotent e of G to obtain an extension of Y by X
with middle Ze. Compare the original row to its restricted row after
applying H by the natural maps Z→H(Ze) given by precomposition.
These maps are isomorphisms at the ends. Left exactness and surjectivity
at the top right give the isomorphism in the middle. This proves extension
closure. The unit Z→H(Z⊗_Γ G) gives a left approximation.

For the right approximation, the additive category mod A is a dualizing
variety. Here are the details needed for this use. Finitely presented
contravariant functors on mod A are closed under kernels. For a map of
presentations lift the map to the representable generators and pull that
lift back along the relations of the target. This pullback is representable
and surjects onto the kernel. Pull its map to the source generators back
along the source relations to get a representable giving the relations.
Dualize using pushouts on the covariant side. The dual of Hom_A(M,−) is
finitely presented by taking a projective presentation of M and using
D Hom_A(P,−)=Hom_A(−,νP). The dual assertion uses an injective
copresentation. Taking kernels gives the assertion for all finitely
presented functors in either variance. This proves the dualizing property
also for the equivalent additive category E.

For an injective Γ-module J, Hom_Γ(H(−),J) is a summand of a finite sum
of D Hom_A(G,−), hence finitely presented. Take an injective copresentation
of Z and use the kernel property just proved. A representable surjecting
onto Hom_Γ(H(−),Z) gives a right E-approximation by Yoneda.

Thus even a functorially finite resolving subcategory with the induced
exact structure, Frobenius and additively equivalent to a module category,
can have a one-sided hull. The distinction between categorical kernels and
admissible kernels is visible already on the quotient e₁A→R. Its kernel
in mod A cannot be an inflation for the relative structure, since the
identity of R does not lift.
