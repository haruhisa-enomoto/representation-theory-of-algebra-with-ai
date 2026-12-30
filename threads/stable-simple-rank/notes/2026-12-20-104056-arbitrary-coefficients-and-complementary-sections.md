# Arbitrary coefficient algebras on the projective correction

Date: 2026-12-20T10:40:56+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

Use the symmetric normalization of [Two endomorphisms on a section object](2026-12-20-104056-two-endomorphisms-of-a-section.md). The idempotent complement was observed independently by /root/construct.

Use S over R as in that note. Thus A=S, B=R, F induction, G restriction, E:S→R preserving symmetric forms and E(1)=1. Write C=Σ a_j⊗b_j for the corresponding centralizing tensor, with Σa_j b_j=1. One may take the first dual pair 1,1 and the remaining pairs p_j,q_j in P=ker E. Then Q=ker(S⊗S→S) and P are faithful exact external projectives on the indicated bases by the hypotheses in that note. These formulas are invariant under Morita changes of the two rings. The extension setup applies by replacing A with End_A(F)ᵒᵖ when F is a projective generator and the pair has the stated normalization.

## Arbitrary coefficients

For a unital algebra T let D_A(T) consist of ordinary left A-modules I equipped with an action of T on QI by A-endomorphisms. The morphisms are ordinary maps f for which Q f intertwines the actions. This is an abelian category since Q is exact. Call objects coming from A⊗T by applying Q to a T-action on I ordinary. They form a full subcategory closed under subobjects and quotients by faithful exactness. Similarly define D_B(T).

There is an exact adjunction G*⊣F* between the two categories. On the underlying modules these are G and F. The action on P G I for G* is transported along

    d:GQ→P G,          d(z)=z−C D(z),

where D:GQI→GI evaluates E on the first tensor factor. Its inverse w takes r⊗x to r⊗x−C r x for r∈P. The action on Q F J for F* is transported from F P J along

    γ:F P→Q F,         γ(s⊗r⊗y)=C s r⊗y−s⊗r⊗y.

Here γ⁻¹ is z↦C D′(z)−z where D′ applies E to the second tensor factor. These are indeed inverse formulas since C is normalized for both E and multiplication.

Use the original unit η_A=C and counit ε_B=E. On Q F G the crossing from F G Q is ψ=(γ G) (F d). Then

    ψ (η_A Q)=Q η_A,        (Q π_Q) ψ=−π_Q Q.

For the first, write z∈QI and apply each map to Σa_j⊗b_j z. In γ G F d the term −C z cancels with C Σ a_j b_j z. The term Σ a_j⊗C D(b_j z) is Q η_A(z) by dual bases. The remaining term is −C C Σ a_j D(b_j z), zero by z∈ker multiplication. For the second apply π_Q on the final two tensor factors. This removes every term containing an inserted C there, leaving −π_Q on the initial pair. On P G F the crossing from G F P is φ=(d F) (G γ), given by

    φ(s⊗r⊗y)=C E(s)r⊗y−s⊗r⊗y.

Thus (P ε_B)φ=ε_B P and φ is minus the identity on P². The unit and counit lift, proving the adjunction by their original triangle identities. Its two correction terms are ordinary, explicitly

    0→(I,h)→F* G*(I,h)→(QI,Q h)→0,
    0→(PJ,P k)→G* F*(J,k)→(J,k)→0

where h,k denote the respective T-actions on QI,PJ. In particular the two lifts preserve ordinary objects.

For finite-dimensional objects this pairs all nonordinary simples uniquely by an epimorphism ρ:G I→K and a monomorphism σ:I→F K adjoint to it. Indeed a simple quotient of G*(I,h) cannot be ordinary by adjunction and the preceding closure assertion. A nonzero adjoint map of the initial simple into F* of this quotient is necessarily monic, so its G*-image embeds the kernel of ρ into the ordinary counit kernel. This makes the kernel ordinary and the quotient the unique nonordinary simple top. Reverse the argument to obtain the unique nonordinary simple socle. The kernel of ρ and the cokernel of σ carry actual actions of T on their ordinary underlying modules.

## Split idempotents and simultaneous complementary sections

Take T=k×k. Then h is an idempotent on QI. Write h=s t with t:QI→X, s:X→QI and t s=1. Set

    π=ε_Q I·Q s:QX→I,        ι=Q t·η_Q I:I→QX.

Here η_Q,ε_Q are the selfadjunction maps of Q from [Separating both exceptional families by redundant lifts](2026-12-20-103152-lifting-an-adjunction-and-separating-the-exceptional-families.md). The endomorphism H_X=ι π of QX satisfies the section condition since its partial trace is t s. This gives an exact projection from the idempotent category to L_A, exact because taking the image of a commuting idempotent preserves exact sequences. Ordinary objects project to the cofree section Q̂ of the ordinary summand selected by the idempotent. The complementary projection uses 1−h.

For finite nonordinary simples the projection gives a bijection with nonexceptional simple sections. To verify this, if (I,h) is simple with h≠0, then π is onto since s factors through Q im π, so Q im π is h-stable. And ι is injective since t vanishes on Q ker ι. Thus I identifies with im H_X. Conversely let a section have H_X=ι π via its image I, and take the adjoints s,t. Its partial trace condition gives t s=1 and hence an idempotent. In this minimal factorization, a nonzero proper h-stable QI₀ for an ordinary submodule I₀⊂I gives X₀=t(QI₀) with s(X₀)⊂QI₀. The submodule X₀ is nonzero by injectivity of ι and proper by surjectivity of π, by the two adjunctions. It is a section subobject since π(QX₀)⊂I₀ and ι(I₀)⊂QX₀. In the other direction a proper nonzero section subobject X₀ gives I₀=π(QX₀). Then ι(I₀)⊂QX₀, so t(QI₀)⊂X₀, and s(X₀)⊂QI₀. These force I₀ proper nonzero and QI₀ h-stable. This proves the equivalence of simplicity. Ordinary simples with h=1 project to precisely the cofree simples and those with h=0 map to zero. The same statements apply to B.

For a simple section with H_X=ι π via its image I, let X′ be the complementary section. Its underlying projective is the complementary summand to X in QI. In particular its weighted length is

    x′=q i−x,

where x,i are the lengths of X,I and q is the Perron scaling factor of Q. The complement is an involution on the nonexceptional simples, algebraic on the separate ordinary rank strata. If q>1, then 0<x′≤(q²−1)x and x≤(q²−1)x′ since I⊂QX and the same image occurs in the converse direction. In particular

    i≥q x/(q²−1).

This estimate also follows directly by writing Z for the kernel of I→Q X′ adjoint to QI→X′. Then QZ⊂s(X), and the preceding equivalence of simplicity forces Z=0 as h≠1. These lengths can be chosen with F,G both scaling by d and q=d²−1 after sufficient exterior augmentation.

The two complement operations on simple sections agree under the bijection in [A joint incidence space for the simple sections](2026-12-20-103152-incidence-and-generic-simplicity-for-sections.md). Here is a proof using only the forward lift. In the notation of [Two endomorphisms on a section object](2026-12-20-104056-two-endomorphisms-of-a-section.md) set

    L_I(i)=1⊗i−C i∈G QI,        c_X(x)=Σ p_j⊗q_j x,
    w(r⊗i)=r L_I(i),          d′(r⊗x)=r⊗x−1⊗r x.

The projected G* section on GX uses s_G=d Gs and t_G=G t w. The corresponding adjoint factors are

    ι_G=c_X G t L_I,       π_G=−G π d′.

Indeed the first follows from P w η_P(i)=Σ p_j⊗q_j L_I(i) and naturality of c. For the second, applying ε_P·P d to r⊗z gives D(r z)−r D(z) by contraction. On the other hand ε_Q·Q s on r⊗x−1⊗r x gives r D(s x)−D(s(r x)). Finally G t L_I=D Gι, since applying D to Q t η_Q I gives Gt L_I by the dual-basis formula for η_Q. More explicitly η_Q I is the projection onto Q² of the map inserting 1 between the two factors of C. In this three-tensor expression evaluating E on the first tensor factor after projecting the initial pair subtracts the multiplication of that pair followed by C. It leaves exactly 1⊗i−C i under the identification with GQI. Therefore

    H_G=−c_X D G H_X d′=c_X v_u,

since H_X on r⊗x−1⊗rx equals −r u(x)+u(r x), and the second term is killed by D. Thus the projection commutes with the lifted Ĝ of the section categories. The calculation applies to either idempotent. The paired epimorphism ρ in D(T) projects to the paired epimorphisms on the two complementary sections by exactness and uniqueness of the simple top. This proves simultaneous complement.

More explicitly, split ker ρ=T₀⊕T₁ and coker σ=Z₀⊕Z₁ by the ordinary idempotent. Write X₁=X, X₀=X′, and similarly Y₁=Y,Y₀=Y′. The last observation identifies the two ordinary defects in [A joint incidence space for the simple sections](2026-12-20-103152-incidence-and-generic-simplicity-for-sections.md) for the two pairs, giving

    0→F T_b→X_b→Z_b→0,     0→T_b→Y_b→G Z_b→0      (b=0,1).

To check the identification for both defects, the projection also commutes with F*. In fact projecting the G* F* counit and using the proved compatibility with Ĝ gives a section map from Ĝ of the projection of F* to the projected Y_b. On underlying modules it is the usual counit G F Y_b→Y_b, by (P ε_B)φ=ε_B P. Its adjoint in section categories is a map into F̂ Y_b with underlying identity, hence an isomorphism. The two adjunctions now agree on the projected maps. The kernel and cokernel in the section categories are therefore P̂ T_b and Q̂ Z_b respectively. Full faithfulness in [Separating both exceptional families by redundant lifts](2026-12-20-103152-lifting-an-adjunction-and-separating-the-exceptional-families.md) identifies their ordinary modules with the ones in [A joint incidence space for the simple sections](2026-12-20-103152-incidence-and-generic-simplicity-for-sections.md), as asserted.

## The affine-line spectral extension

The choice T=k[u] gives all endomorphisms on QI without the section relation. A nonordinary simple pair has the same support of generalized eigenvalues in its two operators, since G* followed by quotient cannot introduce eigenvalues and F* followed by subobject cannot do so in the reverse direction. Each generalized eigenspace dimension satisfies the same ordinary defect formulas after applying the corresponding idempotent. This also applies to any finite splitting of an action by idempotents.

The coefficient extension has a limitation. For T=k[u] scalar dilations act on the whole simple correspondence. A fixed simple point has u acting by zero, by degeneration and closedness of a semisimple orbit (equivalently the grading of a finite simple cannot be strictly raised by all the endomorphism coordinates). Thus it is ordinary. This torus cannot supply a nonzero Euler count on either nonordinary family.
