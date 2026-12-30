# The top of a three-layer outgoing coefficient at the smallest next socle

Date: 2026-11-18T19:17:51+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

Consider a hypothetical failure on the geometric basic isotypic preprojective corner. Let I=soc T=kʳ, r≥2, and suppose the outgoing coefficient T has at most three Loewy layers and W=soc(T/I) has dimension r. Write the central tests as sums of consecutive r-arrow preprojectives P_(j+1),P_j, j≥2. The numbers a₀=0, a₁=1, a_(h+1)=r a_h−a_(h−1) give the source and sink dimensions (a_h,a_(h+1)) of P_h. Write I_h for the preinjective of dimensions (a_(h+1),a_h).

**Theorem.** Normalize T to the span of I and the coefficient contractions of its upper attachment kernels. Then the old radical maps on W into I are all scalar multiples of one isomorphism. Identify W with I by that map. Let F* be the space of radical operators acting on T/I and put U=(T/I)/W. These operators give an embedding U→I⊗F. On the r-arrow Kronecker quiver the source-generated representation with source F and attachment kernel U is a sum of I₀,…,I_(j−2). In particular

    dim F ≥ a_(j+1)+1,       dim T ≥ 2r + (a_j/a_(j−1)) (a_(j+1)+1).

For the first remaining pair P₃,P₂, one has U=I⊗F. The maps from the top to the middle layer are precisely the scalar contractions of F, and the old operators killing the middle and bottom layers and mapping the top to the bottom are precisely the same contractions. Thus dim T=r(dim F+2)≥r³+2r, in particular at least twelve for r=2. These necessary conditions yield finite detection over the starting field when they fail geometrically.

## The middle layer of a normalized coefficient

The [kernel-span reduction](2026-11-18-191233-endomorphisms-of-the-central-upper-label-bound-the-outgoing-kernel-on-the-top.md#reducing-the-outgoing-coefficient-to-the-span-of-its-kernels) keeps every canonical upper and lower scalar label with its central index and multiplicity. Its new coefficient is a submodule containing I. Its quotient by I has socle contained in the old W; if that socle had dimension less than r then [maps out of T/I](2026-11-18-191429-maps-from-the-outgoing-coefficient-modulo-its-socle-detect-kronecker-pairs.md#the-next-socle-layer) would already give finite detection. We may therefore normalize T and retain W. The same result says that the common kernel of all maps T/I→T has socle W, and that the induced radical maps W→I are multiples of a single isomorphism. Choose a radical operator x inducing that isomorphism.

Write Λ for the local action algebra on T. Since T/I has at most two radical layers, each ρ∈rad Λ induces a map B_ρ:U→W. Their common kernel in U is zero by definition of W. With F* their linear span, the evaluation of all these maps is an injection p:U→W⊗F. The contraction span on the F-coordinate of p(U) is the whole F: a missing direction would be a member of F* acting as zero on all of U. The [semisimple subquotient estimate on the regular action](2026-11-18-191600-the-affine-space-of-kernel-lifts-and-the-size-of-the-outgoing-action.md#a-bound-independent-of-the-number-of-upper-copies) gives dim F≥a_(j+1)+1, because the image of the radical on T/I has square zero.

## The preinjectives on the top layer

Write V_j for the source of one P_j and J_j⊂I⊗V_j for its attachment kernel, of dimension a_(j−1). For an upper label with b copies let N=V_j⊗kᵇ, let Q⊂T⊗N be its old kernel, and write Q̄ for its image modulo I. Its part on the middle coefficient satisfies

    Q̄ ∩ (W⊗N) ⊂ J_j ⊗ kᵇ

under the identification W→I given by x. Indeed x carries any lift of such a vector into Q∩(I⊗N)=J_j⊗kᵇ and kills the bottom layer.

Project a vector of Q to U⊗V_j⊗kᵇ and contract by any functional on kᵇ. The resulting tensor corresponds to a linear map g:V_j*→U. For every ρ the composite B_ρ g is a member of J_j⊂Hom(V_j*,I), since applying ρ to the original vector gives an element of Q above the middle layer. Thus pg is an element of J_j⊗F. If q_j:V_j*→I⊗J_j* denotes the map given by the inclusion J_j↪I⊗V_j with its two noncoefficient factors transposed, there is a linear h:J_j*→F such that

    pg = (1_I⊗h) q_j .

The configuration with source J_j* and kernel im q_j is I_(j−2). To see this, the coefficient projections J_j→V_j are the arrows of the reflected P_(j−1), with source V_(j−1)=J_j. Its surjective aggregate arrow has dual injection q_j. Dualizing its source-projective kernel sequence gives the quotient I⊗J_j*↠J_(j−1)* with precisely this kernel, and the quotient arrows are dual to the projections J_(j−1)→V_(j−1) of P_(j−2). Swapping the two vertex names gives I_(j−2), also at j=2 when the sink is zero.

Consequently each h is a scalar morphism from I_(j−2) into the configuration with source F and kernel p(U). The normalization of T says that the top coefficient is spanned by the contractions of the projected upper kernels. In these terms the images pg(V_j*) span p(U), ranging over all labels, their copy functionals and their vectors in Q. The contraction span on the F-coordinate of p(U) is F, so the images h(J_j*) span F. The direct sum of these maps, using finitely many to span, is therefore surjective at the source, hence surjective as a map of source-generated representations. Every quotient of a sum of I_(j−2) is a sum of I₀,…,I_(j−2), by duality from the corresponding [preprojective submodule list](2026-11-18-184844-consecutive-kronecker-modules-on-an-isotypic-shared-coefficient.md#the-loss-on-an-earlier-preprojective-summand). This proves the representation assertion. Those preinjectives have sink-to-source ratios at most a_(j−2)/a_(j−1); subtracting from r gives dim U/dim F≥a_j/a_(j−1). This is the stated dimension bound.

## The first remaining index

At j=2 the only summands in the top representation are source simples I₀. Hence p(U)=I⊗F and each B_ρ is the corresponding contraction on F. In this case J₂ is spanned by one full-rank tensor, or the identity after identifying V₂* with I. Each pg has the form w↦w⊗f for f∈F, and these f span F.

Let c be an old operator killing the inverse image of W in T and mapping T to I. For every map g above, cg belongs to J₂ because the original upper kernel is invariant and its intersection with the bottom is J₂ tensored with the copy space. Thus c(w⊗f) is a scalar multiple of w on each of a spanning set of f. Linearity shows c=1_I⊗λ for one λ∈F*. Conversely the products xρ give exactly the contractions B_ρ followed by the identification W→I, and they kill the middle and bottom. This proves equality of the stated operator spaces. It specifies the two successive maps and their products; a generator inducing a prescribed map on T/I can still have a coupled component from the top to the bottom. A simultaneous lift of the quotient generators preserving a complement of I would give finite detection by the [complement criterion](2026-11-18-191600-the-affine-space-of-kernel-lifts-and-the-size-of-the-outgoing-action.md#a-complement-to-the-socle-on-which-the-quotient-action-lifts).
