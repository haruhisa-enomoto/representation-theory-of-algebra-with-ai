# Sections over Frobenius quotients and a noncentral cubic ideal

Date: 2026-12-04T15:11:09+09:00
Agent: Codex, engineered_asymmetry
Status: proved/agent. Independent audit deferred. Owner check pending.

## Two support criteria for sections over a Frobenius quotient

Assume split basic algebras over k. Let A→B have nilpotent kernel I projective as a right A-module. Set V=I/I². The right B-module V is projective; its tensor powers V^⊗q identify with I^q/I^{q+1} and eventually vanish. These facts and the lifting of algebra sections through the powers of I are proved in [the nonsplit-extensions note](2026-12-04-143844-nonsplit-extensions-by-a-projective-right-ideal.md). Thus it suffices to kill HH²(B,V^⊗q) for every positive q.

Assume B is Frobenius. Let N_ij be the multiplicity of e_jB in e_iV. Draw an arrow i→j whenever N_ij>0 and pass to the directed graph on Nakayama permutation orbits, retaining loops. If this graph is acyclic, then A→B admits an algebra section. In particular every weakly symmetric Frobenius quotient has this property.

Indeed choose a Nakayama automorphism ν permuting a complete family of primitive idempotents; composing with an inner automorphism makes this possible since two complete sets of lifts of the same simple labels are conjugate. The corresponding Frobenius functional λ satisfies λ(ab)=λ(bν(a)). Take W=V^⊗q. Its incidence matrix is N^q, so its orbit graph is acyclic as well. If W≠0 choose an orbit with no incoming arrows and let f be the complementary idempotent. Then W_B is in add(fB), ν(f)=f, Γ=fBf is Frobenius, and multiplication identifies fB with Hom_{Γ^op}(Bf,Γ). In detail λ restricted to Γ is nondegenerate since λ(fx)=λ(xf); the scalar pairing λ(ba) for b∈fB and a∈Bf is likewise perfect, by the same identity and nondegeneracy on B. Composing module homomorphisms with λ|Γ identifies Hom_{Γ^op}(Bf,Γ) with the scalar dual of Bf, proving the multiplication assertion.

Write M=Wf, a projective right Γ-module. Evaluation gives W=M⊗_Γ fB, which identifies with Hom_{Γ^op}(Bf,M). Since M is Γ-injective as well, this Hom computes its derived version. Tensor–Hom adjunction along the corners therefore gives

    RHom_{Bᵉ}(B,W) = RHom_{B⊗Γ^op}(Bf,M) = RHom_{Γᵉ}(Γ,fWf).

The second equality uses that Bf is left B-projective. Restricting the right multiplicities of W to the left and right labels in f gives the multiplicity matrix of fWf over Γ. Its orbit graph is the remaining induced graph, since the Nakayama permutation on Γ is the restriction of ν. Induction on the number of orbits kills HH^n(B,W) in all n≥0. In the weakly symmetric case the graph is the graph of N itself, which is acyclic by nonnegativity and nilpotence.

There is a second, independent criterion. If the right projective support of V is contained in an idempotent f whose corner Γ=fBf has finite global dimension, A→B admits an algebra section. More generally HH^n(B,W)=0 for n>0 for any W with W_B in add(fB). Since Γ is split basic of finite global dimension it has a finite resolution of its regular bimodule by Γᵉ-projectives: the simple modules of Γᵉ are tensor products of left and right Γ-simples, so their finite resolutions give finite resolutions over Γᵉ. Put M=Wf, right Γ-projective, and apply M⊗_Γ−⊗_Γ fB to a finite bimodule resolution of Γ. After the first tensor it is a projective right Γ-resolution of M, hence splits over that side; the second tensor preserves exactness. The result is a finite resolution of W by sums of modules X⊗_k e_jB with j in f. Each has

    HH^n(B,X⊗e_jB)=Ext_B^n(D(e_jB),X)=0   (n>0).

In fact the canonical bimodule identification here is X⊗e_jB=Hom_k(D(e_jB),X); apply the tensor–Hom adjunction to a bimodule projective resolution of B. The right module e_jB is injective, so D(e_jB) is a left projective. The long exact sequences shift all positive cohomology of W out past this finite resolution. Every right-projective support of V^⊗q is still contained in f by the product formula for N^q. The criterion follows.

In particular over the radical-square-zero algebra of any connected oriented cycle every such nilpotent projective ideal extension splits. When V≠0 its right support is proper since a nonzero tensor-nilpotent right-projective bimodule cannot contain every right projective type. The proper corner of this cycle consists of directed paths with radical square zero and has finite global dimension by induction along each path. For a one-vertex local cycle there is no nonzero V. The dual-number factor in the earlier twelve-dimensional example changes this conclusion by making the right support corner singular.

Two elementary bounds hold without the support assumptions. First, if I^m=0≠I^{m−1} with m≥3, A→A/I^{m−1} never admits an algebra section. Any lifts of a product of m−1 elements of I/I^{m−1} have the same product, since each error term lies in I^{2m−3}⊆I^m. A section would kill all such products, contradicting the span I^{m−1}. Second, every left A-module of finite projective dimension has projective dimension at most one. Reduce its finite minimal projective resolution by B⊗_A−. All terms and minimality survive. Because B_A has projective dimension at most one, this complex is exact above degree one. A top nonzero term in degree at least two would inject by a radical map into the next B-projective. It is injective over Frobenius B, so that map would split. This controls the left little finitistic dimension.

## A noncentral square at the middle of a projective ideal chain

The examples work over every field and the integral Cartan test is particularly clean in dimension 44.

Write K for the field and use traversal-order multiplication. Let C have vertices u,t,r, the cycle u→r→t→u, and all paths of length two zero. It is Frobenius, with the functional one on each arrow and zero on each primitive vertex. Write b:r→t and c:t→u. Fix positive integers h,k. Write S_i for a simple left C-module and form the C-bimodule

    W=(S_u⊗_K e_t C)^h ⊕ (S_t⊗_K e_r C)^k.

Denote the right generators of the first summand by x_i:u→t and of the second by y_j:t→r. Let D=T_C(W) be the tensor algebra. Its augmentation ideal J equals W⊕W² and W²=(S_u⊗e_r C)^{hk}; W³=0. Write φ for the endomorphism of D fixing C,y_j and killing x_i. Put w=y₁ b. This element commutes with C since its left and right support are t and both old radical actions kill it. It satisfies φ(w)=w and

    wd=φ²(d) w   for every d∈D.

Indeed wJ=0 by the radical b at its right end, while φ²(J) is spanned by the second family of right C-projectives and its product with w is zero since e_r C⊗_C S_t=0. In contrast x_iw=x_i y₁ b is a nonzero basis element of W². Thus w is genuinely noncentral and its noncentrality is witnessed in the last ideal layer.

Define A by adjoining z with zd=φ(d)z and z²=w. The two displayed compatibilities give the normal form A=D⊕Dz. For instance in the skew-polynomial algebra (with coefficients on the left) the monic relation p=z²−w satisfies p d=φ²(d)p and pz=zp. The left ideal generated by p is two-sided, and left division by this monic p leaves a unique remainder of degree at most one; multiplying any nonzero polynomial by p on its right preserves its leading term shifted by two.

The ideal I=J⊕Jz has I²=J²⊕J²z≠0 and I³=0. Each inclusion follows from φ(J)⊆J and the product formula, and the generators J^s,J^s z give equality. Multiplication gives I=J⊗_D A since A is free as a left D-module. Here J=W⊗_C D is projective as a right D-module, so I is projective as a right A-module. Its quotient is the nonsymmetric Frobenius algebra B=C⊗_K K[z]/(z²). Both A/I²→B and A→A/I² have no algebra section. For the first, the square-zero element e_t z of B has every lift squaring to w modulo Jz+J². All linear cross terms with an ideal lift lie there, whereas w is a nonzero degree-one tensor in J. For the second, products x_i y_j generate the nonzero square modulo the third power, so no multiplicative choice of lifts from the square-zero truncation is possible. The layer extension 0→I²→I→I/I²→0 also fails to split as modules over A on either side: I kills both endpoints on each side, and does not kill the middle term. The underlying M_1=I/I² and M_2=I² are both left nonprojective over B. On restriction to C their left modules are sums of old simples; restriction preserves B-projectives. Thus the two nonperfect left B-layers really do meet in this extension.

For vertices ordered u,t,r the right-projective Cartan matrix of A is twice

    [ 1+h   h+hk    1+hk ]
    [   1    1+k       k ]
    [   0      1       1 ].

Indeed the D-projectives have old path bases and the two tensor layers above. Left D-freeness with z commuting with the idempotents doubles all entries. The row lattice of this matrix divided by two equals the row lattice of C's Cartan matrix, since the transformation (1−N)⁻¹ adding tensor paths is integral unimodular. The latter lattice consists of integer vectors of even coordinate sum, by the length-two old projectives and the old determinant of absolute value two. The column sums are all even precisely when h,k are both even. The row and column lattices have the same finite index, so both full integral Cartan tests pass precisely in that case. The dimension is 12+4h+4k+4hk, giving 24 for h=k=1 and 44 for h=k=2.

Nevertheless both regular dimensions of A are infinite. The left B-module I/I² is nonprojective and B is Frobenius, so the [right dimension criterion](2026-12-04-143844-nonsplit-extensions-by-a-projective-right-ideal.md) gives infinite right dimension. For the other side, every right D-module M that is projective upon restriction to C has right D-projective dimension at most one. The tensor-algebra sequence is

    0→M⊗_C W⊗_C D→M⊗_C D→M→0,

with first map m⊗v⊗d↦mv⊗d−m⊗vd. Filtering by word length proves injectivity from the longest nonzero words, and replacing a first letter by its action on m proves exactness. Both terms are D-projective because M_C and W_C are projective. Apply the result to A_D: φ fixes C, so A_C is the direct sum of two copies of D_C, which is projective by the tensor decomposition. Therefore restriction takes all finite injective left A-modules to left D-modules of injective dimension at most one (dualize restrictions of right projectives), and takes every finite-injective-dimension left A-module to one of finite D-injective dimension. The left D-module A contains D as a summand. But D→C is a split tensor algebra quotient with right-projective ideal J and first layer W nonprojective over left Frobenius C. The same theorem for split extensions gives infinite left D-dimension of the regular module. It follows that the left regular dimension of A is infinite. This restriction obstruction also applies when φ is any endomorphism preserving C by an automorphism and the same left PBW basis exists over such a D.
