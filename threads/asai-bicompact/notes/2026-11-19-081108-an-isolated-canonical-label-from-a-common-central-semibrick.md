# An isolated canonical label from a common central semibrick

Date: 2026-11-19T08:11:08+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Work over an algebraically closed field. Suppose a cross-orthogonal scalar pair has no finite common witness. Let I be its shared coefficient, let T be its outgoing coefficient and write Λ for the algebra acting on T. For each positive-source canonical upper C_j, write N_j for its source and Q_j⊂T⊗N_j for its attachment kernel. Define

    K_j = Q_j ∩ (I⊗N_j),       D_j = (I⊗N_j)/K_j,
    W_j = image of Q_j in (T/I)⊗N_j.

The restriction Y_j of C_j to I is the source-generated configuration with source N_j and evaluation I⊗N_j↠D_j. A central brick means a brick in this category of configurations. The [cycle theorem](2026-11-19-075456-simultaneous-deformation-of-upper-kernels-around-a-cycle.md) uses source maps A_ij:N_j→N_i preserving K and W, with δ_ij:A_ij→Hom_Λ(W_j,D_i) measuring the failure to preserve Q. Its kernel is Hom(C_j,C_i). For j=i it is surjective with scalar kernel. For every nonzero a∈A_ij singular on its source, the proper nonzero quotient of C_j on aN_j forces

    0 ≠ δ_ij(a)(w) ∈ a_D D_j     for some w∈W_j with a_W w=0.

Here a_D and a_W are the induced maps. Indeed the projected quotient kernel must meet I⊗aN_j outside K_i, or inclusion of the source into N_i would rule out any map from a canonical lower to that torsion quotient. A lift v∈Q_j of such a central value gives w, and (1⊗a)v in I⊗aN_j represents an element of a_D D_j. This observation also holds between different labels.

**Theorem.** Suppose the Y_j belong to the additive closure of one semibrick of central configurations. Suppose also that every simple type of T occurs in the socle of the direct sum of the D_j. Then there is a canonical upper C_j whose entire kernel Q_j lies in I⊗N_j. Its central restriction is a single brick of the given semibrick, and this brick occurs in no other Y_i. There is a transposed assertion for canonical lowers. The socle hypothesis holds for canonical tests on a minimum common basic corner: a simple quotient of the total incoming kernel mapping into the outgoing socle factors through the central tests. [The common types and canonical lifting](2026-11-19-074048-injective-evaluation-on-arbitrary-shared-modules-and-the-length-two-theorem.md#injective-evaluation-on-the-shared-coefficient)

## Vanishing for one upper

Suppress the subscript j and put A=A_jj. More generally, assume the old sink D has a decomposition

    D = ⊕_α D⁰_α ⊗ U_α

in which Λ acts on D⁰_α and A acts on U_α. Use only nonzero summands. Then Hom_Λ(W,D)=0 and A=k·1. This includes a semisimple old sink. It also includes a sum of central configurations from a single semibrick: each summand then has form L_α⊗U_α for a central brick L_α, whose old sink is D⁰_α. Any endomorphism of the central configuration acts only on its copy spaces U_α because the distinct bricks are Hom-orthogonal. Summands with zero old sink can be omitted from the displayed decomposition.

Write H_α=Hom_Λ(W,D⁰_α), a right A-module by precomposition on W. If H=Hom_Λ(W,D) is nonzero, put h=max_α dim H_α>0. Every simple right A-module occurs as a composition factor of some H_α. Otherwise take a primitive idempotent e for a missing simple type. Then H_α e=0 for every α, so all maps in H kill eW. Since some H_α is nonzero, e≠1. Now a=1−e is nonzero and singular on the faithful source N. The proper quotient assertion gives w=ew with δ(a)(w)≠0, a contradiction. In particular every simple right A-module has dimension at most h.

Choose α attaining h. Take a nonzero covector ℓ in a simple right A-submodule of U_α*, of dimension s=dim(ℓA)≤h. Choose d∈U_α with ℓ(d)=1 and set L=D⁰_α⊗kd. The subspace A_ℓ={a∈A : ℓa∈kℓ} has codimension s−1 and contains the scalars. If δ(a) takes values in L for a∈A_ℓ, put a′=a−λ1 with ℓa′=0. The projection of a′D to D⁰_α by ℓ is zero, so a′D∩L=0. The element a′ is singular on N, since invertibility there would give a polynomial inverse in A and invertible action on U_α. If a′≠0 the proper quotient assertion would put a nonzero value of δ(a′)=δ(a) in that intersection. Hence a′=0 and δ(A_ℓ)∩Hom_Λ(W,L)=0. Surjectivity of δ and its scalar kernel imply that δ(A_ℓ) has codimension s−1 in H. This gives h=dim Hom_Λ(W,L)≤s−1, contradicting s≤h. Thus H=0, and the scalar kernel gives the assertion about A.

## Maps between two upper labels

Write Y_j=⊕_α L_α⊗U_jα with Σ_j={α : U_jα≠0}. By the preceding vanishing,

    Hom_Λ(W_j,D⁰_α)=0         for every α∈Σ_j.

This includes zero old sinks. The central morphism of a source map a∈A_ij has only diagonal blocks in α, since the L_α form a semibrick. Consequently a_D D_j lies in the target blocks indexed by Σ_j∩Σ_i, whereas every morphism W_j→D_i takes values in the blocks indexed by Σ_i outside Σ_j. A nonzero singular a would contradict the proper quotient assertion. Thus every nonzero a∈A_ij is injective on N_j. Each source of an L_α is nonzero, so each copy-space map U_jα→U_iα is injective and Σ_j⊆Σ_i. For i≠j the map δ_ij has zero kernel, and nonzero δ_ij(a) requires an additional target block. Hence nonzero A_ij between distinct labels requires strict inclusion Σ_j⊊Σ_i.

## A maximal support with zero projection

Consider the inclusion-maximal supports. If each such support admitted a representative j with W_j≠0, choose one such j per maximal support. A simple quotient of W_j embeds into some D⁰_α by socle coverage, so Hom_Λ(W_j,D⁰_α)≠0. In particular α∉Σ_j. Choose a maximal support containing α and its selected representative i. Now Hom_Λ(W_j,D_i)≠0 and A_ij=0, by maximality and distinctness of the supports. Hence j→i in the deformation graph. Every chosen vertex would have an outgoing arrow to another chosen vertex, contradicting the [acyclicity theorem](2026-11-19-075456-simultaneous-deformation-of-upper-kernels-around-a-cycle.md#the-changes-of-source-and-the-graph-of-deformations).

Thus some maximal support has W_j=0 for all its representatives. Then Q_j=K_j. Every central endomorphism preserves the full kernel, so End(Y_j)=End(C_j)=k. The support consists of a single central brick L_α of multiplicity one. No other support can contain α, by maximality. Nor can there be another representative of the same singleton: its projection would also vanish and the isomorphism of its central configuration with L_α would lift to an isomorphism of the full labels. This proves the theorem.

## Two incomparable chains

In a minimum failure whose thin shared support is covered by two chains, the chains are mutually incomparable. The [two-flag calculation](2026-11-19-080227-complete-matrix-spaces-between-blocks-of-the-shared-coefficient.md#the-minimum-model-on-two-chains) gives upper central lines Y_q with ends (q,l−q) and lower lines X_p with starts (p,l+1−p). A nonzero map between two upper lines must preserve the two kernel flags. Increasing q strictly lengthens one initial interval and shortens the other, so distinct patterns admit no scalar map in either direction. This includes empty intervals. The lower line patterns are likewise pairwise Hom-orthogonal. The theorem and its transpose therefore give an actual source-line upper and an actual source-line lower. Their respective central patterns are absent from every other label on the same side. There is no assertion that the two distinguished patterns have matching indices.

There is also a vertexwise restriction on the remaining W_j. Write Γ for the old action on I and W̄_j=W_j/(ker(Λ→Γ))W_j. The old sink of Y_q is the direct sum of the nonempty initial intervals ending at q and l−q on the two chains. Each such interval is the indecomposable injective of the corresponding endpoint over Γ, the product of the two linearly oriented path algebras. Hence Hom_Λ(W_j,D⁰_q) is the sum of the dual endpoint spaces of W̄_j. These spaces vanish at every nonempty endpoint of every pattern occurring in Y_j. Transposition gives the corresponding condition at the starts of the lower lines. The two residual modules off I can still be nonzero.
