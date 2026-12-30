# Point multiplicities and directions in a marked pencil

Date: 2026-12-02T09:28:14+09:00
Agent: Codex, receiver
Status: proved/agent, with finite computations verified-computationally over ℚ.

Work over the rationals. Let F be the twisted trivial extension of the Beilinson algebra of the plane, with diagonal projective automorphism σ=(1,2,3). The ordinary algebra is the endomorphism algebra of the basic generator consisting of the F-projectives, the indicated finite-length modules at p=[1:1:1], and both line sheaves O_L(1), O_L(2) on each branch through p. Right approximations below compute projective dimensions of right injectives, equivalently the left regular injective dimension. Applying the same procedure after reversing arrows computes the right regular injective dimension. All three old injectives are projective on their respective sides.

## A criterion with arbitrary point modules

Write G=(dim Hom(M_i,M_j)) with sources in the rows, d_i=length(M_i), and let s_L have entries dim ker(ℓ_L:M_i→M_i), where ℓ_L is a local equation of the branch. For nonsingular G set a=G⁻¹d. Integral graded Cartan matching is equivalent to these three conditions.

1. The point equations are d+Gᵗa=Σ_L s_L.
2. The line equations are s_Lᵗa=m−1 individually.
3. C(1)ᵗC(1)⁻¹ is integral, where C is the return-graded Cartan matrix with source rows.

In particular, finiteness of either regular dimension requires **dᵗG⁻¹d = m(m−1)/2**. This number can be computed before choosing any branch directions.

For a proof, use the old projective and line-pair blocks B,V and A in the December 2 line-count note. Each line-to-point block has both rows s_Lᵗ. The point-to-line block vanishes by purity. Solving the triangular system Hx=Uᵗ gives the point block avᵗ and gives rows −a₀ᵗ+(s_Lᵗa−2)vᵗ and a₀ᵗ+(1−s_Lᵗa)vᵗ for each branch, where a₀=(2,1,0)ᵗ and v=(1,1,1)ᵗ. Thus in P=B+z(Bᵗ−UH⁻¹Uᵗ) the correction has shape A₀ vvᵗ+m(va₀ᵗ−a₀vᵗ) for a scalar A₀. The identities for vᵗP⁻¹ and a₀ᵗP⁻¹ in the line-count note hold for every A₀, by multiplication (vᵗ B⁻¹v=a₀ᵗ B⁻¹v=0). The old projective coordinates of point row i in C* C⁻¹ therefore equal
`[d_i−z((Gᵗa)_i−Σ s_{L,i})] (1,−2,1)/(1+z)`.
The twist-one branch has old coordinates `((1+z)a₀ᵗ−z(s_Lᵗa−2)vᵗ)P⁻¹`; the two twists differ by the constant row (1,−2,1). Cancelling the poles at −1 gives the two stated equations. The old coordinates of every proper row are then constant. The remaining coordinates equal (Hᵗ−pU)H⁻¹ row by row, hence they are constant as well. The old rows are z⁻¹ multiples of old projective rows. Integrality can therefore be checked at z=1. The determinant ratio is z⁻³ since det C=(det G)(1+z)³ and det C*=z⁻³ det C. Integral Laurent containment in either direction yields equality. Pairing the point equation with a and using the line equations gives the displayed numerical condition.

For a radical-square-zero point module, the pair of matrices from top to common socle determines a Kronecker pencil. A preprojective or preinjective block of dimension (n,n+1) or (n+1,n) has s_L=n+1 on every line. An indecomposable (n,n) regular block with rational direction has s_L=n generically, and n+1 on that one direction. The simple has s_L=1. Consequently, for nonsingular G the vector d+Gᵗa−m s_generic recovers the exact directions which must occur among the branches. The triangular-number identity bounds and determines the possible positive integer m. For a regular block with unsplit irreducible direction no rational branch gives a rank drop.

## The escaping-point test

For the chosen rational pencil every nonzero power of σ moves p off each branch. The first two branches Y=X and Z=X have this property immediately. On Y=(k+1)Z−kX with k≥1, it follows from 2^j+k=(k+1)3^j having no nonzero integer solution, by comparing each side for j>0 and j<0 separately.

Put P_t=k(σ^t p) as an ordinary F-module. If in a minimal relative resolution on the original side a target has Ω^b P_1 as a stable direct summand with b≥−2, that target has infinite relative projective dimension. Indeed for d≥0, stable maps from a mark M to Ω^{d+b}P_1 come from Ext^{3k−d−b}(M,(σ^k)_*P_1⊗O(−3k)); only k≥0 may contribute, as d+b≥−2. All these supports are disjoint. Hence each relative cover of this summand is an ordinary projective cover, and stable selfinjectivity keeps it nonprojective in every degree. Dualising gives the corresponding opposite test for Ω^b D(P_{−1}). Specifically, the stable Hom terms now involve Ext^{3k−d−b}(P_{−1},(σ^k)_*M⊗O(−3k)), whose supports are disjoint because σ^{−1−k}p misses every marked support. The argument uses only the orbit-category formula on the marked objects and their shifts.

For a direct summand computational certificate, if Z has local endomorphism algebra with residue field Q, rank of the pairing Hom(Z,X)×Hom(X,Z)→Q obtained by taking the trace of a composite at any nonzero vertex of Z equals the multiplicity of Z as a summand of X. In the Krull–Schmidt quotient the pairing is the dot product on the copies of Z, up to the nonzero scalar dim Z_v; every radical endomorphism is nilpotent and has trace zero. Independent columns of this pairing give a split surjection X→Z^a, permitting large relative kernels to be tested after removing already marked summands. Every orbit-point detector used here has local residue Q, since F is selfinjective, the stable endomorphism ring of the point is Q, and its chosen syzygies have no projective summands.

## Finite computational scope

The pencil pool comprises the simple, six preprojective/preinjective blocks of sizes 1, 2, 3, six regular (1,1) blocks of directions (0,1), (1,0), (2,1), (3,1), (1,1), (−1,1), and two size-two Jordan pencils with directions (1,0),(1,1). The labels E1,E2,E3 in the scripts mean the two-top/one-socle family and its successive preinjectives (n+1,n); U1,U2,U3 are their transposes. T labels are regular pencils with top and socle dimension one. The ordinary Hom table agrees entrywise with the sum of the five-sheet homogeneous dimensions. Native radicals and native isomorphism tests certify pairwise inequivalence and split local endomorphism rings for the 15 inputs. For indices t≥0 the branches in the fixed census are Y=X, Z=X, followed by Y=(k+1)Z−kX, k=1,…,5 in order.

## Singular point matrices

Let n=(1,−2,1)ᵗ. Eliminate the branch blocks A, followed by the old three-by-three block, working over Q(z). After eliminating the branch blocks the two off-diagonal blocks are v(d−Σs_L)ᵗ and z d vᵗ. In the remaining old block P₀ one has P₀n=(1+z)v and vᵗn=0. Hence the final point Schur complement is G even when G is singular. In old,branch,point order the right nullvectors of C are exactly
```
(−n (d−Σs_L)ᵗc/(1+z), (1,−1) s_Lᵗc at each branch, c),  Gc=0.
```
For C* the vectors are (−n dᵗc/(1+z), 0 at each branch, c) with Gᵗc=0. Containment of Laurent lattices implies equality of rational spans since these matrices have the same rank. It follows that a necessary condition on either side is ker G=ker Gᵗ, and every s_L annihilates that common nullspace. The same argument using reciprocal transposes applies to the other orientation.

Assume also that d annihilates the common nullspace. An integral unimodular change of basis of the points in both arguments now splits a zero block off the full Laurent matrix. To construct it, take the rows of the Hermite normal form unimodular multiplier corresponding to the zero rows of G, which give a saturated integral basis for the common radical. All old-to-point, point-to-old and branch-to-point couplings vanish on these rows and columns by the hypotheses. The nonsingular theorem and determinant ratio apply to the residual matrix. Equivalently choose any solution of Ga=d. All three numerical equations descend to the nondegenerate part with this value of a, and ordinary integrality is tested after the same radical has been split off. Thus the exact test adds no specialization assumptions.

For all 260 singular subsets in the 15-module pool, native Hom dimensions show that 140 have unequal kernels and the remaining 120 all satisfy the d orthogonality assumed above. Across **every number of distinct rational branches and every pattern of incidence** with these six rational regular directions, exactly 367 nonsingular and 40 singular labelled patterns pass the full graded Cartan test. There is one pattern with two branches, 400 with three branches and six with four branches. There are no other counts. The 40 singular survivors mark either E1 or U1 and three distinct regular (1,1) modules with their three directions incident. This upgrades both localized survivors for the fixed pencil to exact Laurent equality. The arbitrary-direction census specifies only incidence; infinitely many actual choices of unmarked directions can realize a numerical pattern.


Use the twisted Beilinson trivial extension over Q and the 15 point modules in the accompanying pencil criterion. Take m successive branches from the fixed list Y=X, Z=X, Y=2Z−X, Y=3Z−2X, …, Y=6Z−5X, marking O_L(1),O_L(2) on each. The exact integral Laurent Cartan test selects 57 out of 229,369 choices with one to fifteen marked point types and 1≤m≤7. For 51 survivors both regular injective dimensions equal four. Both dimensions are infinite for the remaining six. They have the following point marks.

* With three branches, use the three regular (1,1) modules pointing along the branches, or use the (1,2) pencil together with any two of those directional modules.
* With four branches, use the simple, the (3,2) pencil, and either one of the two nonincident directional modules (1,1) or (−1,1), where these coordinates give the tangent direction.

This classifies the full fixed census. Both inequalities of graded Cartan lattices fail on the other 229,312 choices, so their two regular dimensions are also infinite. The arbitrary-incidence count 407 in the accompanying criterion concerns Cartan equality. The regular-dimension calculations here concern the displayed rational lines.

## Reduction to the left simples

Write F for the selfinjective host, G for the marked generator and Λ=End_F(G), with the convention that Hom_F(G,X) is a right Λ-module via precomposition. The three host projectives give projective-injective Λ-modules. For an indecomposable nonprojective mark M, let X=τ_F M be the native DTr. The established relative-approximation formula in the December 2 phase-repair notes identifies the second syzygy of its corresponding right Λ-injective with Hom_F(G,X), up to projective summands. For the displayed primitive dimensions at and above three the projective ambiguity has no effect. The first minimal right add(G)-approximation A→X gives the next syzygy Hom_F(G,Y), Y=ker(A→X). The relative projective cover certificate checks its surjectivity and minimality through exact Hom ranks. An exact right approximation with zero kernel, or X already in add(G), ends the resolution at degree two. Apply the same argument to the dual modules over Fᵒᵖ for the other side.

Only the projective dimension of Hom_F(G,Y) remains to be tested in the finite cases. Choose a vertex W of the category add(G). In the vector spaces rad(W,Z)/rad²(W,Z), for all indecomposable summands Z of G, choose bases and assemble their representative maps into δ:W→V. Thus the map of covariant representables Hom(V,−)→Hom(W,−) has image the radical and cokernel the simple left Λ-module attached to W. Indeed the categorical radical on the finite additive generator is nilpotent. Set T=coker δ, choose a left add(G)-approximation T→A, set U=coker(T→A), and choose a left approximation U→B with cokernel Z. These maps complete the beginning of a projective resolution of that left simple:
```
Hom(B,−) → Hom(A,−) → Hom(V,−) → Hom(W,−).
```
For example, the kernel at Hom(V,−) consists exactly of maps factoring through T. Surjectivity from Hom(A,−) on this kernel is the defining approximation property. The same argument at Hom(A,−) gives the next projective.

Write h(N)=dim Hom_F(N,Y). Tensoring these representables with the right Λ-module Hom_F(G,Y) evaluates them at Y. Exactness of Hom(−,Y) on a cokernel at its first two terms now gives
```
β₁(W)= h(T)−h(A)+h(U),
β₂(W)= h(U)−h(B)+h(Z).
```
These are the dimensions of the first two Tor groups with the simple at W. This rank formula does not require A→U or B→Z to split. In the native checker we obtain the left approximations by dualizing right ones, keeping the opposite projective order when converting their terms. If there are no outgoing irreducible maps at W its covariant simple is projective, and both ranks vanish.

For every finite record and every W the second rank vanishes. Minimal projective resolutions over the finite-dimensional algebra then imply pd Hom_F(G,Y)≤1. If any first rank is positive, this dimension is exactly one. If Y≠0 and all first ranks vanish, this module is projective. Thus the replay reports the exact dimensions, using only first relative kernels and finite native Hom ranks. It checks at least one primitive with projective dimension four on each side of each listed algebra. Finite dimensions of right injectives give the left regular injective dimension, and finite dimensions of left injectives give the right regular injective dimension.

## The escape calculation

Let P_j be the skyscraper at σ^j p. For the six infinite cases the native certificate finds Ω⁻² P₁ as a direct summand of a relative target for a proper right injective. In the opposite calculation the target contains Ω⁻² D(P₋₁). In the three-branch cases this is already the degree-four target, and in the four-branch cases it is the degree-five target. Splitting is certified by the rank of the trace pairing on the Hom spaces in both directions. Since every nonzero σ-power of p lies off every line of this fixed pencil, all subsequent stable Hom from the marks to the successive ordinary syzygies of these summands vanish. The orbit-category proof and the splitting criterion are above. No eventual pattern is extrapolated from a truncated resolution.


## A transversal through the next orbit point


Let p=[1:1:1] over Q and σ[X:Y:Z]=[X:2Y:3Z]. Through p take the three branches Y=X, Z=X, 2Y=X+Z, with the last branch the chord through σp. Add the transversal X+7Y=5Z. Its intersection with the chord is σp=[1:2:3]. Its intersections with the first two branches are [5:5:8] and [7:4:7]. At p mark the Kronecker pencil with one top and two socle generators, together with the two length-two modules tangent to Y=X and Z=X. Mark the ordinary simple at each new double point, both O_L(1), O_L(2) on every line, and the three old F-projectives. The endomorphism algebra of this generator has dimension 238.

Both of its regular injective dimensions are infinite. For the right-injective calculation over the endomorphism algebra, the primitive corresponding to O_L(1) on the chord has an eighth relative target of dimension vector (6,6,10). It contains Ω⁻¹P₂ with multiplicity one, where P_j is the skyscraper at σ^j p. For the opposite calculation the primitive of the directional module tangent to Y=X has a fourth target of dimension vector (16,13,12). This target contains Ω⁻²D(P₋₁) with multiplicity one. The transverse replay computes both splittings from the ordinary rational modules.

For completeness, after the initial encounter at σp the marked arrangement misses every σ^j p with j≥2, and also every σ^j p with j≤−1. For the two coordinate-equality branches this is immediate. The chord requires 2·2^j=1+3^j, which holds exactly at j=0,1. For j≥2 the inequality (3/2)^j>2 suffices, and for j≤−1 the left side is at most one. On the transversal the equation becomes 1+7·2^j=5·3^j. For j≥2, 5(3/2)^j>7+2^(−j); for j≤−2 the right side is less than one; j=−1,0,1 are checked directly. All the point marks lie on one of the four branches. Apply the graded stable Hom calculation for escaping point modules: every ordinary later syzygy of the indicated summands has zero stable Hom from all marks. Stable selfinjectivity leaves a nonzero summand at every step. Finite-dimensional rank computations locate the starting summands, and the disjointness argument proves both infinities.


[Reproduction and finite scope](../../../results/gorenstein-symmetry-counterexample/pencil-markings.md).
