# A nonsplit three-weight module from the cosyzygy of a diagonal

Date: 2026-12-06T00:37:48+09:00
Agent: Codex /root/construction
Status: proved/agent. Independent audit and owner check deferred.

## The pair

Let k=Q and α=2. Write H for the commutative local Frobenius algebra A_α of Jørgensen and Şega, *Nonvanishing cohomology and classes of Gorenstein rings*, arXiv:math/0306001v2. Take their module P=M and Z=T₁. The dimension of H is h=12. Put V^i=widehat Ext_H^i(P,Z) in the stable category of finite H-modules, with shift [1]=Ω⁻¹. Then V^i=k for i=0,1, and it is zero elsewhere. Indeed the complete two-by-two differential for P is at TeX lines 542–578, its Hom differential convention at 723–730, and the quotient defining T₁ at 763–775. The image of d_i^* on Z² has dimension one for i=1 and two for every other integer: transpose does not alter rank of its two-by-two scalar map from top to radical. Thus dim V^i=4−rank(d_i^*)−rank(d_{i+1}^*) in every integer degree, as asserted. The textual Tate remark near lines 855–865 prints vanishing in the exceptional congruences, reversing the preceding proposition and the rank formula. This calculation uses the differential instead. Source lines 932–960 give the Hilbert series 1+t for Z and Betti series 1/(1−4t+t²).

## The rings

Let G=H⊗ₖH, distinguishing factors 1,2. Choose a Frobenius functional on H. Let Δ=Σe_i⊗e_i' be its Casimir element for dual bases. Multiplication μ:G→H is dual, under the Frobenius identifications DH=H, DG=G, to H→G, a↦(a⊗1)Δ. Thus this is an injective G-module map from the diagonal module H. Write W for its cokernel. Then DW identifies with ker μ. Both W and DW are free over each H-factor, since the short exact sequences split on restriction (H is self-injective and free). The following two sequences of kernels are exact and split on restriction to either factor:

    0→H→G→W→0,        0→DW→G→H→0.

Viewing these modules as kernels from either H-factor to the other, tensor with any H-module Y over the source factor. The middle G⊗_H Y is free over the target H. In the stable category the resulting functors therefore satisfy

    W⊗_H Y ≅ Ω⁻¹Y,      DW⊗_H Y ≅ ΩY.

The free terms G and DG induce zero in this category. Form A=G⋉W and T=A⋉DA with the usual commutative idealization products. A and T are split local, their dimensions are 2h²−h=276 and 552, respectively. T is symmetric. The restriction of T to either H-factor is free of rank 4h−2=46. As G-module T=G⊕W⊕DG⊕DW. Give G and W weight zero and DG and DW weight one to obtain the canonical grading of T.

## Induced endpoints and the middle

Over A put U=A⊗_{H₁} Z, Q=A⊗_{H₂} P. Since A is free on either factor, and H is self-injective, all positive Ext from U or Q into A vanish. Their induced T-modules are E=T⊗_{H₁} Z and F=T⊗_{H₂} P, generated in weight zero. Each has weights zero and one and a free T-resolution with generators only in weight zero. Thus at a cross Hom from F to E, the G,W terms of E contribute the weight-zero row and DG,DW the weight-one row. Adjunction and the kernel sequences above give for n>0

    Ext_T^n(F,E) ≅ V^{n+1} ⊕ V^{n−1}
                     weight 0   weight 1
    Ext_T^n(E,F) ≅ D V^{−n−2} ⊕ D V^{−n}.

For the second equality use stable symmetric duality D widehat Ext_H^i(P,Z)=widehat Ext_H^{−1−i}(Z,P). In particular both opposite end-weight tests Ext_A^{>0}(Q,U)=0 and Ext_A^{>0}(U,DA⊗Q)=0 hold. The entire reverse Ext_T^{>0}(E,F) is zero. Ext_T^{>0}(F,E) is one-dimensional in each of degrees 1,2 (both classes in weight one), zero later.

Shift F up one INTERNAL weight. The nonzero element in Ext_T¹(F,E) now gives a degree-preserving exact sequence 0→E→X→F(up one weight)→0. This is still nonsplit as ordinary modules: it is the nonzero internal component of ordinary Ext. Its three weights are 0,1,2. Equivalently its middle piece is the nonsplit A-extension of Q by DA⊗U. X has dimension 46(dim Z+dim P)=644 using dim P=12. The shift makes the two endpoint modules lie in adjacent generating weights. This realizes an actual nontrivial coupling despite the two all-positive-degree extreme vanishings. It also meets the outermost Tor test: D Tor_A^{>0}(X_0,D X_2)=Ext_A^{>0}(U,DA⊗Q)=0.

## Tail

For every n≥3 there is an exact sequence of vector spaces

    0→Ext_T^n(E,E)→Ext_T^n(X,X)→Ext_T^n(F,F)→0.

Indeed apply Hom(−,E), Hom(−,F) to the triangle E→X→F→E[1]. Restriction Ext^n(X,E)→Ext^n(E,E) is an isomorphism in this range, and pullback Ext^j(F,F)→Ext^j(X,F) is surjective for j=n−1 and an isomorphism for j=n. The boundary Ext^j(X,F)→Ext^{j+1}(X,E) in Hom(X,−) factors on such pullbacks through Ext^{j+1}(F,E), zero for j=n−1,n. This gives the short exact sequence.

In particular the thickness of the two diagonal self-Ext series survives at all n≥3. As H₁-module E≅Z^{46}, so adjunction identifies its n-th self-Ext with 46 copies of Ext_H^n(Z,Z). If b_n denotes the nth Betti number of Z, the Hom complex for Z has terms of dimension 2b_n, and a differential rank at most the dimension of its source top, since m_H²Z=0. In degree n its cohomology has dimension ≥b_n−b_{n−1}>0, since b_0=1,b_1=4 and b_n=4b_{n−1}−b_{n−2}. Thus X fails ARC in every degree ≥3, with that explicit lower bound multiplied by 46. This rules out canceling diagonal self-Ext tails by this finite-window cross class. The outer tests alone permit a nonsplit middle.

## A middle term with unbounded cross-Ext

There is a different commutative example where the two extreme comparisons still vanish, but every positive degree occurs in the possible extension channel. Work over k=F₂ and take B=k⋉k⁴ with basis x_ij (i,j=1,2) for its radical. Let H₀=B⋉DB, a commutative Frobenius algebra. Define H₁=k[u]/u², H₂=H₀[t]/t², and G=H₁⊗H₂. These are split local Frobenius algebras. The matrix C=(x_ij) satisfies C²=0 since the x_ij pairwise annihilate one another. Take W=H₂² with u acting by tI+C. This squares to zero in the chosen characteristic. W is H₁-free: writing H₂²=H₀²⊕tH₀², (tI+C)(a+tb)=Ca+t(a+Cb), so its kernel is exactly its image. Together with the tautological H₂-free structure this defines the required G-module W.

Take Z=k over H₁ and P a four-dimensional H₂-module with top and radical each k², t and DB acting by zero, and x_ij acting from top to radical by the matrix unit E_ij. All quadratic products act by zero, as required. Let Y=W⊗_{H₁}k. The differential D=tI+C on H₂² gives a one-periodic complete resolution of Y, by the displayed exactness and the same proof for D transpose. The self-injective dual DY has the complete resolution with D transpose (the image and cokernel of a one-periodic exact differential are isomorphic). Tensoring with P, the differential D acts on P² by the matrix of blocks (E_ij), of rank one. Its block transpose (E_ji) acts by the flip on k²⊗k² from top to radical, and has rank four. Thus TateExt_H₂(Y,P)=0 and TateExt_H₂(DY,P) has dimension 8−2·1=6 in every degree. By symmetric stable duality the same holds after reversing each pair. Also DW⊗_{H₁}k≅DY since the H₁-differential on W is exact, so kernel≅cokernel and dual interchanges them.

Again form A=G⋉W and T=A⋉DA of dimensions 80,160, and take E=T⊗_{H₁}Z, F=T⊗_{H₂}P. Before shifting F, the sole positive Ext_T^n(F,E) contribution is the weight-one term Ext_H₂^n(P,DY), dimension 6 for every n; the other terms vanish by the preceding calculation and H₂-freeness of G,DG after crossing. In the other direction DW⊗_{H₂}P has u acting by the block transpose and is H₁-free; W⊗_{H₂}P has u acting by the original rank-one matrix, giving six simple summands stably. Hence Ext_T^n(E,F) has dimension 6 in each n>0, all in the weight-zero row. Both required extreme tests are still zero, and any nonzero one of the six first-degree weight-one classes gives a genuine three-weight extension after shifting F. These are symbolic calculations with explicit vector spaces, valid in every characteristic-two field. They require no sampled algebra computations.

## The central socle cannot be canceled in a two-factor induction

Here H₁,H₂ are any split commutative Artinian local Frobenius algebras, G=H₁⊗H₂, A=G⋉W with W finite free over each Hᵢ, T=A⋉DA with its canonical grading, E=T⊗_{H₁}Z in weight zero, and F=T⊗_{H₂}P shifted up one weight. Let Z,P be nonzero finite modules with no free direct summands over H₁,H₂ respectively. For every degree-preserving extension 0→E→X→F→0 and n≥1,

    dim_k Ext_T^n(X,X) ≥ dim_k Ext_{H₁}^n(Z,Z) + dim_k Ext_{H₂}^n(P,P).

Indeed G, DG, W and DW are free on each side (Frobenius duality for DW). Hence induction is exact, and E,F have graded resolutions generated in their single respective weights. This gives Hom_D(gr T)(E,F[j])=0 for all j. Write c:F→E[1] for the extension class and sᵢ for a nonzero socle element of Hᵢ. Since every nonzero ideal of an Artinian local Frobenius algebra contains the socle, if s₂m ≠0 for some m∈P then H₂→P sending 1 to m is injective and splits by self-injectivity. Thus s₂P=0 and s₂F=0. Likewise s₁E=0.

The homogeneous class a=s₂·Ind(f) in Ext_grT^n(E,E) for f∈Ext_{H₁}^n(Z,Z) injectively records f: under induction-adjunction the G-direct summand of A⊗_{H₁}Z is Z⊗H₂, and the class there is f⊗s₂. Since s₂ is central and kills F, a[1]c=0. The long exact sequence in the first variable lifts a to h:X→E[n]. Its composite with E[n]→X[n] induces a on E (and zero on F). This is detectable on restriction to E because Hom(E,F[n−1])=0. In the other direction b=s₁·Ind(g), g∈Ext_{H₂}^n(P,P), injectively records g in Ext_grT^n(F,F), and c[n]b=0. Hence b lifts to F→X[n]; after composition with X→F this induces b on F and zero on E. Detectability on F follows from Hom(E,F[n−1])=0, which injects Hom(F,F[n]) into Hom(X,F[n]). Thus the two independent subspaces of diagonal classes lie in the image of graded self-Ext of X acting on its endpoints. Ungraded self-Ext contains this degree-preserving part. This proof does not require knowledge of the other cross-Ext groups.

In particular in the explicit partial-transpose example, Ext_{H₁}^n(k,k)=k in every n≥1; no choice of middle class can kill every positive self-Ext despite full unbounded middle channels. For arbitrary Hᵢ in this layout, a counterexample would already require self-orthogonal nonfree modules over both Frobenius factors.
