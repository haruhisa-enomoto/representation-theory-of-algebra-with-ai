# The two-vertex mixed comparison has no first extensions and its whole linearized boundary has unit pivots

Date: 2026-12-08T17:48:18+09:00
Agent: OpenAI Codex, lead argument.
Status: proved/agent for the raw finite presentation, its ordinary mark maps and first extensions, and the stated linearized obstruction space. No independent or owner review.

Use the [one-variable test](2026-12-08-174818-one-mixed-substitution-recognizes-the-full-torus-character-law-and-the-universal-associative-weight-algebra.md) H(t³)=H(t)H(t²) on the cyclic storage marks of heights x,y≥0. The two-vertex presentation in that note has an invertible gate W:E⊕B→E⊕B, an invertible state identification U:B³→B³, and the intertwining equation for the delay by three and the cascade of delays by one and two. Choose the canonical integral permutation U at each height. Set s=x+y and P_j=k[t]_(≤j). On an ordered pair of these actual marks the entire linearized three-term presentation complex reduces to

    k → P_s → P_(3s),
    c ↦ c(t^x−t^y),        h ↦ h(t³)−t^x h(t²)−t^(2y)h(t).

In particular ordinary Hom is k on the diagonal and zero away from it. Ordinary Ext¹ vanishes on *all* pairs over every field. The linearized cokernel has dimension 2s on the diagonal and 2s+1 off the diagonal. It has a canonical integral monomial basis described below. The last dimension concerns the given equations and their raw derived presentation. A comparison to higher ordinary Ext of an underived quotient would require a resolution of all its syzygies.

To derive the reduction, at a pair of ordinary cyclic gates the variation of its feedthrough gives the constant term, variations of its input and output give the first powers, and variation of an internal state arrow gives the remaining powers. More precisely, with d_x,d_y the two nilpotent shifts, c the first state and b the last coefficient, the varied transfer is

    ṙ + t ḃ(1−td_x)⁻¹c_x + t b_y(1−td_y)⁻¹ċ
      + t² b_y(1−td_y)⁻¹ ḋ (1−td_x)⁻¹c_x.

Every monomial from 0 to s has a lift by one matrix entry: in the last term the two exponents before multiplying by t² independently run from 0 to y−1 and from 0 to x−1. If a state is empty the remaining input or output row covers all exponents 1,…,s on its own. A mixed state change B_x→B_y leaves the transfer fixed, and has zero infinitesimal action only if it annihilates c_x and commutes with the shifts, hence annihilates their spanning iterates. Counting dimensions shows these xy changes give exactly the kernel. The surjection and these kernel isomorphisms hold over ℤ as well: surjectivity has monomial lifts, and the map from the integral state changes to the resulting free kernel is an isomorphism modulo every prime and over ℚ. The remaining scalar change of port gives the first map in the display.

Both degree-three realizations in the comparison are cyclic gates of heights 3x and 3y after reordering their states. Varying the block U gives precisely the 9xy independent state changes for this larger pair. The same calculation identifies its quotient of equation matrices with P_(3s). The residual derivative on varying W is the displayed map by the product rule for transfer functions. This proves the reduction through elementary split summands. The first two cohomologies are the ordinary Hom and Ext¹: choose vector-space splittings of any short exact sequence of the two representations. Its off-diagonal gate blocks satisfy exactly the linearized equations, and changing those splittings gives the first coboundary. Invertibility of diagonal blocks ensures invertibility on the extension. Thus no higher resolution is needed for Ext¹.

For x>y the column at j is t^(3j)−t^(x+2j)−t^(2y+j). Discard the j=y column, which is identical to j=x. For j<y its first monomial has exponent 3j and coefficient 1. For j>y the first monomial has exponent 2y+j and coefficient −1. All these exponents are distinct. In increasing order they give unit pivots. A basis of the cokernel consists of the exponents 0,…,3s outside

    {3j: 0≤j<y} ∪ {2y+j: y<j≤s}.

For equality x=y=n keep the middle column j=n, with its single pivot −t^(3n). For x<y reverse polynomial coefficients, sending h to t^s h(t⁻¹) at the source and multiplying by t^(3s) after reversal at the target. This interchanges x and y, resulting in the reflected pivot set. The proof is integral and shows the kernel before dividing by the port is exactly the primitive root difference at distinct weights. It gives the extension and cokernel formulas, including heights zero, independently of the rational recognition theorem.

For x>y the basis consists even more concretely of t^(3j+1),t^(3j+2) for 0≤j<y, the single t^(3y), and every monomial from exponent 2y+s+1 to 3s. The first and last lists have sizes 2y and 2x. At equality the central monomial is absent. Reversing the polynomial gives the analogous statement on the other end. Thus on every ordered pair the unwanted directions have exactly the sizes of two copies of each of its two jet spaces, with one additional off-diagonal scalar. This is a basis on the marked pairs, and it leaves open whether one common set of finite chart maps realizes those corrections.

This smaller two-vertex presentation now supplies the ordinary weight marks and diagonal/off-diagonal first extensions on these marks. Its outstanding issue is precise: the additional 2(x+y) obstruction directions must be removed functorially over the whole diagram, and the successor needs a returning adjoint on the finite chart. The [established construction](2026-12-08-173624-a-terminating-integral-construction-of-the-unstabilized-single-sphere-successor-and-the-final-multiplication-table.md) supplies both for its own presentation. The present calculation identifies the specific boundary classes that a smaller construction would have to remove.
