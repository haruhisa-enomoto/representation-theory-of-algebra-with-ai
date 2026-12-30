# Cutting words gives a finite adjoint pair for changing generators, inverting matrices and splitting vertices

Date: 2026-12-12T13:09:44+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

For a map of dg presentations the two finite tasks are restriction on repeated modules and the return by its actual adjoint. A single cutoff on all words can leave an unwanted kernel at every height. In the [Laurent example](2026-12-08-132946-kan-extension-pads-a-weighted-window-and-realizes-the-forward-substitution.md) the extremal negative exponent is isolated. **Use two cutoffs.** In the case of a change of generators a word belongs if it has an allowed prefix and suffix. For inversion allow a cut inside the last new relation, charging the part on its right to the suffix. The resulting bimodule has both required actions already at finite heights.

This gives explicit operations for the finite-field ARC problem. The result below needs no search for a finite approximation. It treats changes of weights, polynomial changes of generators, adjoining a generator with its defining equation, adjoining a homotopy inverse of a closed matrix of paths, and splitting a vertex with a specified retraction. The generator and its equation can have nonzero cohomological degrees.

## Windows and the two tests

Let Q be a dg category over k on finitely many vertices, graded free on finitely many homogeneous arrows in an order in which each differential uses only earlier ones. Use cohomological degrees. Give letters positive integer weights with each differential word of weight at most the weight of its letter. Write FₗQ for words of weight at most l, zero for l negative. For m at least the maximum letter weight the finite directed algebra Q[m] has the vertices of Q repeated in layers 0,…,m, with entries from layer j to layer j′ given by F_(j′−j)Q. The repeated module M[m] has M in every layer. The identity paths across layers act as identities.

For a dg functor f:Q → R on the same vertices we give an R[n]–Q[m] bimodule K. Write N for a proper left R-module and M = f* N for its restriction. The two required tests are

    K ⊗ᴸ_(Q[m]) M[m] ≃ N[n],          Dₖ N[n] ⊗ᴸ_(R[n]) K ≃ Dₖ M[m].     (1)

Here Dₖ is linear duality. The second test gives the action of the right adjoint by duality. K is perfect since it is finite on the directed product with the opposite order on the second coordinate. The two tests give actual adjoint return. Indeed the counit at N[n] is split epimorphic since the object lies in the essential image of the left adjoint. By (1) its source and target are isomorphic, hence finite total cohomology makes it an equivalence. The same argument gives the unit at M[m]. This works pointwise. All the identifications below also commute with independent outside actions.

Index an entry of K by i,l, with i the output layer in R[n] and m−l the input layer in Q[m]. Our entries are subcomplexes of R with exterior vertex types understood. Composition on the left is multiplication by R-words and on the right by the images of Q-words. Left multiplication by a word of weight p increases i by p, and right multiplication by one of weight q increases l by q. Empty paths also give the inclusions for any unused layer gap.

## The last-letter test

Here is the finite computation of the first tensor at output layer i. Before taking the cone there are two columns, with direct sums over vertices understood.

    ⊕_(letters a of Q) K_(i,m−w(a)) ⊗ₖ a ⊗ₖ M   →   K_(i,m) ⊗ₖ M,
                u ⊗ a ⊗ x  ↦  u f(a) ⊗ x − u ⊗ a x.                   (2)

An arrow symbol here has the degree of the letter. The left column has the differential induced by differentiating the words in da by the Leibniz rule. The displayed map has degree zero. If it is injective on graded spaces it suffices to take its actual quotient with the induced differential. The other tensor in (1) uses the first-letter version of (2) at i = n with l fixed.

For a proof, homogenize Q by a central link z of degree zero and weight one, replacing a by a z^w(a). Over the vertex polynomial ring in z this is again a graded free category. Its module M[z] has M in every nonnegative weight and identity links. The induced module from the vertices and the induced term on the free letter differentials give a two-term resolution by the formula in (2) before tensoring. Indeed on each weight the leading terms with a final letter are in bijection with nonempty words, and the other term removes one letter. This proves injectivity and identifies the quotient with M[z]. Restricting to weights 0,…,m gives a finite projective cell resolution on the window, allowing complexes of vector spaces as coefficients. The vertex generators start at zero and the letter generators at w(a), and the differential on a letter only uses earlier letters. Now tensor to get (2). This is the [weighted relative diagonal](2026-12-08-132946-kan-extension-pads-a-weighted-window-and-realizes-the-forward-substitution.md). Reversing the order of the layers gives the same argument on right modules.

## Polynomial changes of letters

Suppose f is an isomorphism of dg categories on the same vertices, given in both directions by finite polynomials in the arrows. The weights on the two presentations may be unrelated. Take m,n at least their respective maximal letter weights, and also take

    m ≥ max weight in f⁻¹(b) over R-letters b,
    n ≥ max weight in f(a) over Q-letters a.

Use the ordinary span of products

    K_(i,l) = (Fᵢ R) f(Fₗ Q)  ⊂ R.                                     (3)

No choices of cuts are included as extra basis elements. These spaces are subcomplexes and the two actions have the prescribed bounds.

At the right test edge l = m we have the direct sum of graded spaces

    K_(i,m) = vertices ⊕ ⨁_a K_(i,m−w(a)) f(a).

Directness follows because R is freely generated by the f(a) as a graded category. For spanning, take a product u f(v) in (3). If v is nonempty remove its last letter. If v is empty and u nonempty, expand just the last R-letter using f⁻¹. Each word of this expansion fits within m. Remove its last Q-letter, or continue on the shorter prefix in case of a constant term. These operations express the product in the displayed sum. They also show that decomposing in final letters can be iterated, or use the ordinary length in the free f(a)-alphabet. Therefore (2) is injective by its leading terms and its quotient is M at every i. The map to N is word evaluation, so the answer respects the left window action.

At the other edge i = n one has the first-letter version in the R-alphabet. If the prefix is empty expand just the first f(a), which fits by the hypothesis on n. The same argument proves the second test. In particular changing only weights or window lengths is free of an approximation problem. A common intermediate height suffices if one wishes to pass between two specified small windows.

## Adjoining a solution of a right matrix equation

Keep the weights on Q. Adjoin a row of new letters y and a row h of degree one less, with

    dy in Q,           dh = y A + v,             v in Q.                 (4)

Here A is a closed degree-zero matrix over Q with entries of weight at most b. Use matching vertex types, with all target vertices in a row the same, and assume d² = 0. Allow equal numbers or different numbers of source summands in the two rows. On the module under consideration require A acting on the corresponding sums of vertex complexes to be a quasi-isomorphism. Take w(y) = c > 0 sufficiently large for dy and v and w(h) = c+b. Take m at least b and all Q-letter weights, n at least all R-letter weights. One may process several rows independently.

Give a word u in R a second number p(u). If u has no new letter put p(u) = 0. Otherwise write u = u₀ a v₀ where a is its last new letter and v₀ is a Q-word. Set

    p(u) = w(u₀) + c        for either a = yⱼ or a = hⱼ.

Thus the extra b units of weight of the final h are counted in total weight but omitted from this number. Define the bimodule by the word basis

    K_(i,l) = span{ u : w(u) ≤ i+l and p(u) ≤ i }.                      (5)

It is stable under both actions with the required layer increases. In a differential, changing an earlier letter cannot raise the weight of the prefix. Replacing the final h by y A preserves the bound p, and deleting the final new letter only shortens the required prefix. Thus (5) is a dg bimodule.

At i = n every nonempty word admits removal of its first letter b₀ with remainder in K_(n−w(b₀),l). If the remainder still has a new letter, p has decreased by w(b₀). Otherwise p is zero. Total weight has decreased by w(b₀) in either case. Prepending the letter gives the reverse inclusion. This proves the left test as above.

At l = m all terminal Q-letters can be removed in (2). They give independent leading terms since the categories are graded free. Hence the quotient has the following graded terms at i.

    M,       u₀ yⱼ ⊗ M,       u₀ hⱼ ⊗ M,          w(u₀) ≤ i−c.

Take the appropriate source part of M in each term. Both rows occur for exactly the same prefixes because m ≥ b. The empty term M is a subcomplex. Filter by the number of new letters. On the positive successive quotients the last y,h pair contributes the cone, up to shifts and signs, of A on M, tensored with the complex of admissible prefixes of the given new-letter count. Indeed differentiating the prefix retains its differential modulo lower counts, the old parts of dy and dh lower the count, and y A acts on M by (2). These quotients are acyclic over a field. The finite filtration gives a quasi-isomorphism from the empty term. Evaluation on N is its inverse and respects the left action. This proves (1).

## Matrix inversion and both directions of travel

Let x be a closed degree-zero matrix over Q, a map from a sum of vertices U to a sum V. Use the following free dg model for adjoining an inverse with homotopies.

    dy = 0,      dh = yx − 1_U,       dκ = xy − 1_V,       dt = κx − xh.

Here y has degree zero, h,κ have degree −1 and t has degree −2. On the new modules x is a homotopy equivalence. Apply (4) first to y,h and then to κ,t, with A = x in both steps. In the second step dκ and the extra term −xh are already in the preceding category. If the maximum path weight of x is b, one can use weights 1,1+b,1+b,1+2b respectively. Indeed the formulas give the required bounds directly. This is the free presentation obtained by contracting the cone of x. On ordinary modules it uses the ordinary inverse and zero on negative letters. In particular we have explicit finite adjoints on these marks during the inversion step.

The two adjoints in (1) realize the restriction as the right adjoint. To realize the inverse change of marks as the right adjoint, apply the construction to the opposite presentations and dual marks, then use k-duality to reverse adjunction. This gives a pair of perfect kernels because the windows are finite directed. For inversion the opposite presentation has the same form, interchanging h and κ and changing the sign of the last generator. For an added letter with its definition, A = 1 in (4), the opposite presentation again has that form up to signs. Polynomial isomorphisms already work in either direction. For a general one-sided matrix equation, (4) gives just the direction proved there unless one supplies the corresponding opposite calculation.

One can compose any finite list of these changes with their allowed directions. Identify different intermediate windows by (3). Both equations in (1) are preserved by composing the left adjoints and the right adjoints in reverse order. In particular each such list gives a finite bimodule by finite tensors and finite directed bar resolutions. The weight bounds and the word bases or spans (3),(5) specify it without a compact-approximation parameter.

These calculations also explain the Laurent boundary. In (5) the prefix ending in y has a partner ending in h even at the maximal allowed prefix. The term yx then eliminates the pair because x acts invertibly on the marked input. Giving the entire weight of h to the prefix would omit precisely this partner.

## Splitting a vertex into two summands

Here the functor is allowed to send a vertex to a direct sum. In the old free presentation Q distinguish vertices E,B and keep the letters

    i:E → B,       p:B → E,       η:E → E,     dη = pi − 1_E,

of degrees 0,0,−1 respectively, with i,p closed. Fix weights a,b,a+b. Any other letters x are added freely in differential order after these. Write c for the maximum of the other letter weights, allowing c = 0. Other vertices are allowed.

Form R with vertices E,C in place of E,B and the same unaffected vertices. Take f(B) = E ⊕ C, f(E) = E, with the standard inclusion and projection for i,p and f(η) = 0. For each x give f(x) a free letter in every entry with respect to these direct sums. Use the differential matrix f(dx). This specifies a dg functor to the additive hull since f(dη) = 0 and the remaining differentials use earlier letters. Choose admissible weights on R, for example each new entry can retain the weight of x.

Use (3) with m ≥ c+2(a+b) and n at least the maximum R-letter weight. More precisely at output vertex r and input vertex v take the span of products of rows in Fᵢ R(f(w),r) with f of words in Fₗ Q(v,w), over all vertices w. Each component of a row can be chosen independently. This explicit bimodule satisfies both tests (1).

For the left test the first-letter argument applies. At the end of the prefix, read past any i,p until the first x in the suffix. They only select or project rows, and each nonzero entry of f(x) is one R-letter. Removing it leaves an allowed row. This proves the first-letter decomposition at output layer n, with constant rows for the empty terms.

For the other test fix the output vertex and layer. Use i,p as letter names in this argument and denote the available right budget by l. Write Kₗ(v) for the space of rows at v. Write u = a+b here for the sum of the two weights. In the algebra on the two special vertices modulo pi = 1, the words ending at E (that is, mapping into E) have basis 1_E,p, and those mapping into B have basis 1_B,i,ip. At other vertices take just the identity. Call these the short words. Reducing pi lowers weight, and their images are independent within each morphism space. There are no η terms in the image.

For l ≥ c+u, besides the constant rows, there is a **direct** decomposition of Kₗ(v) into the following pieces, one for each x and short word d with source v and target the source of x.

    K_(l−w(x)−w(d))(target x) f(x) f(d).                                (6)

All rows here still use the same output vertex and layer. For spanning, a product with an x in its suffix is treated by taking the rightmost x and reducing the remaining short word. For a product with only short words in the suffix and a nonempty prefix, remove the last scalar R-letter of the prefix. Its particular entry in f(x) can be selected by the preceding row on the left and by a short word or a difference of short words on the right. In particular the projections at B are ip and 1_B−ip. The chosen suffix x d fits by l ≥ c+u. The shortened prefix fits the original left bound. For directness use independence of the last R-letter, including its block indices. For a fixed x each component of the row at its target is detected separately by the corresponding block index. For the source block B the three short words select the full row, its E entry and its E entry extended by zero. The last two have different input types. At input B independence of the full row and the E projection follows by looking first at the C entry. The two short words at E have different input types as well. This proves directness and injectivity of the parametrization of each piece.

Compute (2) using the **free** old presentation, including the η slot. Filter first by the counts of the x letters, compared lexicographically from the last added to the first. Count the symbol in the letter column too. Matrix entries of f(x) count as x. The subspaces used in (6) respect these counts. Differential words in dx lower the count vector, as do the input-action terms for the x slots. A finite filtration suffices since the two cutoffs bound all word lengths. On each positive part group the differential by the last x. In the vertex, i,p and η terms apply (6), which is available since l ≥ m−u ≥ c+u there. For a fixed x all the resulting slots cancel as follows.

* A vertex row ending in x d with d nonempty pairs with the symbol of the last letter of d, after removing that letter. The coefficient spaces agree, since the removed weight is now charged to the symbol. The vertex row ending in x alone pairs with the x symbol.
* Remaining i,p slots are exactly the ones appending i to a word ending in p, producing the forbidden pi. They pair with the η slot by differentiation of pi−1. Its term with the p on the coefficient side has coefficient one up to sign. The budgets agree by w(η) = u.

To see these pairs as diagonal blocks, filter the short endings by their length including the symbol, counting η as two. An action on the input removes a letter, and reducing pi removes two. In the η derivative, the term with i acting on the input has shorter length. The surviving maps on this associated graded are precisely the indicated pairs, tensored with the vertex complexes. Thus all positive parts are acyclic.

In the constant part the rows at each output type test just the special letters. At E the p slot pairs with the B input and the η slot with the i slot, leaving the E input. At C there is just the inclusion of the E input into the B input from the i slot, leaving the C summand. At other vertices there is the unmodified vertex term. All these computations are induced by evaluation. This proves the right test. Applying the result to the opposite presentation interchanges inclusion and projection and gives the other direction of travel.

## Scope for the ARC construction

The matrix inverse operations needed for the gate and the deletion tests of the [finite-field construction](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md) have this form on the repeated modules in free presentations. For example an entry of an inverse matrix can be used as a new weight-one letter with its two homotopies and their compatibility. Linearization by adjoining named subwords uses A = 1. The argument also gives a finite way to pass between different weight choices on a fixed presentation. A further use is available for a triangular extension whose new letters and differentials are already in the form (4).

For the change of vertex list in the length shift, the split calculation explains how to remove a freely presented inclusion, retraction and relation. It still takes work to obtain precisely this presentation from the given comparison equations. This note does not supply a factorization of that entire shift, with the signed crossing, into the stated changes. The [four-stage construction](2026-12-12-124941-four-finite-stages-and-a-fixed-matrix-give-the-returning-adjoint.md) applies more generally and leaves its stage depths uncontrolled. The explicit word cut handles the indicated changes of presentation within this problem.
