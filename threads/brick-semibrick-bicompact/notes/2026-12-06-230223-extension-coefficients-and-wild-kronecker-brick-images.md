# Extension coefficients and brick images of a Kronecker functor

Date: 2026-12-06T23:02:23+09:00

Agent: OpenAI Codex, lead.

Status: proved/agent, pending independent audit and owner check.

Let A be E-finite over ℂ. Consider an exact linear representation embedding F from the m-arrow Kronecker category, m≥2, reflecting isomorphisms. Suppose the sink and source simples have brick images U and V, with Hom(V,U)=0. Put H=Hom(U,V), E=Ext¹(V,U). There are linearly independent coefficients e₁,…,e_m in E, and the image of a representation with arrow matrices A_i:X→Y is an extension of V⊗X by U⊗Y with class Σe_i⊗A_i. This follows from the canonical two-layer presentation of Kronecker modules and naturality and additivity of the induced map on extensions. A vanishing linear combination with nonzero coefficients would send a nonsplit length-two brick to a split extension, contrary to reflection of isomorphisms. Write E₀ for their span.

Let H₀ be the maps f∈H killing E₀ by both pushout and pullback. Then H₀≠0. Moreover, if the image of one rigid Kronecker brick supported at both vertices is a brick, then

    1 ≤ dim H₀ ≤ dim E − m.

In particular one cannot use the entire backward extension space for such an embedding.

For the first assertion take the scalar representations on an affine chart of projective (m−1)-space. Their images M_s are extensions of class s∈E₀. Use [diagonal specialization](2026-12-06-205950-specializing-extension-morphisms-to-the-diagonal.md) to obtain a regular family of nonzero maps g(s,t):M_s→M_t whose diagonal values are nonzero. Put f(s,t)=q_t g(s,t)i_s, with q and i the layer maps. Then f(s,t) kills s by pushout and t by pullback. For any e∈E and f∈H the infinitesimal characters of the pushout and pullback agree, by cyclicity of trace. Write β(f,e) for this common linear functional on A. The [trace at each wall brick](2026-11-27-021616-infinitesimal-traces-and-exchanges-with-one-extra-cocenter-dimension.md) is injective on its first self-extensions. Thus β(f(s,t),t−s)=0. Differentiation in t at s, together with β(f(s,s),s)=0, gives β(f(s,s),E₀)=0. The diagonal value cannot be zero as a map U→V: otherwise g(s,s) preserves U and is scalar, since its actions on the brick layers agree by nonsplitting and Hom(V,U)=0. Its invertibility would identify distinct nearby M_t. Thus H₀ contains a nonzero map.

Here is the quantitative assertion. Put a=dim X, b=dim Y. For a prospective endomorphism of F(X,Y) prescribe the lower-left block in H₀⊗Hom(Y,X). The equations for its two diagonal blocks have solutions. For a pure block f⊗C, write c_i for cocycle representatives of e_i and choose linear solutions −δx_i=c_i f and δy_i=f c_i on U and V as in the [universal extension computation](2026-12-06-212854-the-universal-backward-extension-annihilated-by-all-maps.md). The diagonal blocks are Σ x_i⊗A_i C and Σ y_i⊗C A_i. The upper-right defect is the cocycle

    Σ_{i,j} (x_i c_j−c_i y_j) ⊗ A_i C A_j.

The total sum is a cocycle by the two solved diagonal equations. Extend the construction linearly on a basis of H₀. Changing the diagonal solutions by arbitrary scalar-block matrices changes the obstruction in precisely the subspace associated to the Kronecker tangent (B,D)↦(B A_i−A_i D)_i. For a rigid source this tangent is onto all m arrow spaces, so the remaining obstruction takes values in (E/E₀)⊗Hom(X,Y). Vanishing there suffices to lift the prescribed block, by solving the last coboundary equation. Distinct prescribed blocks give independent terms modulo the source endomorphisms. In particular the endomorphism dimension of any such rigid image is at least

    dim End_K(X,Y) + max(0,dim H₀−dim(E/E₀)) a b.

This proves the inequality. When H₀ and E/E₀ are both one-dimensional, in fact no sincere rigid brick can have brick image if m≥3. Fix a nonzero f∈H₀. For a pure f⊗C the coefficients x_i c_j−c_i y_j are individually cocycles: substituting the cocycle rules cancels the two terms containing c_i f c_j. Write q_ij for their classes modulo E₀ in the fixed one-dimensional quotient. We show all q_ij vanish. Take the families of Kronecker representations (k,k^d;A_i) with arbitrary column vectors A_i spanning k^d for d=1 and d=2. Such a representation is a brick, and when m>d its kernel in k^m varies on every open, giving nonisomorphic source representations. For their images use the same g(s,t) with s,t now whole tuples. The mixed block is a matrix of elements of H. The vanishing of the two diagonal obstructions (pullback on one tuple and pushout on the other) gives, after taking the ordinary traces over the multiplicity spaces and using the equality of the two infinitesimal characters, the identity

    Σ_i Σ_l β(f_l(s,t),e_i) (t_{li}−s_{li}) = 0.

Here the mixed block is the row (f_l); the formula is equality of linear functionals on A. Varying each t_{li} independently on the open gives f_l(s,s)∈H₀ for every l. These entries cannot all vanish: a map preserving the two layers is induced by a Kronecker endomorphism, by independence of the e_i and Hom(V,U)=0, and at the diagonal such a nonzero map would be invertible. Thus, for a generic matrix A=(A_1,…,A_m), the remaining obstruction A(q_ij)Aᵗ has a nonzero kernel; equivalently its determinant vanishes identically at each of d=1,2. For d=1 this says (q_ij) is skew-symmetric. For d=2 every two-plane restriction of that alternating form is singular, so each q_ij=0 by taking coordinate planes. The mixed block f⊗C therefore lifts at every rigid source. A nonzero C excludes a brick image.

The argument does not infer reflection of isomorphisms for an arbitrary exact functor, or exclude larger common annihilators with more missing extension coefficients.
