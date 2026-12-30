# Two finite lists of paths give the returning adjoint

Date: 2026-12-12T14:35:45+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Here is a finite formula for the ambient adjoint in the finite-field ARC proof. In a common free presentation take

    K = span of products p d,         p in a left list, d in a right list.       (1)

Take the span inside the free path group, with all linear dependencies between the products. On the marked modules one tensor test reads the product from the right, the other from the left. The only extra rule for the length shift concerns the last two letters of d when they are an inclusion and a projection.

We give the formula first and then the construction of the common presentation. The application uses the [single square](2026-12-12-141425-a-signed-orbit-inside-one-square.md) on 36 dg vertices. It needs two applications of (1), one for each coordinate. It does not require any auxiliary algebra, bound on all paths, separate resolutions of two graphs or a succession of changes to path lists. In particular there is no compact approximation. The word spans still need not be small in absolute rank.

## 1. Two presentations of the same category

Use finite directed dg diagrams A,B, graded free on finitely many arrows with differentials in earlier arrows. The degrees can have either sign. The left alphabet presents T by starting with A and adjoining columns of letters in stages. The opposite of each such stage, and each stage used on the right starting from B, has the form

    dY old,               dH = Y x + v,             x,v old.                 (2)

The entries of Y,H in a row have the same target, x is a closed degree-zero matrix, and the differential squares to zero. Independent rows may be added at the same stage. An inverse with homotopies for x is two stages, y,h and κ,t, with differentials 0, yx−1, xy−1, κx−xh. An identity disk uses x = 1. We can use different vertex lists of sources in Y and H.

Write W for the free presentation at the end on the right. In the simplest case this is the second alphabet of T, by a given polynomial isomorphism with polynomial inverse fixing vertices. We allow the following change of vertices as well.

* Use disjoint pairs E,B′ of vertices of B. For each pair some of the additions in W are

      i:E → B′,        p:B′ → E,        r:E → E,             dr = pi−1,
      dα = i−i₀,       dβ = p−p₀,       dλ = r−pα−βi₀−w₀.                 (3)

  Here i,p are closed of degree zero, i₀,p₀ are old closed path combinations of the same types and dw₀ = p₀ i₀−1 in the old presentation. The pairs in (2) are i,α and p,β, then r,λ. All triples i,p,r can also be placed first in the differential order. Any later stages beyond (3) in this version are rows with dY = 0, dH = Y x, with x over the presentation through (3).
* Use the matrix substitution ρ that sends E to E, B′ to E ⊕ C, with C a new name for the complementary vertex. It sends i,p to the standard inclusion and projection, r to zero and every other letter to a matrix of **independent** entries. All remaining vertices are unchanged. With the differential on those entries given by substitution this presents T in the second alphabet. We require a polynomial isomorphism between this alphabet and the left one, and its polynomial inverse. We call i,p,r special and use this language only for the splitting data in (3).

Let M be a proper T-module and N = ρ*M, using the specified isomorphism of alphabets. Require each x in (2) to act invertibly up to quasi-isomorphism on the indicated vertex complexes, in both alphabets. It suffices that this hold on the chosen family. The inversion equations or a homotopy inverse modulo the relations imply this in our application.

**Assertion.** The finite A–B bimodule (1), defined below using just the presentations, has

    K ⊗ᴸ_B N|_B ≃ M|_A,              D M|_A ⊗ᴸ_A K ≃ D N|_B,              (4)

where D denotes field duality. These are the maps by evaluation of the paths. Hence the right adjoint of tensor by K restricts to the indicated change of modules and the counit is invertible on M|_A. Indeed its source is isomorphic to its target by (4), it splits by the triangle identity, and the objects have finite total cohomology.

## 2. The two lists

The right list consists of paths in W, written in matrix order. Include all identities. Close under deletion of the first or last letter, replacement of any letter by any word of its differential, and the following terminal operations.

* When the last letter is from a row of (2), replace it by any Y or H of the same row.
* When a word ends in pi from (3), one may replace these last two letters by r. Anywhere in a word allow cancelling pi to the empty word.

Finally close under multiplication by B paths on the right. Call the list D₀. For the left list P use the opposite rules in the left alphabet, with no special letters. Thus it is closed under multiplication by A paths on the left.

These closures are finite. Here are details since the rules include both ends of a word. Without terminal rules, a positive weight for each letter larger than the weights of its differential words proves termination. Before (3) use the [single-row induction](2026-12-12-134719-finite-lists-of-paths-suffice-for-the-adjoint-on-the-original-diagram.md#1-a-finite-set-of-paths-for-a-single-test). Starting with one letter of a last stage, a row change can run through a finite set. A differential replacement either leaves earlier words or gives Y followed by an earlier word. The latter has finite closure by induction. Until the suffix has gone the Y cannot change rows, and deleting or differentiating that Y leaves only earlier words. For general words, take all subwords after ordinary replacements. At the terminal letter of any such subword one can additionally run the single-letter procedure. If the result there becomes empty one is back at a shorter subword. Deleting from the other end preserves this description. This proves the induction.

For (3) count i,p,α,β with weight one and r,λ with weight two, counting all letters of the preceding stages with weight zero. The new rules never increase this count. While it is constant, changes in (3) insert no old letters. They just exchange one of finitely many special strings of bounded weight, allowing the partners α,β,λ in those strings. The intervening old strings undergo their own finite closure. More explicitly while the count is constant a replacement of positive weight by two positive-weight letters has empty intervening old string. Joining pi to r uses consecutive letters. Hence distinct old strings separated by positive weight stay separated. At a decrease there are only finitely many new possibilities. Induction on the count proves termination. The later rows are again covered by the single-letter argument, since the remaining Y at the start of the suffix is never a p of (3). Finally multiplying by B paths keeps all the rules and adds finitely many possibilities by directedness. For instance no terminal pair or pi can end in an appended B-letter.

We specify the initial paths of the lists. A short word means an identity or one of i,p,ip for a pair in (3). They are the reduced words on i,p after cancelling pi. Include on the right all short words, also followed where composable by a single special symbol i,p,r.

1. In P include all terms of the entries of every ρ(a) expressed in the left alphabet, for each letter a of W.
2. In D₀ include lifts in W of all entries of the left letters in the right alphabet. More precisely, for a left letter and any chosen input component among the sums ρ(b), take the row supported just in that component and having the given letter there. Realize the row as a selected output component of a matrix of W paths. Include all paths in that expression, also followed by any short word and optionally a single special letter.

Such lifts exist on graded paths. Each nonspecial matrix letter gives all the indicated entries. Products can select the internal components by ip and 1−ip, and at a repeated E component one uses i or p. The same operations select individual outer components. These are polynomial formulas, without inversion of a path. In the absence of splits the rule simply includes each letter in the other alphabet.

Now take as the component of K at an A output and a B input the span in T of

    u times a selected row of ρ(w),         u ∈ P,       w ∈ D₀,

with the indicated end labels. In the absence of splits these are ordinary products. Both actions, and the differential, preserve this span by construction. Over ℤ take the **integral span**. It is finite free.

## 3. Testing from the right

Fix an A output. For any path s in W let K[s] be the row span given by the same formula using w such that w s belongs to D₀. It is a complex at the target of s, a subspace of the corresponding row of K. For an empty s it is that row. For a B-letter a it too is the whole corresponding row. Use the two-column resolution for the tensor with N over B. Its map from the unshifted letter column into the vertex column is

    c ⊗ a ⊗ n ↦ c ρ(a) ⊗ n − c ⊗ a n,                 c ∈ K[a].         (5)

Here and below a tensor uses the indicated source or target component of N. The symbol differential is the derivative of da by the Leibniz rule, with the usual signs on shifting the column. This is the free path resolution, proved by matching nonempty paths with their last letters before tensoring.

Enlarge the letter column in (5) to **all** letters a of W, still using K[a]. The vertex column does not change. This is a complex. Indeed a term u b v of da sends the coefficient c to c ρ(u) in K[b], since w a in the list permits w u b v and then w u b. The remaining factor v acts on n. The identities follow from the ordinary symbol differential in W. In each row of (2) all the K[Y] and K[H] coincide by the terminal rule. Thus this enlargement is an equivalence. Modulo the preceding symbols each row contributes just its common coefficient complex tensored with the cone of x on the inputs, with shifts. This includes all three pairs in (3).

We next compute the enlarged complex. When there are no splits, there is the following direct decomposition at each vertex,

    K = constants ⊕ ⨁_a K[a] ρ(a).                                      (6)

For a product in (1) with nonempty right word remove its last letter. For an empty right word expand just the last left letter using the second initial-list rule. The shortened left word belongs to P. A constant term permits continuing on the shorter left word. This proves spanning. Directness is the last-letter uniqueness of the graded free right alphabet. It follows that (5) is injective on graded spaces with cokernel the desired input, by elimination from the longest words down in this alphabet. Equivalently filter by word weight, counting a symbol with the weight of its letter and using weights strictly above differential words. On positive weight the leading part of (5) is (6) without the constants. The constants give evaluation. We give the split calculation in more detail, also covering arbitrary changes of alphabet.

For s empty or one of i,p,r there is a direct sum

    K[s] = constants ⊕ ⨁_(a,d) K[a d s] ρ(a) ρ(d),                       (7)

where a runs over nonspecial letters and d over short words. Constants are all scalar rows of the indicated type, included by the initial-list rule. For spanning take w s in the list. If w contains r its contribution vanishes. If there is a last nonspecial a in w, reduce the trailing i,p string to a short d, using the cancellation rule. Otherwise w reduces to a short word. For a nonempty left factor expand its last letter as in §2, in the selected component and with that short word and s appended. This gives the same reduction or a constant term with a shorter left factor. This proves spanning.

For directness every entry of a is an independent final letter in the right alphabet, with its two block indices. At source E the two possible endings at E are the identity and p, with different input labels. At source B′ the three endings are the identity, i and ip. The i ending has its own input label. For the other two first read the complementary column C to recover the coefficient of the identity ending, then read the E column to recover that of ip. Independence of the entries at every target block recovers each coefficient row in full. This proves directness and injectivity of each parametrization in (7).

Filter by weight in the right alphabet, counting the symbol in (5) as well. Give the special letters weight zero and every nonspecial a positive weight strictly larger than the total weights of the nonspecial letters in any word of da. Such weights exist in the indicated differential order. Use the filtration induced from the free entries on the coefficient spans, regardless of how the left words expand. The decompositions (7) respect it, since the preceding recovery reads only final letters and their components, losing exactly their weights.

In positive weight group the terms by the last nonspecial letter a, which can itself be the symbol. In the nonspecial symbol column only the appending term of (5) remains on this graded piece. In the other columns use (7) and filter further by the length of the short ending, counting i,p as one and r as two when they are symbols. Then the following maps are the diagonal pairs, with the input complexes carried along.

* The a symbol pairs with the vertex term ending in a. A vertex term ending in a d for nonempty d pairs with the symbol of the last letter of d. The coefficient spaces are identical by (7).
* The remaining i symbols append i after a final p, so pi would reduce. These pair with r symbols, by the term p times the i symbol in the derivative of pi−1. The coefficient spaces agree since a terminal pi and a terminal r can replace one another in D₀.

In the second case appending the p to the previous reduced ending always gives a reduced ending. The other term of the derivative of pi−1 has i acting on N and lowers the short length. Similarly action on N in (5) for i,p lowers it, as does cancelling pi. Thus every positive weight is acyclic.

In weight zero only constants and special symbols remain. At an unsplit output there is just its vertex input. At output E the p symbol pairs with the B′ input by appending p, and the r symbol with the i symbol by differentiation, leaving the E input. More precisely appending p maps the entire p slot isomorphically onto the B′ component, and the projection of the r differential onto the i slot is an isomorphism. Splitting these two pivots leaves the original E vertex. At output C the i symbol includes the E input into the B′ input, leaving its complementary component. These computations are evaluation on the indicated output of M, proving the first test in (4). Evaluation is a map on the initial B resolution, and extends over the whole enlarged column by zero on the symbol terms. Thus the identifications are A-linear in the derived category.

## 4. Testing from the left

At a fixed B input do the opposite calculation with P. There are no special letters in the left alphabet. To see explicitly why (6) applies in this direction, a term with a nonempty left word uses its first letter. Otherwise read the product of matrices on the right until its first nonscalar letter. Each entry of this letter was included in P by the first initial-list rule. The remaining suffix belongs to D₀ and the appropriate intermediate row can be selected in forming (1). A constant term can be processed on that shorter suffix. Thus there is a direct decomposition by first letters of the left alphabet, with the constants now the rows of the input sum. Directness is read separately on each input component. The first-letter version of (5), using the left equations in opposite order of multiplication, proves the dual test in (4).

For integral formulas use the actual subgroups in (6),(7) before base change. They split by the displayed direct decompositions and are free. The weight filtrations on any coefficient span have free successive quotients, by intersection with the word filtration and inclusion into its free graded pieces. The second filtrations are direct sums. Thus all the calculations apply upon tensoring with any field, using the resulting **abstract** coefficient spaces. No embedding of a reduced integral span into a path space after reduction is needed. In particular a relation between coefficients created by reduction cannot invalidate the leading pairs in this proof.

## 5. Making the two alphabets without a quasi-inverse

We give the input for (1) when two presentations with inverses are compared to a smaller common diagram R. Use count zero for nonpositive presentations. We also allow additional letters of count one as in [the filtered version of polynomial factorization](2026-12-12-142737-factoring-the-entire-length-substitution-by-changes-of-free-generators.md#5-a-relative-version-for-additional-arrows). All ordinary tests in that case refer to the associated graded regraded by subtracting a sufficiently large even multiple of count. Require the disk test separately on both counts.

Suppose S over A and Q over B first adjoin lists of inverses by the four free blocks. There are given substitutions

    S → R,                       Q → add(R).

In the application the first identifies duplicate vertices and the second also splits off one summand in disjoint pairs. Require full faithfulness on the stated images on ordinary rings and the [ordinary diagonal disk test](2026-12-12-142737-factoring-the-entire-length-substitution-by-changes-of-free-generators.md#1-stable-polynomial-coordinates) for both maps. A chosen list of vertices on the first side selects every R type once. After the indicated splits on the second side both lists are indexed by **the same vertices** with the same labels in R.

First make (3) on the Q side, using [the vertex change formulas](2026-12-12-132203-a-finite-adjoint-pair-from-a-substitution-and-its-ordinary-derivative.md#changing-the-list-of-vertices). Namely take i₀,p₀ to be paths or sums representing the inclusion and projection and w₀ a primitive for their composite minus the identity. Send i,p to the standard matrices. Choose images for α,β by the ordinary identities. The image of pα+βi₀+w₀ is a cycle. Subtract its product on the left by the inclusion from the image of α, making the image of this expression zero. Send r,λ to zero. Thus the map factors after taking the free matrix entries with the strict splitting. Write Q′ for the resulting presentation on the common list. The two maps

    F:S → R,                       F′:Q′ → R

are fully faithful on H⁰ on these labeled vertices and pass the disk test. Indeed the defining pairs add identity disks, and the matrix entry change has just the unit pivots on i,p,pi−1 and identity on the remaining entries, as in [the factorization of insertion](2026-12-12-142737-factoring-the-entire-length-substitution-by-changes-of-free-generators.md#6-the-full-insertion). The constructions use count zero.

Here is an explicit free category U containing both S and Q′. Keep R at the chosen representative vertices. At every other vertex j add a closed degree-zero link Lⱼ from j to its representative, with four inverse blocks. At a representative use Lⱼ = 1. Include the free letters of S and Q′ independently. For each letter a:j → l of either copy take one homotopy of degree |a|−1, with differential given in its own copy by

    d h_a = F(a) Lⱼ − Lₗ a − h_(da),        h_(uv) = h_u v + (−1)^|u| F(u) h_v.   (8)

Use F′ on the second copy and count of a on h_a. The derivation rule proves the square-zero identity. Collapse the links to identities, send the homotopies to zero and use F,F′ on the respective copies. This defines a map U → R. In ordinary degree zero the links are invertible and (8) expresses every letter of the copies by conjugation. Conversely these formulas satisfy all ordinary relations because F,F′ do. Thus the inclusions of S,Q′ into U induce ordinary isomorphisms at the common list of vertices.

The relative ordinary derivative over either inclusion passes the disk test. For example hold S fixed. First remove the inverse blocks by their one-sided pivots. In the Q′ copy the symbols of a and h_a pair by the left factor −Lₗ. In detail, modulo the subcomplex on R, the links and the S homotopies, filter the Q′ pairs in letter order. The other terms of the differential involve earlier pairs. The remaining complex is exactly the cone for the S diagonal comparison to R with common vertex disks removed. To see it, identify copies by the links at the coefficients. In the cone put the vertex generators in degree one and the letter generators in their own degrees before suspending the S column. The representative vertex in that column maps identically to its R vertex. Subtract it from the duplicate vertex generators and cancel those identity disks. What is left consists of the R letters, one difference for each duplicate and one suspended S letter. The duplicate difference corresponds to the variation of Lⱼ. In the row for a the first term of (8) gives the derivative of F(a), the last gives the negative of the suspended differential, and the two link terms give

    F(a) δLⱼ − δLₗ a,

with zero at representatives. These are exactly the vertex boundary entries up to choice of signs on the differences. Entries with an undifferentiated h vanish in the regraded ordinary calculation. This proves the identification and the test. The other inclusion has the identical proof with the copies interchanged.

Apply §§2–3 of [the free generator calculation](2026-12-12-142737-factoring-the-entire-length-substitution-by-changes-of-free-generators.md) to these two relative presentations. Those steps only require a free inclusion with ordinary isomorphism and the relative disk test. Add both finite sets of identity stabilizations from the outset. We get two polynomial coordinate systems over S and Q′ for the stabilized U, each with a collection of left and right equations having zero old term.

We need all new equations over S to be left equations and all over Q′ right equations. For each unwanted right equation over S with matrix x, add a right equation with inverse matrix modulo the relations. Together they become identity disks by the three shears and boundary correction of [the transfer of equations](2026-12-12-142737-factoring-the-entire-length-substitution-by-changes-of-free-generators.md#4-moving-every-left-equation-across-5). On the Q′ side this added equation is already right-handed. Its matrix can be replaced by the corresponding degree-zero representative over Q′. The two matrices agree modulo a boundary dP in U, so changing the lower letters by the upper letters times P with the appropriate sign does this exactly. The same procedure for each unwanted left equation over Q′ adds an allowed equation over S. These changes fix the original copies before stabilization. All the primitives use the ordinary inverse identities and (8). The result has the two required polynomial coordinate systems.

## 6. Matching the matrix entries at a split

One detail is needed to have a presentation W as in §1. The new right equations over Q′ may initially be specified at individual summands of ρ(b). We show that we can take them to be the entries of whole systems **before** splitting.

For a row with dH = Y x and common target j, enlarge the source and target lists of x by the same sum of E vertices and extend x there by identities. Take enough copies for each C occurrence in either list to be grouped with an E. Both lists are now images of unsplit lists. This just adds identity disks at j. If the common target j is C, add the same row at E together with a row on the inverse matrix there. These last two rows together are polynomially equivalent to identity disks by the same three shears. The C and E copies of the original row now form a single row with target E ⊕ C, and the inverse row has target E. All these stabilizations can be present as identity disks in the left alphabet. For each resulting x lift its matrix entries over the unsplit presentation by the component selectors of §2. They are closed of degree zero in count zero. The lift is invertible in the ordinary category by full faithfulness of the matrix entry change. Taking its row of (2) and then splitting gives exactly the required free entries. This supplies W and the two alphabets of §1.

For modules pulled back along U → R use zero on the extra stabilization pairs originally added to U and on the upper and lower letters of the new complementary equations before their changes of coordinates. This is possible since the upper letters are closed and the lower differentials use just the upper letters. One can do the same for the identity stabilizations of this section. Thus the specified S and Q actions on the original letters are the two restrictions from R. The matrices in the row tests act invertibly up to homotopy, by their defining equations or by the ordinary inverse identities witnessed in count zero.

## 7. Using (1) twice for ARC

Take A = B to be the [signed square with two horizontal slices](2026-12-12-141425-a-signed-orbit-inside-one-square.md#2-one-change-to-a-differential), using the six-vertex leaf. It has 36 vertices. Count the letters added between slices, and use count zero elsewhere. Take S by inverting the links and gate matrices on both coordinates, with inverse blocks in every slice. Take R to be the folded square including the added letters, with the folded image of the distinguished path w. Make two choices of Q by inverting also the two [deletion tests](2026-12-12-133009-a-finite-field-arc-construction-using-only-words-derivatives-and-finite-cones.md#2-the-two-ordinary-calculations-for-insertion) in just the first or just the second coordinate. Use the maps into R by folding on S and folding followed by insertion in that coordinate on Q.

We check the one-coordinate variant explicitly. The ordinary categories on the square are the tensor products of the ordinary leaves after the indicated tests. The inverse in the shifted coordinate is ordinary deletion, and on the other coordinate one just identifies the links and definitions. The [tensor derivative](2026-12-12-133009-a-finite-field-arc-construction-using-only-words-derivatives-and-finite-cones.md#3-the-punctured-square-and-its-derivative) uses the derivative of insertion on one factor and the identity on the other after folding. The omitted joint root slot still compares by identity. On the added letters the horizontal comparison of the [two substitutions](2026-12-12-141425-a-signed-orbit-inside-one-square.md#3-the-two-substitutions) uses the leaf comparison when shifting horizontally and just the folded horizontal identity when shifting vertically. In the latter case the second root is fixed. The folded w is fixed in either case because each insertion fixes the root, g and η. Thus the two ordinary disk tests are exactly the [separate calculations by count](2026-12-12-141425-a-signed-orbit-inside-one-square.md#4-counting-the-added-arrows). They use single-sided pivots, elementary operations and identities, with integral witnesses. In each shift the state in the chosen coordinate expands to state plus root. For each layer and opposite vertex these are disjoint pairs E,B′. After splitting, the vertex lists agree with the same labels over R. This is why we shift one coordinate at a time.

Write Uᵢⱼ for the restrictions of the two length marks with the added arrows zero. The two kernels of (1) give tensor functors G₁,G₂ with right adjoints F₁,F₂, satisfying

    F₁ Uᵢᵢ ≃ U_(i+1,i),         F₂ U_(i+1,i) ≃ U_(i+1,i+1).

Each counit returns the preceding object by (4). Thus F₂ F₁ has the required orbit and returning left adjoint G₁ G₂. The diagonally indexed marks are mutually orthogonal and have just one self-map in each of degrees 0,−1 by the square calculation. No orthogonality claim for arbitrary pairs of indices is needed.

There is also an additive size option. Use two disjoint copies of the square and let the successor go cyclically between them by F₁ then F₂. The even iterates in the first copy are Uᵢᵢ, and the odd ones in the second copy are U_(i+1,i). Different copies have zero maps. Within the second copy orthogonality and self-maps follow by adjunction from the first and the invertible counits. The returning kernel on this union is the sum of the two kernels in the reverse directions, so its size before resolution is the sum of the two sizes. One can take the right adjoint and then the [ordinary line](2026-12-12-113513-one-line-realizes-both-a-dg-algebra-and-its-successor.md) on either choice. All diagrams, resolutions and lists can be used over the integers. This gives one ordinary algebra and module working after tensoring with every field.

For example, writing n_P,n_D for the two list lengths in one step, the integral rank of (1) is at most 2 n_P n_D, since each selected row uses at most two choices of output component of a W path. This bound concerns the returning bimodule before resolutions. The polynomial changes can have many terms and no small bound on the final ordinary rank follows from the vertex count alone.
