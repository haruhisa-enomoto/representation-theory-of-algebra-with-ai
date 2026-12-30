# Twisted divided powers are the cohomology of paths in the ARC gluing space

Date: 2026-12-16T15:01:51+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let q be an integer. Put B=ℂP^∞, L its universal line, and take the [space of the last extension](2026-12-16-145600-the-same-three-sphere-at-the-two-ends-of-the-integral-arc-construction.md#3-one-parameter-suffices-even-up-to-homotopy)

    P_q = B ∪ʰ_Z B,          Z=ℙ(L⊕L^q),             x,y:Z→B.

Here x is projection, y classifies the tautological line, and the same letters denote their degree-two Chern classes. The first summand gives a section σ on which x=y=id. It identifies the two maps B→P_q by a homotopy. With the resulting choice of B→P_q form

    E_q = B ×ʰ_{P_q} B,                 F_q = ∗ ×ʰ_{P_q} B.                 (1)

A point of E_q is a path with the two ends lifted to B. The paths compose. F_q has the starting lift fixed. We compute with coefficients R in any commutative ring.

* H*(E_q) is **the ring of twisted divided polynomials on the line** of Gros, Le Stum and Quirós. It has both endpoint maps and the divided-power coproduct given by composition of paths.
* H*(F_q) is the Gaussian divided-power ring Γ_q. In particular F₀≃B and F₁≃ΩS³. Indeed P₀ is contractible, and B→P₁ is the fibre inclusion for P₁→S³ in the [clutching description](2026-12-16-145600-the-same-three-sphere-at-the-two-ends-of-the-integral-arc-construction.md#3-one-parameter-suffices-even-up-to-homotopy).
* The normalized complex of the cohomology of the Čech nerve of B→P_q reduces **as an algebra** to the coordinate q-de Rham model of the extension. The algebra of finite-order distributions on the paths is the q-Weyl algebra. The ordered factorization map of the Milnor quotient is just pullback from the two endpoints after a change of basis.

The first calculation is integral, including q=−1. No division by a quantum integer will be needed in defining the cohomology classes.

## 1. A relative James construction

Think of Z as a space of letters, each going from x to y, with σ designated as the empty letter. Choose y so that yσ=id strictly, by the cofibration of the section. The bundle x is a fibration. Write

    W₀=B,                   W_n = Z ×_B ⋯ ×_B Z

for strings of n composable letters. Let D_n be the union of the n faces with a letter equal to the section. The space J of words is obtained from J₀=B by the pushouts

    J_n = J_{n−1} ∪_{D_n} W_n

where the attaching map deletes the empty letters. We claim that J models E_q with composition, and that its source fibre models F_q. The proof works for any such pointed graph of spaces with B,Z connected. For the source fibre one uses pullback at the initial vertex.

Here are details establishing the homotopy assertion. Use simplicial sets, for instance singular complexes of x,y,σ, taking the indicated unions levelwise. The unit inclusions and all finite unions of unit faces use monomorphisms, and the W_n compute homotopy pullbacks by the fibration condition on x. Each intersection of unit faces is another W_j. Hence the unions, the displayed pushouts and the increasing union giving J all compute homotopy colimits. Form the strict nerve N_a of a words category, with N₀=B, N₁=J and N_a the a-fold space of composable words. These strict pullbacks still compute homotopy pullbacks. Indeed strict pullback distributes over these colimits and preserves monomorphisms. On replacing every word by a finite string or an intersection of faces we have just a longer W_j. Homotopy pullback distributes over homotopy colimits in spaces, so the comparisons on strings give the assertion on words, also for restriction at the initial vertex.

Thus N is a Segal space, in the sense of the Segal equivalences using homotopy pullbacks. It is a groupoid object. For example the shear map (u,v)↦(u,vu) on pairs, with target the pairs having common source, is an equivalence over u. On homotopy fibres at an identity this follows from the unit property, and all u can be joined to an identity since J is connected. The other shear for common target works the same way. These two equivalences give invertibility, and the longer Segal conditions follow by successive composition and inversion.

Compute |N| by total length of letters. Its first stage is B with Z×[0,1] attached along x,y, collapsing each interval on the section to its vertex. This is equivalent to the double mapping cylinder P_q, by contracting the whole subcylinder on the section onto B. In length n≥2 attach

    W_n × Δⁿ     along     D_n × Δⁿ ∪ W_n × (d₀Δⁿ ∪ d_nΔⁿ).

Indeed the n+1 vertices are the cut positions between letters, including the two ends. A face retaining both ends records the successive chunks separated by its cuts, a factorization into nonempty words. Omitting an end loses a chunk, and a unit letter identifies two consecutive positions. This gives the attachment levelwise in the simplicial sets, including all degeneracies. The union of first and last faces is contractible for n≥2 and its inclusion in Δⁿ is a cofibration. Thus all these attachments are homotopy equivalences. This proves |N|≃P_q compatibly with the map from B and the single-letter paths.

Every groupoid object in spaces is the Čech nerve of the map from its objects to its realization, by [Lurie, Higher Topos Theory](https://arxiv.org/abs/math/0608040v4), local `references/items/arxiv/math-0608040v4/source/chap6sec1-definition.tex`, definition of effective groupoid and corollary `alleff`, lines 563–584 and 1083–1085. This proves the claim about J, the higher N_a, and the composition operation.

## 2. A basis made of changes in Chern class

Give degree two weight one. Write x_j for the class at position j and δ_j=x_j−x_{j−1}. The successive projective bundles give

    H*(W_n) = R[x₀,…,x_n] / ((x_j−x_{j−1})(x_j−q x_{j−1}) : 1≤j≤n).      (2)

Over R[x₀] a basis consists of the squarefree monomials δ_I=∏_{j∈I}δ_j. The same calculation applies to any face intersection by setting the corresponding δ_j to zero. These formulae work on the above simplicial models since all the strings are iterated homotopy pullbacks of the bundles.

Consequently H*(W_n,D_n) injects in H*(W_n) with image R[x₀]δ₁⋯δ_n. In detail, compute the union D_n by the finite alternating complex of face intersections. In each row of cohomology the summand for δ_I is the simplicial cochain complex of the simplex on the positions outside I, and is absent when I is full. Hence restriction to the union is surjective and the union is detected on its single faces. This proves the assertion by the exact sequence of the pair. Everything is in even degrees.

Induction on the length now gives a basis e₀,…,e_n over R[x₀] for H*(J_n), detected by W_n. It is

    e_i = Σ_{|I|=i} δ_I,                     e₀=1.                           (3)

Indeed the old elementary sums and these sums agree on D_n, hence lift by Mayer–Vietoris. The new relative class is e_n, and injectivity follows by inserting a unit to test the old stage and using relative injectivity on the new stage. Restriction maps are onto, and stabilize in each degree. Passing to J gives the same basis with i≥0, without completion in the graded ring. For F_q put x₀=0 throughout.

The argument also computes N_a. Bound the lengths of its a words separately. Increasing one length attaches a string with the prescribed block of letters, along the union of its unit faces and the identifications already made in the other blocks. Equivalently filter by total length, attaching all a-tuples of strings with that total along their unit faces. For each tuple the relative class is the product of all its changes, by the very same calculation in (2). The product of the classes (3) on the separate words restricts to just this class on the tuple of their lengths, and vanishes on the other tuples of the same total. Thus over R[x₀] a basis is the products e_{i₁}⋯e_{i_a} on the successive words. This is precisely the ordinary tensor product of a copies of H*(E_q) over R[x], using the target of the first path as source of the second and so on. Splitting the set I at the cut gives

    Δ(e_n) = Σ_{i+j=n} e_i ⊗ e_j.                                          (4)

This is pullback under concatenation. Pullback by the identity is e_i↦0 for i>0. In particular the entire groupoid structure on cohomology is defined over the integers. The inverse is given by path reversal exchanging endpoints, or recursively by applying inversion to the second factor of (4) and multiplying to get zero for n>0.

## 3. Product and operators

Write x=x₀, y=x_n on a string of length n. On the space of words y=x+e₁. From (2),

    x_n δ_I=q^|I| x δ_I + Σ_{j∉I} q^{|{h∈I : h>j}|} δ_{I∪{j}}.

Indeed move x_n backwards, multiplying by q at each selected letter and producing the additional summand when an unselected letter is crossed. Put [i]=1+q+⋯+q^(i−1), [0]=0, and use the usual Gaussian binomial polynomials. Summing gives

    (y−qⁱ x)e_i=[i+1] e_{i+1},        ∏_{0≤j<i}(y−qʲ x) = [i]! e_i.         (5)

In full, writing G(n,j) for the Gaussian binomial,

    e_m e_n = Σ_{i=0}^{min(m,n)}
       q^{i(i−1)/2} G(m+n−i,m) G(m,i) (q−1)^i x^i e_{m+n−i}.               (6)

This is the product of [Gros, Le Stum and Quirós, Twisted divided powers](https://arxiv.org/abs/1711.01907v1) with twisting coordinate (1−q)x. See also [Twisted differential operators and q-crystals](https://arxiv.org/abs/2004.14320v4), local `references/items/arxiv/2004.14320v4/source/Twisted_differential_operators_and_q-crystals.tex` lines 320–330 and 1238–1258 for the product and diagonal. We use their polynomial formulas only. Here is a way of verifying the identification at singular parameters. Take an indeterminate Q in (2). Its monomial basis still works over ℤ[Q] and gives injectivity into the extension to ℚ(Q). There (5) identifies e_i with the twisted factorial polynomial divided by [i]!, so the product rule for those polynomials gives (6). This proves the polynomial identity in (2) before specialization. Since strings detect the cohomology of J, (6) follows at every integer q and with every coefficient ring. The same proof gives the algebraic formulas with arbitrary q∈R, without asserting a space with noninteger weights.

Restricting to F_q gives e_m e_n=G(m+n,m)e_{m+n}. Restriction to J_n kills precisely the span of the e_i for i>n. Thus even the finite orders of the twisted divided polynomials have an interpretation by word length. At q=1 the ring on paths is R[x]⊗Γ₁, at q=0 simply R[x,y].

Take the source-linear duals of the finite orders, in increasing union. For distributions u,v on paths let uv evaluate v on the second factor of Δ and u on the first with that value inserted at its target. The coefficient extractors D_i dual to e_i satisfy D_i D_j=D_{i+j} by (4), and D₀ is the identity. Inserting x on the right of D_i amounts to multiplying by y before extracting, so D_i x=qⁱ x D_i+[i]D_{i−1} for i>0. Hence this algebra is

    R⟨x,D⟩/(D x−q x D−1),                    D=D₁.

Indeed the relations put all expressions in the free basis x^a D_i. The action on functions by applying D to the target pullback is D(xⁿ)=[n]x^(n−1), since induction using (5) gives

    yⁿ=Σ_i [i]! G(n,i) x^(n−i)e_i.                                                (7)

At a root of unity this representation on functions need not be faithful. The operator D^i is still the extractor D_i.

## 4. Descent gives the path differential

Take the cosimplicial rings H*(N_a). In their normalized cochain complex a basis over R[x] in column a consists of

    e_{i₁} ⊗ ⋯ ⊗ e_{i_a},                       all i_j≥1.

This follows by inserting an identity at each position separately. Use the alternating cofaces with d(f)=f(y)−f(x) in column zero. Filter decreasingly by the sum of the indices i_j, at fixed total weight including the exponent of x. In the associated graded, only the splittings into two positive indices from (4) occur. Indeed the first face replaces a coefficient f(x) by f(y) on the first path, with normalized difference given by (7). All these terms increase the sum. In sum l≥1 the splitting complex has one generator for each set of cuts between l consecutive marks, in column one plus the number of cuts. Its differential inserts a cut with the alternating sign. It is contractible for l≥2, by removal of a fixed cut when present with the corresponding sign. Only l=0,1 remain.

In fact quotient by all terms with sum at least two. This is a differential ideal for the Alexander–Whitney product. Multiplication by a coefficient on the ending side cannot decrease an index by (5), and positive columns multiply by adjoining their words. The filtration calculation proves that the quotient is a quasi-isomorphism, including in positive characteristic. Its differential is

    d(xⁿ)=[n] x^(n−1)e₁.

For the product taking the first factor on the first path, e₁·x=y e₁=q x e₁ modulo e₂. In the graded opposite product, as in the operator convention on the [ARC extension](2026-12-16-131903-the-integral-axes-and-the-cubic-path-fibration-have-a-common-q-de-rham-model.md), the quotient is literally

    Ω_q=R⟨t,c⟩/(tc−qct,c²),                t=x,  c=e₁,  dt=c,  dc=0.

Here total degree is internal degree plus column, giving degrees two and three. Thus the complex of the ARC extension also comes from the **cohomology rings of the paths and their composition**, by descent. The spectral sequence of |N| from these rings converges in the first quadrant. It collapses at its second page, since only columns zero and one remain. Internal degree is even, so there is no additive extension ambiguity or ambiguity of products (two classes in column one multiply to zero). The associative cochain comparison for P_q itself was proved [separately](2026-12-16-145600-the-same-three-sphere-at-the-two-ends-of-the-integral-arc-construction.md#2-the-algebra-and-the-marked-category). No formality of the cosimplicial diagram has been assumed.

## 5. Why a quantum integer becomes a factorial in the quotient

Map R[x]⊗R[y] to H*(E_q) by the two endpoints. In weight n use the monic changes of basis x^(n−i)∏_{j<i}(y−qʲx) in the source. By (5) the matrix is diagonal with entries [i]!, 0≤i≤n. Thus the [factorials in the Milnor quotient](2026-12-16-114512-the-noncommutative-plane-and-the-quantum-factorials-of-the-arc-extension.md#3-integral-diagonalization) are the indices of the endpoint polynomials in the paths.

There is a precise bimodule statement. Use the normalized parameter r=1,s=q of the [gluing](2026-12-16-145600-the-same-three-sphere-at-the-two-ends-of-the-integral-arc-construction.md). Write U for the noncommutative plane of the quotient killing the extension, with h=y−x,

    x h=q h x−h²,           x hⁱ=qⁱ hⁱ y−[i+1]h^(i+1).

Let ē_i denote the e_i pulled back by inversion of paths, expressed from the y end. Then

    U → H*(E_q),               hⁱ yʲ ↦ (−1)ⁱ ē_i yʲ

is a left R[x], right R[y] bimodule isomorphism preserving the marked unit. The left action is (5) with x,y exchanged and the indicated sign, and the two displayed bases are free. This compares the ordered map itself. The products are different. For example at q=0 the normalized plane has yx=y² and xy independent of y², while the path product is commutative.

There is a second explanation for the common underlying groups. Over a field, the [quotient calculation](2026-12-16-114307-exceptional-extensions-are-ordered-factorizations-in-the-milnor-quotient.md#2-proof) gives the two-sided bar of the endpoint algebras over RHom(C,C). In the topological description the maps to the endpoints are restrictions. Eilenberg–Moore identifies this derived tensor product with cochains of (1), since P_q is simply connected, the spaces have finite type and the fibre has degreewise finite free cohomology by §2. See [Franz](https://arxiv.org/abs/2311.16947v2), local TeX theorem `thm:em-ainf`, lines 1284–1308, replacing B→P_q by a fibration. The multiplicative structure coming from the path space uses commutative topology. The ordered product uses the directed category and identification of its endpoints. The explicit comparison above works before scalar extension to a field.

The **single** coefficient [n] comes from the linear term e₁ of descent. The factorial comes from multiplying successive changes along a path. Both tests of exceptionality therefore come from the same groupoid.
