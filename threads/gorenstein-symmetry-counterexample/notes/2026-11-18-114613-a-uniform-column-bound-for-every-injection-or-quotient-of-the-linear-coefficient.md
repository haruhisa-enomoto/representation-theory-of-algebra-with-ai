# A uniform column bound for every injection or quotient of the linear coefficient

Date: 2026-11-18T11:46:13+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Over any characteristic-zero field use the [two-row matrix coefficient
T](2026-11-18-114211-balanced-nonsplit-enlargements-of-the-linear-matrix-coefficient.md), with K=Tor₁^Γ(J,T). For any finite left U and any ordinary
map φ:K→U, let X be the pushout of the universal bimodule extension
along φ and put R=Γ⋉X. If φ is injective or surjective, then
id(_R R)=∞. This includes every injective enlargement in every
dimension, regardless of the module placed above K or its extension
class. It also includes all quotient modifications of this matrix
coefficient. The argument for injections uses a bound of 20 against
an Euler requirement of at least 48.

## The ideal grading and the surjective case

The rank-one update has Cartan determinant
1+y(dim T)ᵀ C₀(y)⁻¹u, where u=dim U in ascending vertex order.
Here dim T=2a with a=(0,0,0,1,1)ᵀ. Every nonconstant coefficient
of the determinant is even. Since finite regular dimension requires
the nonzero leading coefficient to be a unit, the determinant must
be one. Explicitly,

    aᵀC₀(y)⁻¹ =
       (−8y³, 8y³+4y², −8y³−8y²−2y,
        8y³+12y²+6y+1, −8y³−16y²−12y−4).

Equating each coefficient in its scalar product with u to zero
gives u=cv with v=(1,4,6,4,1)ᵀ and c≥0. In particular a finite
regular side requires this vector even for maps φ with both a
kernel and a cokernel.

If φ is onto, its kernel S has dim S₀=4−c and dim S₁=20−4c.
The embedding K⊂I₀⁴ has S₁ injecting into S₀⁵ by the five arrows
to vertex zero. This follows from the perfect E₁,E₄ pairings
defining I₀. Hence 20−4c≤5(4−c), forcing c=0. In that case X=J
and both original regular dimensions are infinite.

## Odd extensions in an injective enlargement

Write P₀=J e₀. This left Γ-module has row dimensions 2,2 at vertices
1,0 and top arrow maps D_e,D_f,D_h,I,0. The old right-projective
presentation of J gives

    0 → K → I₀⁴ → P → 0,
    dim K=(4,20,40,36,12)ᵀ,     dim P=(0,0,0,4,8)ᵀ.

For a monomorphism φ identify K with its image and set V=U/K.
Every extension 0→K→U→V→0 is the pullback of I₀⁴→P along a map
g:V→P, since I₀⁴ is injective. The [column criterion](2026-11-18-114211-balanced-nonsplit-enlargements-of-the-linear-matrix-coefficient.md)
requires Extʲ(U,P₀)→Extʲ(K,P₀) injective for every j. Its
persistence hypothesis holds for every φ: ordinary powers on
M_n surject onto M₀, and Hom(M₀,T) has dimension two. By the long
exact sequence, injectivity would make the map from Extʲ(V,P₀)
into Extʲ(U,P₀) zero. The preceding connecting map factors through
Extʲ(P,P₀) by the pullback. Consequently

    dim Ext¹(V,P₀)+dim Ext³(V,P₀)
       ≤ dim Ext¹(P,P₀)+dim Ext³(P,P₀).                         (1)

Over the old algebra χ(Y,P₀) is the scalar product of dim Y with
(2,−8,20,−40,70). This is (dim P₀)ᵀG⁻¹ from its projective
Euler coordinates. Its products with v and dim K are 0 and 48.
Thus χ(V,P₀)=−48, and the left side of (1) is at least 48 since
Γ has global dimension four. The right side is at most 20 by the
next calculation.

## An exterior-algebra bound at the source of the pullback

Use a scalar parameter b and replace sx+xs=d₀x in the graded
coefficient algebra E by sx+xs=b d₀x for the four exterior
generators. Keep s²=0. The exterior normal forms α+βs give a
constant basis, with multiplication entries polynomial in b.
Take the same five vertices. On P replace its s-action by b times
its previous value and keep all exterior maps. On P₀ the s-action
is zero. For b≠0 rescaling s gives the original algebra and
modules. At b=0 the base consists of the five consecutive degrees
of the ordinary exterior algebra on e,f,h,z,s, and s acts by zero
on both modules.

In each degree the ordinary bar cochain complex for Ext has constant
finite dimension and polynomial differential in b. Matrix rank at
b=0 is at most the generic rank. Thus each old Ext dimension is at
most its value at the exterior specialization. Ext¹(P,P₀)=0 also
follows before specialization from the two composition layers of P:
on S₃ and S₄ the first stage does not reach a nonzero row of P₀.

At the specialization use the polynomial algebra on the five
dual variables, with τ dual to s. The simple at vertex i has
the exterior Koszul resolution in which stage j has Γ e_{i−j}
with coefficient the dual of the degree-j polynomials. One can
obtain this resolution by tensoring the five one-generator
resolutions and truncating at vertex zero. For P₀ the final
differential is multiplication on two polynomial coordinates by

    A = [[ z+h, 2e ], [ 2f, z−h ]].

Here the displayed letters denote the dual variables. They give
four independent entries of A and det A is a nonzero irreducible
quadric. Multiplication by A is injective on the polynomial
free module. Put M=coker A with the range in degree zero.
Then Ext³(S₄,P₀)=0, Ext³(S₃,P₀)=M₃ and Ext⁴(S₄,P₀)=M₄.

The extension defining P has submodule S₃⁴ and quotient S₄⁸.
Its connecting map Hom(k⁴,M₃)→Hom(k⁸,M₄) is multiplication by
the linear arrow matrix of P. This follows by lifting the top
generators in the Koszul resolutions: their arrow images are the
four-dimensional row at vertex three, and multiplication by the
dual variables implements Yoneda product with those degree-one
maps. On the two four-dimensional blocks of the upper row, the
arrow matrices at the specialization are A⊗I and I⊗adj(A)ᵀ.
These are just the w- and b-actions in the source presentation;
the zero s-action leaves no τ term. Ext³(P,P₀) embeds in the
kernel of this connecting map.

It remains to bound that kernel. Separate the τ degrees. At
τ-degree 3−j the four coordinates of a kernel element belong
to the degree-j part of the same cokernel over four variables.
On the rank-one locus write A=u vᵀ with u=(u₁,u₂)ᵀ and v=(v₁,v₂)ᵀ.
There is an injection of this cokernel part into polynomials of
bidegree (j+1,j), sending the class of a vector p(A) to

    (−u₂,u₁) p(u vᵀ).

If this polynomial vanishes, adj(A)p(A) vanishes on det A=0 and
is divisible by det A in the polynomial ring. Consequently
p(A)=A·(adj(A)p(A)/det A), proving injectivity. This argument
may be made over an algebraic closure without changing dimensions.

Apply this injection to the four entries of the kernel element,
arranging the resulting entries as a two-by-two matrix. It must
annihilate the line k u in its first input and the line spanned
by (u₂,−u₁)ᵀ in its second input. These are the images of A and
adj(A)ᵀ. Since u₁ and u₂ are relatively prime, the matrix is
a scalar polynomial multiple of (−u₂,u₁)ᵀ(u₁,u₂). That scalar
has bidegree (j−1,j). The dimension bound is j(j+1), with zero
for j=0. Summing over j=0,1,2,3 gives 20. This proves the bound
in (1) entirely from the presentation, in particular for the
[replacement passing all singular-form tests](2026-11-18-114422-removing-all-singular-form-obstructions-exposes-a-first-extension.md).

## Arbitrary partial images

For a map with a nonzero kernel and cokernel, put I=im φ and take
its injective envelope I⊂E_I. The composite restriction through I
shows that finite left regular dimension would require injectivity
also on Extʲ(U,P₀)→Extʲ(I,P₀). The same pullback argument with
U/I and E_I/I gives the necessary inequality

    χ(I,P₀) ≤ dim Ext¹(E_I/I,P₀)+dim Ext³(E_I/I,P₀),

using u=cv. Unlike the injective case, the injective envelope and
its quotient here depend on I. The bound of 20 was obtained for
I=K and does not determine this inequality at all partial images.

The inequality already decides a class of genuine partial images.
If I is supported at vertices 3,4 with row dimensions b,a
respectively, E_I/I is a sum of copies of S₄. Indeed its injective
envelope matches the row-three socle and any socle at four.
Ext¹(S₄,P₀)=0 and Ext³(S₄,P₀)=0, the latter by the same exterior
specialization and the injectivity of the polynomial matrix A.
Thus a finite left side would require 70a−40b≤0, that is, 4b≥7a.

For an explicit map with both kernel and cokernel, project K onto
its upper two rows of dimensions 12 at four and 36 at three. The
arrow θ=s−2z acts injectively on the top of K: RHom(L₀,K)=0 by
old Serre duality and H₀⊗^L J=0, and θ is the first cochain
differential for L₀. Quotient row three by any complement to
θK₄, obtaining Y with dimensions 12,12 and invertible θ.
Embed Y into U=Y⊕B, where B is the sum of 36,36,12 two-row
modules on the pairs (3,2),(2,1),(1,0), each with only s acting
as the identity. Then dim U=12v, so the associated 1104-dimensional
algebra has determinant one. H₀⊗^L U=0 by the invertible
differentials on these pairs, so the right regular side is infinite.
The left side is infinite since a=b=12 violates 4b≥7a.
The same left obstruction holds for any balanced embedding of Y,
including nonsplit enlargements.

## Canonical implications

Every injective or surjective change of the left coefficient in this
linear matrix construction has infinite left regular dimension.
In particular, varying the number, module type or directions in an
injective enlargement while keeping the matrix coefficient cannot
produce the sought finite left side. A genuine partial image confined
to the top two rows must satisfy the additional exact ratio bound
4 dim I₃≥7 dim I₄. Images at other supports retain their
injective-envelope test.
