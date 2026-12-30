# Finite cones and comparison with a corner singularity category

Date: 2026-12-08T10:27:52+09:00
Agent: OpenAI Codex, finite cancellation discovery assignment.
Status: proved/agent, without an independent or owner check.

The question is whether an all-field scalar ARC mark with bounded, nonzero negative singular self-maps supplies a scalar ordinary and singular mark with bounded regular dual. There are precise obstructions inside its thick subcategory and for the triangular realization of a relative quotient.

Write O,F,S for ordinary mappings, the regular-dual tensor, and singular mappings as in [the orbit and finite approximation note](2026-12-08-093821-the-singular-endomorphisms-of-a-scalar-orbit-and-arbitrarily-long-comparison-ranges.md). The cohomological shift moves Hⁿ(X[1]) to Hⁿ⁺¹(X).

## Finite cones, including idempotent summands

For the totally orthogonal returned compact orbit of §1 of that note, suppose H=RHom_B(E,E) is nonpositive in cohomology, with H⁰(H)=k. Then the Euler pairing is identically zero on the whole idempotent-complete subcategory thick(M) of the final ordinary singularity category. In particular no sequence of cones, shifts, finite sums and direct summands formed inside that category can give an object with singular endomorphism algebra k. The same holds in thick(M⊠Y) when the generated endomorphism algebra is H⊗H′ for any proper nonpositive dg algebra H′ with H⁰(H′)=k, and for a finite family of totally orthogonal such marks.

Indeed, all compact orbit values E_i have the same self-Hom, while all their mutual Hom complexes at distinct i vanish. If χ(H)≠0 the classes of every finite orbit segment are linearly independent over ℚ in K₀(per B)⊗ℚ, by pairing with those very classes. This group has finite rank. One may use directly that the smooth proper window has finitely many directed vertices. More generally for a proper connective dg algebra K₀(per B)=K₀(proj H⁰B), by the usual perfect connective dévissage. Hence χ(H)=0. The endomorphism comparison of the orbit note gives thick(M)≃per H by enhanced Yoneda.

For clarity, in per H the free class generates the entire K₀ even after retracts. Replace H by its nonpositive dg truncation, equipped with its canonical augmentation to H⁰H=k. For a bounded-above perfect P with top cohomological degree b, Hᵇ(k⊗ᴸ_H P)=Hᵇ(P), by right t-exactness, truncation at b, and H⁰H=k. Attach finitely many copies of H[−b] mapping to a basis in that degree. On applying k⊗ᴸ_H− the cone removes exactly this vector space and preserves all lower groups. The total cohomology of k⊗ᴸ_H P is finite, since P is perfect. Repetition stops; a remaining perfect with zero derived reduction is zero by its top cohomology test. Every perfect therefore has a finite filtration by shifts of H. The Euler pairing between any two perfects is an integer product times χ(H), proving the assertion. For H⊗H′ the hypotheses hold and χ(H⊗H′)=0, and a totally orthogonal finite union is a product on the generated categories.

## The relative quotient with a scalar coefficient of finite accuracy

Let R be a finite-dimensional ordinary algebra with idempotent e, P=Re and E=eRe. Let A be another finite-dimensional algebra and Z a finite scalar module with O_A(Z,Z)=k, which is nonprojective. Assume RHom_A(Z,A) is bounded and let F_Z=F_A(Z,Z). A scalar ARC simple, including the deep all-field seed above, meets these conditions. For the formulas it suffices that the evaluation F_Z→O_A(Z,Z)=k is zero in D(k); nonprojectivity of a nonexceptional regular-target mark alone need not imply that if there are positive regular extensions, so for definiteness assume Ext_A^{>0}(Z,A)=0 or assume nullity of the displayed evaluation. Under the positive-vanishing hypothesis H⁰F_Z=Hom_A(Z,A)⊗_A Z, and every resulting endomorphism of the nonprojective simple factors through a projective and is zero, which proves nullity.

Use the triangular algebra Γ with source E, target D=R⊗A and arrow T=P⊗Z as a D–E bimodule, and the coinduced embedding JX=(eX,X⊗Z;ev) from [the relative quotient realization](2026-12-06-164050-quotients-by-self-orthogonal-modules-inside-ordinary-singularity-categories.md). The unit k→O_A(Z,Z) suffices for ordinary full faithfulness and JP=B₁=(E,T,id) is projective. Take X,Y in per R. Let

    K(X,Y)=cofib(RHom_R(X,P)⊗ᴸ_E eY → RHom_R(X,Y)).

These are the mappings in per R/thick(P), using the enhanced quotient. Applying e to projectives induces a functor per R/thick(P)→D_sg(E). Denote its actual map on this pair by γ:K(X,Y)→S_E(eX,eY). There is a splitting, natural in X,Y with respect to ordinary R-perfect morphisms,

    S_Γ(JX,JY) ≃ K(X,Y) ⊕ (F_Z[1] ⊗ fib(γ)).

Under it localization from O_R(X,Y) has first component the ordinary quotient map O_R(X,Y)→K(X,Y) and second component zero. This is a statement about complexes and ordinary functoriality, without asserting that the extra summand is a square-zero ideal for all singular compositions.

**Proof.** Kill the two projectives B₀=(0,D) and B₁ in that order, using the enhanced quotient bar. The first quotient on marked objects is the cofiber of

    F_Z ⊗ g_X(Y) → O_R(X,Y),
    g_X(Y)=fib(RHom_R(X,Y)→RHom_E(eX,eY)).

Indeed the regular B₀ mapping complex is G_X⊗RHom_A(Z,A) with G_X=fib(RHom_R(X,R)→RHom_E(eX,eR)), and the other B₀ column is Y⊗Z. Tensoring G_X over R with Y identifies with g_X(Y), since Y∈per R. Evaluation on the terminal vertex identifies the arrow with the inclusion of the fiber tensored with the scalar evaluation F_Z→k. The latter is zero. Choose a single chain nullhomotopy of this scalar map over k; because it tensors with the natural inclusion, this gives a splitting O_R(X,Y)⊕g_X(Y)⊗F_Z[1], natural for ordinary morphisms in both arguments. Ordinary localization is inclusion in the first summand. These statements also follow by writing the finite-resolution comparison into the first bar. After replacing the scalar target by a quasi-isomorphic copy of k, all complexes over k admit the chain homotopy for a zero derived map.

For X=P the fiber g_P(Y) vanishes. Hence in the first quotient the entire row out of B₁ is still RHom_R(P,Y)=eY and its endomorphism algebra is still the ordinary corner (with the right-module opposite as needed). Removing B₁ uses the composition of the row into B₁ with these *ordinary* morphisms out of B₁. The natural splitting of the preceding paragraph therefore splits this bar into the ordinary quotient K(X,Y) and

    F_Z[1] ⊗ cofib(g_X(P)⊗ᴸ_E eY → g_X(Y)).

For this use of the E-action the nullhomotopy is the same scalar map for all Y and commutes with the ordinary action; the splitting is natural on the enhanced category per R. The latter cofiber without its scalar factor is fib(γ): take cofibers of the two rows of the square

    RHom_R(X,P)⊗ᴸ_E eY     →     RHom_R(X,Y)
               ↓                         ↓
    RHom_E(eX,E)⊗ᴸ_E eY    →     RHom_E(eX,eY).

The horizontal maps evaluate. The left vertical fiber is g_X(P)⊗ᴸ_E eY by exactness of derived tensor, and the right vertical fiber is g_X(Y). The bottom horizontal cofiber is the singular mapping complex over E. Commutativity of fibers and cofibers gives the claim. Killing B₀ and B₁ kills precisely per Γ.

## A converse for attempts to make the coefficient exact

Assume F_Z≠0, and let X be an ordinary R-projective with End_R(X)=k. Then JX is ordinary-exceptional with endomorphism ring k, of possibly higher vector-space dimension. If its localization is an equivalence onto its own singular mappings, then

    RHom_R(X,P)⊗ᴸ_E eX=0,             S_E(eX,eX)≃k.

Here the second equivalence is induced by the unit and is therefore one of unital derived endomorphism algebras. If the full regular dual of JX is bounded, then RHom_E(eX,E) is bounded too. Conversely these conditions, including that the indicated comparison is a unital copy of k, give the pure-boundary self-comparison; the asserted regular boundedness in the reverse direction additionally requires bounded G_X, as follows from the terminal column formula. The conclusion applies more generally when End_R(X) is finite and its ordinary-to-singular map is prescribed within this construction.

Indeed the first paragraph of the splitting makes localization into K(X,X) an equivalence if its localization into S_Γ is one. Since the map also has zero component in the other summand, that summand must vanish. Tensor by a nonzero complex over a field is conservative, so γ is an equivalence. This proves both displayed claims. If RHom_Γ(JX,Γ) is bounded, then its B₀ column G_X⊗RHom_A(Z,A) is bounded. The scalar full dual is bounded and nonzero since F_Z≠0. Künneth shows G_X is bounded. Its e-component is fib(RHom_R(X,P)→RHom_E(eX,E)), and its first term is finite in degree zero since X is projective. Thus the full dual of eX over E is bounded.

This is already enough for a pure scalar ordinary mark without the quotient construction. For any nonzero finite E-module V with bounded RHom_E(V,E) and S_E(V,V)=k in degree zero, its ordinary self-Hom is bounded, by the evaluation triangle and the upper bound on F_E(V,V). Add a single scalar source to E with radical V. The source simple has O=k and in the singularity category identifies with the shifted copy of V, since its projective cover has radical V and the terminal embedding preserves singularity categories (the source is smooth). Equivalently in this triangular algebra, the terminal-block quotient description yields the same scalar singular Hom. Its regular columns are RHom_E(V,E)[−1] and cofib(k→RHom_E(V,V))[−1], so they are bounded. Thus the existence of a bounded scalar self-comparison cannot be manufactured from an E-corner without such a bounded mark by this projective relative construction.

In particular the finite tensor and finite cone operations in these two sections can move a nonzero defect arbitrarily far down in the all-field example, but they cannot make it zero without a further input. These are restrictions on the stated operations. They do not preclude a different dg deformation or a construction involving an unbounded inverse system.

## A positive polynomial parameter prevents an exceptional compact

Let D be any dg algebra over k, let d≥2 be even, let x be a central closed indeterminate of cohomological degree d, and set B=D⊗k[x]. For a compact presilting W∈per B with finite-dimensional total self-Hom put V=res_D W. Then V is compact and presilting. If P_C(t)=Σₙ dim Hⁿ(C)tⁿ for a finite complex C, then

    P_End_B(W)(t) = (1+t^(1−d)) P_End_D(V)(t).

Thus per B contains no exceptional object. In the presence of two polynomial variables of the same even degree the square of the factor divides the self-dimension polynomial of every proper-self-Hom presilting compact, with a quotient having nonnegative integer coefficients. In particular a scalar endomorphism in degree zero requires at least two independent classes in degree 1−d and at least one in degree 2−2d.

Indeed x:W[−d]→W is zero in D(B), by presilting. On passing to B/(x)=D the derived fiber W₀=k⊗ᴸ_{k[x]}W restricts over D to V⊕V[1−d]. The fiber of a compact is compact, hence so is its summand V. Perfect base change gives

    RHom_D(W₀,W₀) ≃ k⊗ᴸ_{k[x]}RHom_B(W,W).

This identification holds on finite free sources W and extends by cones and retracts. The multiplication by x on the right-hand mapping complex is nullhomotopic, since it is induced by the zero endomorphism of W. Writing C=RHom_B(W,W) and A=RHom_D(V,V) therefore gives

    C⊕C[1−d] ≃ A⊕A⊕A[1−d]⊕A[d−1].

In particular A has finite total cohomology. Cancelling 1+t^(d−1) from the identity of Laurent polynomials gives the claimed formula. Nonnegative coefficients and the absence of positive terms on the left imply the absence of positive terms in A. Applying this conclusion twice proves the second assertion. Taking C=k already gives a contradiction with just one variable, over any field. This reasoning allows unbounded underlying complexes of k-vector spaces for W itself.

For the regular-null simple T attached to an ordinary scalar ARC mark as in the [endomorphism-algebra note](2026-12-08-093821-a-simple-of-infinite-grade-and-its-koszul-dual-singular-endomorphisms.md), its derived endomorphism algebra is the associative Koszul dual of the augmented singular diagonal H. In the compact-adjunction lift of the orbit note H is the tensor product of the previous marked diagonal with Λ(α,β), with the two generators of degree 1−d, by full faithfulness of window restriction, the Koszul calculation, and the actual singular comparison. These are augmented algebras: at the level of augmented connective dg models the augmentation to H⁰=k is unique as a map to a discrete algebra. Tensoring their augmented bar resolutions gives the corresponding tensor product of Koszul duals, by connectivity and finite-dimensional terms in each degree. The Koszul dual of the exterior factor is k[x,y] on two generators of degree d. Thus the preceding obstruction applies to the entire thick(T) in Dᵇ and in D_sg; all objects of thick(T) are regular-null, so their ordinary and singular Hom coincide. It is stronger here than an obstruction only to cones of the original ARC simple, which lies on the other side of the endomorphism-algebra construction.

## A connected scalar mixed kernel for the exterior-three diagonal

For two ordinary algebras A,B and a finite B–A bimodule K form the triangular algebra Γ with source A and terminal B. Write jX=(X,K⊗ᴸ_A X,id) and iY=(0,Y). Suppose X∈Dᵇ(A), Y∈Dᵇ(B), and K⊗ᴸ_A X is bounded and finite. The mixed singular mapping complex has the form

    S_Γ(iY,jX) ≃ cofib(RHom_B(Y,K)⊗ᴸ_A X → RHom_B(Y,K⊗ᴸ_A X)).

First quotient by iB. The mixed map into jX after this quotient is S_B(Y,K⊗ᴸ_A X), and into jA it is S_B(Y,K). The row out of jA is still its ordinary row because RHom_Γ(jA,iB)=0. Thus quotienting by jA leaves the cofiber of S_B(Y,K)⊗ᴸ_A X→S_B(Y,K⊗ᴸ_A X). The finite-factor sides of the two evaluation triangles agree by associativity of derived tensor; their ordinary sides give the formula. This is exact in K on the locus where the specified derived tensors are bounded. For an exterior kernel K=L⊠N with N⊗ᴸ_A X proper this obstruction is zero by Künneth. At A=B and X=Y=M with O(M,M)=k, Ext^{>0}(M,A)=0, and finite F and H=S(M,M), K=A gives H and K=DA gives D H[1] by dualizing the original evaluation. Thus diagonal and dualizing kernels can have an obstruction with Euler zero even when the actual mixed complex is nonzero.

There is an actual connected kernel with scalar mixed Hom under the exterior-three model. Assume the final ordinary mark has formal singular diagonal H=Λ(α₁,α₂,α₃) with all |αᵢ|=−1. This follows if the intrinsic pre-auxiliary point has formal end k⊕k[1] and the only finite-lift additions are the two degree −1 exterior generators; dimensions alone are insufficient. Put Δ=End_A(A⊕M)ᵒᵖ, let e be the regular idempotent, f its complement, let T be the regular-null f-simple and use K=Δe as a Δ–A bimodule. The cofiber of Δe⊗ᴸ_A M→Δf is the left regular H, inflated from the derived quotient Δ//e to Δ. This follows by tensoring the bimodule quotient triangle Δe⊗ᴸ_A eΔ→Δ→Δ//e with Δf. In particular Δe⊗ᴸ_A M is bounded because H is. The preceding mixed formula and regular-nullity of T give

    S_Γ(iT,jM) ≃ RHom_Δ(T,Δe⊗ᴸ_A M) ≃ RHom_H(k,H)[−1].

The second equivalence uses the cofiber just displayed, RHom_Δ(T,Δf)=0, and full faithfulness of restriction from Δ//e. The graded exterior algebra is Frobenius, with one-dimensional socle in degree −3; as an H-module H is a shift of DH, which is coinduced from k. Hence RHom_H(k,H) has a single scalar in degree −3 and the mixed complex a single scalar in degree −2. This supplies a concrete finite ordinary gluing with a mixed Euler characteristic of one. The reversed mixed singular mapping complex is zero, since the entire source-to-target ordinary row and its factors through the two projectives vanish. The singular diagonal at jM is H, while that at iT is the positive polynomial algebra E=k[x₁,x₂,x₃] with all |xᵢ|=2.

This particular two-object gluing does not yet supply an exceptional compact. In fact it cannot. In the thick category generated by (iT,jM), the two projections yield finite perfect E- and H-components P and Q. The triangles for the triangular category, or finite twisted complex representatives with semiorthogonal diagonal blocks, compute each self-Hom by the fiber of the two component self-Homs into a mixed test. The latter is finite-dimensional for perfect P,Q, since the elementary mixed complex is a single scalar. The H-self-Hom is finite, since H is proper. Hence finite total self-Hom of the whole object implies finite total RHom_E(P,P). The central polynomial algebra acts on this endomorphism by the identity action on P. Each xᵢ therefore acts nilpotently on P in D(E), and hence on H*(P); the latter is finitely generated over k[x₁,x₂,x₃], by perfection and Noetherianity. Thus H*(P) has finite length, supported at the augmentation. In fact P lies in thick_E(k): iterated derived tensor with E/(xᵢ^N) makes P a summand up to shifts when all the xᵢ^N act null; the resulting finite complex is built from k, since E/(x₁^N,x₂^N,x₃^N) is finite-dimensional and has a finite filtration by shifts of k as an E-module. More explicitly P⊗ᴸ E/(x₁^N,x₂^N,x₃^N) is built from that quotient by perfection of P; its restriction contains P as a summand by the splitting at each variable. The endomorphism Euler pairing on this torsion perfect subcategory vanishes since RHom_E(k,k)=H and finite filtered constructions or length dévissage give integer multiples of χ(H)=0. For retracts one may use the Euler class of the finite-length graded cohomology: bounded finite modules over the positively graded polynomial E with no degree-one generators have a finite filtration by shifts of k in the derived category, via minimal models and the increasing-degree condition on higher module operations. Alternatively, duality sends this finite-length category to per H and the finite-cell argument above applies to its retracts. Similarly χ(Q,Q)=0. Finally the mixed Euler pairing between the torsion E-side and the H-side vanishes: on the generators k_E and H its mixed complex is RHom_E(k,k)[s] as a vector space, for the scalar edge shift s. The induced E-module on the edge alone is the augmentation module up to shift: all its reduced positive inputs have degree at least two, so every higher action on its single cohomology class vanishes. The same filtrations show zero mixed Euler on the whole two classes. Additivity of Euler on the triangular fiber gives zero for the proposed finite-self-Hom object. This excludes exceptional objects of the full two-mark subcategory, while exhibiting explicitly where a connected scalar edge can occur in an ordinary algebra.

## Cancellation of every polynomial self-extension over every field

The exterior-three case supplies an actual finite triangular construction where all the positive polynomial classes of T disappear from ordinary self-Hom, and the whole terminal regular column vanishes. A computable source column still prevents bounded regular dual. This calculation takes place in the full derived categories of the finite algebras rather than only in the compact quotient.

Keep Δ,T as above and write h for the left regular H=(Δ//e)f inflated to Δ. All of h and T are in the total left orthogonal to the regular module: both are restricted from Δ//e, and both projectives Δe and Δf are coinduced from eΔe. In the local chart, u:h→T is augmentation and v:T→h[−3] is a socle generator. They give quasi-isomorphisms k→RHom(h,T) and k→RHom(T,h[−3]). Write h_s=h[−3] and E=RHom(T,T)=k[x₁,x₂,x₃]. Form the finite proper connective Δ–Δ kernel

    K=cofib(h⊗D h_s → (T⊗D h_s) ⊕ (h⊗D T)),

using u on the first component and Dv on the second, with the difference sign on the dual mapping test. As a Δ-complex h has cohomology in degrees −3 through 0. Thus h_s lies in 0 through 3, Dh_s in −3 through 0, and the terms and their cofiber are connective. Bounded finite representatives and these maps are available over Δ; arbitrary derived representatives give the same proper connective triangular dg algebra Q with source and terminal Δ.

Put T at both vertices of Q. A marked structure map f:K⊗ᴸ_Δ T→T is the class represented by (id_T⊗v, u⊗id_T), with the common u⊗v value on the overlap. This is an actual lift: choose dg representatives for u,v and take the canonical equality of the two tensor composites, with matching tensor signs since u,v are degree zero. The resulting marked object W is in the heart and has vector-space dimension two. For Y∈{T,Δ,K} in the terminal block, write V_Y=RHom_Δ(T,Y) and U_Y=RHom_Δ(h,Y). Each U_Y has finite total cohomology; this follows from the local computations for h,T, from regular-nullity at Δ, and from finite triangularity for K considered only as a left complex. The mixed mapping test at source T is the fiber

    RHom_Δ(K⊗ᴸ_Δ T,Y) ≃ fib(V_Y ⊕ (U_Y⊗E) → U_Y).

The maps are restriction via u and evaluation via v. Indeed Dh_s⊗ᴸ_Δ T≃k, DT⊗ᴸ_Δ T≃D E, and the latter dual may be unbounded below, but U_Y is finite total. Consequently RHom_k(D E,U_Y)≃E⊗U_Y by finite-dimensionality of each E-degree. The map E→k is the scalar augmentation, since positive maps precomposed with the degree-zero socle have zero class and the end pairing is unital. For the complex decomposition choose the class 1 and its scalar complement E_red=cofib(k→E). The map V_Y→the fiber induced by f is split injective on complexes up to homotopy, with cofiber U_Y⊗E_red. Its projection to the first summand is the identity of V_Y, and the second component uses the unit in E. In particular if C=cofib(f:K⊗ᴸ T→T), then

    RHom_Δ(C,Y) ≃ (U_Y⊗E_red)[−1].

For self-Hom at W the two endpoint complexes are E⊕E. The positive row maps isomorphically to the positive part of the test fib(E⊕E→k): target classes act on the first copy alone and source classes on the second copy alone. Both endpoints act by their scalar difference on its degree-zero line. The mapping fiber is therefore k, in degree zero only, over every field. The terminal projective column of W is RHom_Δ(C,Δ)=0, since h is regular-null. The source projective jΔ=(Δ,K,id) has mapping complex RHom_Δ(C,K), since the remaining old term RHom_Δ(T,Δ) vanishes. As a complex of vector spaces this is

    RHom_Q(W,jΔ) ≃ (RHom_Δ(h,K)⊗E_red)[−1].

It is unbounded. Indeed applying RHom_Δ(h,−) to the finite kernel expresses RHom_Δ(h,K) as the cofiber of H⊗D h_s→D h_s⊕H⊗D T. The domain has total dimension 8·8=64 on cohomology; the target has 8+8=16. This cannot be a quasi-isomorphism. Thus a single nonprojective root test can cancel all three polynomial directions at once and kill the terminal regular column, while its use leaves a precisely identified positive source tail. Enlarging Q by the usual scalar shortening preserves this positive regular tail at degrees ≥2 by its generator triangle, if an ordinary model is wanted.

The assumed exterior diagonal is available from the [single finite sphere](2026-12-08-094743-a-finite-odd-cycle-square-with-the-endomorphism-algebra-of-the-three-sphere.md), with that result's constructing-agent provenance. Its two-vertex test gives the formal algebra k⊕k[1] at the intrinsic signed mark. The direct finite arrow model there introduces no shifted duplicate. Restriction from the local chart to the finite window preserves its derived endomorphism algebra. The auxiliary residue contributes the formal two-generator exterior algebra by the actual Koszul resolution, and external product takes their dg tensor product. The scalar singular comparison from the orbit note then gives the formal three-generator exterior algebra needed here; the total graded dimensions alone would not identify this model.

## A directed finite Koszul cell cannot kill a nonnilpotent operation

Let J be an exact endofunctor, let δ:Id→J[d] be a homogeneous natural transformation, let a:JX→X be any morphism, and let x=a[d]∘δ_X:X→X[d]. Then xᵐ factors through JᵐX[md] for every m≥1. Indeed naturality identifies δ_X∘a with Ja[d]∘δ_{JX}, and the same identity can be applied at each further shift and iterate. More explicitly the right factor is the m-fold composite of δ at X,JX,…,Jᵐ⁻¹X, followed on the left by the shifted composite of a,Ja,…,Jᵐ⁻¹a. Any Koszul signs for a chosen shift convention do not affect the factorization. Thus if JᵐX=0 for a finite m, the operation x is nilpotent. A nonnilpotent polynomial generator in RHom_Δ(T,T) cannot be killed by factoring it through such a natural relative operation for a proposed tensor-nilpotent one-arrow ideal. This only addresses operations represented in the displayed form.

## Open endpoint

Over a finite field, the package does not construct a finite ordinary algebra with a nonperfect mark whose ordinary and singular derived self-endomorphism algebras are both k under their actual comparison and whose full regular dual is bounded. Equivalently for existence one may ask for a scalar regular-null exceptional module, by source framing, high syzygy and the endomorphism-algebra transfer of ARC claims 136 and 264. The arbitrarily long finite approximations, the connected scalar edge and the complete cancellation of ordinary positive extensions above do not make the regular dual bounded in that strict construction.
