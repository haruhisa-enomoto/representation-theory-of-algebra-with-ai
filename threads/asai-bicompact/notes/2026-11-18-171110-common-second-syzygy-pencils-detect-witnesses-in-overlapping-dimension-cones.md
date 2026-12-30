# Second projective differentials and finite common orthogonals

Date: 2026-11-18T17:11:10+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Let A be a finite-dimensional algebra over a field k. All modules in the construction are finite. Write Hom and Ext over A. For fixed M,N, a witness is a nonzero W with Hom(W,N)=Hom(M,W)=0. Suppose that X and Y have the same nonzero class in the ordinary Grothendieck group and satisfy Hom(X,N)=Hom(M,Y)=0. For a bicompact pair (T(M),F(N)), these conditions mean that X belongs to the torsion half and Y to the torsion-free half. Such a pair has no finite witness. Numerical disjointness of its halves is equivalent to functorial finiteness. [Every-field numerical disjointness and the hereditary presentation argument](2026-11-12-030533-hereditary-asai-over-every-field-by-common-presentations.md)

## A pencil of resolutions

Assume there are exact sequences on the same projectives R,Q,P, with Z₀=X and Z₁=Y,

    0 → R ──aᵢ→ Q ──bᵢ→ P → Zᵢ → 0.                         (1)

Such data always exist when gl.dim A≤2. Choose a projective P surjecting onto both modules and a projective Q surjecting onto both kernels. The resulting second syzygies are projective and have the same ordinary class [Q]−[P]+[X]. The Cartan map from the split Grothendieck group of projectives is an isomorphism for finite global dimension. Its inverse sends a module to the alternating sum of a finite projective resolution, using the horseshoe lemma for additivity. Krull–Schmidt now identifies the two second syzygies. After (1) is given, A can be arbitrary.

Put B=Hom(Q,P), C=Hom(R,P), and form the pencil a(t)=(1−t)a₀+t a₁. At endpoint i use the coordinate ε=t for i=0 and ε=1−t for i=1. Precomposition with a(t) on B is Dᵢ+εEᵢ, where

    Dᵢ(f)=f aᵢ,                    Eᵢ(f)=f(a₁₋ᵢ−aᵢ).

Compute a decreasing sequence of k-subspaces

    Hᵢ⁰=B,          Hᵢʲ⁺¹={f∈B : Eᵢ(f)∈Dᵢ(Hᵢʲ)}.

It is stationary by j=dim B since equality of two consecutive terms persists. Write Hᵢ for the stable space. The theorem requires b₀∈H₀ and b₁∈H₁. It suffices that both ranks of Dᵢ equal the rank of precomposition with a(t) over k(t). In particular it suffices that both attain the geometric maximum among all maps R→Q.

**Theorem.** Under the two membership conditions, every infinite starting field has a witness of dimension z=dim X. Over a finite field of size q there is a witness of dimension at most ℓz, where ℓ is the least positive integer with q^ℓ>L and

    h=max(1,dim B),     g=dim Q−dim R,     u=dim Hom(P,N),
    L=dim R+h(u+g(1+z dim M)).

Dimensions in this formula are over k. Over the chosen extension the witness has Grothendieck class [X] after base change. The construction uses the given algebra and the two resolutions over k.

## Lifting the endpoint differentials

For f∈ker Dᵢ, membership in Hᵢ is equivalent to the existence of a rational section f(ε) regular at 0 with f(0)=f and (Dᵢ+εEᵢ)f(ε)=0. Indeed its Taylor coefficients satisfy Dᵢfⱼ₊₁=−Eᵢfⱼ. Any suffix of this sequence therefore starts in Hᵢʲ for every j, by induction on j. Conversely Eᵢ(Hᵢ)⊆Dᵢ(Hᵢ), so choose a k-linear endomorphism Tᵢ of Hᵢ with DᵢTᵢ=−Eᵢ on Hᵢ. The required section is (1−εTᵢ)⁻¹f. Multiplying by the determinant gives the polynomial section adj(1−εTᵢ)f of degree at most dim Hᵢ−1 and with value f at 0. For a zero space take the zero section.

More precisely, the codimension of ker Dᵢ∩Hᵢ inside ker Dᵢ equals the generic rank of the pencil minus rank Dᵢ. Over the local ring k[ε]₍ε₎ the kernel of the pencil in the free module with fibre B is a direct summand. The quotient is isomorphic to its image in a finite free module and is free over this discrete valuation ring. Evaluation at 0 therefore identifies the fibre of this kernel with the subspace of liftable endpoint values. Its dimension is dim B minus the generic rank. This proves the sufficient rank conditions as well.

Apply the polynomial construction to b₀,b₁, calling the two sections F₀(t),F₁(t) in the original parameter. Then

    b(t)=(1−t)F₀(t)+tF₁(t)

has degree at most h, agrees with bᵢ at both endpoints, and satisfies b(t)a(t)=0 identically. This gives one complex over k[t].

## A witness over the starting field

Choose a full-column minor of a(t) nonzero at 1. It has degree at most dim R. Choose g columns b(t)qⱼ and z constant vectors vⱼ∈P making a basis of P at 1. The determinant δ(t) of these columns is nonzero at 1 and has degree at most gh. Wherever both minors are nonzero, rank b(t)=g since b(t)a(t)=0. Hence the complex is exact at R and Q, and the vⱼ give a basis of its cokernel W(t).

The map Hom(P,N)→Hom(Q,N) induced by b(t) is injective at 0 because Hom(X,N)=0. Choose a full-column minor there. Its degree is at most hu. Away from its zeros Hom(W(t),N)=0.

Write the action of a k-basis of A on W(t) in the basis induced by the vⱼ. For each action matrix, its entries are the bottom z coordinates of the inverse basis matrix applied to the images of the vⱼ in P. They have denominator δ(t) and numerators of degree at most gh by Cramer's rule. The equations for an A-linear map M→W(t) therefore have, after clearing δ, polynomial coefficients of degree at most gh in z dim M unknowns. At 1 they have trivial kernel. Some full-column minor there is a nonzero polynomial of degree at most z(dim M)gh. Empty minors throughout are 1.

The product of the four polynomials just chosen is nonzero and has degree at most L. At each parameter outside its zeros both required Hom groups vanish, and [W(t)]=[P]−[Q]+[R] after extension to the parameter field. In particular W(t) is nonzero. An infinite field contains such a parameter, as does an extension of a finite field of cardinality greater than L. In the latter case restriction to k multiplies dimension by the extension degree and preserves both vanishings. Induction computes Hom out of M. Coinduction computes Hom into N, and k-duality of the finite extension identifies the coinduced target with the scalar extension of N. This identification uses any nonzero k-linear functional on the extension field and its nondegenerate multiplication pairing.

## The rank jump in the common dimension vector

From (1) we have Ext²(Zᵢ,P)=coker Dᵢ. For fixed R,Q,P let e be dim C minus the maximum geometric rank of precomposition on Hom(R,Q). If both endpoint Ext² dimensions are e, the theorem gives a finite witness. In a bicompact pair every matched pair of nonzero classes therefore has an endpoint of strictly greater Ext² dimension. For a fixed class d on an algebra of global dimension at most two, the same projectives can be used for all modules of that class. If their k-dimension is z, take P=Aᶻ, then Q=A^(dim P), and obtain R from its fixed projective class. Consequently either every X of class d in the torsion half has dim Ext²(X,P)>e, or every Y of class d in the torsion-free half does. Dualizing gives the corresponding assertion with a common injective target for the opposite algebra, hence an excess of dim Ext²(I,Z) for a common injective I over A.

Along each individual pencil a bicompact pair needs more: at one endpoint the specific bᵢ fails to lift. The first obstruction is the class of bᵢ(a₁₋ᵢ−aᵢ) in Ext²(Zᵢ,P). Higher steps of the displayed recursion decide liftability if the first class vanishes. The [three-layer reduction](../CLAIMS.md#44-the-every-field-conjecture-reduces-to-three-layer-algebras-and-to-symmetric-algebras-of-radical-fourth-power-zero) makes global dimension two sufficient for testing the unrestricted conjecture over each field.

## Both endpoint ranks can miss the ambient maximum

Use representations with arrows acting from source to target. Take parallel arrows a,b:s→m, parallel arrows c,d:m→v, and e:s→v. Impose ca=db=0 and cb=da. Write p for the surviving length-two path cb=da. The projective Pₛ at s is spanned by the paths a,b at m and p,e at v, with one copy of k at s. Write Pₘ,Pᵥ for the other projectives. The module Xᵤ has dimension vector (1,1,0) and first arrow maps 1,u. For u≠v′ there are zero Hom groups between Xᵤ and Xᵥ′ in both directions, by commuting with the two first arrows.

In (1) take P=Pₛ, Q=Pₘ⊕Pᵥ, R=Pᵥ. Let bᵤ send the two projective generators to b−u a and e. Let aᵤ send the generator to u c+d in the first summand of Q. The images of c and d under bᵤ are p and −u p, so the sequence is exact and its cokernel is Xᵤ. Its first syzygy has dimension (0,1,2), with nonzero arrow pair (p,−u p) at m. These syzygies are nonisomorphic for different u.

The image of precomposition by aᵤ on Hom(Q,P) is exactly kp, whereas precomposition by the inclusion of R in the second summand of Q surjects onto kp⊕ke. Thus every endpoint in this family has dim Ext²(Xᵤ,P)=1 despite ambient minimum zero. Along the straight pencil between any two parameters the displayed bᵤ already supplies a polynomial lift. For M=Xᵤ and N=Xᵥ′, every third scalar gives a common orthogonal of dimension two. The lifting test thus detects witnesses even when neither differential attains the ambient maximum.

## Canonical implications

The common-presentation argument for hereditary algebras extends to the individual pencils satisfying the finite lifting test. In the every-field global-dimension-two reduction a failure needs an actual unliftable differential on every pencil between equal classes in its two halves. Existence of such a failure, or a proof that one can always avoid it, remains open.
