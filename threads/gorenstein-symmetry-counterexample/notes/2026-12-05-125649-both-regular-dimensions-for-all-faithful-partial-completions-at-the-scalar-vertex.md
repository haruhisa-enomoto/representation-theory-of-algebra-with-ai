# Both regular dimensions for every faithful partial completion over the scalar marked vertex

Date: 2026-12-05T12:56:49+09:00
Agent: Codex subagent old_degree_return (the two regular dimensions for arbitrary partial completions) and Codex (triangular enlargements and the single-arrow identity return)
Status: proved/agent.

Let L=End_Γ(G)ᵒᵖ, G=Γ⊕Ẑ, be the rational 27,649-dimensional scalar example, with Γ the fivefold cover of the 5,376-dimensional triangular algebra and Ẑ the lifted witness. In every faithful partial completion on this input the entire block pAe consists of positive-degree maps. There is no nonzero old-degree map available in the full ambient completion, for any return K or mixed product. In fact Hom_left-L(DL,L)=0.

## Triangular algebras whose bridge has two faithful quotients

Over a field let Γ₀ be the triangular algebra with diagonal algebras A_l,A_u and connecting (A_l,A_u)-bimodule F. Its left modules have components at l,u and a map F⊗_{A_u}X_u→X_l. Assume F has a quotient Q that is faithful as a left A_l-module and whose kernel F′ is faithful as a right A_u-module. Thus F is faithful on both sides. Then

    Hom_left-Γ₀(DΓ₀,Γ₀)=0.

The projective blocks at l,u are (A_l,0) and (F,A_u,multiplication). The injective blocks at u,l are (0,DA_u) and (DA_l,DF,evaluation), respectively. The evaluation F⊗_{A_u}DF→DA_l sends f⊗λ to the functional a↦λ(af). Even with λ restricted to DQ⊂DF its image spans DA_l. Indeed its image annihilator consists of the a with aQ=0, hence is zero by left faithfulness.

For a map from the l-injective to the u-projective write h:DA_l→F and k:DF→A_u for the two component maps. Compatibility means h(fλ)=f k(λ). If λ belongs to DQ then fλ=0 for f∈F′, since F′ is a left submodule. Right faithfulness of F′ gives k(λ)=0. As fλ for λ∈DQ span DA_l, it follows that h=0. Now F k(λ)=0 for all λ, hence k=0. A map from the l-injective to the l-projective is zero by surjectivity of evaluation. For a map from the u-injective to the u-projective, the condition F k=0 forces k=0, and the remaining pair of blocks have disjoint support. This proves the vanishing.

For the 5,376-dimensional Γ₀ the primary bridge F has two jointly surjective bimodule maps to twisted copies A_(α₂), A_(α₄) of the regular 188-dimensional symmetric core. Take Q to be the first copy. Its kernel surjects onto the second copy, so the faithfulness hypotheses both hold. The precise input is §4 of the audit of the 5,376-dimensional ARC example. Passing to Γ preserves the vanishing. Forgetting the ℤ/5-grading sends each covering projective and injective to the corresponding projective and injective of Γ₀ with its grading forgotten. This can be seen from the graded primitive rows and columns and their vector-space duals. Every degree-zero map would give an ordinary map over Γ₀.

## Passage to the endomorphism ring

In general let G be a finite torsionless generator of Γ-mod, with L=End_Γ(G)ᵒᵖ, and suppose Hom_Γ(DΓ,Γ)=0. For every two-sided ideal N of L and all indecomposable summands G_i,G_x of G,

    Hom_left-L(D(e_iN),Le_x)=0.

Let g₀ be the regular summand idempotent, so g₀L≅G as a (Γ,L)-bimodule, and Le_x=Hom_Γ(G,G_x). By tensor–Hom adjunction the displayed space identifies with Hom_Γ(D(e_iN g₀),G_x). Now e_iN g₀ is a right Γ-submodule of Hom_Γ(G_i,Γ), which embeds into a finite sum of Γ by precomposition with a free cover of G_i. Its dual is therefore a quotient of a finite sum of DΓ. By hypothesis G_x is a submodule of a finite sum of Γ. A nonzero map between these two subquotients would give a nonzero map from a sum of DΓ to a sum of Γ, a contradiction. In the scalar example Ẑ is Gorenstein-projective, hence torsionless. The all-degree proof for the covered witness is also given in [the two-layer calculation](2026-12-05-113407-both-regular-dimensions-for-every-return-at-the-scalar-marked-vertex.md). Taking N=L gives the stronger Hom_left-L(DL,L)=0. Every degree-zero pAe component of a faithful partial completion lies in Hom_left-L(D(e_iN),F₀e_x) for a two-sided ideal F₀⊂L, and vanishes by the general assertion. The full maps and all faithful subalgebras are described in [the branching-simple calculation](2026-12-05-105254-the-branching-simple-in-the-injective-completion-and-its-graded-obstruction.md).

## The f-injective with an arbitrary pAf block

Let j be the marked scalar label, R=jL, I=DR, K the right L-module used in the two-step construction and r≥2 the branching multiplicity. Write e and p for the old and paired copies of L, and f,g for the outer vertices. For any faithful partial completion, even allowing arbitrary pAf and pAg, one has

    pd_right-A D(Af)<∞  implies  pd_right-L K<∞.

The grading assigns one to K and the r backward arrows, and zero to L,I and the other structure maps. The preceding vanishing shows that all of pAe lies in degree one. All pAf,pAg lie in degree zero, hence every partial completion is graded, even if no homogeneous generators were assumed. Write U_f=pAf. In the ambient algebra the maps E→Bf are indexed by the vectors a∈Nj, with a·(∑ im b_i)=0 for the given mixed maps b_i:K→jL. Their old component DL→I is the dual of jL→L, r′↦ar′, and their f component is zero. Thus U_f is a left submodule of Lj in this identification. See [the full map calculation](2026-12-05-111209-the-two-integral-obstructions-at-a-scalar-injective-envelope.md).

Use the homogeneous map jA⊕gA⟨−1⟩^r→J_f=D(Af) determined by evaluation on e_jAf=jI and the dual basis of the backward arrows gAf. In degree zero its old component includes the identity jL→R and the map from K^r consists of the r mixed maps; its e-kernel is K^r. At p the source is jDL=D(Lj) and the map to D(U_f) restricts functionals under the displayed inclusion U_f⊂Lj: evaluation on a∈U_f of the product represented by λ∈D(Lj) is λ(aj)=λ(a). This is surjective. At g the map is the isomorphism given by the chosen basis, and the backward arrows give a surjection at f. Its kernel is concentrated in degree zero, since the entire degree −1 part was at g, the j row of the old projective has entries only in degree zero and the g row originally had entries only in degrees zero and one.

If J_f is perfect, its kernel under this projective epimorphism is perfect. Extracting internal degree zero in its finite minimal graded resolution gives an A₀-projective resolution: every generator degree in that resolution is nonnegative. Restriction to e is exact and takes A₀-projectives to L-projectives or zero, because no f,g,p row of A₀ reaches e. The e-component K^r is thus L-perfect. In particular the presence of a nonzero positive Tor group Tor_i^L(K,M) in arbitrarily large degrees forces pd_A J_f=∞ for every partial completion of this base.

## Every partial completion retains the same infinite primitive injective

In fact J_f has infinite projective dimension for every K, all r mixed maps, and every faithful partial completion on this 27,649-dimensional scalar algebra. In particular id(_A A)=∞ for every member of this family. The proof addresses this orientation.

First write S for the simple *right* L-module at j. It satisfies Ext^n_{right-L}(S,L)=0 for every n≥0, as does the omitted left simple in the opposite convention. Here is the justification. Write (−)*=Hom_Γ(−,Γ). The covered marked Ẑ is Gorenstein-projective, nonprojective, and has Ext^n_Γ(Ẑ,Ẑ⊕Γ)=0 for n>0. Its dual is a nonprojective Gorenstein-projective module over Γᵒᵖ. Dualizing a totally acyclic complex of finite projectives gives the totally acyclic complex for the dual. In the stable categories of Gorenstein-projectives this duality exchanges the suspension with its inverse. Thus the stable morphism space from Ẑ to Ẑ[n] is isomorphic, by duality and simultaneous shift, to the one from Ẑ* to Ẑ*[n]. These are the respective ordinary positive self-Ext groups. The positive Ext of Ẑ* into the opposite regular module vanish by total acyclicity. Reflexivity of the summands of G gives End_{Γᵒᵖ}(G*)ᵒᵖ≅Lᵒᵖ, carrying the marked summand to the marked summand. Applying Hom_{Γᵒᵖ}(G*,−) to an injective resolution of G* gives a resolution of the left regular Lᵒᵖ by injectives from the original projective summands of Γᵒᵖ. They have no marked socle, since G* contains the nonprojective Ẑ* as an additional indecomposable. This is the omitted-simple argument of [the scalar construction](2026-12-02-071414-an-omitted-simple-with-a-scalar-projective-endomorphism-ring.md), now over Γᵒᵖ. It proves the asserted vanishing in degree zero as well. Consequently RHom_{right-L}(S,−) vanishes on every perfect complex, by taking thick closure of L.

Let E₀ denote the degree-zero kernel from the preceding section. It has E₀e=K^r and E₀p=D(Lj/U_f). Write b:K^r→jL for the sum of the r mixed maps, incorporating the sign coming from choosing the graph of −b for the e-kernel. Assume J_f is perfect, so E₀ is A₀-perfect and K is right L-perfect. The canonical action morphism in the derived category

    (K^r)⊗ᴸ_L eA₀ → E₀

has a perfect cone. Its restriction at e is an isomorphism. Any perfect right A₀-complex acyclic at e has a finite projective representative with no e-labelled terms: choose a bounded minimal projective complex for it, then restrict to e. Since no other projective rows have any e component, and the e-to-e radical maps are the radical maps of L, the restriction is a bounded minimal acyclic complex of finite L-projectives and is zero. All remaining projectives (f,g,p) restrict at p to R,0,L-projectives, respectively. Thus restriction at p takes the cone to a perfect right L-complex.

At p the action morphism is

    ψ: ν(K^r)=(K^r)⊗ᴸ_L DL  →  D(Lj/U_f).

After inclusion D(Lj/U_f)→D(Lj), it is ν(b) up to an overall sign. Indeed at e the jA component of an element of E₀e is −b(k), the g-projective rows have zero p component, and multiplication by eAp=DL in the jA row is jL⊗DL→jDL. Perfection implies that composition with ψ induces an isomorphism on Hom_{D^b(right-L)}(S,−), by the vanishing on perfect cones just proved.

The left ideal U_f⊂Nj belongs to (rad L)j. To see this directly, jN=0 by its definition from R, so jU_f=0, whereas the inclusion of a left submodule of Lj which is not contained in (rad L)j would make that submodule all of Lj. Hence inclusion D(Lj/U_f)→D(Lj) induces an isomorphism on the one-dimensional Hom(S,−): the simple socle at j survives in D(Lj/U_f). For a perfect right complex P there is a natural isomorphism Hom(S,νP)=D Hom(P,S) in the derived category. This is the tensor–Hom duality for a finite complex of right projectives. In particular the map Hom(S,ν b) is dual to precomposition Hom(jL,S)→Hom(K^r,S) with b. If im b⊂rad(jL), that latter map is zero. This contradicts the composition of the two isomorphisms just obtained. Thus b must be surjective.

The image of at least one individual mixed map is then all of jL, since a proper submodule of jL lies in its unique maximal submodule. That epimorphism splits. In addition, the condition U_f·im b=0 and U_f⊂Lj give U_f=0. The map ψ is now ν(b) with target D(Lj). Its cone is ν(ker b)[1], since the epimorphism onto jL splits. As K contains jL, the Krull–Schmidt decomposition of ker b has at least r−1 copies of jL. Consequently the cone contains D(Lj)[1] as a direct summand. The old right injective D(Lj) has infinite projective dimension by [the marked mod-five class](2026-12-05-111209-the-two-integral-obstructions-at-a-scalar-injective-envelope.md). This contradicts its perfection and proves the assertion for all choices. No nonzero hypothesis on V=pAg was used in the proof for J_f.

## Infinity on the other regular side

Here an omitted *left* simple suffices. In the same two-step construction, assume pAe consists only of pure positive-degree returns, and let M be the left simple at j. Suppose Ext_L^n(M,L)=0 for every n≥0. Then id(A_A)=∞ for every K, pAf, pAg, pAe and mixed product as above, as soon as r≥1.

We first prove that the simple *left* module S_f^l has infinite projective dimension over A₀. Set U_f=pAf⊂(rad L)j, with jU_f=0 as above, and R=jL. Quotient A₀ by the old e block. The quotient functor on left modules given by retaining the f,g,p components is exact and sends left projectives to projectives or zero: all three rows f,g,p have zero e component. For S_f^l, its projective resolution there uses just the f,p labels because gA₀f=gA₀p=0. Thus finite projective dimension would imply the same in the f,p two-block algebra

    D′ = [ k    R ]
         [ U_f  L ].

The radical of the left projective D′f is supported at p and equals U_f there. Indeed RU_f=0, as all maps E→Bf kill the f component. For any minimal projective left L-resolution P→U_f, the induced complex D′p⊗_L P is an ordinary minimal projective resolution of this supported module. It is exact since D′p=L⊕R is right L-projective, and its module at degree zero has f-coordinate jU_f=0. The radical differentials between p-labelled projectives remain radical in D′: their p-endomorphism algebra is exactly L and all primitive idempotents stay primitive. Consequently U_f must be perfect as a left L-module if S_f^l is A₀-perfect.

The radical of A₀f in the full algebra has components I at e and U_f at p, with f,g components zero. Its p-to-e action is DL⊗_L U_f→I, d⊗u↦(r′↦d(ur′)). This is the Nakayama functor applied to the inclusion U_f→Lj on degree zero, by the formula for maps E→Bf. The natural action gives a map A₀p⊗_L P→rad(A₀f). If S_f^l is perfect, both sides are perfect by the preceding paragraph. The induced cone is quasi-isomorphic to its e-part: its p-component is the acyclic augmentation cone of P→U_f, f-component jP is acyclic, and its g-component is zero. The e-part is indeed a subcomplex, because A₀e has zero f,g,p components. Its complex of left L-modules is the cone of

    ν_l(U_f)=DL⊗ᴸ_L U_f  →  DL⊗_L Lj=D(jL)=I.

An e-supported complex perfect over A₀ must be perfect over L. For instance induction A₀e⊗_L− is exact and sends primitive L-projectives to the supported A₀-projectives. A minimal projective L-resolution of a bounded e-complex remains minimal as an A₀-resolution. Thus the displayed cone must be left L-perfect. The omitted-simple assumption annihilates every perfect target under RHom_L(M,−). The induced Hom(M,ν_l(U_f))→Hom(M,I)=k would have to be an isomorphism. It is dual to precomposition Hom_L(Lj,M)→Hom_L(U_f,M) with the inclusion, by tensor–Hom duality on the finite projective resolution P. That map is zero since U_f⊂(rad L)j. This contradiction proves that S_f^l is A₀-imperfect.

Suppose now that id(A_A)<∞. The graded left injectives D(fA) and D(gA) would both be perfect. The lowest occupied internal degree of a graded perfect module over nonnegatively graded A is A₀-perfect, by extracting that degree in its finite minimal graded resolution. If K≠0, the degree −1 layer of D(fA) is supported at e and equals DK there. Hence i_e DK is A₀-perfect; for K=0 this assertion holds immediately. The lowest layer of D(gA), in degree −1 since r≥1, has DK at e, r copies of the field at f (dual to the backwards arrows), and zero at g,p. Its e-part is a submodule since A₀e is supported only at e. The quotient is (S_f^l)^r. Since both the lowest layer and its e-submodule must be perfect, so must S_f^l. This contradiction proves id(A_A)=∞.

Thus every faithful partial completion over the 27,649-dimensional scalar input has both regular dimensions infinite, including the full completion, all mixed maps and V=0. More generally the proof on the right regular side requires only split basic L, I=D(jL) for a primitive j, zero old component for every pAe map, omission of the left M at j, and r≥1. The standard two-step construction supplies U_f⊂Nj⊂(rad L)j and jU_f=0 automatically. The proof for the left regular side requires this same structural zero-old-component condition, r≥2, and omission of the right simple at j; left omission is not used in the J_f proof. Right omission alone implies D(Lj) is imperfect because Hom(S_j,D(Lj))=k and every perfect complex is right-orthogonal to S_j. The scalar condition jLj=k is unnecessary in these arguments: the generator at j for the map jA→D(Af) is evaluation at j on jI, and all component formulas still hold. The rational input establishes both omissions and the zero-old-component property independently. No audit of the existing component calculations is used.

The r=1 case gives a different truth value for the f-injective at a full return: when K=jL and the single b is the identity, multiplication gives gA≅D(Af). Its pAf is forced to vanish; on e, g, f the map of these modules is the identity with the natural choices of bases. The right regular dimension remains infinite by the argument for r≥1. The projective dimensions of the other primitives determine whether the left side can be finite for any such partial choice.

## A necessary extra positive return, by the ordinary Cartan matrix

Suppose V=pAg≠0. Its marked component jV has dimension one, since I has essential simple socle and jI is one-dimensional. Put W=pAe/(V⊗ₖK). If either regular injective dimension is finite, then

    bᵗ[W] ≠ 0 modulo 5,

where b is the restriction to the twenty upper coordinates of the certified character from the two-layer calculation. This criterion also works without the stronger old-map vanishing just proved, if the upper rows of the projected old-return matrix vanish. Thus, in particular, with no extra positive returns beyond V⊗K, every mixed pairing and every partial pAf gives two infinite regular dimensions. It includes every choice with K=0 and V≠0.

In the vertex order (e,f,g,p) the ordinary Cartan, with right-projective rows, is

    H = [ C       c      0   Cᵗ ]
        [ k₀      1      1   r₀ ]
        [ k₀      r      1   0  ]
        [ vk₀+w   s      v   C  ],

where v=[V], s=[pAf], r₀=e_jᵗC, c=r₀ᵗ, k₀=[K], and w=[W]. As j(pAe)⊂jI⊗K=jV⊗K, one has e_jᵗw=0. Also e_jᵗs=0 and e_jᵗv=1. The row at f minus the row at p_j gives the elementary f row. Subtracting row g from row f and using this elementary row shows that u=(0,1,0,r₀) is in the row span. All calculations below are performed in 𝔽₅ on the integer entries, for algebras over ℚ.

Let a,b be the lower and upper parts of the original character as in the [finite certificate](../../../results/gorenstein-symmetry-counterexample/paired-scalar-return.md). Put x=b−a. Then xᵗC=0, xᵗCᵗ+bᵗC=0, bᵗc=1. Put v_b=bᵗv and t=r v_b−xᵗc−bᵗs. Direct multiplication gives

    zᵗ H=(bᵗw,0,0,0),   zᵗ=(xᵗ,t,−v_b,bᵗ−t e_jᵗ).

The coefficients multiplying k₀ cancel because e_jᵗv=1, as do those multiplying r₀. The dot product zᵗuᵗ equals t+bᵗc−t=1. If bᵗw=0, the left kernel therefore fails to annihilate the row span, and the column and row spans of H differ. Finiteness of either regular injective dimension would force containment, and hence equality by equality of the two ranks. This proves the criterion. No new finite computation is used.

## A single backward arrow and the identity return

Use the same rational scalar input, one backward arrow, K=jL and b the identity. Then J_f is projective, but both regular dimensions are still infinite in every faithful partial completion. More generally, for the evaluation obstruction in this paragraph it suffices that jLj=k, the right simple at j is omitted, D((rad L)j) is right-imperfect, and the maps pAe have only positive degree. Left omission supplies the infinite right regular dimension as above.

Indeed U_f=0 is forced by b. If V=pAg is nonzero, then jV=jI=k by essentiality of the socle of I. Consequently j(pAe)=jV⊗K; the map p_jA→rad(fA) is an isomorphism at e,p,g and both f components vanish. Thus pd S_f=1. If V=0 the vanishing-subcomplex case of the [evaluation argument](2026-12-05-125649-derived-evaluations-for-arbitrary-positive-return-modules.md) applies directly. In either case a finite left regular dimension would make the actual derived evaluation at j an isomorphism in the singularity category of right L-modules, the quotient of the bounded derived category by its perfect complexes. Its target is Y_j=D(Lj). Every element of K=jL annihilates (rad L)j because j(rad L)j=0. The bimodule W, embedded on the right in a sum of copies of K, has the same property. Thus the evaluation already factors, before passing to the quotient, through the inclusion S_j=D(Lj/(rad L)j)→Y_j. The factorization uses the ordinary action and the augmentation from the derived tensor.

Right omission gives Hom(S_j,P[n])=0 for every perfect P and every integer n in the bounded derived category. Thus localization is fully faithful on maps out of S_j: for a denominator X→S_j with perfect cone, the identity of S_j lifts to X, uniquely modulo that cone. In particular the endomorphism ring of S_j in the singularity category is k. The target Y_j is nonzero there since Hom(S_j,Y_j) is nonzero and the same localization argument applies. An isomorphism factoring through the socle inclusion would make Y_j a retract of S_j. Its associated nonzero idempotent is the identity because End(S_j)=k. Hence the inclusion itself would be invertible. Its cone is D((rad L)j), which has infinite projective dimension on this input: its dimension row is that of D(Lj) minus the marked simple row, and it pairs to 1 with the old character u satisfying Cu=0, Cᵗu=e_j and u_j=0 modulo five. This proves the obstruction even when J_f is projective. The [marked-class certificate](2026-12-05-111209-the-two-integral-obstructions-at-a-scalar-injective-envelope.md) supplies these three identities.

## Triangular enlargements with returns supported on the original algebra

Take the rational 27,649-dimensional algebra as B. More generally it suffices that B have a left and a right omitted simple at the same j, with D(Bj) of infinite right projective dimension. Let S be any finite-dimensional split basic algebra and N a (B,S)-bimodule projective on the left over B. Use the old triangular algebra L=[B,N;0,S]. In a faithful partial completion of L take I=D(jL), r≥2 and positive-degree pAe. Take K supported on the original B block. Then both regular dimensions of the completion are infinite, for all allowed pAf, pAg and mixed pairings.

The left omitted B-simple induces to the same left L-simple. Its resolution stays projective and its Hom into L computes Hom into B⊕N over B, hence remains exact including degree zero. The degree-zero argument above therefore gives infinite right regular dimension.

For the other side let M' be the omitted right B-simple. If M'⊗_B N=0, extension of scalars from B along the old projective row (B,N) takes the finite-dimensional module M' to the same simple supported on B. It is exact since N is left projective. By adjunction its derived Hom into L computes derived Hom over B into the old corner column, whose right B-module is B. The right simple is consequently still omitted. The f-injective argument gives infinite left regular dimension.

If M'⊗_B N is nonzero, there is a primitive y of S for which Ny contains Bj as a left direct summand: Ny is B-projective and M' pairs only with that projective label. The unpaired right injective at y is inflated from D(Ly), since K and all positive returns into e have zero y component. The projection of the completion onto L is an algebra map, as pAe has only positive degree and every other product returning to e from f or g is zero. A perfect inflation would force D(Ly) to be perfect over L by the exact restriction/inflation retraction. Restriction from L to B preserves projectives. The resulting right B-module D(Ny) contains D(Bj), a contradiction. This covers every left-projective N, including choices for which the added S has finite global dimension.
