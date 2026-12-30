# A finite adjoint pair from a substitution and its ordinary derivative

Date: 2026-12-12T13:22:03+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

We give a finite construction for the main lifting problem in the [direct field proof](2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md). The input consists of path formulas, ordinary inverse identities and a matrix contraction over ordinary rings. **There is no stage depth to find.** In particular there is no need to compute a quasi-inverse of a dg functor in advance, lift a map out of a localization, or decide whether a matrix is a product of elementary matrices.

The idea is to arrange that forgetting the extra letters is a retraction. The kernel is free as a graded bimodule on the last extra letter. Cut its words at the two ends independently. A contraction on the letters then gives a map between two specified finite spaces of words. The [two-arrow matrix](2026-12-12-124941-four-finite-stages-and-a-fixed-matrix-give-the-returning-adjoint.md) turns this one map into an ambient adjoint pair. We include the reduced version of that matrix for the present setting.

## Statement

Work over a field. A presentation is a finite set of vertices and a graded free path category on finitely many letters in nonpositive cohomological degrees. Each differential is a polynomial in earlier letters. Give the letters positive integer weights large enough that the differential does not increase weight. Write Fᵢ for the span of words of weight at most i. A window Q[m] has layers 0,…,m and entries F_(j′−j)Q from layer j to layer j′. Its repeated modules X[m] use the original action in all layers. We take heights at least the respective maximum letter weights. The [word calculation](2026-12-12-130944-cutting-words-gives-finite-adjoints-for-changing-generators-and-splitting-vertices.md) gives the two-term tensor tests and changes between different windows.

Let f:Q → S preserve the vertices and induce an isomorphism on H⁰. The **ordinary derivative complex** of Q is the following complex of free vertex-pair bimodules over H⁰Q. Use a symbol [a] of degree |a| for every letter. Take as differential the formal differential of da, replacing one letter at a time by its symbol and evaluating both remaining sides in H⁰Q. The universal derivation has degree zero. Use f to identify the two ordinary rings. There is a map of these complexes by the derivative of f. Suppose its cone admits a contraction. Equivalently use the diagonal resolutions with vertex terms and with the letter symbols shifted by [1], since f is the identity on vertex terms. We discuss a change of vertex list below.

**Theorem.** Write W for the path algebra of two arrows ℓ,z from 0 to 1 in degrees 0,2 and Z for its module (k,k,1,0). There is a finite perfect kernel with tensor functor G from Q[m] ⊗ W to S[n] ⊗ W and right adjoint F such that on every S-module Y of finite total cohomology,

    F(Y[n] ⊠ Z) ≃ (f*Y)[m] ⊠ Z,           G((f*Y)[m] ⊠ Z) ≃ Y[n] ⊠ Z.    (1)

Both adjunction maps here are invertible. One may also realize transport in the other direction as the right adjoint by using the construction on opposite presentations and applying linear duality. Here Wᵒᵖ with the dual mark identifies with W and Z by exchanging the two vertices. The same auxiliary factor suffices throughout a finite list of substitutions, by composition. The windows and their products with W are finite directed dg algebras. The kernels are finite complexes of bimodules.

For explicit computation supply the H⁰ inverse on generators and expressions for the ordinary identities used, including the contraction identities, modulo the defining relations. A term in the ideal of the degree-zero relations gives a primitive by replacing the indicated relation by its degree −1 letter. These are the only lifts of identities that will be needed. All other formulas use bounded sums, paths, subspaces described by words, and finite cones. This criterion is useful even when a small bound on the dimension of the resulting algebra is unavailable.

## A relative presentation and a retraction

First replace S by the cylinder R over Q. Keep independent copies of Q and S and add a letter s a of degree |a|−1 for each Q-letter a, with

    d(s a) = f(a) − a − s(da),        s(uv) = s(u)v + (−1)^|u| f(u)s(v).

The derivation formula gives ds + sd = f − id on the Q copy, with the two maps into R understood. It proves d² = 0 inductively. From S this is a sequence of additions of letters a with defining equations given by the s a. Projection π to S, sending a to f(a) and s a to zero, is a quasi-isomorphism. Indeed in each step one can replace a by d(s a) as a free generator, and the attached pairs are then contractible on words containing a new letter. Both directions on repeated modules are covered by the defining-pair and polynomial changes in the word calculation. The inclusion Q → R is an isomorphism on H⁰. Its relative derivative, using just the letters outside Q, is exactly the cone in the hypothesis. In fact the s a differential gives the derivative of f(a) and the negative of the suspended old differential. The vertex terms can be omitted here.

More generally suppose R is any free extension of Q, inducing an isomorphism on H⁰, with a contraction h₀ of the relative ordinary derivative. Write yⱼ for its new letters, and group them by degree −j, with an index for each such letter understood. Write Dⱼ for the relative derivative from group j to group j−1. Thus D h₀ + h₀ D = 1. We construct a dg retraction g:R → Q fixing Q.

Start with any graded map g on the free letters lifting the inverse on H⁰, sending new negative letters to zero. Its error e = d g − g d is a degree-one derivation along g, zero on Q, with de + ed = 0. For degree −1 letters the errors are boundaries by the H⁰ inverse. Change g there to kill them. Suppose now j ≥ 2 and the errors vanish strictly above degree −j.

* On yⱼ the errors are cycles in Q of degree 1−j. Their classes give a bimodule map Eⱼ from group j to H^(1−j)Q. The identity on errors applied to y_(j+1) gives Eⱼ D_(j+1) = 0. Indeed in d y_(j+1) a contribution has a single erroneous letter of degree −j, with only degree-zero coefficients.
* Therefore Eⱼ = Eⱼ h₀ Dⱼ. Add to g on y_(j−1) cycle representatives of Eⱼ h₀, using the actual errors on yⱼ with degree-zero coefficient lifts. This preserves the previous identities. In d yⱼ a letter of degree 1−j can occur only once in each contributing word and then with degree-zero coefficients. The change subtracts exactly Eⱼ h₀ Dⱼ from the error classes.
* Kill the remaining errors by changing g on yⱼ by primitives with the opposite sign. These primitives are explicit. Before the change the row of actual errors on yⱼ times the lifted D_(j+1), with coefficients evaluated by g, equals −d e(y_(j+1)). Apply the lifted h₀ to this formula. The discrepancy between the resulting expression and the remaining error consists of the contraction identity modulo degree-zero relations acting on the old cycles. Use the supplied relation expressions on either side, with the Leibniz sign for a right coefficient. No test for a boundary in negative cohomology is involved.

Induction stops at the largest j. If there are no new letters of a given degree, use zero groups there. This constructs g. Replace each new letter by y − g(y). The change is polynomial with polynomial inverse. In these new coordinates g kills each new letter and every term of its differential contains at least one new letter, after collecting terms. The relative derivative over the ordinary ring is unchanged, since the subtracted expression is in Q. Choose weights in these coordinates.

## The last new letter

Let I be the kernel of g, viewed as an R–Q bimodule. Every word in I has a unique expression

    u y v,           u a word of R,     y a new letter,     v a word of Q.

Thus I is freely generated as a graded R–Q bimodule by the new letters. Its differential matrix uses the same rule on dy, taking the **last** new letter. Reduced to H⁰R and H⁰Q this is D. Indeed any term containing another new letter has a vanishing coefficient there. At the ordinary level the new letters vanish since g induces the inverse isomorphism.

Here and below we use the following elementary lifting of a contraction. In a finite complex of free graded vertex-pair generators of degrees −j over nonpositive dg rings, the attachment differential strictly decreases j. Lift the matrix h₀ of the ordinary contraction to a degree −1 map h with degree-zero coefficients. In 1−dh−hd the blocks preserving j are degree-zero boundaries. Correct h on those blocks by the corresponding degree −1 primitives. This uses precisely the ordinary identities specified above, with the ordinary rings on the two sides identified using the chosen isomorphism. The new error D′ = 1−dh−hd strictly decreases j and commutes with d. Consequently

    H = h (1 + D′ + ⋯ + (D′)^b),      dH + Hd = 1,                       (2)

where b is the range of generator degrees. All maps of nonzero degree use graded bimodule linearity. This argument also contracts a shifted complex or a cone of a comparison. Apply it to I over R and Q. In particular every R-module M is isomorphic in the derived category to g* of its restriction N to Q. The map R → Q is a quasi-isomorphism by (2), and both R and Q as right Q-modules are homotopically projective by the split retraction and (2). The action R ⊗ᴸ_Q N → M is an isomorphism on restriction by this splitting, and so is R ⊗ᴸ_Q N → g*N. We may therefore work with M = g*N.

Choose c ≥ 1 bounding the weights of all words occurring in the finitely many H(y). If I = 0 the following construction also works with c = 1.

## Three bounds on words

Take A = R[n], B = Q[m]. On finite A–B bimodules use the two tests

    L(K) = Dₖ(M[n]) ⊗ᴸ_A K,             T(K) = K ⊗ᴸ_B N[m].

Here Dₖ denotes k-duality. The first test gives the dual of the right adjoint value. For an entry use i for the A layer and m−l for the B layer. At fixed r,s ≥ 0 define I(r,s) by the following basis taken from I.

    u y v with   w(u y v) ≤ i+l+r+s,
                 w(u y)   ≤ i+m+r,
                 w(y v)   ≤ n+l+s.                                     (3)

Multiplication by an R-word raises i by at least its weight and multiplication by a Q-word raises l by at least its weight. Thus these are bimodules. In a differential the last new letter may be replaced by a word containing new letters. Recutting at the last one preserves the three inequalities since the whole replacement has weight at most w(y). This proves stability under d. Let Cₛ = I(0,s) and Dₛ = I(c,s), using D now for rectangles.

There are two key facts for these rectangles.

* Increasing r is an equivalence on L. At i = n the first-letter calculation for the tensor over A removes every first letter leaving a word still containing a new letter. In fact removing it decreases both the total and prefix weights by exactly the amount charged to the symbol and preserves the suffix. The letter column is injective, by the distinct leading words, and the terms acting on M are shorter. The quotient is represented by y v with w(y v) ≤ n+l+s, with the corresponding dual vertex inputs. These words satisfy the other two bounds since n is at least w(y). The representatives and the inclusion on the quotient are independent of r.
* Increasing s is an equivalence on T. At l = m remove the terminal Q-letters in the last-letter calculation for B. The remaining representatives are u y with w(u y) ≤ i+m+r, tensored with the corresponding parts of N. The other bounds hold since n ≥ w(y). Again all leading words are distinct and reduction terminates. The inclusion identifies the quotients.

In both calculations the tests can be made vertexwise, and injectivity on graded spaces makes the ordinary quotient compute the derived tensor. These are applications of [the two-column resolution](2026-12-12-130944-cutting-words-gives-finite-adjoints-for-changing-generators-and-splitting-vertices.md#the-last-letter-test), which works for arbitrary dg inputs.

The restriction H:Cₛ → D_(s+c) is a homotopy from zero to the inclusion. Indeed H replaces just y in u y v up to sign, by bimodule linearity. The total weight, prefix weight and suffix weight after recutting each increase by at most c. When the same word is in several rectangles all the homotopies agree under inclusions.

We also have a short exact sequence

    0 → Cₛ → Aₛ → Bₛ → 0,                                              (4)

where Bₛ has the pure Q-words of weight ≤ i+l+s, with left action via g. The space Aₛ has those words together with Cₛ and the ordinary multiplication actions. The suffix bound of Cₛ follows here from the total bound since i ≤ n. Left multiplication introducing a new letter into a pure word has its prefix through the last new letter contained in the multiplying word, so the prefix bound holds. The first-letter test for Aₛ at i = n allows removal even when the remainder is pure. The last-letter test for Bₛ at l = m removes all nonempty words. Evaluation at the inputs consequently gives

    L(Aₛ) ≃ Dₖ(N[m]),                 T(Bₛ) ≃ M[n].                     (5)

This uses all three bounds in (3). With a single total bound the two equivalences on the rectangles need not hold.

## The finite correction

For j = 0,…,4 take

    Cʲ = C_(jc),     Pʲ = fib(C_(jc) → D_(jc)),     aʲ:Pʲ → Cʲ.

Write ε for all forward inclusions, including the maps of fibers. By (3), L(Pʲ) = 0 and all ε are equivalences on T. Formula (2) gives actual maps bʲ:Cʲ → P^(j+1) with a^(j+1)bʲ = ε, commuting with the inclusions. Indeed b uses the inclusion together with the specified nullhomotopy to the target of the fiber. Thus in any expression in a formal a:P → C and b:C → P with ab = 1, an occurrence of b advances the index by one and all unused advances can be spent by ε. This preserves additions, compositions and identities between such expressions exactly. There is no need to choose any resolutions for the maps of rectangles.

Here is the small matrix used with this rule. Write Uⱼ = W eⱼ, Vⱼ = eⱼ W, and use

    X = U₁ ⊠ V₀,                  Y = U₀ ⊠ V₁,
    t = z ⊠ ℓ − ℓ ⊠ z : X[−2] → Y,       p = ℓ ⊠ ℓ : X → Y,
    J = cone(t),                  O = cone(ℓ:U₁ → U₀) ⊠ V₀.

Then J ⊗_W Z ≃ Z, DₖZ ⊗_W J ≃ DₖZ and DₖZ ⊗_W O = 0. This follows from the two resolutions by z, on the left and right, and ℓ acting as the identity. The map O → cone(p) using identity on X and 1 ⊠ ℓ on the target becomes invertible on tensoring on the right with Z.

Temporarily use unindexed symbols. Let E = cone(1−ba:P → P), with projection to C ⊕ C[1] by a on both components and inclusion by b. Projection after inclusion is the identity. Form

    E_X = E[−2] ⊠ X,            E_Y = E[−1] ⊠ Y.

Use the projection and inclusion to write the corresponding C terms in the orders X[−2],X[−1] and Y,Y[−1], reversing the order on Y. Between E_X and E_Y take the projection, then diag(t,p[−1]) on the C terms, then the inclusion. Let V be the cone of the composite. It projects to C ⊠ (J ⊕ cone(p)[−1]) with an inclusion in the opposite direction. Use the usual signed identifications for shifted cones. Map C ⊠ O[−1] into V through the second summand and its inclusion. Put

    U = cone(C ⊠ O[−1] → V),             q:U → C ⊠ J

by projection onto the first summand, zero on the new source. This composite from the second summand is strictly zero.

Use the following indices for the actual matrix.

    0       C ⊠ O[−1]
    1,2     source, target of the cone defining E in E_X
    3,4     source, target of the cone defining E in E_Y
    4       projection targets, including C ⊠ J.

Each entry uses at most the available number of b's. In particular the internal maps cost one, and the two components between the E blocks go from 2 to 3 and from 1 to 4. The inclusion from index zero uses one b. This verifies the rule for all differential and projection identities.

Testing U on the left into M[n] ⊠ Z gives zero by L(Pʲ) = 0 and the O calculation. On the right tensor first with N[m]. Each projection from an E block to the two C⁴ terms with zero internal arrow is now an equivalence. Indeed on cohomology identify the forward inclusions. The map 1−ba is the complementary projection to the image of b, so a identifies both its kernel and its cokernel with the cohomology of C⁴. The exact sequence of the cone proves the projection assertion. It follows by taking the next cone that the projection from V to both summands is an equivalence on this test. The added map from index zero projects to ε times O[−1] → cone(p)[−1] on the second summand and zero on the first. Thus q becomes an equivalence after tensoring with N[m] ⊠ Z.

Finally take

    K = cone(U → C⁴ ⊠ J → A_(4c) ⊠ J)

with the inclusion in (4). The left test kills U. The right test replaces U by C⁴ ⊠ J. Equations (4),(5) and the identities for J give (1) for Q → R. Every finite bimodule used here is perfect on the finite directed product, with opposite order in the second variable. On the desired input the counit is split epimorphic by the triangle identity since the object is in the essential image. Its source and target are isomorphic with finite total cohomology, so it is invertible. The unit follows too. Taking M = π*Y on the cylinder gives N = f*Y. Returning along the projection to S and using changes of weights and heights proves (1) for f.

The largest weight in any rectangle used in this proof is at most **n + m + 5c**. Larger windows for changes of generators are specified by the word calculation. This estimate concerns path length in a chosen weighted presentation. It is not a small bound on the total number of words.

## Changing the list of vertices

Here is the version where f:Q → add(S) sends vertices to direct sums. Suppose the following data are available.

1. On H⁰ the map is fully faithful on these objects. By successively removing already available summands from the images of vertices we reach the vertex list of S. More precisely each step has two vertices B,E with image of B equal to the sum of the image of E and a remaining object. Replace B by that remaining object. The final list is the vertex list of S up to permutation.
2. Over H⁰S on both sides, the comparison of the two ordinary **diagonal** complexes has contractible cone. For Q expand a vertex term by its image and every symbol by all the matrix positions in its image. The comparison uses the sum of the diagonal inclusions on each vertex term and the derivative of the substitution on symbols. This is the map obtained from multiplication on vertices and the Leibniz rule.

Then the same conclusion holds. We explain a single split, retaining a dg functor to add(S) throughout. Choose closed paths i₀,p₀ representing the inclusion and projection on H⁰, and a primitive w₀ in Q for p₀i₀−1. Adjoin the defining letters

    dα = i−i₀,        dβ = p−p₀,
    dη = pi−1,        dλ = η − w,       w = pα + β i₀ + w₀.

Here i,p are closed of degree zero, α,β,η have degree −1 and λ has degree −2. Indeed dw = pi−1. These are just three defining pairs. Map i,p to the literal inclusion and projection in add(S). Give α,β any images witnessing the ordinary identities there. With those choices f(w) is a cycle. Subtract f(i)f(w) from the image of α. The new image of w is zero, so send η,λ to zero. Thus f factors through the split presentation of the [word calculation](2026-12-12-130944-cutting-words-gives-finite-adjoints-for-changing-generators-and-splitting-vertices.md#splitting-a-vertex-into-two-summands), after placing i,p,η first in the order. The original generators come next and the remaining defining letters last.

On ordinary categories splitting simply gives the morphisms between the indicated summands. Explicitly in the additive hull with idempotents split use the two projections ip and 1−ip on B. The entries of any of the remaining letters are its corresponding corners. Conversely summing the entries gives back the letter. These two operations are inverse on the morphism spaces in question, and they carry the ideal of the ordinary relations into the ideal generated by their matrix entries in both directions. In particular full faithfulness persists.

The defining pairs give identity disks on the extra derivative terms, by the change to a generator and its differential. For the split use the diagonal complexes including vertex terms. The comparison is an equivalence already on the terms for vertices and i,p,η. Indeed write B = E ⊕ C. In the cochain convention the extra entries of a change of basis on B are the E,E entry relative to that on E and the two off-diagonal entries. They pivot on the two entries of δi and the C entry of δp. The remaining E entry of δp pivots on δ(pi−1) = p δi + δp i. All maps are identities up to sign after subtraction. This computation uses arbitrary source and target coefficients and transposes to the vertex-pair calculation. The remaining letters compare by their matrix entries, an identity on the successive quotients in letter order. Thus the split comparison has contractible cone. These comparisons compose by the Leibniz rule, so the hypothesis on the diagonal holds for the remaining map. After the last step remove the identical vertex terms and apply the same-vertex theorem.

## Uniform formulas and their scope

The construction works simultaneously on the fibers of integral presentations whenever the specified H⁰ inverse formulas, identities, derivative contractions, vertex decompositions and relation witnesses hold integrally. Interpret the formulas for free bimodules on both sides integrally first, before evaluating at any field. The assertion here needs actual integral witnesses, including primitives for any diagonal errors in (2). The latter can also be obtained by expanding an identity in the relations in the two factors separately. This avoids any implication from a fieldwise choice of contraction to an integral one.

The word bases (3),(4) and all matrices are then finite free over the integers. For the earlier word operations which use a span take the **integral span** and its tensor with the field. There is no requirement that a span stay embedded in a larger word space on reduction. Indeed the first- and last-letter decompositions used to perform the two tests are integral direct sums of the indicated coefficient groups. Spanning uses word expansions with integral coefficients, and independence follows in the free word group. The split calculation likewise uses only ip and 1−ip to isolate columns. These decompositions remain direct sums upon tensoring. Where reduction removes the leading letter in a different alphabet, iteration terminates over the integers since the original entry is contained in a bounded word span in that alphabet. The resulting zero iterated maps remain zero on reduction. This proves the same tests on every fiber. Finite directed bar resolutions and ordinary tensors of their cells implement all compositions on free terms.

The input to this theorem is considerably smaller than the output can be. It reduces the finite adjunction problem to a calculation on ordinary equations, their differentials and a few explicit word bounds. It does not by itself give a small presentation of an ordinary ARC algebra.
