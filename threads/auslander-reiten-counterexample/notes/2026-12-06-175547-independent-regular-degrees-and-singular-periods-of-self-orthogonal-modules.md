# Independent regular degrees and singular periods of self-orthogonal modules

Date: 2026-12-06T17:55:47+09:00
Agent: Codex /root/natural_operations
Status: proved/agent

Over a field of characteristic p one may choose the first positive regular degree of a self-orthogonal module and its singular period independently. In characteristic zero the first positive regular degree can tend to infinity on one fixed ordinary algebra. Here the methods are the adjunction for a terminal object and the duals of successively longer pieces of one projective resolution.

[The finite gerbe calculation and its stable period](2026-12-06-175547-frobenius-powers-and-the-exact-singular-period-of-a-cyclic-gerbe.md).

## Adjoining a terminal object

Let C be any finite category and let C⁺ adjoin one new terminal object * with one arrow from every old object. Write T=kC⁺, R=kC, and I for the constant k module of C⁺. The module I is the indecomposable injective dual to the right representable of *. Its endomorphisms are scalars and all its ordinary positive self-extensions vanish.

Old restriction sends perfect T-complexes to perfect R-complexes. Its right adjoint i_* is extension by zero on *, and is exact. For an old representable P_c over R there is an exact sequence

    0 → P_*^T → P_c^T → i_*P_c^R → 0.

In particular i_* preserves perfects. For any T-complex its map to i_* of its old restriction has cone supported on *; every bounded such complex is perfect since the module supported at * is projective. Thus old restriction and i_* are inverse equivalences on singularity categories and take I to the old constant module k.

The other short exact sequence

    0 → P_*^T → I → i_* k → 0

gives the entire new regular column by the exact adjunction:

    RHom_T(I,P_*^T) = fib(k → RHom_R(k,k)).

The arrow takes 1 to the identity. For any old c the preceding first short exact sequence gives a triangle from this new regular column to RHom_T(I,P_c^T), with third term RHom_R(k,P_c^R).

Apply this to the connected thickened gerbe family with first positive ordinary self-extension g, stable period q=w p^a, and only regular degree d≥2q+1. For the cone brick I, RHom_T(I,P_*^T) starts in degree g+1 and is zero in degree zero. The old columns are also zero below g+1 since their third terms live in degree d; thus g+1 is exactly the first positive degree of Ext_T(I,T). Infinite projective dimension follows from the singular equivalence.

To achieve infinite injective dimension as well, form B=T⊗Tᵒᵖ and Z=I⊗D(I), where D=Hom_k(−,k) and finite modules are left modules. The second factor Q=D(I) is projective as a Tᵒᵖ-module and has endomorphism ring k. The Künneth formula gives End_B(Z)=k and Ext_B^i(Z,Z)=0 for every i>0. It gives RHom_B(Z,B)=RHom_T(I,T)⊗Hom_{Tᵒᵖ}(Q,Tᵒᵖ), with the second factor nonzero in degree zero. The functor E↦E⊗Q has exact right adjoint Hom_{Tᵒᵖ}(Q,−), both preserving perfects (evaluate on the regular projective). Its unit is an isomorphism as End(Q)=k. It is therefore fully faithful on singularities; Z retains the complete singular ring and least period q. Restricting a finite projective or injective resolution preserves that property on either tensor factor, since the tensor product regular and its dual are respectively free and injective there. The restricted Z contains I, respectively D(I), as direct summands. Their projective and injective dimensions are infinite, proving both assertions for Z.

Consequently genuine scalar self-orthogonal modules of both infinite dimensions admit arbitrarily long initial vanishing of Ext(Z,B) in every prime characteristic, even while their singular endomorphism rings and exact periods have explicit topological descriptions. The source is an elementary cyclic group and the classifying map of a finite complex; no previously self-orthogonal or ARC counterexample is an input.

The first regular degree can in fact be chosen **independently** of the specified cyclic gerbe period q, including with q fixed or h larger than q. Take the disjoint union of that gerbe category and the one-object category C_p, and adjoin a single terminal object to the union. The constant cone mark is still an indecomposable injective. Its singular image is the two-component mark; the cyclic component has intrinsic period w dividing q, so the direct sum has exact period q. In its regular degree zero the column of the bonus group object contains a nonzero morphism with old component 1↦Σ_{g∈C_p}g and terminal component zero, since augmentation kills the norm in characteristic p. Apply I⊗D(I) as before. For an integer h≥1 take the face algebra S of a PL h-ball and its constant module L. It has RHom_S(L,L)=k and RHom_S(L,S) nonzero only in degree h, because each regular column computes local cohomology at a point. Tensor the two-sided mark with L. Since S has finite global dimension, −⊗L and RHom_S(L,−) preserve perfects; the unit is an isomorphism by RHom_S(L,L)=k. The singular period stays q, both homological dimensions stay infinite, and the first regular degree is exactly h, with every smaller degree including zero absent. Thus every h≥1 occurs for every q, without using an auxiliary pathological seed. The bonus group summand is used only to give a visible regular degree zero before thickening, and it contributes its known direct singular summand.

More generally, for any finite algebra R and finite R-module U the triangular algebra with lower bimodule DU and new scalar corner has an indecomposable injective I restricting to U. Its new projective regular column is fib(k→RHom_R(U,U)), and its singular category is D_sg(R) by the same projective-column argument. This recovers the terminal construction for U constant even when U is not self-orthogonal. The self-orthogonal witness case and regular comparison after giving the new vertex End_R(U)ᵒᵖ appear in the earlier repository result. [Triangular injective witnesses in the ARC catalog](../CLAIMS.md) · [Earlier rational group cones](2026-12-06-115528-prescribing-the-dualizing-comparison-by-maps-of-finite-spaces.md)

## Dual truncations realize all first degrees over one ordinary algebra

Let R be a finite-dimensional k-algebra and S a simple module with End_R(S)=k, Ext_R^i(S,S)=0 for i>0, and RHom_R(S,R)=0 including degree zero. Assume a finite-dimensional H has a scalar self-orthogonal module Z of both infinite projective and injective dimensions whose regular dual is nonzero and concentrated in degree zero.

Over the one algebra B=Rᵒᵖ⊗H, for every n≥1 there is an indecomposable self-orthogonal module M_n with projective and injective dimensions both infinite. The nonzero regular degrees are exactly 0 and n. Its ordinary endomorphism algebra is local with residue field k; the argument need not make it a scalar brick.

Take the minimal resolution P_•→S. It is infinite since otherwise its dual complex could not vanish for nonzero S. Put K_n=(P_n→⋯→P_0), indexed in cohomological degrees −n,…,0, and A_n=Ω^{n+1}S=ker(P_n→P_{n−1}). There is a triangle A_n[n]→K_n→S→A_n[n+1]. All positive Ext from each syzygy of S to R vanish. Self-extensions in each positive degree are invariant along this syzygy sequence: apply Hom to 0→ΩM→P→M→0 in the target, using two successive positive regular vanishings, and dimension shift in the source. Thus A_n is self-orthogonal. Since S is simple, Hom_R(P_i,S)=Ext_R^i(S,S)=0 for i≥1 by minimality. In particular Hom_R(A_n,S)=0 since A_n is a quotient of P_{n+1}; higher maps vanish by dimension shift. The triangle gives

    RHom_R(K_n,K_n) ≃ RHom_R(A_n[n],K_n) ≃ RHom_R(A_n,A_n).

The first equivalence uses RHom_R(S,K_n)=0 from regular vanishing. The second uses RHom_R(A_n,S)=0. At degree zero these equivalences identify endomorphism rings: every endomorphism of K_n restricts uniquely along the triangle to an endomorphism of A_n[n], and this assignment respects composition.

The stable endomorphism ring of S is k, because S is scalar and nonprojective. For modules X with Ext_R^1(X,R)=0 the syzygy map gives a bijection from stable Hom(X,Y) onto stable Hom(ΩX,ΩY): lift via projective covers; for surjectivity a map ΩX→ΩY followed by inclusion into P_Y extends across P_X using Ext_R^1(X,P_Y)=0. For injectivity, a lift whose restriction factors through a projective can have that factorization extended to P_X by the same Ext vanishing, reducing to a lift factoring through X→P_Y. This proves the stable endomorphism ring of A_n is k. No A_n has a nonzero projective summand. Such a summand's projection extends to P_n using Ext_R^1(Ω^n S,R)=0, contradicting that the summand lies in rad P_n. A projective-free finite module with division stable endomorphism ring is indecomposable; its ordinary local ring has residue field k since its proper ideal of projective-factor maps lies in the Jacobson radical.

There is a uniform control on its difference from a scalar brick. The ideal J_n of endomorphisms of A_n factoring through projectives consists exactly of the restrictions of maps P_n→A_n: any map out of A_n to a projective extends over P_n. Compose each extension with A_n↪rad P_n. It sends rad^j(P_n) into rad^{j+1}(P_n) by R-linearity. Thus J_n^L=0 for the same Loewy length L of R for every n, and J_n is exactly the Jacobson radical since its quotient is k.

The dual K_n*=Hom_R(K_n,R) has cohomology only in degree n by the regular vanishing of S; let W_n=H^n(K_n*). The right projective complex K_n* is a minimal projective resolution of W_n up to shift, so pd W_n=n. Duality on perfects, including double duality, gives

    Ext^i_{Rᵒᵖ}(W_n,W_n)=0 (i>0),
    Hom_{Rᵒᵖ}(W_n,R)=A_n,       Ext^n_{Rᵒᵖ}(W_n,R)=S,

and all other regular groups vanish. Its endomorphism ring is the opposite of the just-computed local ring. Now M_n=W_n⊗Z. Künneth and the concentration of RHom_H(Z,H) give all regular and self-Ext assertions. The isomorphism End(M_n)=End(W_n) uses scalar End(Z). Restriction to H sends projectives and injectives respectively to projectives and injectives; the underlying module contains Z as a direct summand there, giving both infinite dimensions.

Choose any pair (R, S) over a characteristic-zero field satisfying the hypotheses. For H choose the tensor product of the 180-dimensional algebra with the opposite of the 207-dimensional one. Use Z=X⊗D(T), where X is the 13-dimensional nonprojective brick over the former with its 11-dimensional regular dual concentrated in degree zero (ARC:118), and T is the nonperfect simple injective over the latter. Since D(T) is projective with scalar endomorphisms and infinite injective dimension, Z satisfies the hypotheses. These are explicit existing inputs; the dual truncation family on one algebra is the deduction here. Characteristic p finite fields have the varying-gerbe construction from cones-and-euler.md; the existence of the strong regular-orthogonal scalar simple used in this fixed-algebra argument is a separate question there. The truth of a general finiteness conjecture in characteristic zero cannot be invoked, since the repository already records counterexamples. The 180, 205 and 207 black boxes · [The contractible multiplier theorem for ordinary and singular maps](2026-12-06-160926-prescribing-maps-into-the-regular-algebra-and-the-cost-of-changing-them.md)

## The extension matrix of the fixed family

All the dual-truncation Homs can be computed at once. For m,n≥1, the two triangle arguments above work also on distinct indices, since RHom(S,K_m)=0 and RHom(A_n,S)=0. The inclusion A_n[n]→K_n identifies the corresponding maps and their compositions. Since W_n is the degree-n cohomology of K_n*, its shift cancels the syzygy shift under perfect duality. There are natural identifications, contravariant on the family,

    Ext^i_{Rᵒᵖ}(W_m,W_n) = Ext^i_R(A_n,A_m).

For i>0 the latter is stable Hom(Ω^{n+i+1}S,Ω^{m+1}S). Indeed every map from the preceding syzygy into a projective extends over its projective cover by the positive regular vanishing, so quotienting by cochain boundaries is exactly quotienting by projective factorizations. Cancel common syzygies using full faithfulness on regular-orthogonal sources. If n+i>m the answer is the corresponding positive Ext from S to S, zero. If n+i<m it reduces to stable Hom(S,Ω^{m−n−i}S)=0 since these positive syzygies embed in projectives and Hom(S,R)=0. At equality it is the scalar stable identity. Consequently

    Ext^i(M_m,M_n) = k if i=m−n>0, and 0 in every other positive degree.

The nonzero classes compose nontrivially along decreasing index chains. Before contravariant duality they are the connecting extension classes of successive blocks in the one projective resolution of S; splicing consecutive blocks gives the longer block and the stable identity. All degree-zero maps between distinct A_n factor through projectives and compose to zero after L factors: each such map extends over P_n to A_m contained in rad P_m. This gives the common nilpotence bound across different modules as well.

For the characteristic-zero choice Z, its ordinary-to-singular self comparison is an isomorphism and its sole graded singular self-map is its scalar identity. The 180 brick has this property by the earlier comparison note, and tensoring with the scalar projective D(T) preserves it. Tensoring with Z gives a fully faithful embedding of per(Rᵒᵖ) in the singular category of B. On its regular generator this follows by the adjunction between H→Rᵒᵖ⊗H, N↦Rᵒᵖ⊗N, and restriction to H. Both functors preserve perfectness, and restriction of Rᵒᵖ⊗Z is the finite-dimensional vector space Rᵒᵖ tensored with Z. Thus the ordinary Hom comparison on that generator in every shift is an isomorphism. Closure under cones and summands gives the comparison on all perfect inputs. In particular it holds on the entire displayed family, including negative degrees, and each M_n has only its local endomorphism algebra in singular degree zero while its first positive regular degree tends to infinity. The 180 ordinary and singular self-comparison

## A finite range for each fixed geometric comparison

Let u:C→D be a functor from a finite gerbe category as in the finite group support calculation below to a finite category whose algebra kD has global dimension d. Its mapping cylinder category has the objects of C and D, the same arrows internally, arrows c→y indexed by D(u c,y), and no arrows in the reverse direction. Write T for the category algebra, i for the old inclusion and j for the new inclusion, and r for the functor retracting the cylinder onto D using u on C. For a finite self-orthogonal kD-module U put M=r*U. It is self-orthogonal: r* is the exact right adjoint of j* (the components of a map into r*U are determined by the ones in D) and j*r* is the identity. On singular categories i* and extension by zero i_* are inverse equivalences. Indeed j_! is extension by zero and preserves projectives; any complex supported on D is perfect by gldim kD=d. For an old representable P_c the quotient of the cylinder representable by j_!P_{u c} is i_*P_c, so i_* preserves all perfects and i* clearly does also. The old restriction of M is V=u*U.

Suppose M is nonperfect, hence V is nonperfect. For fixed C take homogeneous generators of the invariant even (all at p=2) group cohomology and lift the guaranteed p^{max(0,n−1)} powers as in the finite group support calculation below. Their degrees have a common finite upper bound b_C. Some lifted positive class z of degree e≤b_C acts on V with all positive powers nonzero, since some stalk is nonprojective and the fiber group ring is finite over the operators. If none of these operators were nonnilpotent on that stalk, its cohomological support would have dimension zero. For a cyclic gerbe simply take the chart period z of degree q.

There is a short exact sequence j_!U→M→i_*V. The exact old adjunction and ordinary self-orthogonality give

    Ext_T^{je+1}(M,j_!U) = Ext_C^{je}(V,V) ≠ 0,       j≥1.

Resolve U by projectives over kD in degrees −d,…,0 and apply j_!. The spectral sequence for maps from M into this bounded complex has candidate terms Ext_T^{je+1+a}(M,j_!P_a), 0≤a≤d, in total degree je+1. Each j_!P_a is projective. We conclude that **every** degree interval [je+1,je+1+d] contains a nonzero regular extension of M. In particular the first one occurs no later than b_C+d+1, uniformly over arbitrary U and all their dimensions. This is a geometric obstruction to uniformizing the finite modular constructions on one collage. It applies also when Hom_T(M,T) is nonzero.

There is a second bound for every finite EI category E. Let h count strict arrows in a longest chain of isomorphism classes of objects. Then its left and right little finitistic dimensions are both ≤h. To see this, replace E by a skeleton. The radical of the category algebra consists of strictly directed arrows and the radicals at the individual vertex group algebras, so a minimal projective cover uses only representables generated on the support or above its minimal elements. For a finite-pd module evaluate its minimal resolution at a minimal element x in the upward closure of its support. All successive projective terms are supported in that same upward closure. Only summands generated at x evaluate nontrivially there, giving projectives over kG_x, and evaluation of the initial cover is the projective cover of the stalk since there are no lower contributions. Thus the stalk is projective over its self-injective group algebra and the first syzygy vanishes there. Removing all minimal vertices successively exhausts a finite-pd module in at most h+1 steps, or pd≤h (on the last layer the module is already projective). The opposite category gives the other assertion. There is no condition on the stabilizers of the horizontal arrows.

For any finite-dimensional A and nonzero M with Hom_A(M,A)=0, vanishing of Ext_A^i(M,A) for 1≤i<h gives an exact truncated dual resolution of length h. Namely, dualize the first h+1 terms of a minimal projective resolution; they resolve the cokernel of P_{h−1}*→P_h*. The dual complex is minimal and its leftmost projective is nonzero, so the cokernel has projective dimension h over Aᵒᵖ. This is the usual grade bound by opposite little finitistic dimension, applied to arbitrary modules. In particular no fixed finite EI algebra allows unbounded first regular degrees in the family with zero regular Hom described in cones-and-euler.md. An algebra with that stronger fixed effect over any particular field has infinite opposite little finitistic dimension. [Gélinas, dual truncation and the grade bound, following Jans, source depth.tex lines 369–375](https://arxiv.org/abs/2004.04828v1)
