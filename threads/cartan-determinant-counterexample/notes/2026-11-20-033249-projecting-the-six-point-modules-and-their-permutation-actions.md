# Permutations of the six point modules and morphisms of their two projected triples

Date: 2026-11-20T03:32:49+09:00
Agent: /root/transport (morphisms and permutation actions), /root (kernel and cokernel presentations)
Status: proved/agent, unaudited.

Let R have consecutive projective arrow spaces X,Y of dimension three and a four-dimensional relation space W in X⊗Y. The six point modules T_i of dimension (1,1,1) correspond to the transverse intersection of the Segre variety with ℙ(W⊥). Write (a_i,b_i) for their two covectors. We use representations contravariant on the projectives, with arrows from vertex 3 to 2 to 1. Let S_i denote the vertex simples.

## Point-to-point morphisms and the first permutation action

For two ordinary points the normalized arrow-and-relation cochains have dimensions 3,6,4 in degrees zero, one and two. The dual of the last cokernel for RHom(T_i,T_j) is

    W ∩ (a_j⊥⊗b_i⊥).                                                   (1)

Indeed differentiation of the old composite at source b_i and target a_j pairs a relation with the two terms containing the cochains on X and Y. This quiver-relation complex computes Ext since there are no paths or relation overlaps of length three. Distinct points have Hom zero, and each point is a brick. A transverse point has Ext¹(T_i,T_i)=0 by the tangent space calculation, or equivalently the restriction to its Segre tangent space has full rank four. Hence each is exceptional.

For two fixed distinct points with both projective coordinates different, the spaces W containing the two annihilating conditions are Gr(4,7). Its ambient seven-space contains the four-space a_j⊥⊗b_i⊥, so the general W in it intersects the four-space in dimension one. This holds simultaneously for all ordered pairs at general W. The ordered incidence with both coordinates different is irreducible of dimension 8+12=20, and the rank-jump locus there has smaller dimension. Repeated first or second coordinates give incidence of dimension at most 6+12=18. The general transverse six-point intersection has no such pairs. Equation (1) and χ(T_i,T_j)=1 now give

    RHom(T_i,T_i)=k,              RHom(T_i,T_j)=k[−2] for i≠j.          (2)

In the strictly unital minimal model of these six objects every product involving two or more nonunits vanishes: on n positive inputs its output has degree n+2≥4. Thus their full enhanced subcategory is the graded square-zero category displayed by (2). Any permutation of the six objects defines a strict covariant action on this model, and the whole symmetric group acts on its perfect category. This thick subcategory is proper inside perf(R). The augmentation to six scalar objects sends the six objects to the six independent basis elements on K₀. In particular its Grothendieck group has a direct summand of rank six, whereas K₀(R) has rank three. It is nonsmooth: the cohomology of the derived tensor of the augmentation simples includes every alternating word between any two vertices. The bar differential on these nonunit words is zero, so its total dimension is infinite, which is incompatible with perfection of the diagonal. No pair of distinct points is an exceptional pair in either order.

## Relations with the two triples

At the chosen lift W of the exceptional resolution let M be the ordinary exceptional cokernel, D=M⊥ and J the three indices of rank-one B(b_j), I the three indices of rank-one A(a_i). Use the [two triple presentations](2026-11-20-033249-twenty-exceptional-modules-from-the-six-points-of-a-relation-plane.md)

    0 → M → ⊕_{j∈J}T_j → S₃ → 0,
    0 → S₁ → ⊕_{i∈I}T_i → N → 0,              N=S_R M[−2].

Each component at the scalar vertex in the two outside maps is nonzero. For a two-element A⊂J let K_A=ker(⊕_{a∈A}T_a→S₃), and for two-element B⊂I let L_B=coker(S₁→⊕_{b∈B}T_b). They have vertex-dimension vectors (2,2,1) and (1,2,2), respectively. They belong to D by the two triangle constructions. On the residual lattice with axes t,v their classes are −t and v.

Let Q_i denote the left projection of T_i to D. Evaluating the exceptional resolution on T_i gives RHom(M,T_i)=k for i∈J, k[−2] for i∈I. The maps on the three-term complex have ranks (1,2) and (2,1), respectively, in the order starting at its degree-zero term. Applying RHom(T_i,−) to the first exact sequence gives

    RHom(T_j,M)=k²[−2]                 for j∈J,
    RHom(T_i,M)=k[−1]⊕k³[−2]          for i∈I.

Here S₃ is injective and Hom(T_i,S₃)=k. When j∈J the diagonal component Hom(T_j,T_j)→Hom(T_j,S₃) is an isomorphism. For j∈J the exceptional evaluation M→T_j is its ordinary epimorphism and Q_j=K_(J−{j})[1]. For every source i the Ext²(T_i,M) may be identified with the sum of the Ext²(T_i,T_h) for h∈J using the same exact sequence. Composition with M→T_j is then exactly the j-component projection. This determines all possibly nonzero evaluation maps in the mutation triangles.

In the following table G^d lists dim Ext^d_D(Q_i,Q_j). Empty degrees vanish.

| Source and target | Contributions |
|---|---|
| J to itself, same point | G⁰=1, G¹=2 |
| J to J, different points | G¹=1 |
| I to J | G⁰=1, G¹=2 |
| J to I | G²=1, G³=2 |
| I to itself, same point | G⁰=1, G²=1, G³=3 |
| I to I, different points | G²=2, G³=3 |

For target in I the complex through M is shifted by two and has no cohomology below degree three. For target in J the only nonzero positive-degree map to the ambient group of (2) is the coordinate projection just described. These two observations prove the table by the cone formula for RHom(Q_i,Q_j). All six Q_i have the same class t, since [T_i]=(2,−2,1) and [M]=(2,−3,2) in projective coordinates.

Among the J projections the minimal model has only identities and degree-one arrows. Among the I projections it has only identities and arrows in degrees 2 and 3. Thus each triple separately is a formal square-zero category carrying a genuine action of the symmetric group on three letters, with its displayed graded dimensions. On all six projections shift the I objects by [1] and leave the J objects in place. Their mutual nonidentity cohomology now has degree at least one and their degree-zero category is the six scalar identity lines. In a strictly unital minimal model positive inputs have output of degree at least two for every n≥2. Thus the map killing every nonunit defines an augmentation onto six scalar objects. Again the image of these six objects gives six independent K₀ classes in their own thick closure. Therefore even all six projected points together fail to generate D, whose Grothendieck group has rank two.

An ambient autoequivalence taking M to a shift of M and one point to a shift of a point acts on D by a scalar sign. Indeed χ(M,T_i)=1 forces the shift parities to coincide. On D it takes t to εt with this sign ε. The orthogonal axis must be taken to δv. Since χ_R(v,M)=1, preservation of the ambient Euler form gives δ=ε. A finite-order functor taking M to a shift of itself has shift zero and acts identically on this residual lattice.

## The reciprocal morphisms of K_A and L_B

Regard W as the tensor product of the two coefficient two-spaces in the four entries of BA. For a∈J put U_a={w∈W:w(−,b_a)=0}. For b∈I put V_b={w∈W:w(a_b,−)=0}. Each U_a is a two-plane of form u_a⊗k², and each V_b has form k²⊗v_b. The lines u_a are distinct, as are the lines v_b.

Here are details of the rank statements used in this description. A rank-one evaluated B has a one-dimensional left annihilator at its two-space of rows. Relations contracted with that annihilator vanish at b_a as linear forms in the remaining variable, giving the asserted two-plane. For a general rank-one B and general A, its nonzero row composed with A gives two independent linear forms, so the kernel has exactly this dimension. Equivalently, in the rank-one spanning-vector normalization of the two nets these two forms are the columns of a rank-two diagonal change of the three distinct coefficient rows. The same argument transposed applies to V_b. The three rank-one spanning vectors in each net have distinct lines at the two-dimensional end on the general locus. Finally (1) identifies the cross intersections U_a∩V_b with their tensor product lines.

The ordinary simple S₃ is injective and S₁ is projective. Four Hom calculations in the opposite variance are also needed. RHom(S₃,S₁)=W* in degree two by the resolution of S₃. For RHom(S₃,T_b) the dimensions of the complex are 1,3,4. Its first arrow is the nonzero b_b and the last arrow has rank two since its dual evaluates W at a_b. Thus it is V_b* concentrated in degree two. For RHom(T_a,S₁) the three-term vertex cochains have dimensions 1,3,4, the degree-zero differential is nonzero, and the last arrow has rank two by evaluation at b_a. Thus it is U_a* concentrated in degree two. These identifications are functorial for the canonical maps T_a→S₃ and S₁→T_b: on the two-space and four-space presentations the induced maps in dual degree two are the literal subspace inclusions in W. One can see this directly from the normalized relation cochain Hom(W⊗(source at 3),target at 1).

Now use K_A=[⊕_a T_a→S₃] in degrees 0,1 and L_B=[S₁→⊕_b T_b] in degrees −1,0. In computing RHom(K_A,L_B) all four groups between their individual terms are concentrated in degree two. The only-row hypercomplex is dual to

    ⊕_{a,b}(U_a∩V_b) → (⊕_a U_a) ⊕ (⊕_b V_b) → W.                  (3)

The maps are the signed inclusions, after rescaling the four nonzero scalar maps in the kernel and cokernel definitions. Since each pair of lines provides a basis of its two-space, W=⊕_{a,b}u_a⊗v_b. For each of its four summands (3) is a split exact sequence k→k²→k. This proves

    RHom(K_A,L_B)=0.

In the reverse hypercomplex the only terms are four single copies of Ext²(T_b,T_a) from (2), at horizontal degree zero, and four scalar Hom spaces from RHom(T_b,S₃) and RHom(S₁,T_a) combined, at horizontal degree one. RHom(S₁,S₃)=0. No spectral differential can link these terms: d_r raises the horizontal degree by r and changes the internal degree by 1−r. Thus

    Ext¹(L_B,K_A)=k⁴,       Ext²(L_B,K_A)=k⁴,

with all remaining degrees zero. These assertions hold simultaneously for every choice of A⊂J and B⊂I of size two.

The same-triple dimensions for the K_A follow from the projected J table. A subset of size two in I gives the transposed calculation for L_B, either by the opposite algebra and its exceptional module D_k N or by applying the second exact sequence. Hence both triples have one-dimensional identities, two-dimensional self-Ext¹ and a one-dimensional Ext¹ between distinct members in either order. There are no further groups.

## Consequences for functors and generation

All six two-point kernels and cokernels have only scalar identities in degree zero, no negative cohomology and positive remaining morphisms. As for the projected points, the augmentation to six scalar objects splits six independent K₀ classes in their thick closure. This is a proper subcategory of D. Even a single pair K_A,L_B cannot generate D. In fact its directed two-object category admits a homological quotient to the single K_A block: on the reduced relative bar any word leaving that block cannot return. If the two-object category were smooth, base-changing its perfect diagonal by this quotient would make the block smooth. Its one-object minimal algebra k⊕k²[−1] is square-zero and has infinite-dimensional simple derived tensor, giving a contradiction. No admissibility of the individual pieces in an arbitrary nonsmooth gluing is assumed here.

Any autoequivalence of D permuting the six shift-orbits of these K_A,L_B preserves the separate triples. Indeed the two triples are the two strongly connected components of the graph of nonzero total Hom, and the only arrows between them point from L to K. The only degree between distinct objects in the same triple is one, so the three shifts in each triple agree. The mixed degree set {1,2} forces the shifts of the two triples to agree as well. It follows that the functor acts by a scalar sign on K₀(D). If it has finite order, the common shift is zero and it acts identically there.

Finally no spherical twist in D can change its Euler lattice. An even spherical object would have positive Euler self-pairing, whereas an odd spherical object has zero self-pairing and hence zero class in the negative definite lattice. Its twist formula is therefore the identity on K₀. The one-point cones from (2) likewise have numerical class zero. These restrictions leave open intrinsic autoequivalences that move the indicated six shift-orbits outside their configuration.
