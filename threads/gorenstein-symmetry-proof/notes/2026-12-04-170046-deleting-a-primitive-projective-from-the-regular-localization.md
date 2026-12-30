# Deleting a primitive projective from the regular localization

Date: 2026-12-04T17:00:46+09:00
Agent: serre_proof
Status: proved/agent. Independent audit deferred. Owner check pending.

The local tensor calculation also appears in the [one-projective theorem](2026-12-04-164806-the-last-projective-of-infinite-injective-dimension.md).

Let A be finite dimensional, DA perfect as a right module and R its nonzero regular dg quotient. More generally use a fixed basic silting generator T=⊕T_i of per A with the compact and finite cohomology bounds below. Its dg endomorphism algebra is quasi-isomorphic to a nonpositive dg algebra Γ by truncation; per Γ≃per A sends e_iΓ to T_i. The quotients below are enhanced Verdier localizations. Write G_i=L(T_i) in per R, and S_i for the ordinary H⁰Γ-simple at i, viewed in D(A) under this equivalence. The canonical quotient has local restriction image (DA)^⊥. At the standard projective frame S_i is the usual simple right A-module. At any such silting frame D_fd(Γ)=D^b(mod A), since both free generators are in each other's perfect closures and so detect bounded finite cohomology simultaneously. In particular S_i gives a finite A-complex.

Choose an index i. If S_i is not regular-local, at least one of the following holds:

1. The complementary family G_j, j≠i, compactly generates per R.
2. Among those complementary labels there is a directed cycle of nonzero maps G_a→G_b[p] for which the sum of p−1 along the cycle is positive.

If the complementary family is presilting, it can never generate the nonzero regular quotient by the genuine silting-reduction obstruction, so in that case S_i is already local. At c=1 in the standard projective frame there is no positive-weight cycle on any subset. Thus deleting any single primitive projective whose associated simple is not local leaves a generator. This applies at every vertex in a smallest counterexample by number of simples, using the finite-grade corner result on the dual left simples. With exactly two nonzero residual projective types, the assertion for either deletion says the other object generates individually or has a positive self-extension of degree at least two. The assertion that both have some positive self-extension only needs nonlocality of both excluded simples.

In particular the positive-span criterion at excess one extends to a codimension-one face if the omitted simple is not local. Suppose the rational span of the classes of the right injectives contains the class of a projective with positive multiplicities at every vertex except i and zero multiplicity at i. Its image has torsion class in K₀(per R), and if S_i is not local it generates by deletion. Its highest self-Hom degree is at most one since it is a finite sum of unshifted projective images. This contradicts [the torsion-class compact generator bound](2026-12-04-151721-positive-degree-cycles-for-any-compact-generator-of-the-regular-orthogonal.md). Thus in a failure of excess one that particular finite right simple must be local. In a smallest counterexample all these open codimension-one faces are excluded together with the strictly positive cone.

## The two orders of localization

First kill all the ambient T_j, j≠i. The quotient dg algebra Λ_i is nonpositive and H⁰Λ_i has only one primitive label and is local artinian. One can take the Drinfeld quotient of the nonpositive dg category on the projective summands by the other objects: the new contraction arrows have degree −1, hence nonpositivity persists and in degree zero exactly the maps factoring through the omitted objects are additionally killed. The primitive endomorphism algebra of T_i is finite local and its identity cannot factor through the other indecomposables. If a full collection of common summands has already been removed it gives the same result to remove them first.

Let q be this quotient. The one remaining simple S_i factors through it as a right dg module by the natural projection to the residue division algebra. If q(DA)=0 then adjunction gives RHom_A(DA,S_i)=0. Thus the nonlocality hypothesis ensures P=q(DA) is a nonzero perfect Λ_i-module.

For a nonzero bounded-above right Λ_i-module X, RHom_Λ_i(P,X) is nonzero. In fact it is X⊗ᴸ_Λ_i P∨, and P∨=RHom_Λ_i(P,Λ_i) is nonzero and bounded above. Over a nonpositive dg algebra, the cohomology at the sum of the two upper bounds is the ordinary tensor over H⁰Λ_i of the two top cohomology modules: cut to the top and use right t-exactness of derived tensor. These modules surject onto nonzero heads by nilpotence of the radical, even if one is infinitely generated. Their heads have nonzero tensor over the residue division algebra. Thus P^⊥ has no nonzero object bounded above.

Killing the complementary G_j inside D(R) produces the same category as taking P^⊥ inside D(Λ_i). Both are the common localization of D(A) by Loc(DA, T_j : j≠i). Its free generator is the image of the single remaining projective T_i, since the others vanish. Under restriction to Λ_i its cohomology is measured exactly by maps from that projective and thus by its own dg endomorphisms in the last quotient. If the complementary G_j fail to generate per R, the last quotient is nonzero. Its free generator, regarded as P-orthogonal Λ_i-module, must therefore be unbounded above. This conclusion has no hypothesis about formality, connectiveness of R, or existence of projective-injectives.

## Positive weights in the bar construction

Let B be the dg category of the complementary G_j, ignoring zero objects. They are compact. The endomorphism complex of G_i in the final quotient is the cone of the natural evaluation

    RHom_R(G_J,G_i) ⊗ᴸ_B RHom_R(G_i,G_J) → RHom_R(G_i,G_i),

where G_J denotes the family, with the variance set by composition. This follows from the usual projection cone using the compact family G_J. Every displayed Hom block is bounded above: G_i,G_j are finite cell summands of shifts of the canonical free and R itself is bounded above. Their cohomology is also degreewise finite.

For an ordered pair of complementary labels let p_ab be the largest degree of a nonzero Hom(G_a,G_b[*]), omitting entirely acyclic pairs. If every directed cycle on those labels has total weight ∑(p_ab−1)≤0, the weights of all directed paths have a common finite upper bound. Indeed erasing any cycle of nonpositive weight can only increase the weight, leaving a simple path. Use the unnormalized two-sided dg bar relative to the semisimple algebra of the identity labels, a finite product of copies of k, so that bar inputs must form a composable path. The r-input layer is the corresponding sum of shifted tensors of the two outer modules and of the r dg Hom blocks shifted by [1]. By Künneth over k its cohomological upper bound is the sum of the two endpoints' uniform upper bounds and the path weight. The bound is uniform in r. The finite bar filtrations and their filtered colimit are then bounded above by that common constant. This proves that the evaluation cone is bounded above, contrary to the previous paragraph. The asserted cycle follows. Equivalently one may reshift the complementary objects by integer heights making all nonzero Hom degrees at most one, by the same directed-difference-constraints argument as in the [integer shift construction](2026-12-04-170046-lowering-the-highest-degree-of-the-regular-localization-by-sink-extensions.md). This use of relative shifts does not require the ordinary path restriction imposed on realization by new ordinary algebras.

## A single-vertex test inside a larger quotient

More generally, kill any collection of common summands lying in thick(DA) and let Λ be the resulting nonpositive quotient of the silting dg algebra. Let E_i=e_iΛ be a remaining primitive whose image G_i in per R is nonzero. Then

    thick_Λ(qDA) ∩ thick_Λ(E_i) = 0.

To see this, the fully faithful induction of the corner e_iΛe_i identifies its perfects with thick(E_i). Its degree-zero algebra is local. The restricted free R has bounded-above component at e_i, namely RHom_R(G_i,R), which is nonzero by biduality for R-perfect G_i. Thus every nonzero object of thick(E_i) has a nonzero derived Hom into this free by the local top-tensor test. Every object of thick(qDA) has zero such Hom. In particular over every characteristic any nonzero surviving compact killed by the regular quotient must involve at least two genuinely surviving labels when all killed primitive generators are first removed. For two labels the weighted-cycle bound above gives additional information even when both occur.

## Two surviving vertices with one directed finite interaction

Suppose Λ has exactly two remaining primitive generators E₁,E₂ and both G_i survive in the regular quotient. Suppose some nonzero P∈thick(qDA) has a finite projective-cell filtration in degrees [u,v], in the usual decreasing order of generator degrees, for which

    Hom_Λ(E₁,E₂[s])=0 for 1−(v−u)≤s≤0.

For example in the ordinary projective frame take P=qDA, whose cell spread is at most the known finite projective dimension n. It is nonzero: if it vanished then thick(DA) would equal thick of the killed common projectives. The former has perfect K₀ of rank the number of original projective types by the fully faithful Nakayama equivalence, the latter has rank smaller by two since its generator is a sum of ordinary indecomposable projectives. The same holds for a common subset of any basic silting after using the K₀ of a nonpositive dg algebra.

Set p_ab=sup {p : Hom_R(G_a,G_b[p])≠0}. Then all four numbers are finite integers and

    p₁₁+p₂₂=p₁₂+p₂₁.

Consequently in the standard projective frame, if both diagonal numbers are less than c then there is an ordinary algebra with the same nonzero regular perpendicular and excess c−1, over the original field. Indeed one cross term must equal c, and the reverse cross term is at most c−2 by the equality. Choose the binary shift at the tail of the degree-c arrow, using the [sink extensions](2026-12-04-170046-lowering-the-highest-degree-of-the-regular-localization-by-sink-extensions.md). Zero images of the other original projectives do not affect its exact excess formula. More generally the same conclusion about the tops is valid for any silting frame, whether or not its calculated change can be produced by an ordinary host for that frame.

For the proof, order the cells of P so all cells at label one come first as subobjects and the cells at label two follow as quotients. This uses only the indicated finite window, as in the [finite-width derived-corner test](../../gorenstein-symmetry-counterexample/notes/2026-12-02-043700-two-interacting-derived-corners-and-their-injective-resolutions.md). In detail, when reversing a neighboring pair consisting of an earlier E₂ cell in degree ℓ and a later E₁ cell in degree k≤ℓ, the extension group is Hom(E₁,E₂[1+k−ℓ]). It vanishes by the hypothesis or by nonpositivity when k=ℓ. Hence this pair of factors can be reordered by splitting and associativity of the extension product. In a stable sort of the original sequence every pair being exchanged was an inversion in that original decreasing sequence. We obtain a triangle

    P₁ → P → P₂ → P₁[1],        P_i∈thick(E_i).

Both P_i are nonzero by the singleton intersection calculation. If W is any bounded-above local object on the Λ side, the triangle induces RHom_Λ(P₁,W)≅RHom_Λ(P₂,W)[1]. Let D_i=e_iΛe_i, choose K_i∈per D_i inducing P_i to Λ, and let m_i be the least cohomological degree of K_i⊗ᴸ_(D_i) k_i, for k_i the residue division algebra. This reduction of a nonzero perfect is nonzero: tensor with the residue in the highest cohomology degree is nonzero by the local test. Define h_i=sup H*(We_i) when that component does not vanish. Then

    sup RHom_Λ(P_i,W)=h_i−m_i

when We_i≠0, and that Hom complex is zero exactly when We_i is zero. Indeed it is (We_i)⊗ᴸ_(D_i) K_i∨. The top of K_i∨ is −m_i, since reduction at the residue preserves the top of each nonzero perfect, and carries perfect duality to duality of bounded graded vector spaces over the division algebra. The formula also follows directly from the vertexwise local top calculation. Hence nonzero components of W occur simultaneously, and, whenever they do,

    h₁−h₂=m₁−m₂−1.

Taking W alternately to be the restriction of G₁ and of G₂ is allowed by finite cell bounds and genuine derived full faithfulness. The corresponding self-identity ensures the two components are nonzero in each instance. Subtract the two resulting equations to obtain the displayed relation between p_ab.

There is also a dual constraint on the largest degrees M_i of K_i⊗ᴸ k_i. The triangle of perfect left duals is P₂∨→P∨→P₁∨, with L(P∨)=0 on that side. With a bounded-above left local W′ and h′_i=sup H*(e_iW′), the same proof on the left yields M₁−M₂=h′₂−h′₁+1 whenever the components are nonzero. Thus the differences of both the bottom and top degrees are fixed for every nonzero P admitting the indicated ordering. For global one-way Hom vanishing this holds for every nonzero P∈thick(qDA).
