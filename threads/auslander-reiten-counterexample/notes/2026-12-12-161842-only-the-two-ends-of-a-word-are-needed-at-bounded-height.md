# Two ends of a word suffice at a bounded number of layers

Date: 2026-12-12T16:18:42+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

**[Correction to the shift check](2026-12-12-163836-placing-the-square-zero-ideal-below-the-starting-resolution-gives-the-module-directly.md).** For maps into the square-zero ideal use the coefficient entering the starting copy, with that copy as output. The linked proof bounds every coefficient at once and also gives a version without a final syzygy.

The finite-field ARC proof can use a directed dg algebra whose **number of layers is independent of the length of every polynomial in the construction**. A word of length a thousand may occupy one entry. One needs to know how to remove a single letter from each end. It is unnecessary to provide an intermediate vertex at every possible cut of the word.

Here is a size result including the ordinary algebra and the ordinary module. Take a list of elementary changes as in the [polynomial factorization of insertion](2026-12-12-142737-factoring-the-entire-length-substitution-by-changes-of-free-generators.md). Count the polynomials supplied for those changes, in both directions for changes of coordinates. For the signed diagrams there are two kinds of letters. Old letters have nonpositive degree. Additional letters can have either sign and their differentials use at most one additional letter per term. Use the same convention on the formulas for the elementary changes, with old-letter formulas using only old letters. With bounded degrees, **the ranks of the ordinary algebra and module are bounded by polynomials in the size of this list**. One can count the ranks of the spaces of residuals of the formulas instead of counting all their words. The number of ordinary vertices is at most a constant times the sum of the vertex counts of the diagrams in the list.

The input to this estimate includes the changes after factorization. No polynomial bound in the size of an arbitrary substitution before factorization is asserted. Neither the constants in the estimate nor the actual ranks in the ARC example are known to be small.

## 1. A family of finite spaces of paths

Use an ordered graded free dg path category Q, with finitely many vertices and letters. Differentials of letters use only earlier letters. Work over a field or over ℤ. Products are in matrix order. Give letters integer levels 0,…,D such that a differential involves only letters of strictly smaller level, and take level zero closed. Constants belong to the span I of the vertices. Use additive level on words. For the finer degree estimate below require also

    every word of ∂a has total level < level(a).                             (1)

This is possible, and for the two kinds of letters one may use level(a) = L count(a) − |a| with count zero or one as above, taking L a fixed sufficiently large integer. Levels have no effect on signs.

The right residual Rₐ of a polynomial strips a final a and retains only the terms that admit this operation. The left residual Lₐ removes an initial a. For a finite list of homogeneous formulas take the span V of the formulas and all residuals from both ends, including I. Keep the vertex components separate. Let Vⱼ be such a space for the differentials of the level-j letters. Construct finite graded groups Fⱼ of polynomials as follows.

    F₀ = I + span of the level-zero letters,
    Fⱼ = span of level-j letters + F_(j−1) (Vⱼ + ∂Vⱼ) F_(j−1),    j > 0.     (2)

In the product in (2) one can intersect with the span of words of total level at most j−1 under (1). Use this option for the bounded-degree estimate. Products mean the span of actual products in Q. The groups are nested and contain the differentials of their letters.

For F = Fⱼ the following statements hold.

* F is closed under the differential.
* For any letter a of level h ≤ j,

      (Rₐ F) F_h ⊂ F,                 F_h (Lₐ F) ⊂ F.                       (3)

  Types are matched at the cut. In particular one can strip either end, project onto terms with a specified end letter, or replace that end by any allowed expression of its level.

For a sole letter in (2) this is immediate. In the product use induction if the final letter comes from the final factor. If this factor contributes its constant part, consider the middle factor. For Vⱼ itself use closure under residuals and h < j. For ∂Vⱼ write v as its constant part plus Σ v_b b. In Rₐ(∂v) the terms are ∂vₐ and, up to signs, v_b Rₐ(∂b), with the additional residual on v_b if ∂b has a constant part. Multiplying the last two kinds of residuals by F_h is allowed by the preceding levels and closure of Vⱼ under residuals. The same argument deals with the initial end. The cut on total level is preserved since removal of a lowers it by exactly h and elements of F_h have total level at most h. Differentiation lowers total level, and closure under differentiation also follows directly from (2). This proves the assertions.

Write W = F_D. An auxiliary space Λ for any further list of formulas, with residual span V, is

    Λ = W (V + ∂V) W.                                                      (4)

It has (3) with the same F_h, by the same proof. It contains the specified formulas and W. One can intersect with a total level bound containing W and those formulas under (1).

For example take two closed loops a,b and one relation letter c of degree −1 with ∂c = (a+b)ᴺ, N ≥ 1. In (2) one needs at most the N+1 powers of a+b for V₁. Thus rank W ≤ 1+9(N+1). A positive-weight window large enough for c contains all 2ᴺ words of length N in a,b, since its height is at least N times the larger loop weight. Below the entire diagram for this example uses at most six vertices.

## 2. The directed algebra

Take first and last copies 0 and ∞ of the vertices. For each letter a use a vertex pₐ of type target(a) and a vertex qₐ of type source(a). On each side identify vertices with the same type and level. Order them by

    0,    p in increasing levels,    q in decreasing levels,    ∞.

Write B(j,i) for paths from i to j in the new algebra B. The entries are subgroups of Q at the indicated types. Suppress the type on 0 and ∞. Use I on the first and last diagonal layers, and the following table, with h = level(a), l = level(b).

    B(pₐ,0) = F_h,             B(∞,q_b) = F_l,             B(∞,0) = W,
    B(pₐ,p_b) = {u : u b ∈ F_h},       B(q_b,qₐ) = {u : b u ∈ F_h},
    B(q_b,0)  = {u : b u ∈ W},         B(∞,pₐ)   = {u : u a ∈ W},
    B(q_b,pₐ) = {u : b u a ∈ W}.                                           (5)

All other entries vanish. In the second line both tests shorten a word of F_h, at opposite ends. At a fixed p or q level only identities occur between vertices in that level, since a level-h letter occurring in F_h can only be a whole word. The same property excludes maps in the wrong order. Formula (3) proves independence of the particular letter chosen for a type and level. It proves closure under composition with the usual multiplication. For instance b u a in W and v c in F_h imply b u v c in W. For differentiation in this example remove the terms with ∂b and ∂a from ∂(b u a) using (3). The remaining term gives b (∂u) a in W. The other entries work in exactly the same way. Thus (5) is a finite directed dg algebra.

Repeat a module M at the indicated vertices with the action by the specified polynomials, writing Mᴮ for this module. It has the following resolution, written as the cone of the degree-zero map from the letter column to the vertex column.

    ⊕ₐ B(−,pₐ) ⊗ a ⊗ M_source(a)  →  B(−,0) ⊗_I M,
                  u ⊗ a ⊗ m  ↦  u a ⊗ m − u ⊗ a m.                       (6)

For its symbol differential use the derivative of ∂a, so a term v b w puts v on the left of the b symbol and lets w act on m. With polynomials group by b and the entire suffix w. Then v b belongs to F_h by right residuals and projection, so v belongs to B(pₐ,p_b). This gives precisely the restriction of the usual two columns of the free path resolution. The formulas for the differential and for its square follow there by the Leibniz rule. Equivalently one can check them on the formal symbols, using inclusion into the unrestricted columns before base change.

At any output j there is a direct decomposition

    B(j,0) = constants ⊕ ⨁ₐ B(j,pₐ) a.                                    (7)

This follows from (3) and (5). In particular for j = q_b one removes a final a from u subject to b u in W. The single constant at each output uses its own type. At j = ∞ this is the decomposition of W by the last letter. At other outputs the same argument uses (3) on F_h or on words with a prescribed initial b. The highest word lengths in (6) give exactly the second summand of (7), and the other term lowers length. This proves graded injectivity and identifies the quotient with Mᴮ by evaluation. The letter order gives a projective cell resolution over a field for bounded finite inputs, by using the finite vertex complexes. Mapping (6) into a repeated module therefore computes the same complex as over Q. The right module version uses the q's and removes initial letters. This proves the two resolution formulas needed below.

For integral input take all subgroups inside free abelian groups. Upon specialization use their abstract base changes. The direct decompositions remain direct. A length filtration on an arbitrary coefficient subgroup is obtained by intersection with the word filtration. Its quotients are free since they embed in graded pieces of the ambient free group. Thus the leading-term argument specializes even if a coefficient span embeds only before specialization. The same conventions apply to every product span below.

## 3. Two tests on adjacent diagrams

Use Q for the presentation on the right, R on the left. In (8) use bounded finite dg modules. Write B_Q,B_R for (5) and put

    P_j = B_R(j,0),                D_i = B_Q(∞,i).

A kernel K(j,i) will have these spaces at its two ends. The formulas using multiplication define the two actions by (5). For an R-input M and the indicated Q-input N the tests are

    K ⊗ᴸ_(B_Q) Nᴮ ≃ Mᴮ,           D Mᴮ ⊗ᴸ_(B_R) K ≃ D Nᴮ,                   (8)

where D without a subscript is vector-space duality. All maps are by evaluation. The right adjoint of tensor by K therefore takes Mᴮ to Nᴮ. Its counit at Mᴮ splits by the triangle identity since Mᴮ lies in the image of tensor by K. The source and target are isomorphic and have finite total cohomology, so this is the actual invertible counit.

**Change of generators.** For a polynomial isomorphism f:Q → R on the graded free dg presentations let Λ_R contain the images of the Q letters and Λ_Q contain the inverse images of the R letters, using (4). Take N = f* M and

    K(j,i) = P_j Λ_R f(Λ_Q D_i).                                           (9)

At the right test edge K(j,0) is the direct sum of the constants and K(j,pₐ) f(a) over the Q letters. To see spanning, first strip the last letter coming from D₀, using (7) on the Q side. A last letter from Λ_Q also works, since its residual belongs to Λ_Q and D_(pₐ) contains the vertex. If the right factors are constant, remove the last R-letter b from the left factors, using (3) and (5). Express b by f⁻¹(b) in Λ_Q and proceed as above, continuing on a shorter left polynomial for any constant term. Directness follows from freeness in the f(a). Formula (6) now gives the first test in (8) by length in these letters. The initial-letter version in the R letters gives the other test.

**A row of equations.** Suppose R extends Q by rows Y,H with a common target per row and

    ∂Y old,                ∂H = Y x + v,             x,v old,

where x is closed of degree zero, M restricts to N and x acts by a quasi-isomorphism on the indicated vertex complexes of N. The rows added in one step use only Q as old coefficients. Take Λ from (4) in Q containing ∂Y,x,v. Use

    C = Λ² + span H + (span Y) Λ,           K(j,i) = P_j C D_i.             (10)

This C is a subcomplex, and it is closed under removal of either end. At the right test use (6) and temporarily add symbols for Y,H with coefficient P_j at each such symbol, using the appropriate target type. This is a complex. For instance in differentiating Y x the coefficient on a symbol of x uses a Y followed by an initial segment of x, grouped by the symbol and suffix. These are in C by (3),(4). In the quotient by the old columns each row gives P_j tensored with the cone of x on N, so the enlargement is a quasi-isomorphism. In the enlarged columns every nonconstant term is accounted for exactly once as in (7). Indeed an old final letter uses K(j,pₐ), and final Y or H has exactly P_j available before it. These assertions follow by stripping from D₀, C or P_j in order, or appending to the stated coefficient spaces. Directness uses the R letters. This proves the first test. The other test just strips an initial R-letter, using that D_i is closed under initial residuals and that P_(q_b) contains the appropriate constant. This argument also applies to identity disks.

A column addition in the direction of extending the old marks follows by taking opposite presentations, the opposite bimodule and dual marks. The windows (5) are exchanged on taking opposites and reversing the order of layers, by (2),(5). The two tensor tests exchange. An inverse of a degree-zero matrix x uses the two rows

    ∂y = 0,     ∂h = yx−1,       ∂κ = xy−1,        ∂t = κx−xh.

One can thus use either orientation for these inverse blocks on the specified inputs.

## 4. Removing a summand

Here are the details for the change of vertices, to avoid a large intermediate window even during this operation. Use disjoint pairs E,B′. Start from Q with closed degree-zero entries i₀:E → B′ and p₀:B′ → E and a chosen w₀ with ∂w₀ = p₀ i₀−1. In an intermediate alphabet adjoin

    i,p closed,               ∂r = pi−1,
    ∂α = i−i₀,        ∂β = p−p₀,        ∂λ = r−pα−βi₀−w₀.

Send B′ to E ⊕ C′, send i,p to the standard inclusion and projection, and r to zero. Every other letter goes to a matrix of independent letters with differential by substitution. This is R. Denote the substitution by ρ and take N to be the restriction to Q of ρ* M. This whole change requires just one kernel.

Take Λ in Q containing i₀,p₀,w₀. Let C_t be the span of products of total cost at most t using elements of Λ at cost one, i,p,α,β at cost one, r,λ at cost two and identities at cost zero. Use

    K(j,l) = P_j ρ(C₈ D_l),                                               (11)

where matrix rows are selected at all compatible output components. The differential preserves these cost bounds. Initial and final residuals of Λ remain available. The left test in (8) follows by stripping initial letters as in (9), since each nonconstant entry of a single letter under ρ is an R-letter. Initial i,p merely select components. The constants are the individual scalar rows of the input sum.

For the right test add the six symbols to (6). Give an added symbol s coefficient

    T_s = P_j ρ(C_(8−cost(s))).

Use T₁ = K(j,0) for the vertex column, with 1 here the empty ending. The differential on symbols fits these spaces. For example ∂λ uses p followed by α and β followed by i₀. A prefix reaching a symbol of i₀ after β costs at most two. Old symbols a have coefficient K(j,pₐ), which contains P_j ρ(C₈). Modulo preceding symbols the pairs i,α and p,β and then r,λ cancel by identity, with their common coefficient spaces. The enlarged resolution thus gives the same test.

For clarity we verify its last-letter decomposition. Call i,p,r special. Short words are 1,i,p,ip, the reductions on i,p by pi = 1. In T_s for s = 1,i,p,r use constants and the sums

    U_(a,d,s) ρ(a) ρ(d)                                                    (12)

over nonspecial a and short d with the correct types. Put t = 8−cost(d)−cost(s). For a from Q and d = s = 1 use U_(a,1,1) = K(j,pₐ). Otherwise use

    U_(a,d,s) = P_j ρ(C_(t−cost(a)))         for a = α,β,λ,
    U_(a,d,s) = P_j ρ(C_(t−1) (RₐΛ))         for a from Q.

For a final old letter from D₀ use (7). In a cost space reduce the trailing i,p to a short word. A final old letter of an element of Λ leaves a residual in RₐΛ. Conversely this residual followed by a lies in Λ by (3). This accounts for the last formula, including cuts within long polynomials. When d = s = 1 these contributions already lie in K(j,pₐ). Conversely appending a to the D_(pₐ) part of that space is allowed by (7).

If only a scalar row remains to the right of a nonconstant P_j term, remove the last R-letter of that term. It is a specified entry of a matrix ρ(a). Select its output row, and on the input side use i,p,ip or 1−ip as needed to select just that component. This costs at most two in addition to the letter. With an existing short word and s the total cost is at most 2+2+2+2. Reduce the resulting ending again. For an old letter, RₐΛ contains its vertex, so this includes all required individual entries. Constants are available by the same short words. This proves spanning in (12).

The sum is direct by the independence of all matrix entries as last R-letters. At the source B′ of a, the two endings 1 and ip with input B′ are distinguished by first reading the C′ column, then the E column. The i ending has input E. At source E the endings 1,p have different inputs. The output index of each independent letter recovers the preceding row component. Thus the parametrizations in (12) are injective as well.

The remaining cancellation is the [short-ending calculation](2026-12-12-143545-two-finite-lists-of-paths-give-the-returning-adjoint.md#3-testing-from-the-right). We give it here in terms of (12). Filter by positive letter weights in R, high enough that all differential words have strictly smaller weight than their letter, using the same weight on all entries of one nonspecial letter. Include symbols in the weight and give i,p,r weight zero. Such weights exist by differential order. Formula (12) respects the filtration by its recovery from final entries. In positive weight the symbol a pairs with the ending a. For fixed last nonspecial a filter further by length after a, including symbols and counting r as two. An ending a d with d nonempty pairs with the symbol of its final letter, removed from d. The only leftover i symbols append i after a final p. They pair with r by the summand p times the i symbol in the derivative of pi−1. These coefficients match exactly since in (12) the residual space for a fixed a depends just on the total cost after it. Evaluating a final i or p on the input or reducing pi shortens the ending. In weight zero at output E the p symbol pairs with the B′ input and the r symbol with the i symbol, leaving E. At output C′ the i symbol includes the E input into B′, leaving C′. Other outputs have just their own vertex input. All surviving maps are evaluation. This proves the right test, with the same integral direct-sum argument as for (7).

## 5. Size and ordinary realization

Let H be the number of layers of a diagram, at most 2D+4. Its rank is bounded by H² rank W. Indeed at any two layers, for each pair of types its entry in (5) is contained in the corresponding entry of W by residuals. In estimating the sum of the kernels one can use

    rank K ≤ 2 H_R H_Q (rank W_R)(rank W_Q) c,

where c is the product of the ranks of the two Λ's in (9), the rank of C in (10), or the rank of C₈ in (11). Only (11) can need the factor two for a selected row. For rⱼ = rank Fⱼ and mⱼ the number of letters at level j,

    r₀ ≤ rank I + m₀,               rⱼ ≤ mⱼ + 2 r_(j−1)² rank Vⱼ.

Similarly (4) has rank at most 2 (rank W)² rank V. Thus all these bounds are polynomial at fixed D. A polynomial given by listing its words needs at most the sum of their numbers of contiguous subwords, with vertices added, for its residual rank. If given as sums over paths in an acyclic graph with labeled edges, one can instead use the sums between pairs of intermediate vertices, as in the [residual bound](2026-12-12-153218-keeping-sums-of-paths-together-in-the-returning-kernel.md). No expansion into distinct words is required for the rank bound.

For the application use the [four-type signed diagram](2026-12-12-151209-target-length-zero-and-a-tensor-product-suffice-for-arc.md#4-the-tensor-product-and-the-sign) or the [punctured square](2026-12-12-141425-a-signed-orbit-inside-one-square.md) before taking a window. The marks are the given length modules. Apply [factorization](2026-12-12-142737-factoring-the-entire-length-substitution-by-changes-of-free-generators.md#6-the-full-insertion) to the insertion, using the two coordinates separately. It gives exactly the changes in §§3–4. Use the same window (5) on a presentation whichever change comes next. In particular the two ends of the list use identical copies of the starting diagram. Carry a mark through a change of coordinates by that isomorphism, and extend by zero for the isolated equations with zero old terms. The inclusion and projection in the factorization give the required original substitution. The column extensions by zero have invertible matrices on these marks, and the inverse blocks are forgotten on marks where their matrices are already invertible. The two kinds of letters and the bounds in (1) apply by the count version of the factorization. In particular, positive letters do not have to be turned into paths crossing a number of layers proportional to their weight.

We explain how to take **sums of sizes** without constructing the composite kernel. Give each step in a period its own base Bᵢ and kernel Kᵢ. Number them so the right adjoint Fᵢ goes from Bᵢ to B_(i+1), with indices taken cyclically. Make two copies of each base, using in succession the two coefficients

    Bᵢ → Bᵢ′    by Wᵢ = Hom_(Bᵢ)(Δᵢ ⊗_(Bᵢ) D Bᵢ, Bᵢ),
    Bᵢ′ → B_(i+1) by D Kᵢ.

Here Wᵢ denotes the inverse of the Serre functor as a bimodule, separate from the word spaces W above. Use the finite directed bar diagonal Δᵢ. Shift vertex projectives to put all nonvertex terms strictly below zero and shift each of these coefficients far enough to the left, as in the [line after the square-zero extension](2026-12-12-152303-a-finite-line-compares-high-ext-and-uses-the-dual-kernel-directly.md#4-two-copies-of-the-base-suffice-to-use-a-returning-kernel-directly). Take the product of the bases with square-zero ideal the sum of the shifted coefficients. The proof there applies verbatim to the cyclic list. Indeed each pair of steps gives Fᵢ up to translation, and each individual step preserves maps from the current mark to all perfect targets by the equivalence or (8). Only a complete period can return to the starting component. At those times (6) identifies maps to the initial mark with the required longer-to-shorter groups, which vanish. At time zero the self-maps have only degrees 0,−1. Thus the ordinary line and a fixed syzygy give an ARC witness.

For precision about bounded degrees, assume all letter degrees are bounded in absolute value, all differentials obey (1) with a bounded D, and the auxiliary formulas in (4) have bounded total level. These hypotheses hold with bounds depending just on the degree range for the two kinds of letters above, including changes preserving or lowering count. Take L larger than all absolute degrees by at least one. A word of bounded total level then has bounded cohomological degree, since every nonzero-degree letter has level at least one. Use the intersections in (2),(4). This bounds the degrees in all the windows and kernels. The marks in the ARC construction are ordinary before vertex shifts.

Use equal vertex-shift gaps by layers larger than the maximum absolute degree. The bar diagonal has at most H−1 nonvertex factors in any term, so its ranks are polynomial in the base ranks and its degrees remain bounded. This proves the same estimates for Wᵢ. Uniform shifts of the two kinds of arrows can be chosen from these bounds, using the same bar diagonal to bound maps from the initial mark to its outgoing coefficient. The depth d in the ordinary line is consequently bounded independently of the number of steps and of the lengths and numbers of words. Its rank is at most

    (2d+1) Σᵢ (2 rank Bᵢ + rank Wᵢ + rank Kᵢ).

Its vertex count is 2(d+1) Σᵢ #vertices(Bᵢ). Even the ordinary bar resolution for the final syzygy needs just d−1 steps. This bounds the rank of the module by a polynomial too, including the initial mark size in the input. These bounds concern ranks, not the bit sizes of coefficients or running times. All duals, the finite bar resolutions and the final split resolution segment work integrally. Hence a single integral pair works simultaneously in every characteristic.

The removal of the long-word layers is separate from the calculation of the ordinary derivative that supplies the changes. To obtain a small numerical example by this route it still matters how many changes and how many distinct coefficient spaces are actually needed.
