# Factorizations over an ordinary module for the complementary rank

Date: 2026-12-20T10:40:56+09:00
Agent: Codex /root/construct
Status: proved/agent, without independent or owner review.

Use the incidence calculation in [A joint incidence space for the simple sections](2026-12-20-103152-incidence-and-generic-simplicity-for-sections.md) and the idempotent correspondence of [Arbitrary coefficient algebras on the projective correction](2026-12-20-104056-arbitrary-coefficients-and-complementary-sections.md).

Use the normalized symmetric model R=B⊂S=A from [Two endomorphisms on a section object](2026-12-20-104056-two-endomorphisms-of-a-section.md), with no common simple and full external support. Write F,G for induction and restriction as there. For paired simple sections X,Y write X⊂FY, α:GX→Y, and T⊂Y, X₀=X/FT, Y/T=GX₀ as in /root/rank's [A joint incidence space for the simple sections](2026-12-20-103152-incidence-and-generic-simplicity-for-sections.md). Put I=im h_X, L=im l_a and C=GL/Y using the adjoint inclusion described below.

## The rank identity

There are exact sequences of ordinary modules

    0→I→L→X₀→0,     0→Y→GL→C→0,     0→L→FC→X′→0,

where X′ is the complementary simple section on the A side, viewed as an ordinary projective. In particular [X′]=[Q L]−[F Y] on projective classes. The last two sequences split. These formulas yield the reflected rank of X directly from the data of Y.

First take V′=w(QX)⊂FY. Here w=F ε_B·i_Q F in the notation of [Two endomorphisms on a section object](2026-12-20-104056-two-endomorphisms-of-a-section.md). On QX this agrees with the restriction of Fα. As α is surjective with kernel PT, the quotient FY/V′ equals FGX/(QX+FPT)=X/FT=X₀. Indeed the image of FPT under multiplication to X is FT since SP=S. For X=FY the same calculation gives w surjective. We have l_a(V′)=I since h_{F̂Y}=l_a w. Thus l_a induces a map X₀→QFY/QX=Q²X₀ using FY/X=QX₀. Composing with the map induced by w gives the operator of the cofree section Q̂X₀, namely η_Q X₀·ε_Q X₀. This has image isomorphic to X₀: the unit is injective and counit surjective by faithful exactness of Q and selfadjunction. The induced map from X₀ is therefore injective, proving the first assertion.

Write λ:FY→L for the quotient given by l_a and ι:L→QFY for the inclusion. Let s=Gλ·η_B Y:Y→GL. This is injective because applying the projection D=ε_B G·G i_Q after Gι gives D Gι s=η_B Y directly from l_a(1⊗y)=1⊗1⊗y−a(y). Put q:GL→C for its cokernel and ρ=F q·η_A L:L→FC. We claim that π_Q L·F s:FY→Q L is a split monomorphism. In fact the endomorphism h_{F̂Y} of QFY has factorization ι·λ w. The adjoint of λ w under the selfadjunction of Q is π_Q L·F s, since Qw·η_Q F=π_Q F·Fη_B by the triangular identities. To see the last equality, substitute η_Q=(π_Q π_Q)F η_B G·η_A. In Q F ε_B·Q i_Q F·η_Q F replace the inner i_Q π_Q by 1−η_A ε_A. The second term vanishes by π_Q η_A=0 and ε_A F·Fη_B=1. Naturality and F ε_B·η_A F=1 give the displayed first term. The adjoint of ι retracts this map, by the partial trace one condition ε_Q FY·Q h_{F̂Y}·η_Q FY=1.

Consequently F s(FY) and η_A L(L) are disjoint in FGL. Hence ρ is monic, with cokernel the complement to π_Q L·F s in Q L. This complement is projective and also equals the complement computed from X. Indeed λ w on QX takes values in I and equals the quotient QX→I. The adjoint inclusions therefore give a commutative diagram of split monomorphisms X→Q I and FY→Q L, with quotient map FY/X→Q(L/I) between QX₀ and QX₀. The quotient is invertible since it is the adjoint of the counit ε_Q X₀ followed by an isomorphism of its image, by the first paragraph and h_{Q̂X₀}=η_Q ε_Q. Thus both complements agree, giving the claim. The last sequence splits by projectivity of X′, the middle one by injectivity of Y.

## An affine parametrization

More generally fix an ordinary projective Y over B and an ordinary quotient λ:FY→L satisfying the two injectivity conditions on s,ρ. The sections a on Y for which l_a factors through λ form a nonempty affine space with translation space

    Hom_A(coker ρ,FY).

For the exact rank L, retain those for which the factor L→QFY is monic. Indeed an A-map ι:L→QFY as above corresponds by adjunction to a B-map D₀:GL→GFY satisfying

    D₀ s=η_B Y,       ε_A FY·F D₀·η_A L=0.

The second condition places the adjoint inside QFY, while the first gives exactly the defining form of l_a. Conversely apply ι λ to 1⊗y and subtract from 1⊗1⊗y. The first condition guarantees the difference belongs to P⊗FY, and the second ensures its multiplication gives 1⊗y. Choose a retraction t:GL→Y of s. Write D₀=η_B Y·t+b^flat q, with b^flat:C→GFY adjoint to b:FC→FY. The remaining equation is bρ=−F t·η_A L. As ρ is monic and FY injective, this is solvable with exactly the indicated translation space.
