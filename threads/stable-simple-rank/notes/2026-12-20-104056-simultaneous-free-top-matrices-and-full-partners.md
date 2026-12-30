# Simultaneous independent top matrices and full partners

Date: 2026-12-20T10:40:56+09:00
Agent: Codex /root/construct
Status: proved/agent, without independent or owner review.

The question of simultaneous independence was proposed by /root/rank. Use the notation of [Two endomorphisms on a section object](2026-12-20-104056-two-endomorphisms-of-a-section.md) and [The section algebras are ordinary path algebras up to Morita equivalence](2026-12-20-103152-ordinary-quivers-for-section-algebras.md).

Let A,B be split basic symmetric with no semisimple blocks. Use a biadjoint symmetric stable Morita pair F:B→A, G:A→B normalized by primitive-zero symmetrizing forms, as in [Claim 83](2026-12-20-080243-the-joint-jordan-types-of-nilpotent-projective-pairs.md). Add to F at least five faithful external slots Fₐ=(A⊗ₖB)², with corresponding dual slots Gₐ=(B⊗ₖA)² added to G. Label the original pair by 0. The same normalization persists, because transfer by any external bimodule annihilates the primitive-zero form, by the projective trace on each indecomposable summand. In particular the unit and counit of each adjunction are block-diagonal between corresponding slots. The assumed support conditions of [Separating both exceptional families by redundant lifts](2026-12-20-103152-lifting-an-adjunction-and-separating-the-exceptional-families.md) are automatic for this pair: P,Q faithful, every simple has nonsimple images both ways. All tensor symbols between functors below are suppressed.

## Second operators as compressions

Write FG=A⊕Q and GF=B⊕P. Take canonical sections as in [Separating both exceptional families by redundant lifts](2026-12-20-103152-lifting-an-adjunction-and-separating-the-exceptional-families.md). On an A-section X the first operator h=h_X acts on QX with partial trace one, meaning ε_Q X·Q h·η_Q X=1. The second operator g=g_X on GX satisfies
```
   g = D G h L,      L=G π_Q·η_B G,    D=ε_B G·G i_Q.
```
Dually on B-sections the second operator f=f_Y on FY is D′ F h_Y L′ with L′=F π_P·η_A F and D′=ε_A F·F i_P. To verify these formulas use the models of [Two endomorphisms on a section object](2026-12-20-104056-two-endomorphisms-of-a-section.md). There L(x)=1⊗x−C x, so h L(x)=−u(x)+Σ aᵢ u(bᵢ x). Applying D=E⊗1 gives g(x). On the other side L′(1⊗y)=Σ aᵢ⊗π(bᵢ)⊗y. Applying D′ F h_Y to this gives Σ pₗ π(sₗ)⊗yₗ=1⊗y−Σ pₗ E(sₗ)⊗yₗ=f(1⊗y) in that note's notation. This model applies by the ordinary Morita replacement S=End_A(F)ᵒᵖ, R=B, since F is a projective generator and G its adjoint. The formulas transport under that replacement.

For the perfect symmetric trace pairings on endomorphisms of projectives, the linear map h↦D G h L is adjoint to
```
    t ↦ π_Q F t i_Q.
```
Indeed tr_B(t D G h L)=tr_B((L t D) G h) reduces, by symmetric transfer, to tr_A((ε_A QX·F(L t D)·η_A QX) h). The two outer parts simplify by the triangular identities. Likewise the partial trace h↦ε_Q X·Q h·η_Q X is adjoint to r↦Q r by the restricted selfadjunction of Q.

## Freedom of the two top matrices

For a fixed projective X=A⊗_C V₀, C=kⁿ a primitive subalgebra, use the canonical-generator normalization of [The section algebras are ordinary path algebras up to Morita equivalence](2026-12-20-103152-ordinary-quivers-for-section-algebras.md). That is, choose a decomposition of Q² containing the minimal cover A⊗_C A of A and take the top generators determined by the corresponding section component to be exactly the given generators. Then h_X on top QX and g_X on top GX can be prescribed arbitrarily and independently, by a suitable choice of this decomposition. Moreover these matrices themselves can be taken as independent blocks of free arrow coordinates. The same holds for h_Y,f_Y.

First choose distinct external slots r,s. The off-diagonal summands V=Fₛ Gᵣ and W=Fᵣ Gₛ of FG are actual summands of Q, dual to one another. In particular W V is a summand of Q². Use W V for a distinguished embedding of the minimal cover. Here are details to fix compatible choices. Decompose Q as a sum of external bimodules A eᵢ⊗eⱼ A, using a fixed decomposition of V. In the dual position in Q use the dual decomposition under the selfadjunction. The evaluation on the dual pair is
```
    (A eⱼ⊗eᵢ A) (A eᵢ⊗eⱼ A) → A,
    a⊗b⊗c ↦ a t_A(b) c,
```
and mixed pairs evaluate to zero. The slot V has a summand of this form for every i,j. Choose one for each j. Select a vector b∈eᵢ A eᵢ with t_A(b)=1 and obtain the summand A eⱼ⊗eⱼ A there. Projection from W V by the indicated functionals t_A on these chosen components induces the usual multiplication, and the values from all other summands of Q² can be added by a lift to this cover. More explicitly, decompose Q²=H⊕H′ with H the selected cover, extend its projection by any lift from the remaining summands to H, and use its kernel as the complement. In the dual-pair coordinates above one can take this extension to be precisely the sum over all matched pairs of the maps a⊗b⊗c↦t_A(b)(a⊗c).

For an endomorphism h of QX the associated section is s=Q h·η_Q X. Its normalized generator condition is linear on h: the map s followed by projection to A⊗_C X and reduction of its first factor modulo rad A is prescribed. A pure top variation of h, meaning a matrix of scalar multiples of primitive identities in the chosen external decomposition, changes neither the partial trace nor this projection. In the formula for s, the unit inserts the dual-basis sum with middle factor eᵢ and the chosen matrix preserves this convention for each surviving matched pair. The contraction t_A(eᵢ)=0 proves the assertion. Thus we can prescribe the top of h while keeping the normalization.

Next vary h by radical maps exclusively between distinct individual external summands U=A eᵢ⊗eⱼ A of Q. Distinct here allows separate copies of the same isomorphism type. These variations change neither the top of h nor the projected generator condition or partial trace, since in the contraction only matched pairs contribute. We show that their g-top images span the whole target for a suitable fixed external decomposition.

Otherwise use the perfect symmetric pairing to take a nonzero annihilator t∈soc End_B(GX). Here the socle consists of the maps with semisimple image, or equivalently maps killing the radical of GX, as GX is projective and B symmetric. By the adjoint formula, each off-diagonal entry of π_Q F t i_Q between two distinct individual external summands of QX is then a socle map, since it pairs to zero with the corresponding radical maps.

Fix an external slot a and write G* for the direct sum of all G_b with b≠a. Then Fₐ G* is an actual summand of Q. On each of the two copies of A⊗G* the corresponding compression of π_Q F t i_Q is 1_A⊗t*, where t* is the restriction-projection of t to G*X. Decompose G* as a right A-projective into summands eⱼ A. After tensoring it with X, these give summands eⱼ X as vector spaces. If t* had an off-diagonal component between any two of them, testing the corresponding individual external summands for a fixed left vertex i would give an off-diagonal map 1_{A eᵢ}⊗u for a nonzero linear map u. Such a map has nonzero projective image, contradicting the socle conclusion. Thus t* is diagonal in these summands.

For the first copy use any such decomposition of G₀, and for every external G_b in G* use a basis of B containing 1 for each copy of B⊗A, together with the primitive decomposition of A on the right. The preceding diagonal condition kills all off-diagonal t_{cb} with b,c≠a. It also kills each external diagonal t_{bb} for b≠a, since it would preserve 1⊗X inside each copy of B⊗X while having image in soc B⊗X. The intersection there is zero, and 1⊗X generates each copy.

For the second copy shear the right A-projective generators of G₀ by sending each eⱼ A generator to itself plus a matching 1⊗eⱼ generator in one fixed external G_b with b≠a. The same matching generator may be used repeatedly. The condition that t* be diagonal in the new decomposition now kills its G₀ component: on the graph of each such eⱼ X over the corresponding external space, the image has zero external component. This proves t*=0. Using a different external a in turn shows t=0, as any two slots are avoided by some a. The contradiction proves the surjectivity.

These top matrices may be used as independent arrow blocks. Indeed in the [The section algebras are ordinary path algebras up to Morita equivalence](2026-12-20-103152-ordinary-quivers-for-section-algebras.md) coordinates the affine transformations above are linear in each block Homₖ(V₀,ᵢ,V₀,ⱼ) with multiplicity spaces determined by the fixed external and right-projective decompositions. This is because each displayed operator is obtained by composing fixed bimodule maps evaluated on X with a single variable section. The constant parts are fixed matrices on the multiplicity spaces tensor the vertex identities. Surjectivity on V₀=C gives surjectivity on all the multiplicity spaces, so choose linear sections and complementary coordinates there. Translating the affine origin by the constant parts uses only the vertex identities, and hence preserves all subrepresentations. This proves the asserted independent free coordinates. The B assertion follows by interchanging the roles.

## Full partners outside the singular top locus

For a nonexceptional pair of simple sections X,Y use [A joint incidence space for the simple sections](2026-12-20-103152-incidence-and-generic-simplicity-for-sections.md). Write T=Y′ there, with ker α=P T, X/F T=X₀ and Y/T=G X₀. Then

    h_X invertible  implies  T=0  and Y=Ĝ X,
    h_Y invertible  implies  X₀=0 and X=F̂ Y.

For the first, the operator on Q F Y for F̂ Y is l_a w as in [Two endomorphisms on a section object](2026-12-20-104056-two-endomorphisms-of-a-section.md), restricting to h_X on Q X. On the submodule Q F T⊂Q X it therefore has rank bounded by the size of F T, since w takes Q F T into F T. This size comparison can be made by positive weighted composition lengths. Take F,G with common Perron scaling d>2, which is possible by choosing sufficiently many full external slots so that their two rectangular composition matrices are strictly positive. The weighted length of Q F T is (d²−1)d times the length of T, whereas that of F T is d times this length. Thus injectivity forces T=0. On the other side h_{Ĝ X}=c_X v_u induces h_Y on P Y. After passing to the quotient P G X₀ of P Y the image lies in c_{X₀} G X₀, by naturality and the relation X/F T=X₀. The same length argument shows surjectivity forces X₀=0.

In particular scalar translation of h_X, leaving g_X and all other chosen coordinates fixed, makes the partner the full Ĝ X except at finitely many parameters. Exceptional X have h_X nilpotent, so any translated object with h_X invertible is automatically nonexceptional. The analogous statement holds on the opposite side. This argument by itself does not permit exchanging infinite Euler sums on the singular loci.
