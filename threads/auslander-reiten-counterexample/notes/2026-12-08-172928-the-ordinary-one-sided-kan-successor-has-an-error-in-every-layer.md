# A visible ordinary boundary in every layer of the polynomial torus window

Date: 2026-12-08T17:29:28+09:00
Agent: OpenAI Codex, elementary successor assignment.
Status: proved/agent with the range and extraction qualifications stated below. No independent or owner review.

The finite polynomial chart, weighted presentation and same-layer successor f are the ones exhibited in [integral torus-character law](2026-12-08-160830-the-torus-character-law-and-its-strict-successor-in-a-three-vertex-finite-presentation.md). The actual marks X_h are ordinary, their root is k, their bulk dimension is h and every correcting arrow acts by zero. Before the gate and link localizations, take any width n≥8 and any taller target N≥n, with the source placed in the first n+1 layers. At the B vertex in EVERY target layer 1≤l≤N, the kernel of the map H⁰(f_!f*X_h)→X_h has dimension at least

    (h+1)·5^(l−1)

for each h≥0 over every field. This is also an integral split free subgroup on integral marks. Only two of the five loops are needed for a dimension bound (h+1)·2^(l−1) which uses exclusively the correcting arrows. Thus the boundary in this graph is already visible on the ordinary coequalizer, independently of numerical Euler arguments.

Write W=(r,b;c,d). For V use the same letters supplied with a V subscript. The four entries of the state isomorphism U:B⊕C→C⊕B are indexed by target then source. The fresh E summand of f(B)=B⊕E at the input is seen by just the following degree-one parts of the source arrows out of B, where gate output identities may also occur as layer links. The raw outgoing list is

    b, d, w_B, O_W, r_V, c_V, I_V, H_V, U_CB, U_BB, D_+, D_-.

On the fresh E input their respective entries are 0 (possibly a link), 0, 0, possibly a link, g, 0, 0, g, 0, (c,r)^t, 0, 0. This follows directly from W′=FW, V′=(FV)⊕g, U′=U⊕W and from the linear formulas for the six steady names and the signals. In particular on a window with all links zero, the fresh E is killed by all these outgoing arrows if g,c,r vanish on its initial layer. The explicit source B list uses three arrows to E (b,w_B,O_W), six to B (d,r_V,H_V,U_BB,D_+,D_−) and three to C (c_V,I_V,U_CB).

Let V₀=(f*X_h)_B=B_h⊕E_h, free of rank h+1. Define a target window module Y with V₀ at E of layer 0, and at B of layer l≥1 a copy of V₀ for every word of length l−1 on five letters. Set all links to zero. Set Z_B from initial E to first B equal to the empty-word inclusion. At subsequent B layers take

    d, r_V, U_BB, D_+, D_−

as the five distinct word extensions. Set all remaining arrows to zero. This satisfies the degree-two steady equations because the named I,O,H entries all vanish and the terms with r,c,b alone multiply a link. In the comparison equations λ is zero because every entry of O_all vanishes. What remains of ΞS−T(Ξ+L) has word degree at most three. The whole comparison is homogenized to weight eight, hence every such term contains a zero link. The full specialization works as well, since g and the links are zero. This proves that Y is an ordinary dg window module. Setting its three structural loops to zero and using the other two as word extensions gives the promised signal-only version.

There is an ordinary source morphism f*X_h→f*Y which sends V₀ at the B vertex of the initial layer by the identity into the fresh E component of f(B), and is zero at every other vertex or layer. The displayed outgoing table shows that it respects every source letter and link; the source object has no previous layer. Induction gives a morphism f_!f*X_h→Y, also at the derived level. Let j_v be the length-zero coend generator in H⁰ of that induction at initial target E obtained from v∈V₀ and the projection f(B)→E. It is a cycle in the two-sided bar. For each word w of length l−1 in the five loops, w Z_B j_v evaluates to zero under the counit, because Z_B vanishes on X_h. Under the morphism to Y it is v in the distinct summand w. The words and a free basis of V₀ are consequently independent, with the indicated explicit retraction. This supplies the stated kernel at every layer, even if the source is cut off far below that layer.

There is a second detector at the root itself. Put k at E in all layers of Y, let H_W act as the identity between layers and take every other arrow and every link zero. The relation defining H_W has weight two, so its linear H_W multiplies a zero link. The other equations vanish. All source arrows out of the fresh E in f(B) still have zero action. Letting V₀ replace k, the same morphism detects (H_W^l−z^l)j_v for every v, where z is the layer link. Both terms act as the identity on the actual mark, so these classes all belong to the counit kernel. This gives a split copy of V₀ at the E vertex for every l≥1.

For a nonpositive dg category, ordinary H⁰ of derived left Kan on ordinary objects is ordinary left Kan on the H⁰ categories. One can see this directly from the nonpositive two-sided normalized bar: total degree zero has only length-zero degree-zero paths, and its boundaries are the internal degree-zero boundaries and the ordinary length-one tensor relations. The example therefore survives arbitrary negative-degree decorations or changes to the successor on their symbols which preserve these ordinary H⁰ categories, ordinary restriction and the displayed test. Breaking only the equivariance in negative degree, while retaining that same ordinary presentation, cannot remove this boundary.
