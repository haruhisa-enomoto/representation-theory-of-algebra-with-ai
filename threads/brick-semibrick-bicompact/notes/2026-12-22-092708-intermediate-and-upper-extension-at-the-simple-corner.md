# Intermediate and upper extension at the simple corner

Date: 2026-12-22T09:27:08+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over any field, with
I=[u,s] a maximal interval avoiding functorially finite classes,
W=s∩u^⊥ in mod A. Use the [ring epimorphism](2026-12-22-091138-one-infinite-brick-determines-a-ring-epimorphism-and-two-semibricks.md)
A→F=F_u with least nonzero ideal K=FeF and [simple corner](2026-12-22-091532-a-simple-corner-and-regular-modules-for-every-infinite-semibrick.md)
R=eFe for 0≠e=e²∈K. Write

    J(X) = im(Fe⊗_R X → Hom_R(eF,X)),        C(X)=Hom_R(eF,X)

for left R-modules X. Use the left F-action by precomposition
with right multiplication in the Hom term. For u⊆t⊆s write
τ_t for the torsion radical of Gen t. Unless indicated,
perpendiculars against t,u,s,W in large module categories
refer to vanishing of maps from finite modules.

## From one simple ring to the entire family

For an arbitrary simple left R-module X, the corresponding
infinite almost torsion bricks at the various pairs are

    G_u(X) = J(X),                 G_s(X) = C(X),
    G_t(X) / J(X) = τ_t (C(X)/J(X)).                           (1)

In particular deciding whether one brick is unchanged from
u to s asks exactly for surjectivity of the natural map

    Fe⊗_R X → Hom_R(eF,X).

The same formulas give the **whole hereditary categories**
B_s(t) with X ranging over all regular R-modules, meaning
modules all of whose submodules are pure. In particular
C(−) on regular modules preserves their short exact
sequences, giving pure exact sequences of A-modules, and
commutes there with filtered colimits. These assertions
do not require eF to be projective or finitely presented
over R.

On [pointed finite modules](2026-12-22-023544-uniform-detection-and-algebras-of-operators-on-infinite-semibricks.md)
there are identifications, natural in finite V,

    P_s(V) = C(eP_u(V)),          F_s = End_R(eF)ᵒᵖ,           (2)
    P_t(V) / P_u(V) = τ_t (C(eP_u(V))/P_u(V)).

The ring identification extends F acting by right
multiplication. In particular **eF_t=eF** for all t and
F_t is obtained inside (2) using only the torsion radical
on the quotient by F.

## The larger class determined by the small heart

Use the family Σ of infinite simple shifts at u in the
large heart H_u. Identify its [subobject, product and
filtered-colimit closure](2026-12-22-084907-countably-generated-subobjects-of-products-modulo-the-socle.md) with a class 𝒟 of
ordinary modules by removing the shift. It is contained
in F-Mod by the ring theorem. For Λ=F or R write 𝒟_Λ
for modules Y satisfying

    every map M→Y kills sing M for every finitely
    presented left Λ-module M.                               (3)

Here sing means the submodule of elements with essential
left annihilator. Then

    𝒟 = 𝒟_F = {Y∈F-Mod : Ann_Y K=0, eY∈𝒟_R},                   (4)

where Ann_Y K={y:Ky=0}. The class 𝒟_R is itself the
submodule, product and filtered-colimit closure of any
one simple R-module. Every eY=X in (4) gives inclusions

    J(X) = KY ⊆ Y ⊆ C(X).

Conversely **every** F-submodule between these ends belongs
to 𝒟 and has e-part X. The same assertions hold on the
opposite side at the opposite interval. For any Y in (4)
the upper extension by Ind W is C(eY). In particular

    Hom_A(V,C(eY)/Y) ≅ Ext¹_A(V,Y)             (V∈Ind W),     (5)
    Hom_A(Ind W,C(eY))=0=Ext¹_A(Ind W,C(eY)).

The class of possible intermediate modules with e-part X
amounts to the F/K-submodules of C(X)/J(X).

## The finite tests and the upper extension

For either Λ the [singularity theorem](2026-12-22-092157-the-two-kernels-of-a-finite-presentation-over-an-operator-algebra.md)
identifies (3) with all precomposition vanishings on
finitely presented modules holding at one infinite simple,
or at Λ. All simple R-modules are infinite since R is
simple of infinite dimension. For F we may test equally
at E_l(F), its left regular injective envelope, by the
same proof. Each such class is the smallest one containing
the test module and closed under submodules, products and
filtered colimits. Indeed for a map M→Y as in (3),
the quotient M/sing M embeds in a product of copies of
the test module. Alternatively embed Y in an ultraproduct
of products of copies of that module as follows. Write
Y as a filtered colimit of finite presentations. For any
finite list of elements, relations between them and required
nonzero elements of the list, realize the relations at a
common stage. The required nonzero elements are still
nonzero modulo sing at that stage by (3). Take a product
of test modules separating them there. Now use an
ultrafilter on the finite lists containing all tails, with
zero for absent elements. This gives a monomorphism. The
ultraproduct is a filtered colimit of products, and the
tests are preserved by all three operations. For F these
are exactly the heart operations on shifts by the ring
theorem, proving the first equality in (4).

In particular every Y∈𝒟 embeds into a member Z of the
[least category ℳ](2026-12-22-092325-the-canonical-superdecomposable-as-an-ordinary-injective-envelope.md) by using E_l(F).
Conversely ℳ⊆𝒟 by definability of (3) and minimality,
or by the same tests on E_l(F). Every such Z satisfies

    Hom_A(W,Z)=0=Ext¹_A(W,Z).

Indeed this holds for one of the simultaneous infinite
bricks by [the endpoint extensions](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md)
and passes to its definable closure since W consists of
finite modules. Then use ℳ inside that closure. Vanishing
passes to sources in Ind W by the unique glueing of
splittings in [the universal extension argument](2026-12-22-021703-pure-transport-and-universal-extensions-by-a-wide-subcategory.md).

Inside Z take U to be the preimage of the largest submodule
annihilated by K in Z/Y. This is precisely the largest Ind W
submodule there. Indeed every finite W-submodule is F-stable
and hence killed by K, while modules killed by K are unions
of finite modules in W. Thus U/Y∈Ind W and Hom_A(W,Z/U)=0.
For the latter assertion a finite image from W lies in W
by the u-free and s-torsion tests, and no further K-annihilated
submodule is possible since K²=K. Consequently U has the
two vanishings in (5) by the long exact sequence. The boundary
gives (5) with U in place of C(eY).

To see U=C(eY), the adjunction unit U→C(eU) is monic
since U has no submodule killed by K. Its cokernel is
killed by K, hence belongs to Ind W. The extension therefore
splits over A, and the cokernel is zero since C(eU) has
no submodule killed by K. Use eU=eY. All identifications
are canonical by the unit.

This also gives the second equality in (4). Applying e
preserves all three closure operations and sends F to
a submodule of a finite power of R by the [finite generator
argument](2026-12-22-092157-the-two-kernels-of-a-finite-presentation-over-an-operator-algebra.md). Conversely J sends R to Fe,
preserves monomorphisms, products and filtered colimits
and hence sends 𝒟_R to 𝒟. Apply the preceding construction
to J(X) to get C(X)∈𝒟 for X∈𝒟_R. For an arbitrary Y on
the right in (4), its adjunction unit embeds it into
C(eY), and the image of the tensor map is exactly KY.
The assertions on intermediate submodules follow since
e kills the quotient C(X)/J(X).

## Transport and multiplication

By the corner theorem, G_u(X)=J(X) for regular X. This
lies in 𝒟 by [uniform detection](2026-12-22-023544-uniform-detection-and-algebras-of-operators-on-infinite-semibricks.md).
By (5) the upper extension is precisely the extension
of the pure transport theorem. At t use the radical from
s in that theorem. On dividing by G_u the result is the
displayed τ_t. Indeed the radical there is generated by
the finite class {}^⊥(W∩t^⊥). In Ind W its trace is
exactly τ_t by the ordinary t-decomposition on finite
W-submodules. The radical contains G_u since the class
contains {}^⊥W and G_u is generated by it. For taking
the quotient here, the preimage of the τ_t term is already
in the radical class by extension closure. This gives (1)
and all the assertions about exactness and filtered
colimits by pure transport.

Finally P_u(V) embeds in a product of infinite simples,
so (5) applies. The universal extension characterization
of P_s(V) and the radical formula in the pointed module
theorem give (2) additively. At V=A the resulting F-action
on F_s is the one by inclusion by full faithfulness, using
the given inclusion F⊆F_s and its ordinary A-action.
The unit sends z∈F_s to the map w↦wz on eF=eF_s.
Composition therefore gives precisely the asserted opposite
endomorphism ring, with its algebra structure over A.
