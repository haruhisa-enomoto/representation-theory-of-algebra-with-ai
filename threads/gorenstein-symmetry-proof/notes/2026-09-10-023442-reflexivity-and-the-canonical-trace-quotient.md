# Reflexivity and the finite trace quotient in the canonical n=2 branch

Date: 2026-09-10T02:34:42+09:00
Agent: /root; proof by /root/fresh_gsc_route and /root, independently audited by /root/fresh_arc_route
Status: proved/agent; independently audited; no publication-novelty claim.
Provenance: /root/fresh_gsc_route identified the trace quotient in the failed finite core and the canonical bidual comparison. /root identified the action-preserving k-duality and proposed the extension of every trace-ideal map. Both independently checked the resulting finite regular-orthogonal quotient; its nonvanishing is not assumed.

## 1. Statement and canonical hypotheses

Let A be a finite-dimensional algebra with id(_A A)=pd(DA_A)=2. Let A→R be its actual canonical DA localization and assume that the unit induces an isomorphism A→H⁰R. No vanishing of the negative cohomology of R is assumed.

The canonical construction and duality identities used below are those
of [GSC13, GSC102 and GSC104–105](../CLAIMS.md).

Put

    T=DA, U=RHom_right-A(T,A),
    F=−⊗_A^L T, G=RHom_right-A(T,−),
    K=U⊗_A^L T → A → R → K[1],
    Q=H¹R, W=H^(−1)R.

The canonical properties are

    GF=Id, T⊗_A^L U=A, GR=0,
    RHom_left-A(R,A)=RHom_left-A(DR,A)=0,
    H^iR=0 for i>1.                              (1)

The finite-dimensional module

    V=Ext_right-A²(T,A)

has a right trace ideal τ=tr_right-A(V)⊂A. We prove that the finite LEFT module Z=A/τ satisfies

    Ext_left-A^i(Z,A)=0 for every i≥0.            (2)

Consequently Strong Nakayama for finite left modules makes V_A a generator. If the ordinary left regular Ext Euler map is injective, the resulting generator and canonical dimension equality give a contradiction. Thus under that Euler hypothesis the actual unit A→H⁰R cannot be an isomorphism when id(_A A)=2. This conclusion allows every negative cohomology group of R.

## 2. Concentration and the two right regular duals

Every ordinary right-module map f:T→A has zero composite with A→R because GR=0. Taking H⁰ of that composite and using the unit isomorphism proves f=0.

In the finite-width spectral sequence

    Ext_right-A^p(T,H^qR) ⇒ H^(p+q)(GR)=0,
    0≤p≤2,

the middle column has no possible incoming or outgoing differential. Therefore Ext_right-A¹(T,A)=0. The finite right projective dimension of T now gives

    U=V[−2], pd(_A V)≤2,
    RHom_left-A(V,A)=T[−2].                      (3)

The left action on V comes from the target A of Ext_right(T,A); the right action comes from the left action on the source T. Finite duality makes U⊗_A^L− fully faithful on LEFT derived categories, with right adjoint T⊗_A^L− and unit T⊗U=A. Hence

    RHom_left-A(V,V)=Aop[0]                     (4)

with the degree-zero isomorphism b↦r_b given by the actual right action. In particular V_A is faithful, and V is left self-orthogonal.

Since FV=K[2], the unit isomorphism gives

    V⊗_A T=Q, Tor₁^A(V,T)=0, Tor₂^A(V,T)=W.

Taking k-duals yields

    E:=Hom_right-A(V,A)=_A D(Q_A),
    Ext_right-A¹(V,A)=0,
    Ext_right-A²(V,A)=_A D(W_A).                 (5)

Only the displayed degrees are asserted. Throughout, D(Q_A) and D(W_A) use the RIGHT action of Q and W to define their LEFT module structure.

The same finite-width spectral sequence identifies

    Hom_right-A(T,Q)≅V                           (6)

as right A-modules. Its only possible differential incident with either term is d₂ from (0,1) to (2,0); both terms must disappear at the zero abutment. This isomorphism retains the right action induced by the fixed left action on T, even when a later right-module isomorphism involving Q does not preserve Q's left action.

## 3. Action-preserving transpose and ordinary reflexivity

Exact k-duality gives bimodule isomorphisms

    Ext_right-A^i(DA,A)≅Ext_left-A^i(DA,A).       (7)

This is an isomorphism of Ext vector spaces induced by the contravariant equivalence D, not an additional k-dual of the Ext space. The bimodule actions agree. For an ordinary right map f:T→A, target multiplication L_a on A transposes to precomposition with D(L_a)=r_a on the left source DA. This is the left action on Ext_left(DA,A). Precomposition with L_b on the right source DA transposes to postcomposition with D(L_b)=r_b on the left target A, which is its right action. The same identities on extension sequences prove (7) in every degree. We identify D²A=A by its natural bimodule evaluation.

In particular, with V'=Ext_left-A²(DA,A), one has V'≅V as A–A bimodules. The degree-zero and degree-one left Ext groups of DA into A vanish as well.

Apply the regular-left-dual hyper-Ext spectral sequence to DR. Since id(_A A)=2, its only columns are 0,1,2; a fixed total diagonal has finitely many terms, even though DR may be unbounded above. Its zero abutment from (1) gives

    Ext_left-A¹(H^jDR,A)=0,
    Hom_left-A(H^jDR,A)≅Ext_left-A²(H^(j+1)DR,A) (8)

for every j. These are the middle-column vanishing and the unique d₂. All outside bimodule actions are retained.

Here H^(−1)DR=E, H⁰DR=DA and H¹DR=D(W_A), while H^(−2)DR=0. It follows that

    Ext_left-A^{>0}(E,A)=0,
    Hom_left-A(E,A)≅V'≅V,
    Ext_left-A^{>0}(D(W_A),A)=0.                 (9)

For the last line, Ext¹ vanishes by (8), Ext² is Hom_left(DA,A)=0, and higher Ext vanishes by the assumed injective dimension.

Write M*=Hom(M,A), with the module side reversed. Equations (5) and (9) give an ordinary right-module isomorphism V**≅V. Every ordinary right dual of a finite left module is torsionless: dualize a finite left free cover. Thus V** is torsionless, and the abstract isomorphism implies that V is torsionless. Its NATURAL evaluation e_V:V→V** is therefore injective. The isomorphism of finite vector spaces gives equal dimensions, so e_V is an isomorphism. This proves ordinary right reflexivity without identifying the spectral-sequence edge map with e_V. The ordinary left dual E=V* is reflexive as well, by the evaluation identities for a reflexive module.

## 4. The exact trace quotient in the failed finite core

Apply Hom_left-A(−,V) to a finite left projective resolution

    0→P₂→P₁→P₀ --π→ V→0.

By (4), the resulting RIGHT sequence is exact:

    0→A_A→V₀→V₁→V₂→0,
    V_i=Hom_left-A(P_i,V)∈add(V_A).              (10)

The first map sends b to r_bπ. Its right-module identification is correct because r_b multiplied on its target by a is r_(ba).

Let C=im(V₀→V₁). Since Ext_right¹(V₀,A)=0, dualizing 0→A→V₀→C→0 gives

    coker(V₀*→A)≅Ext_right-A¹(C,A).              (11)

The image in (11) is exactly τ=tr_right(V). One can identify V₀* with E⊗_A P₀; under this identification the map is the balanced evaluation

    f⊗p ↦ f(π(p)).

Equivalently, choose projective generators of P₀ mapping to left generators v_j of V. Every functional on the corresponding summand e_jV extends to V by precomposition with e_j, so the image is the sum of all f(v_j). Conversely, writing v=Σ_j a_jv_j gives f(v)=Σ_j(f∘L_(a_j))(v_j); every f∘L_(a_j) is right A-linear. Hence the full trace is obtained. It is a two-sided ideal.

The sequence 0→C→V₁→V₂→0 and Ext_right¹(V₁,A)=0 give a LEFT module injection

    Z=A/τ≅Ext_right-A¹(C,A) ↪ Ext_right-A²(V₂,A).

The target is in add(_A D(W_A)) by (5). By (9), it has vanishing positive regular-left Ext. Since id(_A A)=2, the long exact sequence of this injection and its finite cokernel proves

    Ext_left-A^i(Z,A)=0 for i≥2.                 (12)

No splitting of the injection into D(W_A) is assumed.

## 5. Reflexivity extends every trace-ideal map

First Hom_left-A(Z,A)=0. Such a map is given by an element a∈A satisfying τa=0. Then for every v∈V and f∈E,

    f(va)=f(v)a=0.

Torsionlessness of V gives va=0 for every v. The actual right-action isomorphism Aop→End_left(V) in (4) makes V_A faithful, so a=0.

Next let h:_Aτ→_AA be any left A-linear map. For each v∈V, evaluation ev_v:E→A has image in τ and is left A-linear. Hence h∘ev_v lies in V**. Right reflexivity gives a unique g(v)∈V satisfying

    f(g(v))=h(f(v)) for every f∈E.              (13)

This defines a k-linear map g:V→V. It is also LEFT A-linear. For a∈A, use the right action on E induced by the left action on V, namely (fa)(v)=f(av). Equation (13) gives

    f(g(av))=h(f(av))=h((fa)(v))
            =(fa)(g(v))=f(ag(v)).

Torsionlessness therefore yields g(av)=ag(v). By (4), g=r_b for some b∈A. Thus h(f(v))=f(v)b for every f,v, and additivity over the trace ideal gives h(x)=xb for all x∈τ. Every h extends to right multiplication by b on the left regular module A. Consequently

    Hom_left(A,A)→Hom_left(τ,A) is onto,
    Ext_left-A¹(Z,A)=0.                         (14)

Equations (12) and (14), together with Hom vanishing, prove (2). This argument uses the natural right reflexivity map, the actual source action on E, and the canonical right-action description of End_left(V). It does not exchange the two sides of the algebra.

## 6. Consequence under the ordinary Euler hypothesis

Injectivity of the ordinary left regular Ext Euler map implies Strong Nakayama for finite left modules: a nonzero composition vector cannot have zero Euler vector. Therefore (2) forces Z=0 and τ=A. A finite sum of right evaluations V→A is then onto, and it splits because A_A is projective. Hence A_A∈add(V_A), and ordinary duality gives

    _A A∈add(_A E).                             (15)

The same Euler hypothesis gives the required dimension equality. Set X=τ≥0R and N=τ≤−1R. The unit yields A→X→Q[−1]. Since id(_A A)=2, RHom_left(X,A)≤1. But RHom_left(N,A)≥1, and (1) yields RHom_left(X,A)=RHom_left(N,A)[−1]≥2. Thus both vanish, and

    RHom_left-A(Q,A)=A[−2].

The Euler vectors of Q and A coincide. Passing to a basic Morita representative if necessary, Euler injectivity gives [Q]=[A] and dim_k E=dim_k Q=dim_k A. By (15), E contains all indecomposable left projective types; basicness makes their direct sum A itself. Therefore E≅_A A and Q_A≅DA_A. The edge isomorphism (6) now gives V_A≅A_A.

Under this right-module isomorphism the left action of V is a unital algebra endomorphism λ:A→A, and V⊗_A− is restriction along λ on left modules. It is fully faithful by (3)–(4). Choose m with S=im λ^m=im λ^(2m) and define the algebra retraction e=(λ^m|_S)^−1λ^m:A→S⊂A. The equality eλ^m=λ^m makes e linear after restriction along λ^m. Full faithfulness makes it an ordinary left A-module endomorphism; e(1)=1 then gives e=id. Thus λ is an automorphism.

The left module V is consequently a twisted regular projective module. This contradicts Hom_left(V,A)=0 from (3). The assumed unit isomorphism is impossible under the Euler hypothesis.

This excludes one actual canonical branch in injective dimension two. It does not prove that an arbitrary canonical degree-zero unit is an isomorphism, and it does not resolve general Gorenstein symmetry.

## 7. Literature boundary and canonical implications

The trace ideal is the usual evaluation image. Ragnar-Olaf Buchweitz,
*Morita Contexts, Idempotents, and Hochschild Cohomology—with Applications
to Invariant Rings*, [arXiv:math/0301347v1](https://arxiv.org/abs/math/0301347v1),
TeX source `references/items/arxiv/math-0301347v1/source/arxiv-source.tex`,
lines 990–1025, identifies this trace and its generator criterion;
lines 1065–1079 relate grade at least two to the appropriate Morita-context
centralizer map. These passages provide background. The reflexive
bimodule argument and the canonical application above are proved directly;
no exact literature match or publication novelty is asserted.

This strengthens [GSC108](../CLAIMS.md): at n=2 its Euler hypothesis now
excludes the entire unit-isomorphism case, including the negative
cohomology forced by the [previous finite-window theorem](2026-09-10-021336-the-canonical-localization-forces-nearby-negative-cohomology.md).
That theorem retains its independent higher-dimensional scope. The
[positive-grading theorem](2026-09-10-020840-positive-grading-and-finite-injective-dimension-detect-all-modules.md)
supplies the Euler hypothesis without a nonsingular ordinary Cartan
assumption. The general degree-zero map A→H⁰R remains uncontrolled.
The full classical goal is active and the resolution counts are unchanged.
