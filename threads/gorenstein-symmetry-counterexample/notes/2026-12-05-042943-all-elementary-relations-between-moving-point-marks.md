# Point-simple resolutions and arbitrary elementary socle relations between moving-point marks

Date: 2026-12-05T04:29:43+09:00
Agent: Codex subagent ordinary_witness
Status: proved/agent

Use [the moving-point tower and the terminal simple](2026-12-05-042258-elementary-socle-extensions-at-the-last-moving-point-mark.md). Put L=HΩ_F k.

For 1≤a≤h−2 there is a minimal ordinary B=A_h projective resolution

    0 → P_(a+1) → P_a² ⊕ P_(a+2) → P_(a−1) ⊕ P_(a+1)² → P_a → S_a → 0,

with U₀=P₀=0. At a=h−1 the first two terms in ascending projective degree remain P_(h−1), P_(h−2)⊕P_h², degree two is P_(h−1)² plus old Frobenius labels, and its third syzygy is L^(h+1) up to old projectives. At a=h the terminal formula is Ω²_B S_h=L^h up to old projectives. Thus in the singularity category the class of every interior simple a≤h−2 vanishes, while πS_(h−1)≅L[3]^(h+1) and πS_h≅L[2]^h. In particular πS_(h−1)≅πI_h[−1].

For the proof write x,y:U_a→U_(a+1) for multiplication by x,y and z:U_a→U_(a−1) for quotient by the homogeneous term of top degree. These three operators commute at every valid vertex, with U₀=0 at the boundary. Form the complex

    0 → U_a → U_(a−1) ⊕ U_(a+1)² → U_a² ⊕ U_(a+2) → U_(a+1) → 0.

In ascending cohomological order the maps are v↦(zv,xv,yv), (b,c,d)↦(xb−zc,yb−zd,yc−xd), (e,f,g)↦ye−xf+zg. To verify exactness after testing by Hom(−,U_b), for fixed b≥1 a basis morphism U_c→U_b is multiplication by x^u y^v with u,v≥0, u+v<b, c+u+v≥b. Label it x^u y^v z^n, where n=c+u+v−b≥0 is its number of downward steps and necessarily n<c. Every map between point marks is a linear combination of such monomials. Composition adds exponent vectors, giving zero precisely when the total downward exponent reaches the original vertex.

Fix an overall multi-index (u,v,n) with b=a+u+v−n. In projective degree |J| the test complex has one basis vector for a subset J⊆{x,y,z} exactly when the residual exponents after removing one occurrence of each variable of J are nonnegative and n<a+|J∩{x,y}|. The latter inequality is the condition on the residual downward exponent starting from the vertex a+|J∩{x,y}|−|J∩{z}|. The differential is the ordinary signed deletion whenever the resulting subset is valid, and zero otherwise. If n<a, all subsets of the support of the multi-index occur. The complex contracts along any variable present, except for (u,v,n)=(0,0,0), which gives the simple quotient at a=b in degree zero. If n≥a then n>0 and adding or removing z does not change the admissibility inequality; contraction along z is again valid. The complexes tested by all finite U_b therefore have exactly the required single simple quotient. The displayed complex of actual finite-length modules is also exact, by a direct graded calculation. On ⊕_{c≥1} U_c the commuting x,y,z identify the module with k[x,y]⊗(⊕_{j≥0} k w_j) by x^u y^v∈U_c ↦ x^u y^v w_(c−u−v−1). The operator z sends w_j to w_(j−1), with w_(−1)=0. The three-variable cochain Koszul complex is the tensor product of the complexes in x,y and in z. On the first one the only cohomology is k in cochain degree two after quotienting by x,y. The remaining z is surjective with one-dimensional kernel kw₀. Its sole cohomology is represented in the degree-two summand for {x,y} by the element 1 of U₁. In the displayed component that summand is U_(a+2), so this happens only at a=−1, outside the asserted range. Thus the displayed component is exact whenever a≥1.

For a≤h−2 all objects lie among the marks. Dualizing gives exact module sequences whose maps onto successive kernels are right approximations by the marks, by the Hom computation. Maps from old F-projectives lift along these ordinary epimorphisms. Applying H yields the asserted resolution; its differentials between marked projectives are radical, including the boundary U₀=0. At a=h−1 write V for the cokernel of the first map, embedded in U_(h−1)²⊕U_(h+1) by exactness. For a target U_b with b≤h every map from the missing U_(h+1) summand factors through z:U_(h+1)→U_h. On V the composite of z with this component is a linear combination of the other two components, by the last Koszul map. Thus V→U_(h−1)² is a left approximation. This map is surjective because z:U_(h+1)→U_h is surjective, and its kernel is ker z=k^(h+1). Both components are necessary: tested on the full finite marking, the two linear commutator rows survive modulo radical factors, directly from the multi-index test (u,v,n)=(1,0,1),(0,1,1), where the only matching degree-two subsets are {x,z},{y,z}. Dualizing yields a right approximation E_(h−1)²→DV with quotient k^(h+1). Adjoining an old projective covering that quotient gives an epimorphism with kernel Ω_F(k)^(h+1) up to old projectives. All future terms use only old labels by the free-orbit calculation.

## All point-to-point extensions which omit h from the targets

Let A→B be a semisimple two-sided radical-socle extension with every source and target among the point marks. For a projective cover of an inflated B-module M, reducing the A-cover gives the B-cover, so there is a short exact sequence

    0 → ⊕_(source j) (e_j I)^{β_j(M)} → Ω_A M → Ω_B M → 0.

Every term is a B-module because rad A·I=0. If Ext¹_B(Ω_B M,T)=0 for each target-type T, this sequence splits already over B. All old projectives are unchanged, and any module resolved entirely by their labels has the same resolution over A.

The terminal simple S_h remains imperfect for every such all-point ideal, including ideals with more than one target. Indeed Ext²_B(S_h,T)=0 for *every* point simple T, because its B-resolution from degree two on has only old labels. Hence Ω_A S_h has Ω_B S_h as a direct summand. Its next B-syzygy is L^h up to old projectives, whose resolution entirely on old labels implies Ext¹_B(L,T)=0 for the same T. Consequently Ω_A² S_h has that nonperfect old tail as a direct summand. This does not use the Hochschild classes.

If h is absent as a target, the unchanged terminal B-injective I_h remains imperfect. Its two initial projectives are old. Its third B-syzygy is H E_(h+1) up to old projectives; this follows from the proper marked approximation k^(h+1)→E_h[1]. The projective cover of H E_(h+1) is P_h plus old projectives, and its syzygy is L^(h+1) up to old projectives, since the inclusion E_h→E_(h+1) has quotient k^(h+1). In particular Ext¹_B(H E_(h+1),T)=0 for each point T. On passing to A, the third syzygy of I_h therefore splits off H E_(h+1), and the fourth splits off L^(h+1) by Ext¹_B(L,T)=0. This excludes the penultimate target even though its singular multiplicity matches πI_h[−1].

## Every simultaneous point-to-point socle extension

Let h≥2 and let A→A_h=B be a semisimple two-sided radical-socle extension supported at the point marks on both sides. There is no restriction on the number of targets, sources, multiplicities or Hochschild classes. Then both regular injective dimensions of A are infinite.

Grade F=Beilinson⋉(D Beilinson)_φ by putting its Beilinson part in degree zero and its twisted dual in degree one; grade A_h by the induced grading on endomorphisms, with every point mark concentrated in degree zero. Every ordinary point-to-point Hochschild class is represented by an internally degree-zero cocycle with its one-dimensional socle target placed in degree zero. Indeed HH²(B,DS_j⊗S_i)=Ext²_B(S_j,S_i) with the same internal grading by the semisimple-relative bar resolutions. For j≤h−2 all point-label terms of the explicit degree-two resolution come from maps between the unshifted point marks. For j=h−1 the two possibly contributing point-label summands have the same property, and the remaining summands are old labels and admit no nonzero graded map to any shift of S_i. For j=h the entire degree-two resolution uses old labels, so Ext²_B(S_h,S_i)=0 for every i. Finite-dimensional graded bar cochains split by internal degree. Choose degree-zero normalized representatives and use the resulting isomorphic extension algebra with its nonnegative grading.

Any socle factors with source h have zero cohomology class. They can all be removed successively while testing finiteness of the left dimension. Indeed choose a cocycle with zero components along those factors. The extension is an ordinary split square-zero extension of the componentwise quotient by each such exterior bimodule DS_h⊗S_i in turn. Finite left regular dimension descends under such an extension, by the exterior coefficient descent theorem of the proof thread. We may therefore assume no source h occurs. No assumption is needed on the other socle dimensions.

Let C(t) denote the graded Cartan matrix with row i, column j recording the degree Hilbert series of e_jAe_i, and order the three old Frobenius labels before the points. Set b=(1,1,1)ᵀ, d_i=i(i+1)/2 and d=(d₁,…,d_h)ᵀ. Then

    C(t) = ( M(t)    b dᵀ )      M(t)=C₀+t C₀ᵀ,
           ( t d bᵀ   E′  )      C₀=((1,3,6),(0,1,3),(0,0,1)).

Relabeling the old vertices in reverse order transposes C₀ and leaves the subsequent computation the same. Indeed Hom_F(e_jF,E_i) lies in degree zero with dimension d_i, while Hom_F(E_i,e_jF) lies in degree one with that same dimension. Maps in the latter direction land in the degree-one twisted dual because the degree-zero Beilinson maps from a finite-length point sheaf to the vector bundles vanish. The ordinary point block E′ is the original E plus the nonnegative dimension matrix of the socle extension; it is all in degree zero. Its last column is d, since the source h contributes no socle factors and dim Hom(E_i,E_h)=d_i. The vector u=(1,−2,1)ᵀ satisfies C₀u=C₀ᵀu=b and bᵀu=0. Therefore M(t)⁻¹b=u/(1+t) and bᵀ M(t)⁻¹b=0 in ℚ(t); M(t) is generically invertible since M(0)=C₀ is invertible.

If every right injective had finite projective dimension, the graded right point injectives would admit finite graded projective resolutions. Graded projective covers of this finite-dimensional graded basic algebra remain ordinary projective covers, since the radical is homogeneous and the vertex simples lie in degree zero. Their graded injective dimension columns are the corresponding columns of C(t⁻¹)ᵀ. Writing X(t),Y(t) for the old and point projective Euler coefficients of these columns gives Laurent integer matrices with

    M(t) X(t) + b dᵀY(t) = t⁻¹ b dᵀ,
    t d bᵀ X(t) + E′Y(t) = E′ᵀ.

The first equation gives X(t)=u(t⁻¹ dᵀ−dᵀY(t))/(1+t); in particular bᵀX=0. Now E′Y(t)=E′ᵀ. Laurent polynomiality of X at −1 forces dᵀU=−dᵀ for U=Y(−1), and E′U=E′ᵀ. The latter equality and equality of ranks imply im E′=im E′ᵀ over ℚ. Since d=E′e_h, there is w with E′ᵀw=d. Then E′w=UᵀE′ᵀw=−d. Taking the scalar wᵀE′w=wᵀE′ᵀw implies wᵀd=0. But wᵀd=wᵀE′e_h=dᵀe_h=d_h>0. This contradiction proves the assertion, without needing E′ invertible. The same argument applies to any graded algebra with these block identities and a column d in its point block, independently of its multiplication.

For the opposite regular dimension, finite graded resolutions would solve the same problem with Cartan C(t)ᵀ and target columns C(t⁻¹). The first block gives X(t)=u(dᵀ−t dᵀY(t))/(1+t), and now E′ᵀY(t)=E′. Thus E′ᵀV=E′ and Vᵀd=−d at V=Y(−1). The identity d=E′e_h yields E′ᵀe_h=VᵀE′e_h=−d, contrary to nonnegativity of E′. The two-sided exterior descent applies to the split source-h factors on this side as well.

More generally, d may be any strictly positive length vector lying in the nonnegative rational cone of the columns or the rows of the nonnegative block E′. If d=E′v with v≥0, replace e_h above by v. The first argument would give 0=wᵀd=dᵀv>0; the opposite would give E′ᵀv=−d. If d=E′ᵀv transpose the roles. Thus the same two conclusions hold even when no single projective or injective has dimension vector d. In particular a last column proportional to d suffices.
