# Regular duals and what singular maps to injectives detect

Date: 2026-12-06T17:53:42+09:00
Agent: Codex /root/relative_duals
Status: proved/agent

For a bounded complex over a finite algebra, the singular maps to its injectives record the failure of the canonical map to its derived bidual. This detects an unbounded regular dual on commutative Artin algebras. A two-sheeted construction in characteristic zero shows how completely these tests can diverge in general. The input for that construction is the [ordinary realization of a quotient by a self-orthogonal object](2026-12-06-164050-quotients-by-self-orthogonal-modules-inside-ordinary-singularity-categories.md).

All algebras are finite-dimensional and modules finite unless an unbounded derived category is expressly used. Write D for k-linear dual, H_A(X)=RHom_A(X,A), S_A(X,Y) for the enhanced singular mapping complex, and δ_A(X)=fib(X→RHom_{Aᵒᵖ}(H_A X,A)). Complexes use cohomological grading. A complex concentrated in degree j is denoted V[−j].

## The derived bidual measured by the singular injectives

For every X in Dᵇ(mod A) there is a natural identification of left A-complexes

    D S_A(X,DA) ≃ δ_A(X).

Indeed the composition triangle through the regular projective is

    H_A(X) ⊗ᴸ_A DA → D X → S_A(X,DA).

All terms carry their right action from DA. Dualizing over k and using DDA=A identifies the arrow with derived evaluation into the regular bidual. At the level of the bar it sends x to evaluation f↦f(x). This argument allows H_A(X) unbounded above.

For any finite-dimensional A, M has finite Gorenstein projective dimension if and only if H_A(M) is bounded and S_A(M,DA)=0. Both properties survive high syzygies. Choose U a syzygy with Ext_A^{>0}(U,A)=0. Its first derived dual is U*=Hom_A(U,A). The defect formula then identifies D H⁰ S_A(U,DA) with ker(U→U**), D H⁻¹ S with coker(U→U**), and D H⁻ⁿ S with Ext_{Aᵒᵖ}^{n−1}(U*,A) for n≥2. All positive singular groups to DA vanish. If the entire defect is zero, splice a finite-termwise projective resolution of U to the regular dual of one of U*, through U≅U**. The splice and its regular dual are exact, giving a totally acyclic complex of finite projectives. Conversely a totally acyclic complete resolution gives the same three vanishings at every cycle.

Without a bound on the regular dual the vanishing of the entire singular injective probe does not in general imply finite Gorenstein projective dimension. An ordinary finite-dimensional realization follows below.

## Boundedness reflected by the dualizing module over an Artin central base

Let R be commutative Artin local with residue field l. For every W∈D(R), with no cohomological boundedness requirement, and every nonzero finite module N,

    sup H(W ⊗ᴸ_R N) = sup H(W).

Write p(W)=sup H(W), allowing ±∞. Right t-exactness gives p(l⊗ᴸW)≤p(W). A composition series of R with factors l gives the reverse inequality by exact triangles. The monoidal base change to l gives

    l⊗ᴸ_R(W⊗ᴸ_R N) ≃ (l⊗ᴸ_R W)⊗_l(l⊗ᴸ_R N).

The second factor has top cohomology in degree zero by Nakayama's lemma. Künneth proves the formula, including unbounded supremum. For a commutative Artin product R the same argument works for N nonzero on every local factor. In particular one may always take N=DR.

Let A be finite projective over a central commutative finite-dimensional k-algebra R, and set V=Hom_R(A,R) with its usual left A action. Suppose there is an exact coresolution 0→A→V⁰→⋯→Vᵈ→0 of left A-modules with Vʲ∈add V. For any right A-complex W,

    p(W⊗ᴸ_A DA) ≤ p(W) ≤ p(W⊗ᴸ_A DA)+d.

Finite projectivity over R gives DA≅V⊗_R DR, and V is R-projective. The commutative-base argument over R therefore gives p(W⊗ᴸ_A DA)=p(W⊗ᴸ_A V). The first bound is right t-exactness. Tensor the coresolution by W and use its finite filtration with factors W⊗ᴸ_A Vʲ[−j] for the second bound. This includes A=C⊗ₖR whenever id(_C C)=d<∞, by extending a finite injective coresolution of C. The absolute regular injective dimension of A may be infinite. For A=R the estimate is exact with d=0.

On these algebras a finite module M has bounded regular dual if and only if HⁿS_A(M,DA)=0 for n≫0. In this class all-degree annihilation by DA characterizes finite Gorenstein projective dimension by the first section. For A commutative and p(H_A(M))=h≥2 finite, the last positive singular degree to DA is exactly h−1. The triangle gives Hⁿ S_A(M,DA)≅H^{n+1}(H_A(M)⊗ᴸ_A DA) for n≥1. For commutative rings the all-degree bidual criterion also follows from Avramov–Iyengar–Lipman, *Reflexivity and rigidity for complexes I*, [arXiv:0904.4695v2](https://arxiv.org/abs/0904.4695v2), Theorem 3.3, source lines 918–947. The positive singular-tail criterion here uses the Artin tensor calculation.

The full negative range matters on one fixed ring. Jørgensen–Şega, *Independence of the total reflexivity conditions for modules*, [arXiv:math/0410257v2](https://arxiv.org/abs/math/0410257v2), source lines 178–201, 292–319 and 511–545, give one 8-dimensional commutative local algebra over a field containing an element of infinite multiplicative order, and reflexive modules N_s for all s≥1 with Ext_R^{>0}(N_s,R)=0 and Ext_R^j(N_s*,R)≠0 exactly for j≥s among the positive degrees. The preceding defect formula gives

    Hⁿ S_R(N_s,DR)=0           for every n≥−s,
    Hⁿ S_R(N_s,DR)≠0           for every n≤−s−1.

Thus the positive test for bounded regular duals is exact on this fixed commutative ring, while arbitrarily long initial intervals of negative injective tests omit a genuine failure of total reflexivity.

## Transport of the entire bidual defect through a self-orthogonal object

Let H be a finite-dimensional algebra and Z a finite nonzero H-module with RHom_H(Z,Z)≃k and RHom_H(Z,H)=0. Its existence is the black box of the 205-dimensional example. Let P be any self-orthogonal left R-module, E=End_R(P)ᵒᵖ, D₀=R⊗H, T=P⊗Z, Γ=[[E,0],[T,D₀]], with source idempotent e, terminal f. The embeddings J constructed in ARC:175 identify ordinary Homs and the quotient by thick(P) on the domain of bounded C_X=RHom_R(P,X). Put W_X=RHom_R(X,P), a right E-complex, and

    Δ_P(X)=fib(X→RHom_{Eᵒᵖ}(W_X,P)).

The map is the original action-evaluation. The source and terminal restrictions of the absolute defect are

    e δ_Γ(JX) ≃ RHom_R(P,Δ_P(X)),
    f δ_Γ(JX) ≃ Δ_P(X)⊗ₖ Z.

In particular δ_Γ(JX)=0 iff Δ_P(X)=0, and JX has finite Gorenstein dimension iff W_X is bounded and Δ_P(X)=0. The terminal defect is also D RHom_{D_P/thick(P)}(X,DR)⊗Z, since RHom_R(P,DR)=DP.

Here is the compatibility of the maps and the unbounded functors. ARC:175 gives H_Γ(JX)f=0 and H_Γ(JX)e=W_X as right E-complex. In a right Γ-module the source component is a submodule canonically induced from E: eΓ=(E,0) as a right module. Inclusion of the source into H_Γ(JX) is thus a quasi-isomorphism, including unbounded cases. Derived induction–restriction gives

    RHom_{Γᵒᵖ}(H_Γ(JX),Γ) ≃ RHom_{Eᵒᵖ}(W_X,Γe).

Its two coordinates are RHom_{Eᵒᵖ}(W_X,E) and RHom_{Eᵒᵖ}(W_X,P)⊗Z. The latter identification uses only that Z is a fixed finite-dimensional vector space, hence Hom commutes with this finite sum in the target. Derived evaluation into Γe restricts at the terminal to f↦f(x)⊗z and at the source to g↦f∘g for g∈RHom_R(P,X), under the usual enriched adjunction. More explicitly,

    RHom_R(P,RHom_{Eᵒᵖ}(W_X,P))
       ≃ RHom_{Eᵒᵖ}(W_X,RHom_R(P,P))
       ≃ RHom_{Eᵒᵖ}(W_X,E).

The last equivalence is of complexes with both E actions defined by pre- and postcomposition. Composition makes the ordinary E quasi-isomorphic as a bimodule by self-orthogonality. Applying RHom_R(P,−) to the terminal evaluation gives exactly the source evaluation. This yields the displayed defects without an exchange of two infinite tensor sums. Both vertex evaluations jointly detect quasi-isomorphisms.

If DR∈add P, then Δ_P(X)=0 for every bounded X, independently of whether W_X is bounded. Indeed DP=Hom_R(P,DR) is projective as a left E-module. The natural composition

    W_X⊗ᴸ_E Hom_R(P,DR) → RHom_R(X,DR)=DX

is an isomorphism: it is one for P in place of DR, hence for every object of add P. Its D-dual is the prescribed X→RHom_{Eᵒᵖ}(W_X,P). This identifies the identity of the fiber functor and its natural map, not just its cohomology dimensions.

## A finite algebra with unbounded regular extensions invisible to every singular injective

The following construction works simultaneously for all finite modules over any finite characteristic-zero algebra C. Fix the same regular-null scalar pair (H,Z) above. Put L=H⊗C and B=L⋉DL, the ordinary symmetric trivial extension. For Y∈mod C let K(Y) be the inflation of Z⊗Y along B→L. Derived induction from L gives K(Y): the L-restriction of B⊗ᴸ_L(Z⊗Y) is

    (Z⊗Y) ⊕ (DL⊗ᴸ_L(Z⊗Y)) ≃ Z⊗Y

because the second summand is D RHom_L(Z⊗Y,L)=0 by external Künneth and RHom_H(Z,H)=0. The natural augmentation is an isomorphism of B-complexes by faithful restriction, identifying it with K(Y). Derived induction–restriction and the scalar endomorphisms of Z thus give

    RHom_B(K(Y),K(Y')) ≃ RHom_C(Y,Y').

This holds with composition and for bounded complexes by finite extensions. Take P=B⊕K(C), E=End_B(P)ᵒᵖ. Its positive self-extensions vanish: B is projective and injective, and Ext_C^{>0}(C,C)=0. The symmetric identification B≅DB puts DB in add P. For each finite C-module Y, X=K(Y) has C_X=RHom_B(P,X) concentrated in degree zero, so M(Y)=JX is an ordinary Γ-module. Its regular complex has vector-space components

    H_Γ(M(Y)) = W_X ≃ Hom_B(X,B) ⊕ RHom_C(Y,C).

Here Hom_B(X,B) is concentrated in degree zero since B is injective. Therefore, for every n>0,

    Ext_Γ^n(M(Y),Γ) ≅ Ext_C^n(Y,C),
    S_Γ(M(Y),DΓ)=0 in every degree.

All ordinary mapping complexes on this family agree with those over C. In particular all the M(Y) have actual derived bidual isomorphisms, including those whose first regular dual is unbounded. The injective cogenerator DΓ itself has infinite projective dimension. Here P is projective on the right over E since B∈add P and P=Hom_B(B,P); hence T=P⊗Z is right E-projective. The exact derived functor L(V,N,a)=cofib(T⊗ᴸ_E V→N) on bounded finite diagrams sends Γ-projectives to perfects over D₀=B⊗H. For the finite source injective (DE,0), a summand of DΓ, its value is (P⊗_E DE)⊗ₖZ[1]. The first factor is nonzero since P is a nonzero projective right E-module. Restricting to H gives a nonzero finite sum of Z[1], which is nonperfect since its endomorphism is nonzero and its regular dual is zero. Every B⊗H-perfect complex restricts to an H-perfect complex. Thus (DE,0) is nonperfect in Γ. This explicitly keeps the counterexample local to the chosen modules.

For an explicit ordinary exceptional mark, let C₀=k[x,y]/(x,y)², l its residue field, and C=[[k,0],[l,C₀]]. Write V=(k,0) for the new injective simple. Its projective cover has radical (0,l). Thus REnd_C(V)=k and Ext_C^n(V,(0,C₀))=Ext_{C₀}^{n−1}(l,C₀) for every n≥1. With r=dim rad C₀=2, l has Ω^m l≅l^{r^m}. The maps rad C₀→C₀ have dimension r², and those induced by maps C₀→C₀ span the 1-dimensional subspace of scalar maps into rad C₀. Hence dim Ext_{C₀}^j(l,C₀)=(r²−1)r^{j−1} for every j≥1. For n≥2 the other new-source projective contributes exactly Ext_{C₀}^{n−1}(l,l), of dimension 2^{n−1}; in degree one its contribution is zero since its map to itself lifts the identity of l. Thus the positive regular dimensions for M(V) are 2 at n=1 and 5·2^{n−2} at each n≥2. On the one ordinary finite Γ, M(V) has only scalar ordinary self-maps in degree zero, has nonzero regular Ext in every degree n≥2, and has zero singular maps into every injective in every shift. Its projective and Gorenstein projective dimensions are infinite.

More generally within the family the finite-Gorenstein locus is exactly the image of the bounded-regular locus of C, since every M(Y) is already singularly orthogonal to DΓ. Taking C with a module of unbounded regular Ext gives the promised strict distinction inside a fixed finite algebra. The construction uses characteristic zero only for the regular-null scalar input used in the symmetric induction and the strong Γ-embedding; it yields the same conditional theorem over any field that admits that input.

## Adjoining a finite diagram of projectives

Let B be any finite algebra and E a finite algebra of finite global dimension, with arbitrary finite B–E bimodule T. Form Γ=[[E,0],[T,B]]. Let i be the old inclusion from B, and put P=Γe for the projective on the new block. The cone L(U,V,a)=cofib(T⊗ᴸ_E U→V) and i induce inverse equivalences of singularity categories. Indeed there is a functorial triangle from the source induction Γe⊗ᴸ_E U to the diagram, with cofiber iL. The first term is perfect because E is smooth in the one-sided sense of finite global dimension. Both i and L preserve perfects; L(P)=0 and L(iB)=B. This includes E a finite face algebra or a finite acyclic path algebra.

For every M∈Dᵇ(B), the complete left Γ-module defect has a triangle

    δ_Γ(iM) → i δ_B(M) → RHom_{Eᵒᵖ}(S_B(M,T),P) → δ_Γ(iM)[1].

The second term is the old block extension by zero, now on possibly unbounded complexes. Indeed eDΓ=D(P) and fDΓ=DB, with the latter's right Γ action through B. As a B–Γ bimodule,

    T⊗ᴸ_E D(P) → DB → L(DΓ)

is the actual vertex evaluation triangle. Applying S_B(M,−) and using finite left E-projective dimension of D(P) identifies the first term with S_B(M,T)⊗ᴸ_E D(P). This identification is natural in the left E-complex D(P), including its right Γ action: composition defines it and it holds first on E and then on all perfect left E-complexes by closure under cones and summands. The old-to-new equivalence identifies the last term with S_Γ(iM,DΓ). Dualize with D.

Because the source coordinate of the middle term after dualization is zero and eP=E, the new all-shift orthogonality criterion is exact:

    S_Γ(iM,DΓ)=0   ⇔   S_B(M,DB)=0 and S_B(M,T)=0.

Indeed RHom_{Eᵒᵖ}(S_B(M,T),E)=0 implies S_B(M,T)=0 even unbounded, since DE belongs to thick(E) on the right and RHom_{Eᵒᵖ}(U,DE)=DU detects every U. In the same way boundedness above of S_Γ(iM,DΓ) is equivalent to boundedness above of both S_B(M,DB) and S_B(M,T). To see the required cohomological estimate at the source, D(P)e=DE, and the relevant functor on S_B(M,T) is −⊗ᴸ_E DE. The finite regular injective coresolution of E proves that it reflects boundedness above for arbitrary right E-complexes by the Artin-base argument with R=k. With boundedness at the source, tensoring S_B(M,T) by the finite left E-perfect D(P) gives boundedness at every vertex, and the triangle gives boundedness at DB. The forward direction follows directly from the same triangle.

The regular cochain complex of iM has the old projective columns H_B(M) and the new columns RHom_B(M,T). On objects with bounded H_B(M), ordinary and singular maps to T agree in sufficiently high degrees: in the comparison triangle H_B(M)⊗ᴸ_B T is bounded above. It follows from the full two-row test that under D_sg(B)≃D_sg(Γ),

    {finite Gorenstein dimension over Γ}
       = {finite Gorenstein dimension over B} ∩ {S_B(M,T)=0}.

If B is selfinjective, then DB is perfect and the formula is simpler:

    δ_Γ(iM) ≃ RHom_{Eᵒᵖ}(S_B(M,T),P)[−1].

Whenever S_B(M,T) has finite total cohomology, the defect is Γ-perfect. If that cohomology is nonzero, it is a nonzero perfect defect. Its source corner detects nonzero cohomology by the preceding shift-independent criterion. Such an iM has bounded regular dual: H_B(M) is bounded for bounded M, and ordinary-to-singular comparison to T is an isomorphism at all sufficiently high degrees. Its bidual map is an isomorphism after passing to D_sg(Γ), although its actual regular bidual map in D(Γ) has a nonzero fiber and its Gorenstein projective dimension is infinite.

For E=k, the formula specializes to

    δ_Γ(iM) ≃ P⊗ₖ D S_B(M,T)[−1].

By ARC:102 over characteristic zero, there is a symmetric finite B with a nonprojective self-orthogonal module M and stable graded endomorphisms k in degrees 0 and −1, zero elsewhere. Choose T=M. The ordinary finite Γ-module iM has defect P[−1]⊕P[−2], exactly. This lifts two singular arrows to an explicit failure of derived reflexivity supported wholly on a single indecomposable projective.

The regular dual functors of both sides give a second refinement. For any X, not necessarily bounded, denote its alternating regular duals by X*,X**,…. Let C=δ_A(X). The triangle identities say (η_X)* is split epi with section η_{X*}. Dualizing the triangle C→X→X** therefore yields C*≃δ_{Aᵒᵖ}(X*)[2]. Dualizing once more gives δ_A(X**)≃C**. If C is perfect then C**≃C, and η_{X**} is split mono, with complement C[1]. Inducting and using the vanishing of the defect on perfect summands gives

    X^{(2n)} ≃ X** ⊕ C[1]^{⊕(n−1)}           (n≥1).

Thus in the preceding example the even biduals add precisely P⊕P[−1] at each step. The splitting is an isomorphism of objects; no choice of splitting on the first map X→X** is asserted.

## Keeping the entire original singularity category inside the annihilator of the injectives

There is a stronger choice of the intermediate selfinjective algebra. Over the same field let L=H⊗C and let

    B = [[L,DL],[DL,L]]

with ordinary left and right L-actions on the two off-diagonal blocks and all products of two off-diagonal elements zero. This is the two-sheeted trivial extension of L. It is Frobenius. Namely the linear form λ(a,u;v,b)=u(1)+v(1) gives a nondegenerate associative pairing λ(xy). Multiplying a single diagonal entry by an appropriate off-diagonal dual detects it; multiplying a single off-diagonal dual by an appropriate diagonal entry detects it. Each of these tests can isolate its entry by choosing the block of y. Hence B is selfinjective, with DB in add B. Its Nakayama automorphism exchanges the two diagonal idempotents (under the ordinary dual bimodule convention the swap itself pairs the products).

Write e₀ for the first sheet. For Y∈Dᵇ(C), K(Y) is Z⊗Y on the first sheet and zero on the second. There is an augmentation identifying it with Be₀⊗ᴸ_L(Z⊗Y). Restriction at the first sheet gives the identity; restriction at the second is DL⊗ᴸ_L(Z⊗Y)=0, using the regular-null input exactly as above. Ordinary derived Hom on K(Y),K(Y') is therefore RHom_C(Y,Y'). The full regular evaluation contribution to their singular mapping complex is zero:

    H_B(KY)⊗ᴸ_B K(Y')
      ≃ (H_B(KY)e₀)⊗ᴸ_L(Z⊗Y') = 0,

because H_B(KY)e₀=RHom_B(KY,Be₀)=RHom_L(Z⊗Y,L)=0. Consequently, on the whole embedded ordinary bounded derived category all ordinary maps and all higher compositions survive singular localization, with its actual unit as the comparison. The existence of additional stable arrows into the second sheet is compatible with this calculation.

Now let N be any finite self-orthogonal left C-module. Set P=B⊕K(N), E=End_B(P)ᵒᵖ. It is self-orthogonal and contains the injective cogenerator up to add, because B is selfinjective and K preserves ordinary Homs. For bounded finite Y with RHom_C(N,Y) bounded, set M(Y)=J K(Y) in the strong coefficient realization of the preceding sections. This defines an enhanced, fully faithful ordinary embedding on that domain. Both true singular comparisons are preserved: after removing B, K still preserves every original morphism between objects in its range. Killing K(N) now computes the bar through K(N), with both endpoint modules, its endomorphism dga and its composition maps identical to those in the original category. Thus for every Y,Y' in the domain there is an equality of the specified comparison morphisms and an equivalence

    S_Γ(MY,MY') ≃ RHom_{D_N(C)/thick(N)}(Y,Y'),

where D_N(C) consists of bounded Y with bounded RHom_C(N,Y). Equivalently one can compute the two successive dg quotients by B and K(N) wholly on the span of the marked objects and B; the first full subcategory cannot change any of its Homs upon inclusion in D_sg(B), since the bar through B uses the same two endpoint complexes. Since the inclusion into D_sg(B) is fully faithful on K(D_N), the second bar through K(N) continues to agree. No inclusion of a larger category of unbounded modules is involved.

Every mark M(Y) has S_Γ(MY,DΓ)=0 by the relative bidual formula and DB∈add P. For finite modules Y with Ext_C^{>0}(N,Y)=0 it is an ordinary module, and

    Ext_Γ^j(MY,Γ) ≅ Ext_C^j(Y,N)      for j>0.

Indeed W_{KY}=RHom_B(KY,B)⊕RHom_C(Y,N), and the first term is concentrated in degree zero. If N=C, M is exact on the *whole* original heart. To see exactness directly, K is exact, then the new source evaluation is Hom_B(P,K(Y))≅K(Y)⊕Y, exact in Y; the new terminal is K(Y)⊗Z, also exact. It sends the category of perfects of C into perfects of Γ since K(C)∈add P and J(P) is projective. The induced functor

    D_sg(C) → {X∈D_sg(Γ) : RHom_sg(Γ)(X,DΓ)=0}

is fully faithful and preserves the original ordinary-to-singular comparison on the heart. Within this copy the *genuine* finite Gorenstein locus over Γ is precisely the bounded-regular locus of C. Thus the entire pattern of usual singular morphisms and one-sided regular bounds on a heart can coexist with total annihilation of all singular injective probes. The construction is effective over every field with the scalar regular-null input and hence over every characteristic-zero field on the evidence used here.

The preceding proof that DΓ is nonperfect still applies, because the intermediate B is selfinjective and B∈add P. The explicit exceptional input with regular dimensions 2 and 5·2^{n−2} accordingly has its original graded singular endomorphisms as well as the original ordinary scalar endomorphisms. All preexisting singular and regular phenomena of any source C can be used in the same way.

## A cyclic family of Serre-dual morphisms

For every r≥2 put B_r=T_r(L), with r diagonal copies of L indexed in ℤ/r, a copy of DL in e_{j+1}B_r e_j, and all products of two such off-diagonal elements zero. Let K_j(Y) have Z⊗Y on sheet j and zero elsewhere. The same augmentation gives K_j(Y)≃B_r e_j⊗ᴸ_L(Z⊗Y). Applying ordinary adjunction twice gives

    RHom_{B_r}(K_iY,K_jY') = RHom_C(Y,Y') if j=i, and zero otherwise.

The three possible regular columns are H_{B_r}(K_iY)e_i=0 by regular nullity, H_{B_r}(K_iY)e_{i−1}=D(Z⊗Y), and zero on all remaining columns. Tensoring with the induced K_j(Y') proves

    S_{B_r}(K_iY,K_jY') ≃ RHom_C(Y,Y')                   if j=i,
                         ≃ D RHom_C(Y',Y)[1]               if j=i−1,
                         ≃ 0                                otherwise.

For the middle case use D(Z⊗Y)⊗ᴸ_L (Z⊗Y')=D RHom_L(Z⊗Y',Z⊗Y). This identity uses the bounded finite inputs and degreewise finite projective resolutions; Z and the modules can first be taken in the heart, then extended to bounded complexes by finite triangles. The singular comparison is the ordinary equivalence on each sheet and the zero-to-dual arrow between adjacent sheets. The formula is natural in both labels, hence identifies composition with same-sheet arrows on both sides of an adjacent-sheet dual. It makes no claim identifying a higher product around the entire cycle. The Frobenius form is the sum of the off-diagonal functionals at 1, and its Nakayama permutation rotates the sheets. The two-fold operation and its ordinary induction are those of Enomoto, [arXiv:2609.19172v1](https://arxiv.org/abs/2609.19172v1), Proposition 2.4 and Theorem 3.1, recorded in homological-implications:27; the vanishing of the evaluation term uses the stronger regular-null input.

## Prescribing the regular complex while keeping every ordinary map singular

Here is a different use of the strong coefficient. Let B,C,E be any finite-dimensional algebras, U a finite C–B bimodule, and T a finite C–E bimodule. Take the ordinary algebra R of diagrams with two disjoint sources b,e and one old terminal c, with diagonal blocks B,E,C and arrows U from b to c and T from e to c. Let q(Y) be the stalk of Y at b, and put P=Re (all e-source projectives). The projection to the b-coordinate is exact, and maps into q(Y') are precisely b-coordinate maps to Y'; this also gives ordinary fully faithfulness on Dᵇ(B) by derived adjunction. The incoming maps from P into every q(Y) are zero. For every bounded finite Y there is a natural equivalence of right E-complexes

    RHom_R(q(Y),P) ≃ RHom_C(U⊗ᴸ_B Y,T)[−1].

Indeed the natural map Re_b⊗ᴸ_B Y→q(Y) is the identity at the b-vertex and has fiber equal to the c-stalk of U⊗ᴸ_B Y. The e-vertex is zero. Maps from Re_b⊗ᴸ_B Y to P vanish because e_bP=0. Derived adjunction from the old terminal now gives the formula. The triangle lives in the full derived category if U⊗ᴸ_B Y is infinite on the left. The finite bounded q(Y) has no such restriction.

Apply the characteristic-zero strong realization of ARC:175 at P. The resulting functor F(Y)=Jq(Y) is exact on all finite modules, and is fully faithful on Dᵇ(B) both before and after passing to the singularity category of the new ordinary algebra. The full singular comparison on F(Y),F(Y') is an equivalence in all degrees because its bar through P has the zero factor RHom_R(P,q(Y')). The entire absolute regular dual on this family, including its right E-action, is

    RHom_Γ(F(Y),Γ) ≃ RHom_C(U⊗ᴸ_B Y,T)[−1],

induced from the e-source as a right Γ-module. Choosing C=B and U=B allows any finite B–E coefficient T in RHom_B(Y,T)[−1]. Choosing a more general U allows the coefficient RHom_C(U,T) in D(B⊗Eᵒᵖ), by derived tensor–Hom adjunction. This separates the ordinary-to-singular morphism on the whole given bounded derived category from the chosen incoming regular tests.

In particular, for any finite collections of finite C-modules U_i,T_j, take B=kʳ, E=kˢ, U=⊕U_i, T=⊕T_j. The r source simples q_i are one-dimensional injectives (their sources have no incoming arrows), their derived self-maps are scalars in degree zero, and all maps in both directions between distinct members vanish. Choosing the known Z to be the one-dimensional injective regular-null simple of the 205-dimensional algebra, F(q_i) is again a one-dimensional injective simple: its source coordinate is zero and its terminal coordinate q_i⊗Z is injective as a tensor of finite injectives. The coinduction from the terminal of this injective has source zero since RHom_R(P,q_i)=0 and the scalar endomorphisms of Z give source value zero. Coinduction sends injectives to injectives because terminal evaluation is exact. The full matrix of ordinary and singular Homs on these simples has only the r diagonal scalar identities. The j-th right E-column of their absolute regular complexes is exactly RHom_C(U_i,T_j)[−1]. This constructs one ordinary finite algebra for the entire prescribed finite matrix, with no requirement on the original modules U_i,T_j. The conclusion about an injective simple uses the one-dimensional injective property of the scalar coefficient; the fully faithful family version only uses its scalar regular nullity. The assertion is conditional in fields where that stronger coefficient is not available.

Each single characteristic-zero affine orbit in the companion dynamics construction may therefore be assigned a singularly exceptional injective simple with its mixed positive Ext profile shifted up by one. The scalar framing uses the chosen module U_i, so varying an infinite parameter family does not produce infinitely many simple types on one ordinary algebra. The original curve realization, whose marks need not be exceptional, does keep its algebra fixed.
