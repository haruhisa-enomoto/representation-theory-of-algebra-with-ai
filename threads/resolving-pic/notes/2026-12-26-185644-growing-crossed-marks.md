# A twisted construction with growing multiplicities and an exact functor

Date: 2026-12-26T18:56:44+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Over
any field there is a split algebra A of dimension 191 with five
simples, Cartan determinant 16, and two Hom-orthogonal scalar
bricks with the same vector, all their positive mutual extensions
zero. A larger example retains the vanishing in arbitrary deformations
over complete discrete valuation rings. Either example would refute
resolving PIC **if** both bricks belonged to the core of one complete
hereditary pair. For the scalar corner joint membership is
[excluded](2026-12-26-185644-exclusion-for-the-scalar-growing-algebra.md).
For the larger corner it remains open.

The [twisted construction](../../self-orthogonal-pathologies/notes/2026-12-05-030336-a-three-simple-self-orthogonal-semibrick-in-every-characteristic.md)
uses a fixed spherical label. We replace that condition by a
multiplicity matrix with row sums three. We use finite left modules.

## The labels before twisting

Use disjoint Kronecker algebras H_a on three arrows x,y,z and H_b
on two arrows x,y. In each case the arrows go from vertex 0 to
vertex 1. Use labels R₁,R₂ over H_a and S₁,S₂ over H_b, each of
dimension (1,1), with the two coordinate choices (x,y)=(1,0),(0,1)
respectively and z=0 where applicable. In each list the Homs are
scalar on the diagonal and zero off it. The matrices of first
extensions are respectively

    D = [[2,1],[1,2]],                 I₂,

by the ordinary pencil resolution or Euler form. Put

    H = H_a × H_b,         T = ⊕ᵢ Sᵢ ⊗ₖ Dₖ Rᵢ,        B = H ⋉ T

with Dₖ denoting k-linear duality. Thus T connects the two blocks
in just one direction. Let Xᵢ have components Rᵢ,Sᵢ with the i-th
crossing acting by evaluation. Then

    dim Hom_B(Xᵢ,Xⱼ)=δᵢⱼ,            dim Ext³_B(Xᵢ,Xⱼ)=Dᵢⱼ,

and all other positive extensions vanish.

Indeed the relative diagonal sequence computes derived Hom as the
fiber of

    RHom(Rᵢ,Rⱼ) ⊕ RHom(Sᵢ,Sⱼ)
       → ⊕ₗ RHom(Rᵢ,Rₗ) ⊗ₖ RHom(Sₗ,Sⱼ),

where the Homs are over the respective Kronecker algebras. The
degree-zero map is the difference to the common scalar component
if i=j. In degree one the two terms map isomorphically onto the
two parts by the evaluations. The remaining degree-two term is

    Ext¹(Rᵢ,Rⱼ) ⊗ₖ Ext¹(Sⱼ,Sⱼ),

which produces the asserted third extension. The diagonal argument
is the one in the [folded calculation](../../self-orthogonal-pathologies/notes/2026-12-05-014734-small-algebras-with-self-orthogonal-semibricks.md#three-simples-by-folding-the-two-pencils),
here with disjoint blocks and hence zero derived square of T.

## Exact functors on the two blocks

On each block define a functor F, distinguished by subscripts a,b
when needed. Triple the spaces at both vertices and use the matrices

    F(x) = [[x,y,0],     F(y) = [[0,0,0],
            [0,x,0],             [0,0,y],
            [0,0,0]],            [y,0,x]].

Set F(z)=0 where applicable and triple the maps on morphisms.
Both functors are exact. The images of the labels are direct sums
of the same list with multiplicity matrix D. At the first input
label the source-to-target matches of the three basis vectors are
(1,1),(2,2),(3,3), carrying labels 1,1,2. At the second label the
matches are (2,1),(3,2),(1,3), carrying labels 1,2,2.

F_b induces zero on all first extensions between the Sᵢ. It suffices
to test the nonsplit self-extension at each point, represented by
turning on the other arrow to first order. At the first point the
variation in F(y) has entries (2,3),(3,1) in row-column order and
therefore no component between the two copies of S₁. The variation
in F(x) at (1,2) has no component on S₂. At the second point the
variation in F(x) has entries (1,1),(2,2) and therefore no component
from columns 1,3 to rows 3,2 occupied by S₂. The variation in F(y)
at (3,3) has no component from column 2 to row 1. All off-label
components are split by Ext¹=0. This proves the assertion in every
characteristic.

Write P=P_a ⊕ P_b for the ordinary H-bimodule representing these
functors. Choose the same multiplicity spaces for F_a Rᵢ and F_b Sᵢ.
The natural transformation

    T ⊗_H F(−) → F(T ⊗_H −)

uses the dual of the map on Hom into each Rᵢ. Explicitly for input
Y over H_a take the dual of

    Hom(Y,Rᵢ) → Hom(F_a Y,F_a Rᵢ)
                = ⊕ⱼ Hom(F_a Y,Rⱼ) ⊗ₖ k^{Dᵢⱼ}.

For fixed j restrict the dual map using one basis functional on
the multiplicity space, multiply by the matching basis vector
in the Sⱼ-component of F_b Sᵢ, then sum over i and all those basis
vectors. This gives the required map from the j-th input summand.
It is represented on the derived tensors by the same dual-Hom
construction, now using derived Hom and the functor on complexes.
Its degree-zero part agrees with the displayed ordinary map.

As in the twisted construction this lifts F to Φ over B, whose
action on a B-module is obtained by following the transformation
by F of its crossing. It is exact on the underlying H-modules, so
represented by a bimodule U projective on the right. For clarity
the derived transformation lifts F by the tensor dg algebra on a
projective resolution of T. All products of two such crossing
complexes are zero by the disjoint blocks. Its kernel on the
regular generator restricts to P ⊕ F_b T as H-bimodule since F is
exact, hence has no other cohomology. Its induced ordinary functor
is the one just described. Evaluation at Rᵢ on the identity gives

    Φ Xᵢ ≅ ⊕ⱼ Xⱼ^{Dᵢⱼ}.

The functor kills all third extensions on this list. In their crossing
description it first applies F_b to a morphism represented by a first
extension between target labels, then precomposes with the derived
transformation. The first step already gives zero.

## A universal third-extension class

There is a class η in HH³(B;U) such that precomposition by η on
Xᵢ induces an isomorphism

    Hom_B(Φ Xᵢ,Xⱼ) → Ext³_B(Xᵢ,Xⱼ)                               (1)

for every i,j. Indeed by the diagonal sequence and bimodule projective
dimension one of H we have

    HH³(B;U) ≅ Ext²_{Hᵉ}(T,F_b T)
       ≅ ⊕ₗ,ᵢ Ext¹(Sₗ,F_b Sᵢ) ⊗ₖ Ext¹(Rᵢ,Rₗ).

On evaluation at Xᵢ the component with second index i maps to
the corresponding crossing class. To see this directly, the derived
tensor of the source with Rᵢ includes Sₗ tensored with the dual of
Ext¹(Rᵢ,Rₗ) in shift one. The right first-extension factor pairs
that dual with the chosen vector, leaving the degree-zero evaluation
in Dₖ Rᵢ ⊗ Rᵢ. The left first-extension factor supplies the target
extension. The map to Φ Xᵢ on this component is F_b of the original
evaluation. The other second indices have zero degree-zero evaluation.
Thus for l=j the Dᵢⱼ copies of Ext¹(Sⱼ,Sⱼ) may be assigned an
arbitrary basis of Ext¹(Rᵢ,Rⱼ). This proves (1).

## The algebra and its marked modules

Let W=B e_{a0}, projective of dimension eight. It is faithful since
the H_a-column sees its entire algebra and generates both source
labels, the two Sᵢ see all of H_b, and each summand of T acts
faithfully across its own branch. Put V=Φ W. The natural map

    U → I=V ⊗ₖ Dₖ W,           u ↦ (w ↦ u ⊗_B w)

is injective, by tensoring the faithfulness embedding of B with
the right projective U. The class η dies in HH³(B;I)=Ext³_B(W,V).
Lift it to a class α in HH²(B;I/U). Use the ordinary crossed
extension A with diagonal B_α (the square-zero extension by I/U)
and k, off-diagonals V,Dₖ W, product I→I/U and zero reverse product.
Inflate the Xᵢ. The dimensions are

    dim B=17,    dim U=51,    dim V=24,    dim I=192,
    dim A=17+(192−51)+24+8+1=191.

The Schur complement of the scalar in the Cartan matrix is
Cartan(B)−[U]=−2 Cartan(B), since Φ triples every vertex dimension.
As B is directed on four vertices this gives determinant 16.

The [crossed bar computation](../../enomoto-questions/notes/2026-10-11-164622-eno004-nonsplit-third-ext-cancellation.md)
uses the minimal algebra B ⊕ U[1] with m₃=η. In column r the page
for the ordinary product has Ext_B(Φʳ Xᵢ,Xⱼ), shifted up by 2r.
The only possible differential is from internal degree zero to
internal degree three in the preceding column. It precomposes with
the signed sum of Φᵃ(η_{Φᵇ Xᵢ}) over a+b=r−1. Every term with a>0
vanishes by the zero action on third extensions. The remaining term
is an isomorphism by additivity of (1) on the semibrick. Only the
ordinary Hom at r=0 remains. Hence all positive extensions vanish.

The classes of the two Xᵢ coincide in the ambient Grothendieck group.
If both are in the same complete hereditary core, their difference
is nonzero in the exact Grothendieck group of the left class by
pairing with X₁ on the right. The projectives already have full
rational rank in the ambient group by the Cartan determinant. Thus
the [exact rank theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
would give positive discrepancy.

## A larger version pinning the operator in deformations

Use exactly the auxiliary blocks, quiver, arrows and products of
[the ramification construction](2026-12-26-172400-ramification-in-deformations-of-two-marks.md#the-additional-corner)
with these replacements.

* Use B and the diagonal P above in the middle two copies and
  their crossing. In the row N_i use Dₖ Sᵢ. In the i-th diagram
  use Sᵢ and its nonsplit self-extension Jᵢ in place of R_s and
  J_s. A nonzero map Sᵢ→B exists into T.
* Use W and V above as the old W₀ and V₀. As before U embeds by
  its evaluation and its projection to P in the sum I ⊕ P.
  The new projection kills η since the crossing block of P is
  zero. The Schur complement eliminating the auxiliary corner
  remains −2 Cartan(B), and the auxiliary determinant is one.
* Use **all four** triples of products to N_j ⊗_B P ⊗_B Jᵢ.
  Their dimensions are 2Dᵢⱼ by the zero action of F_b.

All assumptions for the two-term dg quotient and its action on
the inflated labels still hold. Over a complete discrete valuation
ring deforming this larger algebra, lift all idempotents and both
marks as in the ramification note. In particular the marks still
vanish on the auxiliary idempotents. The zero reverse product
persists, since each of the two off-diagonals is still the same
one-sided projective over the auxiliary algebra and the returning
corner dimensions are zero. The product onto the square-zero
ideal does not gain rank. Indeed the action on the off-diagonal
right projective e_l E is a homomorphism from the old block to the
left middle corner, reducing to the quotient onto B. It is therefore
surjective and kills every product by the reverse vanishing. Since
that corner has the original dimension of B, a rank gain is
impossible. This argument uses no faithfulness of the marks.
By reduction the product cannot lose rank either. As before both
middle corners identify with the deformed quotient B′ and the
deformed kernel U′ projects onto P′.

Here are details identifying the labels and functor in the
deformation. The Kronecker diagonal blocks are unchanged on lifting
bases. The connecting bimodule T′ is the sum Sᵢ′ ⊗ Dₖ Rᵢ′ for
lifted points. Indeed the sum of the first two arrows acts
invertibly between the two rows and also between the two columns.
Identify the four spaces, obtaining commuting left and right
operators for arrows on opposite sides. On the left the first
arrow has distinct residual eigenvalues and splits the rank-two
space into two lines. Both right operators preserve the splitting.
This yields the indicated description, with scalars and duals
understood over the base. The two lifted marks have the same
nonzero evaluations because the lifted arrows force these same
input and output labels. More explicitly a coefficient of the action
on the i-th crossing is a unit, and the two arrow equations on that
coefficient give the corresponding input and output scalars.

The off-diagonal crossing P′ of the middle blocks still has just
the two diagonal H-bimodules, by zero corner dimensions. Likewise
the kernel of U′→P′ is entirely in the target-source block. Right
multiplication induces the isomorphism

    P_b′ ⊗_{H_b} T′ → U′_{ba}

by reduction, since the bimodule P_b′ on the right
remains projective over H_b. More explicitly both P_a′ and P_b′
remain projective as right modules, by lifting their projective
generators and using invertibility on reduction. Thus the lifted
functor Φ′ has the two lifted exact functors on the underlying H
components. Its crossing action uses the left multiplication
T′ ⊗ P_a′ → P_b′ ⊗ T′. At the special fiber Φ Xᵢ is the direct
sum specified above, rigid over B by the first-extension calculation.
Consequently Φ′ Xᵢ′ is the corresponding sum of Xⱼ′. To justify
uniqueness, two lifts equivalent modulo the maximal ideal can be
compared one successive power at a time. Their next-order difference
is a derivation with coefficients in endomorphisms of the common
residue module, hence an Ext¹ class. Its vanishing gives conjugacy
at that step, and completeness gives an isomorphism. In particular
the lifted functor F_b′ has exactly the same list of labels and
multiplicities.

Each target input module in the auxiliary diagram stays Sᵢ′.
Indeed the identity arrows identify its three copies, and the
surviving nonzero map into the regular B′-module has image in T′
since there is no map from a regular simple to the Kronecker
projectives. The length-two extension stays nonsplit by the
nonzero arrow entry as in the ramification note. The deformed
row remains dual to a regular simple near Sⱼ. The four compositions
remain surjective onto their blocks. Thus on the geometric generic
fiber the dimension of Hom from F_b′ Jᵢ′ to this row's dual is
at least 2Dᵢⱼ. The only possible slope is Sⱼ′, and this bound is
attained only if the whole Sⱼ′ portion splits. Both j together
show that F_b′ kills all the first extensions between the Sᵢ′.

Finally the crossed-extension class is furnished in the deformation
by the same connecting construction. The determinants of (1) stay
nonzero since these extension spaces are computed by the two
pencil resolutions and the diagonal sequence, with the same free
components over the ring. The evaluation maps commute with
reduction by the relative bar resolution. The multiplicity
cancellation therefore persists on the geometric generic fiber
in every characteristic. This rules out one potential deformation
obstruction. It does not give a finite approximation pair.
