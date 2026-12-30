# Finite lists of paths suffice for the adjoint on the original diagram

Date: 2026-12-12T13:47:19+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

The [bounded construction](2026-12-12-133009-a-finite-field-arc-construction-using-only-words-derivatives-and-finite-cones.md) fills whole weight balls with words. Many of these paths never occur in a coefficient, a comparison, or a homotopy. We give a version in which the two original finite diagrams can be kept, even when the substitution uses nested matrix inverses. The extra factor is again a single quiver on two vertices with two arrows. **Only paths obtained from the given formulas are needed outside the original diagrams.** The construction works for formulas of any length.

There are two ingredients. A path ending at an inverse is kept with its partner in the defining equations. After tensoring with a mark these additions cancel. The comparison of the two graphs has a preferred direction for this purpose. Take the graph resolved using the **output** diagram as source of the comparison. This leaves room for its coefficients in the other graph. One then uses an inclusion into the finite correction matrix, instead of its projection.

## 1. A finite set of paths for a single test

A diagram B here is a finite directed graded free path category on finitely many nonpositive letters over a field. The differential uses earlier letters. Consider Q obtained by adjoining homotopy inverses to closed matrices of degree zero, with earlier inverses allowed in later matrices. We use the four blocks

    dy = 0,    dh = yx − 1,     dκ = xy − 1,     dt = κx − xh.              (1)

Each matrix x goes between sums of vertices. In particular it can be rectangular. View (1) as two successive attachments, by rows, each of the form

    dY old,          dH = Y x + v,          x,v old.                      (2)

The second uses Y = κ, H = t. Independent rows or independent matrices can be processed at the same stage. For the operation on the other side use the opposite presentation, interchanging h,κ and changing the sign of t. The modules of interest extend to Q. In fact all that will be used in this test is that the matrices act by quasi-isomorphisms.

Fix a vertex e. For a finite list of paths in eQ include the empty path at e and close under these three operations. We multiply paths in matrix order, so a prefix lies on the left of a product.

* Remove the last letter.
* Replace any one letter by any word occurring in its differential.
* When the last letter belongs to a row of (2), replace it by **any** Y or H in that row. These all have the same target.

Write D for the resulting set. Only composable products are used. Put DB equal to the span **inside Q** of its products with B-paths. This is a finite right dg B-module.

**Termination.** Without the last rule, a word of degree −b undergoes at most b differential replacements, since each replacement increases degree by one and deletions never decrease degree. One may take prefixes of words obtained by just the replacements, since operations on a retained prefix can still be performed before discarding the suffix.

For the last rule first consider all words obtainable from just one new letter of a given stage, allowing all three rules. This set is finite by induction on the stage. One may change freely within the row while there is just the one letter. A replacement either gives an old word or gives Y followed by a word of x. In the latter case the suffix uses only earlier stages. It has finitely many possibilities by induction. While nonempty it prevents a row change at Y. Differentiating Y then leaves an old word, also covered by induction. Once the suffix is empty one is back at a single letter.

For a general starting word take its finite set of prefixes after differential replacements alone. For each such prefix u a ending in a new letter, also allow u times the set just constructed starting from a. This union is closed under the three rules. In particular replacements in u can be done already on u a, and an empty final factor leaves a prefix in the original set. This proves termination, including for (1) with arbitrarily long paths in x.

**Tensor test.** For any left Q-module N there is an equivalence by evaluation

    DB ⊗ᴸ_B N|_B → eN.                                                   (3)

The result holds for every such list, compatibly with inclusions. Use the vertex and letter resolution for a free path diagram. More explicitly the letter column maps to the vertex column by

    u ⊗ a ⊗ n  ↦  u a ⊗ n − u ⊗ a n

with a a B-letter. It is injective since the distinct leading words have a specified last letter and all other terms are shorter. Every word of DB ending in a B-letter can be treated this way, by the prefix rule. Thus the quotient computing the tensor has the empty term and each word ending in an added letter, tensored with its input part of N. The quotient differential uses the given differentials, evaluating each final B-word on N. This resolution follows by taking the same two columns first with B itself on the left, when the quotient is N by word reduction. The symbol differential differentiates da by the Leibniz rule and is triangular in the letter order, so the resolution computes the derived tensor.

Proceed by induction on the number of stages. Filter by the number of occurrences from the last stage. The zero piece is the preceding case. For a positive count, write the last such occurrence as u a followed by a word of earlier stages. Filter further by decreasing subspaces of prefix degree, retaining degrees of u at least a given integer. At fixed count, differentiating u increases this degree. In the associated graded fix u. For each a the allowable earlier suffixes after u a in D form a list with the same closure properties in earlier stages and with the appropriate empty path. Moreover every end of that row is present by the third rule. The resulting complexes following u a are exactly the earlier quotients just described for those lists. The remaining map from the H terms to the Y terms is left multiplication on their suffixes by the matrix x, up to the shift signs. The differential rule ensures the images belong to the required lists. By induction evaluation identifies this map with x on the input complexes, a quasi-isomorphism. Hence every positive part is acyclic. The filtrations are finite and the surviving evaluation is (3). In particular the test does not require a bound on a joint word length at the two ends.

## 2. Input for two tests

Let A,B be two finite diagrams as above. In applications they may be the same diagram. Use S over A and Q over B built by (1). All bimodules below have a left S action and right Q action before cutting, with cohomological shifts understood. A finite cell bimodule has a finite ordered list of graded free vertex-pair generators whose differential uses earlier generators. The algebras S,Q themselves can be infinite. Suppose we have the following finite data.

* Two cell bimodules X,Y. For X every right coefficient in a generator differential is in B. For Y every left coefficient is in A. Thus one can read the same formulas as X₀ over S–B and Y₀ over A–Q, before extending the indicated variable.
* A chain map α:Y → X with a contracting homotopy h on its cone C over S–Q. Use the given generator bases on the two terms.
* Families of proper modules M over S and N over Q. We suppress restriction to the diagrams in the notation. The two inputs satisfy

      DₖM ⊗ᴸ_S X₀ ≃ DₖN as right B-modules,
      Y₀ ⊗ᴸ_Q N ≃ M as left A-modules,                                  (4)

  where Dₖ is duality over the field.

**Conclusion.** On the finite diagrams A,B tensored with W, the path algebra of two arrows ℓ,z:0 → 1 in degrees 0,2, there is a finite bimodule with tensor functor G from the B side to the A side and right adjoint F with

    G(N ⊠ Z) ≃ M ⊠ Z,             F(M ⊠ Z) ≃ N ⊠ Z,                      (5)

for Z = (k,k,1,0). The adjunction maps on these objects are invertible. A list of ordinary paths on each generator suffices to construct this bimodule.

## 3. Cutting the cone of the comparison

A left list Pₓ for a generator x is the opposite version of §1 inside S at its left vertex. A right list Dₓ lies in Q at its right vertex. Use the subspace

    ⊕ₓ  (A Pₓ) x (Dₓ B)  ⊂ C.                                         (6)

Each summand is the exterior tensor product of the two indicated spans, on the given generator. Words with different cuts **within** a coefficient contribute just once. For a generator differential with a term u y v in dx require

    Pₓ u ⊂ P_y,                 v Dₓ ⊂ D_y.                              (7)

These conditions suffice for (6) to be a subcomplex. One can arrange them by processing x from later to earlier in the attachment order, closing the lists of each x as in §1 before passing its requirements down to earlier generators y. Include all empty paths at the appropriate vertices. In the left condition, if u is in A we can instead require Pₓ u ⊂ A P_y, and similarly for a coefficient in B on the right.

Define on finite A–B bimodules the tests

    L(U) = DₖM ⊗ᴸ_A U,                    T(U) = U ⊗ᴸ_B N.

By (3), enlarging just the left lists is an equivalence on L, and enlarging just the right lists is an equivalence on T. Indeed filter by the finitely many generators, using (3) on each filtration quotient. The comparison identifications are by multiplication, so they apply also to the differentials between the quotients. For instance the map on the left test to the version with unrestricted S coefficients is evaluation of M on these coefficients. One may compute it by first using the B or A symbol resolution as appropriate. More formally it is the map from the derived tensor to the ordinary tensor followed by multiplication into the complex with evaluated coefficients, and it is a quasi-isomorphism on the graded pieces.

Order C with X first, then the shifted Y. Use just two choices P⁰ ⊂ P¹ of left lists and five choices D⁰ ⊂ ⋯ ⊂ D⁴ of right lists.

1. Take P⁰ on Y to be the empty paths only, so A P⁰ is the corresponding A column. This is possible because all the left entries within Y belong to A. Propagate its requirements from α into X and complete the left lists there by (7). On the right make D⁰ by (7) on the whole cone.
2. For each term u y v of h(x), include P⁰ₓ u in P¹_y. Include P⁰ itself and close by (7). To obtain D^(j+1), use v Dʲₓ in D^(j+1)_y for the same terms, retain Dʲ, and close by (7). This requires just four steps and is only used with j < 4.
3. Write Cʲ for (6) with P⁰,Dʲ and Eʲ for (6) with P¹,Dʲ. The map Cʲ → E^(j+1) by inclusion is nullhomotopic via the restriction of h. All these homotopies commute with the forward inclusions.

There is one further finite bimodule V. Take X with the left lists P⁰, using on the right the original B rows only. It is a subcomplex since the right entries of X are in B. Its inclusion into C⁰ gives

    L(V) ≃ DₖN,                fib(T(V) → T(C⁰)) ≃ M.                     (8)

Indeed the first assertion follows by §1 and (4). The quotient C⁰/V has an X part killed by T by the inclusions on the right. Its remaining part is the shifted Y with unaltered A columns on the left, whose right lists give T equal to M[1] by (3),(4). This proves (8). This is why the orientation Y → X matters. A long word in α can enter X without changing the restricted A columns in Y.

## 4. Inserting into the correction matrix

We recall how to use the [five indices in the two-arrow matrix](2026-12-12-132203-a-finite-adjoint-pair-from-a-substitution-and-its-ordinary-derivative.md#the-finite-correction), including the map needed here. Write Pʲ now for the fiber of Cʲ → Eʲ. It is zero on L, and the forward inclusions of both Cʲ and Pʲ are equivalences on T. Projection and the specified homotopy give maps a:Pʲ → Cʲ and b:Cʲ → P^(j+1) whose composite ab is the inclusion. All commute with inclusions. Write matrices formally with ab = 1, charging one index increase to b and filling unused increases by inclusions. These operations commute strictly, so all matrix identities are preserved.

To recall the notation, put

    X′ = W e₁ ⊠ e₀ W,                  Y′ = W e₀ ⊠ e₁ W,
    p = ℓ ⊠ ℓ : X′ → Y′,              t = z ⊠ ℓ − ℓ ⊠ z : X′[−2] → Y′,
    J = cone(t),                       O = cone(ℓ:W e₁ → W e₀) ⊠ e₀ W.

Form R = cone(1−ba:P → P), with projection to C ⊕ C[1] by a and inclusion by b. Between R[−2] ⊠ X′ and R[−1] ⊠ Y′ use projection, diag(t,p[−1]), inclusion, reversing the order of the two Y′ terms. Take its cone U₀. Projection to and inclusion of C ⊠ (J ⊕ cone(p)[−1]) are chain maps since ab = 1. Take U = cone(C ⊠ O[−1] → U₀), using the map to the second summand given by identity on X′ and 1 ⊠ ℓ on the target, then inclusion. Use indices 1,2 for the source and target of the internal R on X′, 3,4 on Y′, 0 for the added source and 4 for projections.

Projection onto the first summand gives q:U → C⁴ ⊠ J. In the present direction we use the map

    i:C⁰ ⊠ J → U

by inclusion of the first summand into U₀, then into U. Each nonzero inclusion entry costs just one b, with target index at least 1. Thus this map uses the same five indices. The composite qi is the forward inclusion. The calculation in the linked proof gives L with the dual Z factor zero on U, and q invertible on T with the Z factor. Indeed L kills the P pieces and DₖZ ⊗_W O = 0. On T the two copies of P in each R block are joined on cohomology by the complementary projection 1−ba. The maps a identify both its kernel and cokernel with C. Projecting the cone U₀ therefore gives an equivalence, and O → cone(p) becomes an equivalence on tensoring on the right with Z. Hence i is invertible on this test as well. Both tests on J give Z or its dual by the resolutions by z.

The answer is the finite bimodule

    fib( V ⊠ J → C⁰ ⊠ J → U ).

Equations (8) prove (5). The counit on M ⊠ Z splits by the triangle identity and is between isomorphic objects of finite total cohomology, hence is invertible. The unit follows too. All terms are perfect over the directed product. Left and right derived functors can use finite directed bar resolutions.

## 5. Size and base change

Let a,b be the numbers of paths in A,B including vertices. Let

    d = a b  Σₓ  #P¹ₓ · #D⁴ₓ

for the two largest lists from §3. Each Cʲ,Eʲ,V has total dimension at most d and each Pʲ at most 2d. In the matrix the two R blocks have dimension at most 4d each, with multipliers 1,9 from X′,Y′. The added source costs at most 4d and V ⊠ J costs at most 10d. Thus the answer before resolving has total dimension at most **54d**. This estimate includes the auxiliary factor.

There is a useful difference from cutting by the maximum word weight. At fixed range of generator degrees, fixed maximum depth of letters (depth is minus the degree) and fixed number of successive row attachments of the form (2), the number of paths in the lists is polynomial in the **expanded** input size. Count individual terms and the lengths of words in all differentials, α and h, together with all vertices and generators. Independent rows at one level count as one stage.

For one word of bounded depth the number of prefixes after ordinary differential replacements is polynomial. Each branch uses at most its depth many replacements, each choosing a position and a differential term, and each word grows by at most the maximum differential length per step. In the single-letter induction for a row change, the suffixes of x start in degree zero. Their closure in earlier stages has bounded depth and polynomial size by induction. Applying dY to the remaining Y gives only polynomially many new starting words of bounded depth for the earlier stages, which proves the same assertion at the next stage. The prefix decomposition in §1 now gives bounded depth and polynomial growth for arbitrary words of bounded depth. In (7) an attachment strictly decreases depth of the cell generator since all coefficients have nonpositive degrees. Thus a branch of propagation uses at most the generator degree range many attachments between successive uses of h. The coefficients of h have depth bounded by one plus this range. There are only four uses along any right branch and one on a left branch. These bounds compose the preceding polynomials only a bounded number of times, proving the assertion. It concerns the lists, with a,b separately displayed in the dimension bound. It gives no small estimate for the expansions producing the input formulas or for the ordinary line at the end.

For integral formulas on free paths take the same lists over the integers, including all terms before reduction. Differential and multiplication act on literal word spans. Applying (3) over a field still works when some differential coefficients become zero, since the mate and prefix conditions are retained. Thus integral inputs and contractions with (4) on every fiber give a single finite free kernel working on all fields.
