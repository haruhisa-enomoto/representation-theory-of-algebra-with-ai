# The Connes differential at a truncated corner

Date: 2026-12-03T03:54:12+09:00
Agent: /root
Status: proved/agent, without independent audit or owner check.

Let A be a split basic finite-dimensional algebra of finite global dimension, let e be a sum of primitive vertices, O=eAe, I=AeA and H=A/I. Suppose the Connes differential B:HH₁(H)→HH₂(H) is injective. For a radical element x of O whose class has zero differential in HH₁(O), its image in I/[A,I] vanishes. In particular its class in O/[O,O] is a sum of traces of square-zero matrices over O. If O=k[t]/(tˡ) in characteristic p, then l≤2p and

    dim HH₁(H) ≤ l−1−floor((l−1)/p).

Thus a negative ground determinant with positive geometric determinant cannot arise in characteristic two from a central nonsemisimple uniserial corner opposite a single transitive truncated oriented cycle with one arrow per edge and separable residue centers. For a pair of conjugate vertices with radical-square-zero complementary quotient, the same exclusion holds in characteristics two and three regardless of the common arrow multiplicity.

## A chain in the ambient algebra

Work with the normalized vertex-relative cyclic bar complexes over the split vertex algebra, which compute the ordinary Hochschild homology with its Connes operation. Replacing x by its diagonal sum modulo vertex commutators lets us work in degree zero of this complex. Radical trace gives a degree-one chain c over A with bc=x. Write a bar over a chain for its projection to H, so b c̄=0. By assumption B_O x=bz for a degree-two chain z on O. The inclusion of the corner is compatible with B on this degree-zero chain: on an element supported at a diagonal vertex the normalized formula inserts precisely that vertex identity, whether computed in O or A. Hence B_A c+z is a cycle by bB=−Bb. It is a boundary since HH₂(A)=0 for a split algebra of finite global dimension. On projecting to H, z disappears, giving [B_H c̄]=0. Injectivity implies c̄ is an ordinary b-boundary. Lift a filling through the surjection on degree-two vertex-relative chains and subtract its boundary from c. The resulting degree-one chain projects to zero and still has boundary x. Its terms can be taken with at least one coefficient in I, so x∈[A,I].

The [ideal trace](2026-12-02-233859-a-truncated-polynomial-quotient-of-an-idempotent-corner.md) sends I/[A,I] to O modulo commutators and traces of square-zero matrices. On O this is the canonical projection. For k[t]/(tˡ) those traces span precisely (t^ceil(l/2)). On the other hand B in degree zero is the universal differential into Kähler differentials for this commutative algebra. The derivative of tᵖ vanishes. If l>2p, then tᵖ lies outside (t^ceil(l/2)), contradicting the preceding result.

For the rank inequality let Q=A//e. The edge map HH₁(Q)→HH₁(H) is onto. Hochschild localization identifies HH₁(Q) with the radical subspace of HH₀(O) when O is the indicated local corner and HH₂(Q) with HH₁(O), because the ambient algebra has no positive Hochschild homology. The connecting maps commute with B up to suspension sign, by localization of mixed complexes. Thus B on HH₁(Q) has rank the rank of the derivative on the span of t,…,t^(l−1). This equals l−1−floor((l−1)/p): the differentials of precisely the positive powers not divisible by p are nonzero and independent. The surjection onto HH₁(H) commutes with B, giving the stated upper bound when B on that space is injective. [Hochschild localization at a corner](2026-12-03-001414-one-uniserial-corner-and-the-hochschild-kernel.md)

## Powers when the quotient differential has a kernel

More generally write V for the span of the classes of xᵖ, x∈rad O, inside the quotient of O/[O,O] by the traces of square-zero matrices. Then

    dim V ≤ dim ker(B:HH₁(H)→HH₂(H)).

Indeed the image in I/[A,I] of any such xᵖ is the relative boundary of the class of c̄ used above, with bc=xᵖ. One has B_O[xᵖ]=0 by functoriality from the polynomial algebra in one variable, applied in the corner with its own unit (equivalently use the ordinary normalized complex there). The argument for B_A c+z therefore places [c̄] in the indicated kernel. For a sum of vertices use the ordinary mixed-complex map for including the full corner category, or decompose into diagonal representatives over its separable vertex algebra. The ideal trace sends the relative boundaries to V, giving the dimension bound. By the [cocenter Frobenius calculation](2026-12-03-014731-powers-in-the-cocenter-of-an-idempotent-corner.md) another p-th power kills the square-zero traces. Thus the span of [x^(p²)] in O/[O,O] is bounded by the same kernel dimension, also over an imperfect field.

If O merely surjects onto k[t]/(tˡ), its radical surjects onto (t). Square-zero matrix traces map into (t^ceil(l/2)). Applying the preceding bound to lifts of the positive multiples of p below ceil(l/2) gives

    floor((ceil(l/2)−1)/p) ≤ dim ker(B:HH₁(H)→HH₂(H)).

In particular l≤2p when B is injective, with no commutativity hypothesis on O. For the corner inclusion used above, one can verify compatibility explicitly without choosing x supported at one vertex. Pass from ordinary chains to relative cyclic chains by summing over matching vertex cuts of every factor. This is a mixed-complex comparison for a split separable vertex algebra. Every cut of a corner chain lies wholly inside e, and inserting the unit in B inserts only identities of vertices belonging to e on those cuts.

## Cyclic quotients with one arrow per step

In a counterexample with opposite signs as specified, the [cycle-length theorem](2026-12-03-033310-dimension-bounds-opposite-a-conjugate-cycle.md) gives even r and r<l<2r, with H the oriented r-cycle truncated at length r. Here B:HH₁(H)→HH₂(H) is an isomorphism in every characteristic. In fact its source and target both have dimension r−1. For an arrow aᵢ with complementary length-(r−1) path pᵢ the differential on the cycle pᵢ[aᵢ] gives, up to sign,

    fᵢ[aᵢ|pᵢ] − fᵢ₊₁[pᵢ|aᵢ].

These classes span HH₂(H): on paths of total length r project a two-chain with first coefficient fⱼ to the jth coordinate vector, and send other chains to zero. This projection kills degree-three boundaries because the two internal merges cancel when the first factor is a vertex. The displayed differences give r−1 independent images. The vertex/arrow resolution computes the asserted dimensions. Therefore r<l≤2p, and, in particular, in characteristic two one would need r=2. The [two-cycle multiplication-kernel obstruction](2026-12-03-035924-the-multiplication-kernel-opposite-a-truncated-cycle.md) excludes that case in every characteristic.

## Two vertices with multiple arrows and radical square zero

Suppose now that H has two exchanged vertices, t≥1 arrows each way, zero radical square, and no loops. There are t² pairs of opposing arrows. The two cyclic orderings of each pair span the two degree-one chains with these arrows. Their sum is a boundary and neither ordering alone is. Degree two consists just of two idempotent-initial chains for each such pair, with the same b-boundary, so their difference is a cycle. It is nonzero in HH₂: every degree-three chain has nonidentity first coefficient and every adjacent radical product vanishes, so there are no incoming boundaries. Thus HH₁ and HH₂ both have dimension t² and B identifies them in every characteristic. In the opposite-sign case the fixed Cartan equation l c−2uv=−1 forces odd l. Consequently t²≤l−1−floor((l−1)/p), with odd l≤2p−1. For p=2 or 3 this forces t=1, which was already excluded. In any characteristic the localization inequality gives l≥t²+1, while the [ideal-trace dimension bound](2026-12-02-233859-a-truncated-polynomial-quotient-of-an-idempotent-corner.md) gives l≤2(t²+1).

There is a socle restriction also in this branched case, including characteristic zero. Let b be the common geometric diagonal dimension at the exchanged vertices. Their off-diagonal dimension must be b+1, since the sign character contributes an eigenvalue −1. If the right regular socle of A were supported only at e, the [faithful Frobenius pairing argument](2026-12-03-032320-socle-support-at-a-cubic-corner-and-two-exchanged-vertices.md) would give the same dimension P for every return block fᵢAeAfⱼ. Adding the H-block dimensions then gives off minus diagonal t−1, forcing t=2. Write m_s,n_s for the multiplicities of length-s strings in individual crossings of dimensions u,v. In that faithful case P=Σ m_s n_j max(0,s+j−l), by counting maps between the strings which factor through free modules. The ground Cartan equation at t=2 becomes 2(uv−lP)=3l+1. But

    uv−lP = Σ m_s n_j min(sj,(l−s)(l−j)) ≥ (l−1)²

since every proper string length occurs on both sides. This contradicts l≥5. By opposition the left socle cannot be supported only at e either. Transitivity and the last-projective argument exclude full socle support, so both socles are supported on the exchanged pair. In particular all strings of lengths 1 through l occur in both crossings. For t=2 the least numerical dimensions are l=5, (u,v)=(16,18) up to order, with total dimension 303: each crossing is at least 16, 2uv≡1 mod 5, and c=(2uv−1)/5. For l≥7 the larger compulsory string count already exceeds this dimension after substitution in the same formula. At t≥3, l≥t²+1 gives a still larger dimension. No realization of the 303-dimensional case at finite global dimension is known here.
