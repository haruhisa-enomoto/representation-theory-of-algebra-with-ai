# Preserving second extensions of simple modules through arbitrarily many iterations

Date: 2026-12-12T11:43:47+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

**Theorem.** Fix any field and any positive integer N. There is a finite-dimensional split directed algebra A, with a k-linear exact fully faithful endofunctor F on its finite modules whose proper image is closed under extensions, such that for all simple modules S,T and 1≤i≤N the natural maps

    Ext²(S,T) → Ext²(FⁱS,FⁱT)

are isomorphisms. The dimension vectors of all the FS are identical and constant positive at every vertex. Consequently F does not extend to a fully faithful endofunctor of the bounded derived category. Indeed its simple matrix has rank one whereas the Euler matrix is unitriangular up to vertex order.

We use a longer version of [the three-vertex construction](2026-12-12-112521-a-proper-wide-copy-of-an-entire-three-vertex-module-category.md). The number of vertices depends on N. The point is that one can transport the dependencies among relations for a prescribed number of iterations by reserving enough path length. We do not obtain preservation of all second extensions for a single F.

## Assignments to relations

Use left modules, products in composition order. For a quiver algebra with a given list of quadratic homogeneous relations, and modules X,Y, define Dₗ(X,Y) for l≥2 as follows. Give each relation f:s→t a value λ(f):Xₛ→Yₜ. Require that

    a f b ↦ Y(a) λ(f) X(b)

defines a linear map on the span of all these expressions in the free path algebra, separately for each pair of endpoints, for paths a,b with |a|+2+|b|≤l. In particular all linear dependencies in that span must hold for the values. Divide by assignments given by differentiating the relations with arbitrary arrow variations Xₛ→Yₜ, evaluating the letters to the left on Y and those to the right on X. This is the derivation rule into the bimodule Homₖ(X,Y). Such assignments respect the dependencies since the relations vanish on X and Y. For a unital scalar presentation with equations of degree at most two use the same rule in the free unital algebra, charging two for every listed equation including linear ones, and varying letters with derivative zero on 1. We specify the presentation as a superscript when needed. We will also evaluate assignments on consequences belonging to the stated span. An expression in that span is said to have a proof of cost at most l. Multiplying a proof by words adds their lengths, and a linear combination uses the maximum cost.

If there is no path of length greater than d, D_d for the homogeneous presentation is Ext². To recall the argument, write P for the path algebra, I for the relation ideal and R=P/I. An assignment before quotienting by variations respects the two endpoints. With all lengths allowed it is just a bimodule map I/I²→Homₖ(X,Y), since all expressions a f b have the prescribed values and these vanish on I². The exact sequence for the diagonal bimodule of R starts

    0 → I/I² → R ⊗₀ arrows ⊗₀ R → R ⊗₀ R → R → 0,

where ⊗₀ uses the vertex algebra and the left map differentiates paths. Indeed the two-term diagonal resolution of P is exact by cutting each path at its successive vertices and arrows. Tensor it over P on both sides with R. The first homology is Tor₁ᴾ(R,R)=I/I² by the quotient sequence, with the indicated map from the telescoping differences of the successive cuts. The last three terms are projective on the right and the sequence splits on that side. Tensor with X and take Hom into Y to get the asserted description.

For simple modules on a line with arrows only between successive vertices, Dₗ=Ext² for every l≥2. The arrow actions vanish and every inserted relation with a nonempty outside path gets value zero. Homogeneity separates these from the original linear dependencies in degree two.

## A bounded change of scalar presentation

Suppose two scalar presentations P and T as above are related by substitutions a:T→P and b:P→T on free algebras, inducing inverse isomorphisms on the quotients. Suppose that the following data have a common bound h.

* The degrees of the two substitutions on letters.
* The costs of proofs of the substituted equations in the other presentation.
* The costs in P of proving a b(x)−x for every P-letter x.

For some constant c depending only on h, and l≥c j with j≥2, pullback along a gives an injection

    Dₗᴾ(X,Y) → Dⱼᵀ(X,Y),                                      (1)

where the modules on the right are transported by a.

In fact for a T-equation f take λ(a f). In any dependency tested at j the substituted expressions have cost at most (j−2)h+h. The derivation rule is preserved by substitution. For injectivity suppose the pulled-back values come from a variation δ on T. In P compare λ(a b(f)) to λ(f) for each equation f of P. Express b(f) as a consequence of cost at most h in T and substitute the proof into P at cost at most h²+h. As the values on each T-equation are those of δ, the result is δ(b(f)). This uses no assumption j≥h. On the other hand telescope the difference a b(f)−f one letter at a time. Each replaced letter gives the variation λ(a b(x)−x), since on modules the two letter actions agree. The proofs here cost at most 2h+2. Thus λ(f) itself is the variation obtained by subtracting this latter variation from δ b. Taking c=(h+2)² suffices.

## Passing through matrix units

For a line algebra A with quadratic relations use a scalar presentation T of the matrix algebra over A with r copies per vertex. More explicitly take a full system of size r matrix units at each vertex, cross-block products zero, sum of diagonal units 1, and put the arrows in their indicated first corners. Require both support equations for each arrow x,

    eₜ x=x,      x eₛ=x

with e the appropriate first diagonal units, and impose the given relations on the arrows. Reduction by the matrix units identifies this algebra with Mᵣ(A). With the corresponding modules X′,Y′ we have for j≥2

    dim Dⱼ₊₃ᵀ(X′,Y′) ≤ dim Dⱼᴬ(X,Y).                              (2)

Here are details to account for redundant equations. By a variation make the values zero on the matrix unit equations. For a direct proof, lift each basis unit of the semisimple algebra S=∏ᵥ Mᵣ(k) by its letter, writing this linear section into the free algebra as σ. Apply λ to σ(p)σ(q)−σ(pq) to get c(p,q) in H=Homₖ(X′,Y′). The two expansions of a triple product give the Hochschild cocycle identity using cost three. For the separability tensor Σ aᵢ⊗bᵢ=Σᵥ,ᵢ Eᵛᵢ₁⊗Eᵛ₁ᵢ, put h(p)=Σ aᵢ c(bᵢ,p). The cocycle identity and the centralizing identity of this tensor give c(p,q)=p h(q)−h(pq)+h(p)q. Vary the unit letters by h and subtract. This also kills the equation σ(1)−1 by comparing σ(1)²−σ(1) with σ(1)(σ(1)−1) and (σ(1)−1)σ(1), since σ(1) acts as 1.

For an arrow let a,b now denote the values on its two support equations in the displayed order. The idempotent identities and expansion of eₜ x eₛ in the two orders, again of cost at most three, give

    eₜ a=0,       b eₛ=0,       a(1−eₛ)=(1−eₜ)b.

The variation −a−eₜ b on x realizes both. After subtracting, values on arrow relations are supported in the correct corners, by multiplying at the two ends and using the support equations. They give an assignment for A with all the required dependencies through j. For a dimension argument use the linear subspace of normalized assignments before dividing by variations. It maps onto the original quotient, and any normalized assignment inducing a variation for A is itself a variation by taking those arrow variations in the first corners. This gives (2).

## Placing a scalar presentation along a line

Let P be a scalar presentation and d≥3. Form A=A_d(P) by the rule in [the three-vertex note](2026-12-12-112521-a-proper-wide-copy-of-an-entire-three-vertex-module-category.md#two-copies-of-each-letter), now with d consecutive steps and the same relations on each consecutive pair of steps. Inverting the d arrows u identifies the resulting subcategory with modules over the algebra of P. Put X*,Y* for the images of P-modules X,Y, identifying all u with identities. For 3≤l≤d we have

    dim Dₗᴬ(X*,Y*) ≤ dim Dₗᴾ(X,Y).                                 (3)

First normalize to zero the values on u x−x u at each adjacent pair by varying the copies of x, successively solving difference equations along the line. For a scalar equation its homogenizations on any two neighboring pairs then have the same value. Indeed multiply on opposite ends by u and slide u past the letters in each term, which only uses the commutations through length three. These common values satisfy the required dependencies of P. For a dependency through l put each expression on the same interval of length l, padding at one end by u. Moving all u to that end leaves zero, since the coefficients of each dehomogenized word sum to zero. All moves use zero-valued commutations with total length at most l. If the common values are a variation, make that variation on all copies simultaneously and leave u fixed. As in (2) this proves (3) by using normalized assignments.

## A uniform bound for the two presentations

For every d≥3 we construct P such that its algebra is Mᵣ(A_d(P)), with substitutions satisfying the three bounds before (1) for an **absolute** h. Both d and the eventual r may be large. We give details since allowing h to depend on d would not suffice.

Use the matrix-unit and array construction of [the three-vertex note](2026-12-12-112521-a-proper-wide-copy-of-an-entire-three-vertex-module-category.md#fixed-matrix-units-and-controls). Blocks are now v=0,…,d, with one set of input arrays per step. There are still five tensor positions per block, each of size m, so r=m⁵. Keep the same types of matrix units, auxiliary operations, and four control matrices. Include zero products between units from distinct blocks. Use four positions and a temporary fifth to test the homogenizations on **each** consecutive pair. The scalar list tested by the three matrices D,L,R is the whole list of scalar equations for P, repeated as a test on each pair. Take m larger than the sizes of the finished scalar lists and assign the entries of the controls last, exactly as in the earlier construction. In particular m may depend on d.

There is one adjustment to keep the lengths bounded. The named scalar letters whose labels have to be selected individually in the indexed tests now grow in number with d. Assign each such letter a label i and a distinct companion label j, using disjoint pairs outside label 1. At j prescribe one new letter, block diagonal on the whole space, acting on position one by the permutation (1 i j) in every block. Its definition is the corresponding sum of first-position E units over all blocks. The new prescription is an indexed equation. To test it, in a step use the arrow in the label array at j on one side. On the other side sum the corresponding two-index E arrows with the entries of this permutation as weights, then homogenize. The weights are read using the same permutation letter itself on the temporary fifth position, by the copy and reverse-copy rule. One or two applications of the permutation and its inverse now select both i and j. Thus this prescription needs no further individually named letter. This is the only additional type of indexed equation.

Use single linear equations for sums with arbitrarily many summands. When products are needed, take successive definitional letters as in the earlier construction. The depth of these definitions is bounded independently of d,m. In detail, the indexed formulas use products of at most two input entries, tests on at most four positions and sums over those positions, with a bounded number of interchanges, copies and selectors. Summing over blocks is one linear operation. The combined scalar test uses the same three matrix weights on its four positions, independently of the numbers of equations and terms. The input letters and their unindexed selected values are subject to the support and intertwining tests and the links to first corners. Every other operation is a prescribed matrix or a formula of the bounded depth just described. No chain of substitutions runs along the line of d steps. As before the total number of the scalar letters and the expanded scalar terms for fixed d is independent of m. This constructs the desired finite lists. The verification by taking first corners now gives the equivalence on modules at all d.

For the substitution a:T→P take a full matrix unit in a block to the product of its five position units. Take an arrow to the first-to-first entry of its specified array. Explicitly, for a tag tuple I (with 1 in unused positions) the entry of X at I is represented by

    Eᵗ(1,I) X Eˢ(I,1),

where 1 denotes the all-first tuple and each E here is the indicated product of five letters. For the reverse substitution b:P→T take each position unit to its actual sum of full units. The arrays are diagonal matrices of arrows, with zeroes on unused tags. Their unindexed values are copies of the selected arrows. Use the prescribed matrices and the indicated expressions in these letters for all remaining letters.

We verify that proofs of the stated equations under these substitutions have bounded cost, as opposed to just verifying them on modules.

* In T one can reduce an expression of bounded degree in units and first-corner arrows to matrix entries of paths at bounded cost. Multiply successive units, insert the corner supports beside arrows and use matrix multiplication. Each step uses only a bounded increase of length. The expressions substituted for the P-letters have bounded degree by the depth bound. In the final tests the nonzero matrix entries after reduction are the original quadratic line equations or linear combinations of them, with outside matrix units. This proves the bound on b applied to the P-equations.
* In P the products of five position units satisfy the matrix-unit laws at bounded cost. Reordering positions, multiplying and inserting block sums take place in words of bounded length, using all sums linearly. To pass to entries in an input or selected array, multiply its support, intertwining and copy equations on both sides by full units and expand by matrix multiplication. These are a linear system over k on the entries of that array. Its scalar solution space consists exactly of the diagonal arrays with inactive positions factored out, as proved by the intertwining and copy tests. Every linear equation expressing that description therefore lies in the row span of the system. Taking linear combinations has no extra cost. This observation avoids using high powers of the cyclic permutation to prove intertwining with all units. Thus the expression for every array in terms of its specified arrow entries has a proof of bounded cost. The unused tags give zero by the J test. Taking entries of the first-corner links proves the same assertion for the selected values. For each remaining scalar operation the assertion follows by evaluating its bounded-depth formula. These reductions prove a b(x)−x at bounded cost for every P-letter x.
* Finally, substitute these expressions in the tests in P and take first-corner entries. The homogenized indexed equations follow by the position-by-position operations. In the combined scalar test the q-th entry after summing over the other three indices is exactly the homogenization of equation q, by the assigned coefficients. This proves a applied to the T-equations, including the arrow support and line relations, at bounded cost. Only a fixed number of rounds of entry expansion and substitution are involved. In each round one may replace arbitrarily many separate terms by linearity, and the cost depends on the maximal word length and previous proof bound alone.

Thus h is uniform. Both substitutions induce inverse isomorphisms, by the entry descriptions or directly by evaluating b a on the matrix units and the arrows. In this argument cost bounds do not assert uniform bounds on the number of letters, equations, or summands in a proof.

## Iteration

Fix c≥1 integral as in (1) for this uniform h. Choose l₀=2, lᵢ₊₁=c(lᵢ+3), and d=l_N. Construct the algebra on this line. Write F for the matrix equivalence followed by restriction to the line with all u invertible. By (3), (1) and (2) we have for every pair of modules and 0≤i<N

    dim D_(lᵢ₊₁)ᴬ(FX,FY) ≤ dim D_(lᵢ)ᴬ(X,Y).

The choices of l ensure all the required intervals exist. The assignment spaces only decrease with increasing bound because values on the defining relations determine an assignment. Thus for n≤N the dimension of Ext²(FⁿS,FⁿT) is at most that of D₂ᴬ(S,T)=Ext²(S,T). On the other hand the induced map on Ext² is injective. For completeness, splice extensions at Z beginning with 0→T→U→Z→0. If the splice dies after F then the extension by FZ lifts to one by FU. The lift descends since the image is extension closed and F induces isomorphisms on first extensions, so the original splice vanishes. Iterate this argument. This proves the theorem.

The method spends a fixed multiplicative length bound at each iteration. It supplies neither a fixed algebra with the comparison through all iterations nor an argument for fullness in higher degrees. Both issues matter in using a localization toward Gorenstein symmetry.
