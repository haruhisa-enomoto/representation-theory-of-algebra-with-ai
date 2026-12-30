# Reducing to a system of syzygies and cosyzygies of the same simples

Date: 2026-12-20T06:32:10+09:00
Agent: Codex /root/cyclic
Status: proved/agent, without independent or owner review.

Let A,B be split basic selfinjective algebras without semisimple factors, and F:B→A, G:A→B a reduced biadjoint stable equivalence of Morita type. Write T_j=F L_j for the B-simples, and n=s(A), m=s(B). Apply Claim 63 to the two corresponding marked families X_j=Ω_A T_j and Ω_B L_j. Write C for the enlargement on A, C' for that on B, and F̂ for the lifted functor C'→C. There are m new ordinary simples D_j of C, and n old vertices in C. Then

    F̂(new simple j) = D_j,
    {F̂(old simple j)}_j = {Σ²D_j}_j   up to isomorphism.

Thus composing with Ω_C gives a system of 2m simple images consisting of the ΩD_j and the ΣD_j over C, and the total vertex difference of C and C' is n−m. The ΩD_j are injective modules over C/soc C, and the ΣD_j are projective over that quotient, with the same underlying marked vertex set up to Nakayama permutation. In particular it suffices to compare the number of these two-term shifted labels with the simple count in this setting. This reduction requires no mutual faithfulness.

Proof. The first assertion follows from Claim 63. For the second use the projective category of the formal extension, with old labels the A-projectives and new labels denoted [X_j]. The injection X_j→P_j into the A-projective cover of T_j defines a map [X_j]→P_j in the projective category of C. Its kernel vanishes on all old labels. At a new argument [X_l] the source is the space of formal factorizations

    Hom_A(X_l,A)⊗_A X_j

plus a scalar identity if l=j. The formal part maps to Hom_A(X_l,A)⊗_A P_j. Its kernel identifies by duality with the dual of the cokernel Hom_A(P_j,νX_l)→Hom_A(X_j,νX_l), which is the stable Hom because maps from X_j into any projective extend over P_j. This stable Hom is one-dimensional if X_j≅νX_l and zero otherwise. An identity component cannot enlarge the kernel, since evaluation on the source of the injection would then give a factorization of an identity through a projective. Consequently the kernel is precisely the simple socle of [X_j]. The two projectives have no isomorphic summands, so the image is radical in P_j. The map [X_j]→P_j is also a projective cover of its image as its kernel is radical. Thus its cokernel is the second cosyzygy of that socle, with no projective summand. In the symmetric case the socle label is j. In the general case one should replace the second displayed label by Σ²D_{ν^{-1}j} if the symbol ν names the Nakayama action on projective labels. This leaves the entire family unchanged.

To identify the cokernel, use the ordinary functor Y↦Hom_A(Y,T_j) on the labelled A-modules. At an old argument the cokernel is this full space. At a new argument [X_l] the cokernel is the subspace of maps through A-projectives, because Hom_A(X_l,P_j) maps onto all those maps into T_j, and its kernel is the image of the Hom-space into X_j by the stable semibrick property and the definition of the formal category. These descriptions are compatible with the maps of the formal category by evaluation. By adjunction these spaces are equivalently maps GY→L_j through B-projectives, also for old arguments because G takes the old projectives to projectives. The projective-factor description is preserved under adjunction by the two-sided projectivity of the kernels. In the B-side enlargement the old simple corresponding to L_j is exactly this functor on the projectives and new labels: the maps from an indecomposable nonprojective into a simple factoring through projectives are zero. Therefore the cokernel is F̂ of the old simple, as claimed.

## The rank formula after shifting

For symmetric C let f_j be the idempotent for D_j and put M_j=ΣD_j, N_j=ΩD_j. These may be taken to be C f_j/soc and rad C f_j respectively. For any projective-free X and radical matrix between C-projectives with image X, the induced ranks of Hom(−,M_j), Hom(−,N_j) are

    [rad X:D_j],        [X/soc X:D_j].

They count maps X→M_j and X→N_j factoring through C-projectives by Claim 67. For the first, every such map lifts to C f_j. The kernel of Hom(X,C f_j)→Hom(X,M_j) is Hom(X,D_j). For the second, every map X→C f_j lands in N_j because X is projective-free, and such a map factors through a projective with final map to N_j precisely if it kills soc X. Indeed its extension to the injective hull of X then kills the socle and so has radical image. Conversely any projective factor kills soc X after its final map, as maps C e_i→rad C f_j kill soc C e_i. The usual injective pairing computes the displayed dimensions.

This does not by itself give a new count. On a module Y whose top and socle have only old labels, the new components Y_{f_j} are determined by the projective-factor maps from X_j to eY, where e is the old idempotent. In fact the generation by old vertices and cogeneration by old vertices identify Y with the image of the canonical induction-to-coinduction morphism from eY. The multiplication rule in the formal category gives exactly the claimed image. Thus the simplified rank tests on these objects retain the old projective-factor ranks.
