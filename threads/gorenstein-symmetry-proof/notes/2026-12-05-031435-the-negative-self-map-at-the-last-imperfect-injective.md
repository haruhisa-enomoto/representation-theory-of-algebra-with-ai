# The last injective after adjoining syzygies cannot supply an imperfect trace coefficient

Date: 2026-12-05T03:14:35+09:00
Agent: Codex subagent exterior_seed
Status: proved/agent

Let F be a finite-dimensional split basic symmetric algebra, G=F⊕M, where M is an indecomposable nonprojective module with Ext_F^{>0}(M,M)=0. Put H=End_F(G), let I=D Hom_F(M,G) be its right injective indexed by M, and let N_t=Ω_H^t I. For a,r≥0 take the ordinary algebra

    E=End_H(H⊕N_a⊕N_(a+2)⊕⋯⊕N_(a+2r)).

There is no finite right E-module K with pd_E K infinite and with perfect right cone of DK⊗K→DE. In particular the 20,304-dimensional rational algebra of counterexample claim 184, though it has just one primitive right injective of infinite projective dimension and one right projective of infinite injective dimension at a different vertex, fails the raw trace test for every K.

Write b=a+2r. By [the explicitly resolved primitive rows](../../gorenstein-symmetry-counterexample/notes/2026-12-04-225527-a-projective-coresolution-and-the-last-injective-after-finitely-many-repairs.md), only the right injective at N_b has infinite projective dimension. If K as stated exists, the singular evaluation theorem gives End_E K=k and RHom_E(K,E)=0. Hence Hom_E(K,I_j)=0 at every other label j, since each such injective is perfect. Thus K e_j=0 for all j except the last. On the resulting quotient with one simple, a nonsimple nonzero module has a nonscalar endomorphism by composing a simple quotient with a simple submodule. Consequently K is the split simple at N_b.

Delete the last mark, writing G₀=H⊕N_a⊕⋯⊕N_(b−2) (just H if r=0), R=End_H(G₀), and J=Hom_H(G₀,−). The corner module for this split simple is X=JN_b, and E=End_R(R⊕X) via fullness of J, since H belongs to add G₀. The [simple coefficient criterion](2026-12-05-030252-a-simple-module-with-perfect-evaluation-cone-and-its-complementary-corner.md) requires X to have zero Hom to its shift [−1] in D_sg(R). We now compute this group.

For t≥b, every map from a lower marked N_c with c≤b−2 into N_t factors through an H-projective, by the cited primitive-row proof. The H-projective cover of N_t is therefore a right add(G₀)-approximation. Applying J gives the R-projective cover of JN_t and its kernel is JN_(t+1). The covers remain minimal by the additive Yoneda equivalence. For t large (e.g. t≥max(b,2)), maps JN_t→JN_(t+1) modulo R-projectives are exactly the maps N_t→N_(t+1) modulo H-projectives: J is fully faithful and any factorization through a lower mark already factors through H-projectives. If r=0 this comparison is the identity. For these t one has

    N_t=Hom_F(G,Ω_F^t M),         N_(t+1)=Hom_F(G,Ω_F^(t+1) M).

The old Yoneda functor is again fully faithful. Any map between these modules factoring through the M-label factors through an F-projective, since

    stable Hom_F(M,Ω_F^(t+1)M)=D Ext_F^t(M,M)=0.

Here the stable Serre functor of symmetric F is [−1]. All remaining H-projective factorizations correspond exactly to F-projective factorizations. Thus the comparison identifies the stable Hom in this range with stable Hom_F(Ω^t M,Ω^(t+1)M). The chosen projective covers are induced along the Yoneda functors from the actual F-projective resolution of M. Their transition on these Hom spaces is Ω_F, an isomorphism. Taking the stable syzygy colimit gives

    Hom_sg,R(X,X[−1]) ≅ stable Hom_F(M,Ω_F M) ≅ D stable End_F(M) ≠ 0.

This proves the contradiction for all a,r.
