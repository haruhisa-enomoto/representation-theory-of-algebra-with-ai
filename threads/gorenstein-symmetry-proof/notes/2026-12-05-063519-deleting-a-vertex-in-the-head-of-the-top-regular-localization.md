# The head of the top localization and an ordinary primitive deletion

Date: 2026-12-05T06:35:19+09:00
Agent: relative_frobenius and Codex
Status: proved/agent

Let A be a finite-dimensional basic algebra. All modules used to form Hom are right modules unless expressly indicated. Suppose id(_A A)<∞ and id(A_A)=∞. Let L be the nonzero canonical localization A-bimodule at DA. Its cohomology is bounded above. Write t=sup H*L and V=H^t L as a left A-module. For a right perfect module or complex in J=thick(DA), tensoring on the right with L gives zero. These are the [canonical localization properties](2026-09-09-200507-canonical-dual-annihilation-and-the-truncation-window.md). The [last-projective theorem](2026-12-04-164806-the-last-projective-of-infinite-injective-dimension.md) implies that J cannot contain all but one indecomposable right projective.

Let f be primitive with its simple label in the head V/(rad A)V, and put h=1−f, B=hAh. For every primitive p≤h for which id((pB)_B)<∞, right multiplication restriction is surjective and has no higher derived cokernels:

    pA → Hom_B(Ah,pB),    x ↦ (a h ↦ x a h),
    Ext_B^i(Ah,pB)=0   for every i>0.

If the restriction is also injective, pA has finite right injective dimension. Its injectivity means that pA has no nonzero right submodule annihilating Ah; equivalently its right socle contains no simple of label f. In fact its kernel is the largest submodule with zero h-component.

In particular a primitive occurring in the specified head must satisfy at least one of the following: id(B_B)=∞, or the right socle of hA contains label f. Thus at a head vertex a single deletion with finite right regular dimension and no such kernel already excludes asymmetry. No assumption on id(_B B) is needed.

## Coinduction at the head vertex

Put Y=RHom_B(Ah,pB), using a finite injective resolution of pB. Coinduction sends B-injectives to A-injectives because its left adjoint X↦Xh is exact. Thus Y is represented by a bounded complex of finite right A-injectives and Y⊗ᴸ_A L=0. There is a natural map pA→Y given in degree zero by the displayed multiplication pairing; write Q for its cone. Restricting to h identifies the source and target maps with the identity pB→pB in the derived category: indeed Hom_B(Ah,I)h=Hom_B(hAh,I)=I. Consequently every H^iQ is a finite right A-module annihilating h. The cone has cohomology only in degrees −1,0 and positive finite degrees, with H^(−1) equal to the restriction kernel, H^0 equal to its cokernel, and the indicated Ext in positive degrees. Tensoring the cone triangle with L gives

    Q⊗ᴸ_A L ≅ (pA⊗_A L)[1] = pL[1],

which has no cohomology above t−1. Suppose H^dQ is the highest nonzero group, with d≥0. The uppermost derived tensor group satisfies

    H^(d+t)(Q⊗ᴸ_A L) = H^dQ⊗_A V.

This identity holds for bounded-above complexes over any ordinary algebra by truncation or the upper edge of the derived tensor spectral sequence. The nonzero right module H^dQ lives only at the primitive f, so its head contains the right f-simple. The head of V contains the left f-simple. The tensor of their two heads contains a nonzero summand over the residue division algebra of f, and is a quotient of H^dQ⊗_A V. The displayed group is nonzero, in contradiction with d+t>t−1. Thus all the cohomology of Q in degrees ≥0 vanishes. If its kernel also vanishes, pA≅Y gives finite injective dimension. Applying this to every p≤h proves the single-deletion consequence by the last-projective theorem.

For the kernel assertion, an element x in pA belongs to the kernel exactly when xAh=0, which is equivalent to the right submodule xA having zero h-component. With h complementary to one primitive, a nonzero such submodule contains a simple of label f; any simple right submodule of pA of that label is in the kernel. This argument needs no splitting-field assumption.

## The left socle and the uniqueness of the head label

Every label in the head of V is absent from the left regular socle of A. Indeed Hom_A(V,A)=0 by the top truncation of the [canonical vanishing RHom_A(L,A)=0](2026-09-09-200507-canonical-dual-annihilation-and-the-truncation-window.md). An embedding of a head simple into A would give a nonzero composition from V.

If id(B_B) is finite, f is the only label in this head. For p≤h denote the kernel of pA→Hom_B(Ah,pB) by K_p. The preceding calculation gives a short exact sequence with that kernel and a quotient killed by derived tensor with L. Therefore the inclusion K_p→pA induces an isomorphism K_p⊗_A V→pV in degree t. The inclusion has image in p(rad A)f, since K_p is supported at f and p differs from f. It follows that pV⊂p(rad A)V for every p≤h.

Assume now A is split basic and f is loopless. If id(B_B) were finite, summing over p≤h would give vanishing of Ext_B^i(fAh,B) for all i>0 and surjectivity of hAf→Hom_B(fAh,B). Since the left regular socle omits f, the [splitting theorem at the last occurrence of f](2026-12-05-061835-splitting-over-a-corner-of-finite-right-injective-dimension.md) would give finite id(A_A). Thus **every loopless label in the head of V has a complementary corner of infinite right regular injective dimension**.

In particular, let A be split basic of finite left regular injective dimension. If every vertex absent from its left regular socle is loopless and its complementary corner has finite right regular injective dimension, then A has finite right regular injective dimension. The hypothesis allows several missing vertices. When there is only one such vertex, only its one corner needs to have finite right dimension.

## Deleting ordinary marks from an endomorphism ring

Let R be a finite-dimensional Frobenius algebra and G=R⊕N_1⊕⋯⊕N_m. Up to basic Morita choices the marks are pairwise nonisomorphic indecomposable nonprojectives. Put A=End_R(G) and B_j=End_R(G_j), with G_j the sum of R and the marks other than N_j. Then A as an ordinary algebra is End_(right B_j)(B_j⊕T_j), where T_j=Hom_R(G_j,N_j). Indeed Hom_R(G_j,−) is fully faithful on modules as G_j contains the regular generator. Restriction along deletion h_j is fully faithful on the retained projective targets: for a retained summand P of G_j its comparison is

    Hom_R(G,P) → Hom_(right B_j)(Hom_R(G_j,G),Hom_R(G_j,P)),

an isomorphism by the same fullness. The projectives at R are right injective, since Hom_R(G,DR)≅D Hom_R(R,G) and add DR=add R. Hence these vertices satisfy eL=0 and cannot occur in the head of V.

If id(_A A)<∞ and id(A_A)=∞, there must therefore be some j such that id((B_j)_(B_j))=∞. More precisely this holds for every marked j in the nonempty left head of V. Consequently finite right regular injective dimensions of all ordinary one-mark deletions force the finite-left to finite-right implication for A. The opposite statement uses the left regular dimensions of the B_j, by right-to-left duality of the Frobenius algebra and all modules (duality on finite modules commutes with deleting a mark). In particular, if all B_j are Iwanaga–Gorenstein, A satisfies GSC. No condition on the stable maps between the marks is used. For two marks the B_j are the ordinary algebras with a single nonprojective mark, so each already satisfies GSC by the one-omitted-projective theorem. Thus any asymmetric two-mark endomorphism algebra must have a one-mark deletion with **both** regular dimensions infinite.

More generally, in an ordinary basic algebra, let U be any collection of primitives whose right projectives have finite injective dimension. If for every f outside U the complement h=1−f has right finite regular dimension and the right socle of hA omits f, the same argument proves id(_A A)<∞ ⇒ id(A_A)<∞. Projectives at U vanish after tensoring with L, so one of the remaining labels occurs in the top head. The analogous opposite test uses the other side's projectives, socles and corner dimensions.

Minimal dimension among asymmetric algebras gives symmetry for all smaller ordinary corners. It permits both dimensions of a corner to be infinite.
