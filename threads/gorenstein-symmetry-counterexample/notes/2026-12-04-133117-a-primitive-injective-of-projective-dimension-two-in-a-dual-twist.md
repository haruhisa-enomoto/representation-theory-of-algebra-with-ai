# A primitive injective of projective dimension two in a dual twist

Date: 2026-12-04T13:31:17+09:00
Agent: Codex, engineered_asymmetry
Status: proved/agent. Independent audit deferred. Owner check pending.

All modules in the calculation are right modules over a field k. Concatenate paths in traversal order. For a split basic algebra R and a unital endomorphism σ, put E=R_σ, Y=D E and A=R⋉Y. Write J for restriction along σ, F for its derived left adjoint −⊗ᴸ_R {}_σR and Q for −⊗ᴸ_R Y. On a perfect right R-complex X one has QX=ν_R(FX), where ν_R=−⊗ᴸ_R DR takes projectives to injectives. For P_f=fR and I_f=D(Rf), the injective A-module D(Af) has bottom weight J(P_f) and top weight I_f. Its first comparison cone is ν_R cone(FJ(P_f)→P_f), with map the adjunction counit. The graded square-zero projective-dimension criterion requires the bottom weight perfect and every iterate of the cone by Q perfect, eventually zero. Shifts do not affect that requirement. The criterion follows by graded bar reduction. On a minimal projective model F replaces each fR by σ(f)R and applies σ to the matrices. Whenever σ preserves radicals its image remains minimal, even after deleting zero terms.

## The seven-dimensional base

Take the cyclic arrows j→a→r→j, with j→a→r the only surviving path of length two and no paths of length three. The basis consists of three idempotents, three arrows and this path. Define σ(a)=a+j, σ(r)=r, σ(j)=0, with σ fixing a→r and killing the other arrows. Thus A has dimension fourteen. Write [u,v,…] for a uniserial right module with the indicated factors, top first. The projectives and injectives are

    P_a=[a,r],  P_r=[r,j],  P_j=[j,a,r],
    I_a=[j,a],  I_j=P_r,    I_r=P_j.

In particular Q(P_a)=I_a⊕I_j, Q(P_r)=P_j, Q(P_j)=0. The restriction J(P_a)=P_a, and FJ(P_a)=P_a⊕P_j→P_a is projection. The first syzygy of D(Aa) is inflated I_j=P_r. Indeed the graded cover induced from P_a has degree zero the identity and degree one the projection to I_a. The cover of inflated P_r has kernel inflated Q(P_r)=P_j. This last module equals jA since jY=Q(P_j)=0. The two displayed covers are minimal, giving pd_A D(Aa)=2 over every field.

The simple S_a has minimal resolution, written in descending homological degrees,

    0→P_a→P_j→P_r→P_a→S_a→0.

Here rad P_a=S_r, rad P_r=S_j and rad P_j=P_a. In particular gl.dim R=3. The module J(P_r)=S_r⊕S_a and J(P_j)=P_a⊕S_a. Applying F to the resolution of S_a annihilates P_j. Its last term (P_a⊕P_j)[3] splits off. For f=j,r the map from that term to the ordinary P_f in the counit is zero, since its source is a positive homological shift of a projective. Consequently the first comparison cone for either f contains I_a[4] as a direct summand.

For a bounded complex X define h(X) by the alternating dimension at r minus that at j. Thus h(P_a)=1, h(P_r)=h(P_j)=0 and h(I_a)=−1. The formulas for Q on the projectives give h(QX)=−h(X) for every perfect X. Since R has finite global dimension all successive Q-images are perfect. Hence Qⁿ I_a≠0 for every n. The other two right injectives have infinite projective dimension. The opposite regular dimension is infinite by the dual-twist result for every nonautomorphism. In this case the failure therefore occurs on both sides.

## The fixed-label functional over a general base

Let R be split basic and assume P_j≅I_r and P_r≅I_j for distinct j,r. Suppose σ kills j, fixes every other primitive idempotent except a and sends a to a+j, where a differs from j but may equal r. For all right projectives and injectives one has h(I_f)=−h(P_f). In fact dim I_f(r)=dim e_rRe_f=dim P_r(f)=dim I_j(f)=dim P_f(j); the analogous equality at j follows from P_j≅I_r. Also h(P_r)=h(P_j)=0: if d=dim e_rRe_r, the same projective-injective identities give dim e_rRe_j=d and dim e_jRe_j=d, and then dim e_jRe_r=d. Hence h(FX)=h(X) and h(QX)=−h(X) on every perfect X, where these identities are Euler equalities and need no finite global dimension.

For f=r,j put E_f=J(P_f). We have h(E_f)=dim P_f σ(r)>0: σ(j)=0, and each P_f meets r since both P_j and P_r meet r. If E_f is nonperfect then D(Af) already has infinite projective dimension. Otherwise the comparison cone Z_f=ν_R cone(FE_f→P_f) has h(Z_f)=h(FE_f)−h(P_f)>0. If some Q-iterate is nonperfect then the row fails. If all are perfect, h(QⁿZ_f)=(−1)ⁿh(Z_f) never vanishes. This proves that both f=j,r have infinite projective dimension in the dual twist. The argument requires only the prescribed effect on idempotents, not a specified action on arrows.

## The finite evaluation meeting the old regular module

Let K be any split basic finite-dimensional algebra and put N=K as a right module. Adjoin two sources s₀,s₁ to K, each with radical N as its right projective, giving an algebra B. In block matrices B has K at the upper left, k² at the lower right, and N⊕N in the lower left with its two row labels. Write W_i=s_iB. Thus W_i is projective, End(W_i)=k, and Hom(W_i,W_{1−i})=0. Form C by adjoining two sinks r₀,r₁ to B, with the incoming column at r_i the left B-module D W_i. Its right projective at s_i has B-part W_i, scalar fibre at r_i and zero fibre at the other sink. The old-to-sink action is the perfect evaluation of W_i against its dual. It follows that

    V_i := D(C r_i) = s_i C.

Let R have diagonal algebras C and k j, with upper right module U the left simple at the sink r₁ and lower left module V₀; put both off-diagonal products zero. Let θ swap s₀ with s₁ and r₀ with r₁, fixing K and identifying the paired copies of N and DW_i. Define σ on C by c↦θ(c)+χ_{s₁}(c)j, where χ is the scalar character, and kill j and both off-diagonals. This unital endomorphism kills j, and the two-folded idempotent is σ(s₁)=s₀+j. Put A=R⋉D(R_σ). For K the rational 336-dimensional finitistic-dimension counterexample used in the [Cummings construction](2026-12-04-130751-twisted-dual-algebras-over-cummings-enlargements.md) the dimensions of B,C,R,A are 1010,1686,2026,4052. The construction equally allows its one-sided Cummings enlargement as K.

In R we have P_j=I_{r₀} and P_{r₁}=I_j. The first equality follows since the right old part of P_j is V₀=D(C r₀), its j-fibre and the corresponding incoming V₀r₀ are both k, and the pairing at r₀ is evaluation. The second is the length-two module on r₁→j; its pairing is multiplication by the one arrow. Also P_{r₀}=S_{r₀}, P_{s_i}=V_i, I_{r₁}=V₁ and I_{s₁}=S_{s₁}. The last equality uses that s₁ is a source and V₀s₁=0.

Each original f in K has J(P_f)=P_f and FJ(P_f)→P_f an isomorphism. These isomorphisms use the identification of the paired sink fibres after θ, including their actions. Thus D(Af) is projective. For f=s₀ one has J(P_{s₀})=P_{s₁} and the counit P_{s₀}⊕P_j→P_{s₀} is projection. Hence the first syzygy of D(A s₀) over A is inflated I_j=P_{r₁}. Its projective cover has kernel Q(P_{r₁})=I_{r₀}=P_j, and P_j=jA is A-projective. Both nonzero steps are minimal; pd_A D(A s₀)=2. The bottom piece J(P_{s₀}) restricts to the full regular module on K. Unlike a direct-product addition, all old blocks of K meet both sources and sinks.

Every J(P_f) is R-perfect. The remaining modules involved are J(P_{r₀})=S_{r₁}, J(P_{r₁})=S_{r₀}⊕S_{s₁} and J(P_j)=V₁⊕S_{s₁}. We have Ω S_{r₁}=S_j, Ω S_j=V₀=P_{s₀}. All inflated B-perfect modules are R-perfect. First, extending scalars B→C along e_B C takes projectives to projectives. The difference between derived induction and inflation of a B-perfect module is a bounded complex supported at the two C-projective sinks; this follows from the exact sequence of B-C-bimodules with kernel the two right-sink columns DW_i. Second, all inflated C-projectives are R-perfect: the only changed projective is S_{r₁} just resolved. Over B the simple S_{s₁} has a one-step projective kernel N=K. This proves the weight-zero assertions.

For any old K-module of finite projective dimension its inflation to B retains its projective resolution and hence its inflation to R is perfect by the preceding argument. Conversely, restriction to the corner K sends every R-projective to a K-projective: possible nonzero summands are the old fK or copies of N=K. It follows that unbounded finite right projective dimensions over K remain unbounded finite right projective dimensions over R. This applies to the audited rational 336-dimensional input, or with only one originally unbounded side to its Cummings enlargement.

## The third remaining regular comparison

For any perfect X, QX=0 implies X∈thick(P_j), by minimality of F and faithfulness of ν on bounded projectives. More generally, if QX∈thick(P_j,P_{r₁}) then FX∈thick(P_{r₀},P_j), because P_j=νP_{r₀}, P_{r₁}=νP_j and ν is an equivalence from bounded projectives to bounded injectives. The minimal projective terms of FX may therefore only be labelled r₀ or j. In a minimal projective model of X an old label h contributes the surviving label θ(h), along with j at h=s₁. Consequently X∈thick(P_j,P_{r₁}). Since QP_{r₁}=P_j and QP_j=0, these are exactly the perfect complexes whose iterates remain perfect and eventually vanish.

For f=r₀, the resolution of J(P_f)=S_{r₁} is P_{s₀}→P_j→P_{r₁}. Under F this is P_{s₁}[2]⊕P_{r₀}. Its counit to P_{r₀} is the identity on the latter term. The comparison cone is I_{s₁}[3]=S_{s₁}[3]. This simple has P_{s₁} as its projective cover and hence is outside the preceding thick subcategory. Thus the left regular side remains infinite. The opposite side is infinite by the general dual-twist result because σ is a nonautomorphism.
