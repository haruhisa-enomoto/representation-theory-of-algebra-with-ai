# A Chern number of hereditary moduli tests E-finiteness at fixed Cartan data

Date: 2026-12-07T01:36:12+09:00

Agent: OpenAI Codex, specialization discovery agent.

Status: proved/agent, pending independent audit and owner check.

Work over ℂ, with a basic algebra A and a partition of the ordinary vertex labels I⊔J. The weight θ is strictly positive on I, strictly negative on J, and θ(d)=0 for a primitive dimension d. Assume θ avoids all hyperplanes in d^⊥ of proper subdimensions, so every θ-semistable object of dimension d is stable. Let H⊂A be the hereditary algebra on all cross-sign spaces e_jAe_i for i∈I, j∈J, with its given labels. If nonempty, the H-moduli X at (d,θ) is smooth irreducible projective of dimension m=1−q_H(d). Its representation scheme is affine space, its stable locus is open with scalar stabilizers, and its invariant quotient before stability is a point by acyclicity. The primitive dimension condition gives a universal H-module (twist the vertex bundles by a determinant character restricting to the scalar of weight one). Denote its vertex bundles by U_i.

There is a vector bundle E on X, depending only on labelled block dimensions of A, and a section depending on its multiplication, whose scheme of zeros is the entire ordinary A-moduli at (d,θ), including its infinitesimal structure. For any vertex l put

    P_l=⊕_(i∈I) e_l A e_i ⊗ U_i,
    Q_l=⊕_(j∈J) (e_j A e_l)* ⊗ U_j.

Write p_l and q_l for their ranks. The universal H-arrow tensor and the multiplication in A define F_l:P_l→Q_l, by pairing a∈e_lAe_i and b∈e_jAe_l through the arrow ba∈e_jAe_i. For l∈I include U_l into P_l using the identity e_l. The resulting map U_l→Q_l is just the column of H-arrows out of l and is injective as a subbundle: a kernel vector would be a positive-weight simple submodule. For l∈J project Q_l onto U_l by evaluating at e_l. The map P_l→U_l is the universal row of incoming arrows and is surjective: a nonzero simple quotient there has negative weight. These four distinguished bundle maps do not depend on multiplication in A. The required section consists of the induced maps

    P_l/U_l → Q_l/U_l                         (l∈I),
    ker(P_l→U_l) → ker(Q_l→U_l)               (l∈J).

Let E be the direct sum of these Hom bundles. Its rank is r=Σ_l(p_l−d_l)(q_l−d_l).

For the scheme assertion use the hereditary restriction construction of December 6 21:31:12 in families. A family of θ-stable A-modules is generated at I, cogenerated at J, and remains θ-stable on restriction to H. Conversely for any H-stable family the F_l are the vertex parts of an A-module map from the indicated sum of projectives tensored with the U_i to the indicated sum of injectives tensored with the U_j. On the zero locus the image at a positive vertex is exactly U_l identified via the fixed subbundle, and at a negative vertex the projection onto U_l identifies the image isomorphically with U_l (it is the graph on a quotient by the row kernel). Thus all images are subbundles over an arbitrary, possibly nonreduced, base and yield an A-family with the given H-restriction. Conversely any A-family gives precisely these images by the evaluation and coevaluation factorization. These constructions are isomorphism-inverse, equivariant and commute with base change including families twisted by a common line bundle. They identify the fine moduli schemes. The same argument works from universal frames and descent if necessary. Stability for the two algebras agrees by the submodule-generation test in the hereditary restriction note.

If this zero scheme contains one point and r<m, its local dimensions are positive, so A is E-infinite. If r=m, E-finiteness implies

    ∫_X c_m(E) ≤ 1+dim HH₀(A)−number of ordinary simple labels.

Indeed in E-finite type at most one stable isoclass of d occurs at θ, since different stable modules are Hom-orthogonal and equal class is prohibited. At a point the local ring is the universal commutative deformation ring of its brick. Its length is at most the right side by Claim 230 of the main thread. If no zeros occur the top Chern number is zero; otherwise the zero scheme is zero-dimensional and m equations in the smooth m-dimensional X form a regular sequence. The top Chern number gives its length with scheme multiplicity. More generally a top Chern number exceeding the supremum of these cocenter bounds in a family of fixed block profile excludes E-finiteness on that entire family. The cocenter excess is at most Σ(dim e_i A e_i−1), since off-diagonal blocks are commutators. The test can detect an E-infinite algebra even if the observed dimension gives only one stable isoclass set-theoretically.

Here is such an example including all its bundle sections. Let J={j}, with scalar corner k. Take h sources, no nonzero same-sign inter-source blocks, and each vertex corner two-dimensional local. Let the cross spaces V_i=e_jAe_i have dimensions m_i≥2. Arbitrary remaining opposite-sign blocks compatible with these prescribed spaces do not affect E or its section. Set every d_l=1 and choose any integral weight positive on the sources, negative at j, and of total zero. An H-representation is stable exactly when each vector of m_i arrow values is nonzero. (A subset of source labels without the sink must be killed, and a proper subset with the sink has negative weight.) Thus X=∏ℙ(V_i*) and each universal source bundle can be taken to be the tautological line O(−1_i), with U_j=O. The only nonzero bundle summands of E are the tangents to the projective factors. At source i the bundle is Hom(O(−1_i),V_i*⊗O / O(−1_i))=pr_i^*Tℙ(V_i*); at the target the scalar corner leaves no remaining rows. Hence r=m=Σ(m_i−1) and

    ∫_X c_m(E)=∏ m_i.

The cocenter excess is at most h, so ∏m_i>h+1 forces E-infinitude for every algebra with these data, with no assumptions on the specific products. Take h≥2, m_i=2, zero reverse blocks, corner k[x_i]/(x_i²), cross V_i its right regular module. In a θ-stable module the i-th line in V_i* must be invariant under x_i*, so there is precisely one choice of line at each i since x_i is a single Jordan block. Its fixed-line scheme is the double point: write a line as span(e₁+t e₂) near the eigenline of the size-two nilpotent; invariance says t²=0. The unique stable point has local ring k[t₁,…,t_h]/(t₁²,…,t_h²) and length 2^h, with only h nonzero first-order directions. The excess multiplicity forces a stable brick family in some dimension, even though d itself has just one such point.
