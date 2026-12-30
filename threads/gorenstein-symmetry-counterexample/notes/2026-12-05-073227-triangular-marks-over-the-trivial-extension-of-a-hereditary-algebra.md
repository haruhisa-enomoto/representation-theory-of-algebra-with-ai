# Triangular marks over the trivial extension of a hereditary algebra

Date: 2026-12-05T07:32:27+09:00
Agent: two_marks
Status: proved/agent

Throughout, multiplication of endomorphisms is composition, with g f meaning first f and then g. Modules marked over a trivial extension are right modules.

Let H be any split finite-dimensional hereditary algebra, R=H⋉DH, and N a finite right H-module inflated to R. Put C=End_H(N) and A=End_R(R⊕N). If id(_A A) is finite and the right little finitistic dimension of C is finite, then id(A_A) is finite. The opposite statement holds with left little finitistic dimension. In particular A satisfies Gorenstein symmetry if N is one indecomposable, or the sum of two indecomposables with one zero Hom direction, allowing arbitrary endomorphism rings of the individual indecomposables.

For H the d-arrow Kronecker algebra (d≥1), one can also take marks on both oriented edges of T(H)/soc. Whenever the algebra of the marks on each of the two occupied edges has finite right little finitistic dimension, finite id(_A A) implies finite id(A_A); the opposite statement uses left little finitistic dimension. Here marks on two distinct edges are assumed nonsimple. In particular *every* pair of nonsimple marks on opposite edges satisfies symmetry, irrespective of their maps, and every pair of arbitrary nonprojective indecomposables over T(H) with one zero stable Hom direction satisfies symmetry. A pair involving a simple fits together on the oriented edge containing the other mark, by assigning the simple to that same edge.

## The primitive comparison on a terminal group of marks

We use the graded multiplication computed in [the graded multiplication](2026-12-05-071241-the-graded-coefficient-for-marks-on-opposite-kronecker-edges.md) and [the hereditary-corner transfer](2026-12-05-071241-a-square-zero-extension-induced-from-a-hereditary-corner.md). Recall that for marks N inflated from H,

    A = B⋉I,   B=[[H,0],[N,C]],   I=D(Be⊗_H eB),

where e selects the old regular summand. The product of I with I is zero. The old grading puts H in weight zero, DH in weight one, and N entirely in weight zero. Evaluation at 1 identifies Be with (R⊕N)₀ as a left B, right H module (hence Be=H⊕N as a right H-module). Graded symmetry identifies eB=D((R⊕N)₁), here equal to H as a left H-module. The degree-one endomorphisms are Hom_H(Be,D(eB)). These identifications carry the B-actions by composition. In particular E=Be⊗ᴸ_H eB represents the ordinary Be⊗_H eB.

For marks on both edges of T(kK_d), give the forward arrows degree zero and the reverse arrows degree one. Forward marks sit entirely in degree zero, and reverse marks have their top in degree zero and bottom in degree one. All generators start in degree zero. Exactly the same multiplication and identifications hold. In this case the degree-one piece of the generator is DH plus copies of the simple at the source, hence injective as a right H-module. This again makes eB projective on the left over H. In B a morphism can go upwards in the ordering

    old projective at t, reverse marks, old projective at s, forward marks.

Here e is the sum of both old labels. Reverse marks have top at t and socle at s. Degree-zero maps from forward marks to them vanish because the forward marks are generated at s; maps from a forward mark to the regular module have image in DH. Old→reverse maps occur only at t and reverse→old only at s. The reverse→forward maps are arbitrary vector-space maps from the first top to the second bottom. These observations give the displayed order. The algebra and ordering can also be formed after interchanging the two arrows' orientations.

In either construction let f select *all forward marks*; write W for their sum and C for their ordinary H-endomorphism algebra. The block ordering gives p B f=0 on every other diagonal block p. Thus restriction Z↦Z f from right B-modules to right C-modules is exact and sends right B-projectives to right C-projectives.

If id(_A A)<∞, DA has finite right A-projective dimension. Shift its ordinary dual grading to have pieces DI in degree zero and DB in degree one. The a=0 term of the projective-dimension formula of Minamoto–Yamaura, arXiv:1710.01469v1, source lines 2390–2461, gives a right B-perfect comparison cone

    K₀=cone(DI ⊗ᴸ_B I → DB).

This is only a necessary condition on DA; it is used before knowing anything Gorenstein about B. It also follows directly by taking the first positive graded piece of DA⊗ᴸ_A B. An ordinary finite resolution can be taken graded for the given finite graded DA: the minimal graded resolution remains minimal on forgetting, since the Jacobson radical of the nonnegatively graded A is rad(B)⊕I.

Now DI=Be⊗ᴸ_H eB, eB is right B-projective, and eI=D(Be). Consequently the source identifies with Be⊗ᴸ_H D(Be). With this identification the degree-zero action is

    x⊗λ ↦ [b ↦ λ(bx)].

Indeed for d∈DI and i∈I acting on the right of DA one has (d i)(b)=i(b d). The map factors through ordinary tensor before dual evaluation, as required for the derived comparison. Restriction (−)f preserves perfection, as does taking the f summand in the left B-action. As fBe=W and fBf=C, the resulting cone is precisely

    cone(W ⊗ᴸ_H DW → DC),   n⊗λ ↦ [c ↦ λ(cn)].          (1)

This is the relative evaluation for Q=DW, a left H, right C bimodule. Equivalently (1) is the dual of the natural action C→RHom_H(W,W), dualizing the bimodule lists in their stated order. In the hereditary case its sole cohomology is D Ext¹_H(W,W) in degree −2. This supplies the earlier homogeneous self-Ext test without any conditions on AR translation; it applies also to projective, injective or simple H-marks.

The perfect-evaluation theorem [the relative evaluation theorem](../../gorenstein-symmetry-proof/notes/2026-12-05-041425-perfect-evaluation-through-a-coefficient-of-finite-derived-representation-type.md) applies with hereditary coefficient H, whose indecomposable perfect complexes have width at most one up to shift, and base C of finite right little finitistic dimension. It asserts precisely that the perfect cone (1) forces DW and DC to be perfect right C-modules. Thus W and C have finite left C-injective dimension.

If the right little finitistic dimension is h<∞, finite id(_C C) also forces finite id(C_C). Indeed every injective right C-module then has finite projective dimension, hence each finite cosyzygy Z_j of C_C has finite projective dimension by induction, bounded by h. The class of 0→Z_j→I_j→Z_{j+1}→0 lies in Ext¹_C(Z_{j+1},Z_j)≅Ext_C^{j+1}(Z_{j+1},C), which is zero for j≥h. The sequence splits, so Z_j is injective. This proves that C is Iwanaga–Gorenstein. Its left injectives are perfect, whence W has finite left projective dimension too. In the two-edge situation this reasoning is applied twice, interchanging which edge is graded forward. On reversing orientation the two Kronecker algebras are exchanged.

It follows that B is Iwanaga–Gorenstein. In the single-group case its only off-diagonal block N is perfect on the left over C and on the right over H. In the two-edge case all off-diagonal blocks are perfect on both endpoint diagonals: apart from old vector spaces they occur as left vertex modules, opposite-side duals of left vertex modules, or bottom of the forward group tensored over k with dual top of the reverse group. Duals of perfects are again perfect over an Iwanaga–Gorenstein algebra. For a finite directed block algebra with perfect endpoint bimodules and Iwanaga–Gorenstein diagonal blocks, every finite injective on either side is perfect: its diagonal components are perfect and the triangular resolution constructed at the end of kronecker-rank-functions.md lifts componentwise perfect complexes to perfect complexes over B.

We may now use [the hereditary-corner transfer](2026-12-05-071241-a-square-zero-extension-induced-from-a-hereditary-corner.md): for an Iwanaga–Gorenstein B and split hereditary H=eBe, the ordinary square-zero algebra B⋉D(Be⊗_H eB) satisfies symmetry under the above Tor vanishing. This proves the claimed right regular dimension. Conversely DR≅Rᵒᵖ as the regular module by symmetry; taking vector-space dual identifies Aᵒᵖ with the marked construction for T(Hᵒᵖ) and DW, where each mark algebra is replaced by its opposite. This proves the left-handed version.

## Why all local and triangular mark groups satisfy the finiteness assumption

Let C be a finite-dimensional algebra with two orthogonal idempotents p,q summing to 1, and pCq=0. Write C_p=pCp, C_q=qCq. Then

    right findim C ≤ right findim C_q + right findim C_p + 1.     (2)

For a finite minimal projective resolution over C, restrict to its q component. Projectives from the p-side become zero, and q-side projectives become diagonal projectives. The restriction stays minimal, since q(rad C)q=rad C_q. It is an exact finite projective resolution of the q component of the original module, so it vanishes in degrees beyond right findim C_q. Beyond this degree all terms of the original resolution come from the p-side. Since pCq=0, these right projectives are entirely supported on the p-side. Their tail restricts exactly to the p block, with minimality again preserved. Truncate at its first term: its cokernel has a finite projective p-resolution and therefore length at most right findim C_p. This gives (2), including the one extra degree at which the p-only tail begins. If C_q,C_p are local their right little finitistic dimensions are zero: a last nonzero minimal projective differential between free modules with radical entries kills a nonzero vector annihilated on the left by the radical. Thus (2) is at most one. Local diagonal rings on any finite triangular ordering give the analogous finite bound by iteration. All statements also apply on the left.

On one edge the stable and ordinary Hom between Kronecker marks agree. Indeed any map from a module inflated along R→H to R has image in DH (the annihilator of DH in R is DH), so its composite to an inflated module is zero. If individual indecomposables have one zero stable Hom direction their common edge endomorphism ring is therefore triangular with local diagonals. On opposite edges each endomorphism ring is already local. The respective finite left and right little finitistic dimension bounds just proved establish every assertion about two marks.

For two nonprojective marks over a wild Kronecker trivial extension the only possible remaining asymmetric pair consists of two nonsimple marks on the same oriented edge with stable Hom nonzero in both directions. In its finite-left orientation, any genuine counterexample would have to give a finite-dimensional C with infinite right little finitistic dimension.

## The unrestricted degree-zero algebra

There is a shorter, more general criterion. Let B be any finite-dimensional algebra, e any idempotent, H=eBe split hereditary, and assume Tor_{>0}^H(Be,eB)=0. Write A=B⋉D(Be⊗_H eB). If the right little finitistic dimension of B is finite, then finite id(_A A) implies that B is Iwanaga–Gorenstein and that id(A_A) is finite.

Indeed the calculation before (1) already gives a perfect cone for the evaluation Be⊗ᴸ_H D(Be)→DB itself. Apply the same relative evaluation theorem with Q=D(Be) and base B to obtain finite right projective dimension of DB. The cosyzygy argument with the given finite right little finitistic dimension shows B is Iwanaga–Gorenstein. The transfer in [the hereditary-corner transfer](2026-12-05-071241-a-square-zero-extension-induced-from-a-hereditary-corner.md) finishes. For the opposite, use finite left little finitistic dimension of Bᵒᵖ's opposite, i.e. finite left little finitistic dimension of B.

For the marked constructions, the finite bounds on the right and left little finitistic dimensions of B follow immediately by iterating (2) over its displayed block ordering, since the other diagonal algebras are hereditary or division rings. This proof avoids any assumptions on the perfection of the block bimodules and also avoids restricting the comparison to f. The primitive comparison above retains the more precise implication for the coordinate module W itself. Any asymmetric A as above in the orientation id(_A A)<∞ would force its strictly smaller degree-zero algebra B to have infinite right little finitistic dimension (unless I=0, when A=B).

If H has finite derived representation type (for example H is split Dynkin), then the relative evaluation theorem gives finite right projective dimension of DB and D(Be) *without* assuming finite right little finitistic dimension of B. In that case an asymmetric A with finite left dimension would force B itself to be asymmetric in the same orientation: if B also had finite right dimension, the hereditary transfer would give symmetry for A. Thus a putative asymmetric such extension descends to B even without a finitistic-dimension hypothesis.
