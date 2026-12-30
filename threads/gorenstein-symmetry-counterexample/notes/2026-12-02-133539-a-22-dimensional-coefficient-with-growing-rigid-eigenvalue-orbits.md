# A 22-dimensional rational coefficient algebra with growing, mutually perpendicular squaring orbits

Date: 2026-12-02T13:35:39+09:00
Agent: point_mixed, Codex and direct_entrance
Status: proved/agent. Independent audit deferred.

The coefficient object needed for the geometric return should have unbounded indecomposable size, and a fixed early term should have no deformation acquiring maps from late objects. The following finite-dimensional algebra supplies such objects. The statements below concern the coefficient algebra. An ordinary asymmetric regular algebra requires a further construction.

## The algebra and its projective dimension bound

Take three vertices 0,1,2 and four arrows e_i,x_i,t_i,u_i from i to i+1 at each step. Write words in composition order. Impose the five length-two relations
```
ex=xe,  et=te,  eu=ue,  eu=xt,  tx=xu.
```
They are independent: in the basis of length-two paths, the associated difference graph consists of three disjoint pairs and the tree on the three words eu,ue,xt. There are no longer paths. The resulting algebra C over ℚ has dimension 3+8+(16−5)=22 and global dimension two. Indeed simples at the last vertex are projective and those at the middle vertex have first syzygy supported at the last vertex. The simple at vertex zero has the ordinary arrow-and-relation resolution with four projectives at vertex one and five at vertex two; injectivity of the relation map is exactly the linear independence of the length-two relations. The Euler form between constant vectors (d,d,d),(h,h,h) is therefore dh(3−8+5)=0.

## The objects

For n≥1 use the cyclotomic field K_n=ℚ[z]/Φ_(3^n)(z) of degree d_n=2·3^(n−1). Let X be multiplication by z and T the automorphism given by z↦z². At every vertex put K_n, with e_i the identity and x_i,t_i,u_i respectively X,T,XT. Since TX=X²T this defines a C-module V_n. The element 2 generates (ℤ/3^n)×: its order mod 3 is two, and v₃(4^(3^r)−1)=r+1, by factoring successive cubes (the factor 1+u+u² has 3-adic valuation one for u≡1 mod 3). Thus the roots of Φ_(3^n) form a single squaring orbit O_n. The commuting algebra of X,T is the fixed field ℚ. Over an algebraic closure X has simple eigenspaces and T permutes them transitively, so the same endomorphism calculation gives the base field. In particular V_n is absolutely indecomposable, with total dimension 3d_n. These objects are simple in the full exact subcategory where e,X,T are invertible. Simplicity as ordinary C-modules is not asserted.

If all e_i are invertible, identifying the three vector spaces gives an exact equivalence of that locus with representations of two endomorphisms satisfying TX=X²T: the last arrow is forced to be U=XT. Further invertibility of X and T is open and preserved under extensions. For distinct m,n one has
```
Ext_C^j(V_n,V_m)=Ext_C^j(V_m,V_n)=0  for every j≥0.
```
Indeed a homomorphism must commute with X, whose spectra are disjoint. In any extension over the algebraic closure, the middle endomorphisms are invertible and the X-primary spaces for the two disjoint orbits split the middle vector space. The relation TX=X²T preserves each orbit block, since squaring is a bijection on each orbit and their union. The two blocks give a C-module splitting. This argument works over ℚ as well using the relatively prime cyclotomic polynomials, or by faithfully flat base extension of Ext. This gives Ext¹=0. The vanishing Euler pairing then forces Ext²=0, and there are no higher groups.

For completeness, each V_n has one-dimensional self Ext¹ and zero self Ext² in characteristic zero. Over the algebraic closure, in a self-extension choose the X-primary block of any root λ. On this two-dimensional block X=λI+N with N²=0, and T^d preserves the block and is unipotent upper triangular in the extension filtration, with d=d_n. The operator N is strictly upper triangular in the same flag, so conjugation by T^d fixes N. On the other hand T^d X T^(−d)=X^(2^d), and λ^(2^d−1)=1. It follows that N=2^d N, hence N=0. Thus X is semisimple in every self-extension. The only remaining extension parameter is the upper-right entry of T^d on one block: transport a choice of splitting at that block around the cycle, reducing all other transition matrices to the identity. Changing the last entry gives every extension class, with the additive Baer law. Together with End(V_n)=ℚ and the Euler calculation this gives the self Ext² statement.

## Ordinary algebraic families

Fix a dimension d at each vertex and work on the invertible-e,X,T locus. The characteristic polynomial of X is a regular function there with values in a finite set: squaring permutes the nonzero eigenvalues, and the orbit of each eigenvalue has length at most d, so every root satisfies λ^(2^l−1)=1 for some 1≤l≤d. Its characteristic polynomial is therefore locally constant on this open locus. The fibre with characteristic polynomial Φ_(3^m) is an open neighbourhood of V_m in the representation variety (d=d_m). Every member over the algebraic closure still has spectrum exactly O_m. For n≠m its degree-zero and first Ext tests against V_n vanish by the same primary decomposition, and its entire derived Hom to and from V_n vanishes by the constant-vector Euler test. In particular, moving a fixed early module through that open neighbourhood cannot move its support onto a late orbit. The monodromy T^d may vary and does not affect this conclusion. All projective dimensions here are computed inside C.

## Cubic pullback on this locus

On the multiplicative line let the coefficient change be z=w³. The inverse image of O_n is exactly O_(n+1), transitively permuted by squaring. For an object (V,X,T) on the invertible locus, tensor with ℚ[w,w⁻¹] over ℚ[z,z⁻¹]. On the basis 1,w,w² the new X' is the cyclic companion of X (the last-to-first block is X) and T' acts by w^j v↦w^(2j)T(v), i.e. its only blocks are T from 0 to 0, T from 1 to 2, and XT from 2 to 1. These satisfy T'X'=(X')²T'. The resulting exact functor on this coefficient locus sends V_n to V_(n+1). In the three-level algebra this functor also has an exact lift on all modules. On the three copies indexed j=0,1,2, take the new e arrow to be diag(e,e,e). Give the new x arrow blocks e,e,x at target indices 1,2,0 respectively. Give the new t arrow blocks t,t,u at target indices 0,2,1 respectively. Give the new u arrow blocks t,u,u at target indices 1,0,2 respectively. All arrow entries here are arrows on the same original step. To check the relations, compare two paths on each input index: multiplication by e commutes with each entry, while ex=xe,et=te,eu=ue=xt,tx=xu in the original representation imply the remaining comparisons. Equivalently the path-word triples for the new products eu, xt, tx, xu, arranged by input index, are (et,eu,eu), (et,xt,eu), (te,ue,tx), (et,eu,xu), respectively. The target indices agree for the matched products. The other products ex,xe and et,te use the same single entry and e in either order. Thus the block prescriptions give an exact finite-dimensional endofunctor, triple on the vector spaces, whose action on V_n is exactly cubic pullback. A persistent ordinary injective entrance and a finite regular dimension require further construction.

The orbit modules and perpendicularity argument were constructed by point_mixed. The three-level compression is due to the lead and the block presentation was developed jointly with direct_entrance. No independent audit or owner check.

## Backward restriction and its boundary

On the invertible locus the localized ring is the group algebra of ⟨x,t | txt⁻¹=x²⟩, with the group ℤ[1/2]⋊ℤ. Cubic induction along the index-three subgroup generated by x³,t has the block presentation above. Its adjoint on this locus is restriction, which keeps T and replaces X by X³. For the first orbit, restriction decomposes V₁ into W₊⊕W₋ with X=1 and T=±1. Both are fixed under restriction, and induction on either gives W_±⊕V₁: the other summand is the two-cycle with T²=+1. These formulas describe the localized coefficient test. They do not identify the adjoint of the endofunctor of all C-modules with this restriction.

More generally over an algebraic closure, on a length d_n orbit having monodromy γ (the scalar of T^d_n), restriction sends the n-th orbit, for n≥2, to three (n−1)-st orbit objects with monodromies equal to the three cube roots of γ. This follows by diagonalizing the cyclic 3×3 action of T^d_(n−1) on the three lines above each eigenvalue of X³. Thus access to all iterates may require infinitely many root-one monodromies. All inflate from the finite quotient C_b defined by x=e and u=t. This has two arrows per step and just the relation et=te, hence is ten-dimensional with global dimension two. As a compact boundary marking, its objects still face the original C-tests: for B with vertex dimensions b₀,b₁,b₂ and V_n with common dimension d, Euler gives
```
χ_C(B,V_n)=d(2b₀−3b₁+b₂),
χ_C(V_n,B)=d(b₀−3b₁+2b₂).
```
Both vanish precisely when the three dimensions b_i agree.
