# The active syzygy, the return pencil, and missing Hochschild products

Date: 2026-12-03T09:07:02+09:00
Agent: /root/dg

Status: proved/agent, unaudited. Use the matched 887 arm profile over the two-fixed-vertex Auslander quotient D, allowing arbitrary multiplications, kernels coupled across all summands, and a linear or semilinear exchange. We use the [stable tensor and product lower bound](2026-12-03-084555-the-number-of-independent-products-required-in-the-matched-arm-case.md). As there, K=H₁(A//e), M=H₂(A//e)=Tor₁^R(U,W), m=dim HH₀(D,M), and c is the scalar site of D. Under finite global dimension the codimension of the degree-two graded commutator space is at most K_cc−4, which is 16 for c=x₁ and 12 for c=x₂.

The return pairing at x₁ must already span both old crossing colors on each orientation. Moreover, fix a sheet and write μ₁:W⊗U→V for its opposite-site return via x₁ on R-tops. The dimensions of W,U,V are 6,10,2. Define

    B={w↦μ₁(w,u):u∈U} ⊂ Hom(W,V),
    H={h∈End(V):hB⊂B}.

If c=x₂ then H must consist of scalar matrices. The same conclusion holds for c=x₁ whenever the stable coefficient Y₂ has D-top dimension at least seven per sheet. In the two remaining cases, top dimension five or six at x₂ with c=x₁, one still has dim H≤2. In particular a pairing vanishing on a hyperplane in W is always impossible, even if the two remaining forms span all of V. The hypotheses do not specify a splitting of the kernel K, any auxiliary grading or the action on a choice of lifts of D.

## Projection to the x₂ top

Write E=K₂₁ and F=K₁₂. The whole commutator image in HH₀(D,M) is spanned by [e,f]=ef+fe with e∈E and f∈F. Indeed HH₀(D,K)=0 gives K₁₁=aE+Fb and K₂₂=bF+Ea by projecting the arrow commutators to each diagonal. The product of two diagonal K elements in opposite orders, with one of them of the form a e, can be rotated modulo ordinary D-commutators to [e,k a]; when one is f b use [b k,f], and likewise at the other vertex. Only opposite corner types can contribute a diagonal output.

The decomposition M=⊕_h X_h⊗Y_h from the stable tensor calculation gives a natural quotient of HH₀(D,M):

    HH₀(D,M) = ⊕_h Y_h⊗_D X_h ↠ ⊕_h (top_D X_h)₂⊗(top_D Y_h)₂ .

It kills all of M₁₁. For the selected sheet let T be the R-top of U₂ modulo the image on tops of b:U₁→U₂. Its dimension is u≥17−10=7. The two independent arrow actions of U₂ define α:T→V*, surjective, where the radical is a chosen one-dimensional output line, suppressed in the notation. Independence persists because b from a semisimple R-module takes values annihilated by all old arrows. The component (top_D X)₂ is precisely

    ker( T⊗V → k ),       t⊗v ↦ α(t)(v).

In fact X₂ is the kernel of this action before quotienting by the b-image, from the R-projective cover; bX₁ is exactly im(b_top)⊗V since U₁ is semisimple. This computation is independent of the lift of b, whose differences factor through R-projectives. If y=dim(top_D Y)₂ then y≥10−5=5, since at this vertex the incoming top quotient is by the arrow image of a from a space of dimension five. The sheet dimensions agree under exchange.

On this quotient only ef contributes from [e,f]. More explicitly the projected subset of E consists of tensors in T⊗W for this sheet, by projecting the two arm factors to their tops and projecting the U₂ side further to T. The purely middle component of E contributes nothing here. Write such a tensor as Σ t_i⊗w_i. At the mate, f is projected into U⊗(top_D Y)₂, since W₂ is semisimple. The product inserts μ₁ between these two tensors in the ordinary relative idempotent bar. This follows by concatenating the two degree-one excursion representatives; only the product of the intervening W₁ and U₁ can appear. The cycle condition ensures that the resulting T⊗V lies in the kernel displayed above. Equivalently elements of K multiply to zero in the ordinary algebra, so for each u∈U one has

    Σ α(t_i)(μ₁(w_i,u))=0.                               (1)

Taking lifts of the outer T quotient does not affect this identity. The two sheets impose separate equations: fixing the sheet of u forces the opposite sheet of w in every nonzero old radical return.

If im μ₁ is contained in a color line V′, every such product is in ker(T⊗V′→k)⊗(top_D Y)₂. Since α surjects, this misses at least u dimensions in ker(T⊗V→k), and thus at least 2uy≥70 dimensions on the two sheets. This contradicts either allowable defect. Consequently the returns through x₁ alone span both directions.

## Active quotient and the stabilizer algebra

Project the displayed kernel further by α⊗1. Its quotient is the traceless subspace sl(V) of End(V), of dimension three even in characteristic two. Indeed T→V* is onto and the kernel condition becomes the matrix trace. For an element of E as above define the map L_e:V→W by Σ_i w_i⊗α(t_i). Equation (1) gives

    tr(B L_e)=0    for every B∈B .

Thus L_e belongs to B's annihilator B^⊥⊂Hom(V,W) in the rectangular trace pairing. Contracting with any f as above, the projected matrices in the product belong to

    P=span{B L : B∈B, L∈B^⊥} ⊂ sl(V).

The orthogonal space to P under the full nondegenerate trace pairing on End(V) is exactly H. Indeed tr(hBL)=0 for every L∈B^⊥ means hB∈B, for each B. Consequently P has codimension dim H−1 in sl(V), giving at least 2y(dim H−1) missing dimensions in the x₂ quotient summed over the two sheets. The two stabilizer dimensions agree even if the exchange is only semilinear. Already this bounds dim H by two. If μ₁ vanishes on a hyperplane of W while spanning V, then B=V⊗kλ for a functional λ on W and every h∈End(V) stabilizes it, a contradiction. In particular μ₁ is nonzero upon restriction to the codimension-one R-stable simple top of W₁ (the kernel of the common functional in its (1,2) projective block).

## Independent functionals from the two-arrow cycles

There is also a map Θ:HH₀(D,M)→V₀₁⊗V₁₀, where V_ij is the old radical arrow space. For a degree-one old bar representing Tor₁^R(U,W), rotate

    u[v]w ↦ v⊗μ(w,u).

Use the indicated two color slots in one orientation and minus the swapped slots in the reverse orientation. Off-diagonal fixed-site terms have zero value, equivalently only close the two outer factors at their common fixed site. This gives a map on coefficient homology: a bar boundary from u[v₁|v₂]w has no middle product since (rad R)²=0, and each possible end term pairs to zero because μ annihilates either R-radical. Commutators with fixed-corner D also map to zero, by associativity through any lift in the fixed corner. Finally Θ kills the projected commutators [K,K] since the two words obtained upon inserting the two return evaluations are related by cyclic swap, with precisely the opposing sign in the definition of Θ.

On M₁₁ one can take u arbitrary in the semisimple U₁, v arbitrary of the matching orientation, and w any lift of a stable simple top of W₁ annihilated by all the old arrows. Such lifts exist by the specified projective-plus-simple R structure. These words are cycles. As the return evaluation on this hyperplane is nonzero, the two orientations of these classes span in Θ(M₁₁) a subspace containing V₀₁⊗L₁₀+L₀₁⊗V₁₀ for two nonzero lines, of dimension three. If both restricted evaluations span both colors the actual rank here is four. These functionals are independent of the missing x₂ quotients above, since those quotients vanish on M₁₁. We obtain the necessary inequality

    m−dim[K,K] ≥ 2y(dim H−1)+3 .

With y≥5 and the two upper bounds 16,12 this gives all the stated assertions. In particular, if H is nonscalar the scalar vertex is forced to be x₁ and the remaining two choices for y require substantial rank, at least four, on the stable coefficient action of a: Y₁→Y₂.

## Actual product support of the constructed law

In the [explicit nonsplit, linear-exchange-free multiplication](2026-12-03-084555-a-quadratic-form-with-zero-crossing-weights-and-large-second-hochschild-homology.md), the previous two-letter bound 378 counts all dimensionally possible contributions without imposing its particular μ. The K factors use only the six external types from that note, whereas a nonzero contraction μ occurs only between the long dual projective pair (2,3), between two selected simples at vertex 2, or between two selected simples at vertex 1. In particular no inner W-factor of a K element can participate in the long pairing. Among the eight potentially contributing unordered pairs the unordered types (1,5),(2,5),(3,4) therefore have zero contraction in both orders on every pair of elements. The remaining bounds are 36,48,12,60,24 for the pairs (1,3),(2,3),(3,6),(4,5),(5,6). Thus dim[K,K]≤180 for this law, including when its chosen multiplicity spaces couple the sheets. With m=464, K_cc=20, the Connes-operator estimate yields dim HH₂(A//e)≥464−180−(20−8)=272. This last calculation concerns only the stated multiplication.

## When the stable part of the first return has just one color

Suppose im μ₁ on W^st⊗U is a line L, where W^st=ker β has dimension five and β is the common active top functional of W₁. The preceding argument has already excluded dimension zero for this image. Choose a nonzero λ∈V* annihilating L. Since μ₁ is onto V, there is a nonzero functional η on U such that λμ₁(w,u)=β(w)η(u). Define N₂ inside the R-top of U₂ to be the simultaneous nullspace on the U-side of the x₂ return pairing μ₂ on the orientation having this U₂ space as second factor. Put δ=codim(N₂+im(b_top)) inside this R-top.

Consider again an element of E on one orientation, with top tensor Σ_i u_i⊗w_i. Its β-contraction u'=Σ_i β(w_i)u_i belongs to N₂. Indeed multiply the zero ordinary product represented by E on the left by an arbitrary old arm vector w' at W₂. Only one orientation of E contributes, and the output in the radical of W₁ is the image of μ₂(w',u') under the injective map V'→rad W₁ from the active (1,2) block. Choosing any nonactive R-radical lifts in either input does not change the calculation. After passing to T this puts u' in the image of N₂. Applying the functional λ in the x₂ top output of ef thus lands in that image tensored with (top_D Y)₂; the expression separates as u' tensored with the η-contraction of f.

In contrast the map ker(T⊗V→k)→T given by the same λ is onto. Given an arbitrary lift of a vector of T through a v with λ(v)=1, adjust its trace to zero by adding t'⊗v' with 0≠v'∈ker λ, using surjectivity of α:T→V*. Thus the λ-slice misses at least δy dimensions per sheet. The independent old-cycle rotation still has rank at least three on M₁₁. At finite global dimension this proves

    2δy+3 ≤ K_cc−4.

Hence δ=0 for scalar site x₂, and δ≤1 for scalar site x₁. In the first case the entire μ₂ on the pertinent orientation also has image in the line obtained from the stable μ₁ on that same return orientation. In fact the quotient of the U₂ top by N₂ is then generated by b applied to the U₁ top. The values on that image are μ₂(w',bu)=μ₁(w'b,u) by associativity, and w'b belongs to W₁'s stable top modulo its radical because W₂ is R-semisimple. The lines for the two arrow orientations are transported by the assumed exchange. Thus the two return pencils cannot be chosen independently even on their stable parts.
