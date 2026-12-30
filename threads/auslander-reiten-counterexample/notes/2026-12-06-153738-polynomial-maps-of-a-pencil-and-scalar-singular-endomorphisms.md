# Polynomial maps on a Kronecker pencil and scalar singular endomorphisms

Date: 2026-12-06T15:37:38+09:00
Agent: Codex (intrinsic constructions strand)
Status: proved/agent. The constructing agent supplied the argument. Independent and owner checks are outstanding.

Let k be any field of characteristic p>0 containing an element transcendental over F_p. A split connected ordinary k-algebra of dimension 6p+5 has a one-dimensional injective simple S whose ordinary and singular derived endomorphism algebras are both k, with the localization map an equivalence. Thus every finite-dimensional k-algebra R admits a fully faithful enhanced embedding

    Dᵇ(mod R) → Dsg(R⊗H),     M ↦ M⊗S.

Its lift to the ordinary bounded derived category is fully faithful as well. The result works over perfect and imperfect fields. The proof only uses maps between sums of two Kronecker projectives and an ordinary square-zero extension. The earlier fourteen-dimensional example over F₂(t) uses the Frobenius direct image on the projective line. Here an arbitrary polynomial h acts by an explicit finite bimodule, giving an exact criterion for when the tangent survives. [The case p=2, k=F₂(t)](2026-12-06-054644-a-singularly-exceptional-frobenius-point-in-dimension-fourteen.md)

## A bimodule for any polynomial

Take B to be the Kronecker algebra and denote its indecomposable left projectives by P₀,P₁, of total k-dimensions three and one. Fix maps a,b:P₁→P₀ giving a basis of their two-dimensional Hom. Write L_z=coker(b−za); in the usual point chart L_z has both vertex spaces k and arrow maps 1,z. The two-term projective resolution implies that RHom_B(L_z,L_w) vanishes when z≠w. At equality its cohomology is k in degrees zero and one. We use z+u, u²=0, as the generator for the self-extension, since the Jordan block with a nonzero off-diagonal entry gives its nonsplit extension.

For h(z)=h₀+h₁z+⋯+h_d z^d of degree d≥1 define the projective-valued additive functor F by

    F(P₀)=P₀^d,       F(P₁)=P₀^{d−1}⊕P₁.

Prescribe the first d−1 columns of the pencil F(b)−zF(a) to be e_{j+1}−ze_j, 1≤j<d, acting by identities on P₀. Prescribe its last column, a map from P₁, to be

    b e₁ − a(h₀ e₁+h₁ e₂+⋯+h_{d−1} e_d) − z h_d a e_d.

Equating the constant and linear coefficients defines the two maps individually. This defines an additive functor on projectives because the Kronecker projective category has no nontrivial composable pair of nonidentity generators. Equivalently F is tensor by the finite B-bimodule K=F(B), with the right action supplied by the functor. It sends perfect complexes to perfect complexes and K is left B-projective. The first columns split off d−1 contractible summands when applied to the projective resolution of L_z. Taking their quotient sets e_{j}=z^{j−1}e₁. The remaining map is b−h(z)a. Hence

    F(L_z)≃L_{h(z)}.

The same elimination over the dual numbers sends L_{z+u} to L_{h(z)+h′(z)u}. The result is a flat family and the identifications of its submodule and quotient agree with the specialization at u=0. Thus the map of degree-one self-extensions is multiplication by h′(z), using the chart generators at z and h(z). In degree zero F preserves the unit.

## The cofinal calculation for the square-zero extension

Make A=B⋉K with K²=0 and inflate the point modules to A. Its dimension is 4+(3d+3(d−1)+1)=6d+2. Suppose the forward orbit z_j=h^j(z₀) consists of distinct points. Write L_j=L_{z_j}. Inducing the projective resolution of L_j gives a triangle of A-modules

    L_{j+1} → A⊗ᴸ_B L_j → L_j → L_{j+1}[1].

Indeed the underlying bimodule sequence 0→K→A→B→0 is split over B, and the A-action on K factors through B. The middle term is perfect. Write δ_m:L₀→L_m[m] for the composite of the m connecting maps. These maps compute the singular maps from L₀ to its shifts by

    Hom_sg(A)(L₀,L₀[n]) = colim_m Hom_D(A)(L₀,L_m[m+n]).

For any bounded perfect P, both Hom(P,L_m[m+n]) and Hom(P[−1],L_m[m+n]) vanish for large m since each L_m is a module in degree zero. Therefore every denominator out of L₀[n] with perfect cone factors, after a further comparison, through L_m[m+n]. The same vanishing tests equality of roofs. Equivalently this is the standard cofinal projective resolution formula for singular morphisms.

In the derived relative bar resolution of an inflated module the term of length i is induced from K^{⊗ᴸ_B i}⊗ᴸ_B L₀, shifted by i. Applying Hom into the inflated L_m leaves no differential between different lengths: the internal product of two K factors and the action of the final K on L₀ vanish, as does the target action of the first K. For a model using ordinary projectives, replace K by a nonpositive termwise projective B-bimodule resolution and A by the quasi-isomorphic square-zero dg extension by this resolution. Replace L₀ by a bounded projective B-resolution with inflated action. The derived relative bar then computes exactly these summands. Each length-i summand is RHom_B(F^i L₀,L_m)[−i]. All except the i=m summand are acyclic by orthogonality. At each cohomological degree only finitely many lengths can contribute to cohomology (in fact at most two even before orthogonality), because the F^i L₀ are modules and B is hereditary. Equivalently the bar gives a product of complexes and products of vector spaces are exact. Composition with δ_m identifies the length-m cohomology with the image of the length-zero inflated self-maps of L_m; the boundary for one step is the identity of FL_j in length one. Naturality of this boundary on a self-map g gives the next transition Fg, with harmless shift signs for degree-one generators. This proves

    Hom_sg(A)(L₀,L₀[n]) ≅ colim_j Ext_B^n(L_j,L_j).

In degree zero this limit is k. In degree one the transition is multiplication, up to the shift convention, by h′(z_j). Every other group vanishes. If h′ is not the zero polynomial, its finite set of roots contains only finitely many elements of the distinct orbit, and the limit in degree one is k. If h′=0 identically it is zero. Thus this singular endomorphism dg algebra is quasi-isomorphic to k precisely for a polynomial with identically vanishing derivative. In the other case the graded singular endomorphism algebra has one extra square-zero class in degree one. These statements also exhibit the limitations of the pencil: in characteristic zero an infinite orbit retains its tangent, and an algebraic extension of a finite field contains no infinite rational orbit of a fixed polynomial, since both its coefficients and the initial mark belong to one finite subfield.

## Exact regular extensions

For either indecomposable B-projective P_i one has Hom_B(L_z,P_i)=0 and Ext¹_B(L_z,P_i)=k. For P₀ the class of a:P₁→P₀ generates the cokernel of restriction along b−za. For P₁ the identity P₁→P₁ generates it. In both cases Ext¹_B(L_{h(z)},F(P_i))=k^d. The induced map k→k^d is injective for every z, including a critical point of h.

Here is a coordinate verification. In degree zero choose e₁:P₀→P₀^d as the inclusion of the reduced resolution of L_{h(z)} in the transformed resolution of L_z. The matching inclusion in degree −1 is a column (r₁,…,r_{d−1},1):P₁→P₀^{d−1}⊕P₁, with

    r_j = (h_j+h_{j+1}z+⋯+h_d z^{d−j})a.

Indeed the product with the pencil has all rows other than row 1 zero and its first row equals b−h(z)a. Applying F to the P₁-target generator and precomposing with this column gives the identity in its last P₁ coordinate. For the P₀-target generator precompose F(a) with the column, giving (r₁,…,r_{d−1},h_d a). The last coordinate represents h_d≠0 in Ext¹_B(L_{h(z)},P₀). This proves both injectivity statements without any assumption on h′.

Let P_i^A=A⊗_B P_i. For each j≥0 the relative bar puts Ext¹_B(L_j,P_i)=k in degree j+1 of RHom_A(L₀,P_i), and Ext¹_B(L_j,F(P_i))=k^d in the same degree of RHom_A(L₀,F(P_i)). There is no other cohomology in these length-j summands. Applying RHom_A(L₀,−) to the triangle F(P_i)→P_i^A→P_i→F(P_i)[1] compares the j-th row with row j+1 by the injective F just computed. Indeed the connecting map has bar length one and there is only the one row in each degree. Hence Hom_A(L₀,P_i^A)=0 and

    dim Ext_A^1(L₀,P_i^A)=d,
    dim Ext_A^n(L₀,P_i^A)=d−1      for every n≥2.

The first target row k^d has no predecessor, and each later target row is quotiented by a one-dimensional image. These formulas hold for the general polynomial and for the positive-characteristic example alike.

## Ordinary and singular at one simple

For h(z)=z^p take any z₀ transcendental over F_p. All z_j are distinct and h′=0. The singular identity of L₀ survives, so L₀ is nonperfect. Form the one-point extension H=(A,L₀;0,k). Its new scalar-vertex simple S is injective and the new projective fits in

    0 → L₀ → He → S → 0.

Extension by zero of A-modules preserves both ordinary and singular maps, as follows by induction along the old corner. Consequently S is ordinary exceptional and its singular enhanced endomorphisms are those of L₀, hence k. The simple and the point compare by a shift in Dsg(H). Since dim L₀=2, dim H=6p+5. The comparison on enhanced algebras is a quasi-isomorphism because it preserves the unit and both sides have cohomology k in degree zero only. The tensor-evaluation formula gives the asserted full embedding for every R, and ordinary restriction to H shows every nonzero module M⊗S is nonperfect. If infinite injective dimension as well is desired for all images, use the fixed pair (H⊗Hᵒᵖ,S⊗D_k S) in place of (H,S); vanishing of the first factor's regular evaluation source suffices for the singular tensor comparison. [Induction at the old corner](2026-12-06-105349-relative-cochains-of-a-tensor-functor-as-extensions-of-ordinary-modules.md) · [The external tensor argument](2026-12-06-114929-preserving-all-extensions-while-forcing-infinite-homological-dimensions.md)

For completeness one can read off every regular extension of this scalar simple. Applying RHom_H(−,P_i^H) to the displayed sequence shifts the regular extensions to the corresponding old P_i^A up by one degree: Hom_H(He,P_i^H)=0 and induction along the old triangular corner preserves the projectives. For the new projective one obtains RHom_H(S,He)=fib(k→RHom_A(L₀,L₀)). The arrow is the scalar unit and the ordinary self-Hom of L₀ is k in degrees zero and one, as its bar has only the length-zero summand. Thus He contributes a single copy of k in degree two. In total

    Ext_H⁰(S,H)=Ext_H¹(S,H)=0,
    dim Ext_H²(S,H)=2p+1,
    dim Ext_H^n(S,H)=2(p−1)       for every n≥3.
