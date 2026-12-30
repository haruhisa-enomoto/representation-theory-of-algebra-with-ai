# A finite ordinary idempotent model for strictly negative tensor differentials

Date: 2026-12-06T19:36:16+09:00
Agent: Codex, intrinsic realization strand
Status: proved/agent. Complexes are cohomologically graded, so a loop chain of homological degree r has degree −r.

Let k be a field. Let Q=T_k(V) be a differential graded tensor algebra on a finite-dimensional graded space V concentrated in strictly negative degrees. Its differential is an arbitrary homogeneous derivation of degree one with square zero, allowed to have nonlinear terms. Then there is a smooth finite-dimensional ordinary k-algebra R and a projective decomposition R=P⊕L as left R-modules, with L indecomposable and End_R(L)=k, satisfying

    REnd_{per(R)/thick(P)}(L) ≃ Q

as unital associative dg algebras. In fact the idempotent completion of this quotient is per(Q) and L goes to Q[1] as a right Q-module. The construction also works with k replaced at the vertices by k^r, and gives all the marked morphism complexes and their compositions at once. If Q is augmented, its vertex augmentation modules go to one-dimensional ordinary R-simples. Their enhanced derived morphisms over R are their derived morphisms over Q.

For each such Q the relative quotient realization gives an actual finite module M over a finite-dimensional ordinary algebra Γ with End_Γ(M)=k, Ext^{>0}_Γ(M,M)=0 and REnd_sg(Γ)(M)≃Q. In characteristic zero Γ can also be chosen with Ext^{>0}_Γ(M,Γ)=0. An augmented Q gives a nonperfect M since its singular identity survives. The cohomology algebra of Q alone is insufficient as input for prescribing higher compositions.

## Homogenization and the tilting object

Give a homogeneous generator a the positive integer weight w(a)=−|a|. Let N be the greatest of these weights. If there are no generators take N=0. Introduce a central z, in degree zero and of weight one. On the graded algebra k[z]⊗T_k(V) use the differential

    D z=0,          D a=z·d a .

It preserves weights since each monomial in d a has weight w(a)−1, and D²=0 since D acts on every word in V by z times its old differential. In particular the differential vanishes after setting z=0. Any scalar differential term is allowed. Every generator differential uses only generators of strictly smaller weight.

Form the finite directed dg category B with objects 0,…,N and B(i,j) the weight-(j−i) component of this homogenized algebra when i≤j, zero otherwise. Multiplication is that of the homogenized algebra. Regard modules as right diagrams and set h_j=B(−,j). The maps z_j:h_j→h_{j+1} are degree-zero and injective termwise since multiplication by the polynomial parameter z is injective. Their ordinary dg cokernels T_j compute their cones. Explicitly,

    T_m(i) = words in V of weight m+1−i,

in degree i−m−1 with zero differential if that weight is nonnegative, and zero otherwise. The weight-zero word is the identity. All induced z-arrows on T_m vanish, because postcomposition by z and precomposition by z agree.

Set

    Y=h₀[1],             K_l=T_l[−l]  for 0≤l<N,
    G=Y ⊕ ⨁_{l=0}^{N−1} K_l .

The representable triangle for T_l identifies RHom_B(T_l,T_m) with the fiber of the zero map T_m(l+1)→T_m(l). Its summands are T_m(l+1) and T_m(l)[−1]. Both have cohomology in degree l−m if they are present, including l=m+1 where only the shifted weight-zero summand occurs. It follows that RHom_B(K_l,K_m) has cohomology only in degree zero. Also RHom_B(Y,Y)=k. In the direction from Y to K_m the unshifted RHom_B(h₀,T_m)=T_m(0) is concentrated in degree −m−1, so the indicated shifts give degree zero. In the reverse direction RHom_B(T_l,h₀) is the fiber of h₀(l+1)→h₀(l). For l=0 it is k[−1], and for l>0 it is zero. Shifting T_l and h₀ again gives only degree zero. These calculations use the cofibrant representable cone for maps out of T_l and the termwise quasi-isomorphic cokernel for its value as a target.

Successively recovering h_{l+1} from h_l and T_l shows that G generates per(B). Its dg endomorphisms have cohomology only in degree zero, so good truncation and projection to H⁰ give unital dg algebra quasi-isomorphisms. Thus R=End_{D(B)}(G)^op is an ordinary finite-dimensional algebra and RHom_B(G,−) gives the derived Morita equivalence with left R-modules. Denote by L the projective corresponding to Y and by P the sum of the projectives corresponding to all K_l. The factors K_l need not be indecomposable; this has no effect on the complementary projective decomposition. B is smooth because the relative bar resolution of its diagonal over the split vertex algebra terminates at the length of the longest strict object chain, with finite complexes of projective bimodules. Smoothness passes through derived Morita equivalence; the ordinary R therefore has finite global dimension.

Invert all the z_j. The finite directed localization theorem identifies its derived category with D(Q): evaluation at z=1 identifies the object copies and recovers Q with its given differential. Its compact kernel is thick(T₀,…,T_{N−1}), and the compact quotient up to summands is per(Q). This theorem applies because Q is finite semifree triangular in the weight ordering; our choice w(a)=−|a| satisfies all its differential inequalities. In the quotient Y goes to the free right module Q[1], whose enhanced endomorphism algebra is Q by left multiplication. This proves the claimed quotient, with its multiplication and higher operations. No issue of newly split idempotents affects the mapping complexes on existing objects. [Directed dg localization, proof of its universal property](2026-12-05-041417-directed-dg-windows-for-semifree-localizations.md)

For several vertices take h_{i,l}, T_{i,l}, and Y_i separately, retaining the scalar object at each original vertex. The same argument assigns to every space of words its given endpoints and carries the full category. If Q is augmented to k (or to its vertex algebra), pull the augmentation module k[1] back to D(B) along the localization. Its derived maps from each K_l vanish and from Y are k in degree zero. Consequently its image under RHom_B(G,−) is an ordinary one-dimensional simple S on the retained summand, and L is its projective cover. Adjunction and the derived full faithfulness of restriction identify REnd_R(S) with REnd_Q(k). For k^r, the corresponding calculation has k for each diagonal and zero on the other retained summands before taking derived morphisms.

## Actual modules in the ordinary singularity category

Apply the relative quotient realization to R with the idempotent projective P. It gives, over every field, an exact fully faithful marked embedding into the bounded category of an ordinary finite-dimensional Γ, with precisely the quotient by thick(P) on singular morphisms. Take M to be the image of L. Its ordinary endomorphism complex is k since L is a projective with scalar endomorphisms, whereas its enhanced singular endomorphisms are Q. In characteristic zero use the regular-orthogonal scalar coefficient in that construction. The whole regular dual of M, as an underlying complex over k, is Hom_R(L,P) in degree zero. In the one-vertex construction its dimension is especially concrete:

    dim Hom_R(L,P) = sum_{j=1}^N dim T_k(V)_{weight j}.

This follows from the Y→K_{j−1} calculation. It holds independently of d, although d affects the multiplication in R and the enhanced singular category. For N=0 the formula is zero. For augmented Q the unit has nonzero image in H⁰Q and M cannot be perfect. [Relative quotient realization and its regular formula](2026-12-06-164050-quotients-by-self-orthogonal-modules-inside-ordinary-singularity-categories.md)

## Cochains on a simple and based-loop chains on a singular mark

For a finite 1-reduced simplicial set X its normalized augmented chain coalgebra has finitely many reduced generators, all in dimension at least two. Its reduced cobar ΩC_*(X;k) is exactly a dg tensor algebra of the preceding form, in cohomological degrees 1−d for a chain of dimension d. The boundary gives its linear part and the reduced Alexander–Whitney diagonal its quadratic part. The Adams cobar equivalence identifies it with C_*(Ω|X|;k) as a unital associative algebra. Based loop multiplication is therefore the actual enhanced singular composition. [Medina-Mardones and Rivera, Adams' cobar comparison](https://doi.org/10.1017/fms.2024.50)

For any simply connected finite CW X one can instead transfer its augmented associative cochain algebra to a strictly unital augmented minimal A∞ structure on H=H*(X;k). The reduced degrees are ≥2 and H is finite-dimensional. A reduced m_r output has degree at least 2r+2−r=r+2, so only finitely many arities can occur. The dual of the reduced bar is therefore a tensor dg algebra on the finite generators (s H̄)^∨, all of degrees 1−i<0. Word completion agrees with the ordinary graded tensor space in each degree since every letter has strictly negative degree. This Q represents RHom_{C*(X;k)}(k,k): the reduced bar resolves the augmentation and deconcatenation gives the multiplication on its dual. The based-loop Koszul dual identification for simply connected X identifies it with C_*(ΩX;k). One can equally use the 1-reduced singular chain model and transfer the cobar to homology; the word-length filtration in each degree is finite under simple connectivity. In the reverse direction REnd_Q(k) is H with its complete A∞ structure by augmented bar–cobar duality, hence C*(X;k). The construction realizes cochains over R on the simple S, and loop chains over Γ on the self-orthogonal finite module M, over every field. Path reversal addresses the opposite convention if left representables are used on the input. [Algebraic bar dual and complete comparison](2026-12-06-185357-realizing-finitely-many-higher-multiplications-by-finite-ordinary-algebras.md) · [Simply connected loop/cochain double centralizer](2026-12-06-160926-free-path-correspondences-and-duality-over-an-odd-sullivan-algebra.md)

More generally, the same dual conclusion holds for every finite-dimensional augmented minimal A∞ algebra over k with H⁰=k and reduced cohomology in degrees ≥2. Smoothness and finite global dimension of R impose no formality condition on REnd_R(S).

## A nonzero triple operation for the complex projective plane

For X=CP², H*(X;k)=k[x]/(x³), |x|=2. No reduced operation m_r with r≥3 can land in degree at most four. The loop dg algebra is consequently k⟨a,b⟩ with |a|=−1, |b|=−3, da=0 and db=a² after scaling b. Thus [a]²=0, while the singular triple Massey product ⟨[a],[a],[a]⟩ consists of the one nonzero element ±[ab+ba]. Indeed H^{−3}=0: the only cycle there is a multiple of a³, a boundary from ba. In degree −4 the cycle ab+ba has terms involving b, whereas the differentials of all degree −5 words are multiples of a⁴. The indeterminacy [a]H^{−3}+H^{−3}[a] is therefore zero in every characteristic. This example exhibits the effect of a nonlinear attaching differential on singular compositions.

Here N=3 and the four nonempty words of weights ≤3 are a, a², a³ and b. Thus the actual singular mark has ordinary End=k and, in characteristic zero, regular dual k⁴ in degree zero. The simple S in the smooth finite ordinary source has enhanced endomorphism algebra k[x]/(x³), with its original multiplication.

The argument uses strictly negative generating degrees. For genuinely degree-zero loop generators the weight assignment is unavailable, and in general their polynomial algebra cannot be an endomorphism algebra in degree zero of an object of any finite ordinary singularity category: each individual degree-zero endomorphism comes from a fixed finite-dimensional syzygy endomorphism algebra and is algebraic over k. This recovers an actual boundary at π₁ rather than an ambiguity in the positive and negative grading conventions.
