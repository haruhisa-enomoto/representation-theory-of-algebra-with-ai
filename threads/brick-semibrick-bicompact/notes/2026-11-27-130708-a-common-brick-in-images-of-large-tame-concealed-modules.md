# A common brick in the images of large tame concealed modules

Date: 2026-11-27T13:07:08+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Let k be algebraically closed, H a tame concealed k-algebra and A a finite-dimensional E-finite k-algebra. Let F:mod H→mod A be any nonzero exact k-linear functor between finite-dimensional module categories. There exist a single A-brick Z and a bound b such that **for every indecomposable H-module U of length greater than b, FU has Z both as a quotient and as a submodule**. In particular every nonzero composite from FU onto Z and then into FV gives a map of rank at most dim Z, for arbitrary pairs of sufficiently large indecomposables U,V. Fullness, a covering group and a restriction on repeated vertex labels are unnecessary.

## From homogeneous quasi-simples to one finite brick

Write Eλ for the homogeneous quasi-simples of H. Their common dimension vector h is sincere. Exactness implies that all FEλ have the same nonzero composition class: a nonzero exact functor is nonzero on at least one simple. By the [equal-class Hom criterion](2026-11-22-074631-short-proofs-of-the-brick-finiteness-equivalences.md), Hom(FEλ,FEμ)≠0 for every pair. A map of least positive image length for that pair has brick image, since a nonzero noninvertible endomorphism of the image could be inserted between its quotient and inclusion to reduce this length. All these bricks have a common bound on ordinary dimension, and E-finiteness gives finitely many possibilities.

For a possible image Z take the parameters where FEλ surjects onto Z and, separately, those where Z embeds into FEμ. The products of these two sets, as Z varies, cover all pairs. Some Z has infinitely many parameters on each side: otherwise remove the finitely many parameters in all finite first sets and all finite second sets to produce an uncovered pair. Fix this brick Z.

The functor F has finite-dimensional left and right adjoints L and R. Indeed right exactness expresses F as tensor with the finite bimodule F(H), using projective presentations, and exactness makes that bimodule projective on the H-side. The usual Hom and projective-dual tensor formulas give both adjoints. Let P be the sum of the preinjective summands of RZ and J the sum of the preprojective summands of LZ. There are maps
```
FP ↠ Z ↪ FJ .
```
For the first, a quotient FEλ→Z corresponds to Eλ→RZ. For all but finitely many λ the latter map lands in P by separation and Hom-orthogonality of distinct tubes. The counit on FP must be epic. Dually, for all but finitely many parameters the adjoint of Z→FEμ factors through the projection LZ→J. Hence the unit followed by that projection under F is monic. In particular P,J are nonzero.

## Large indecomposables over H

For every fixed nonzero sum P of preinjectives, every sufficiently large indecomposable U surjects onto P. Dually every sufficiently large U contains any fixed sum J of preprojectives. We give details since allowing all tubes and both transjective components simultaneously matters here.

Write ∂(w)=⟨h,w⟩ for the Euler defect and a=length(U)/length(h). Uniformly over indecomposables U, dim U=a h+O(1) coordinatewise. This is Euclidean Coxeter growth on the finitely many projective and injective orbits. In a tube every complete period of quasi-simple factors contributes h, and the residual vectors in the finitely many exceptional tubes form a finite list. For the directional growth and tube decomposition see the [tame concealed covering argument](2026-11-22-104124-tree-bricks-over-brick-discrete-monomial-algebras.md).

For any fixed preinjective P′, as U becomes large,
```
dim Hom(U,P′) = a ∂(dim P′) + O(1).
```
In fact Ext¹(U,P′) vanishes eventually by Auslander–Reiten duality: a fixed preinjective has finitely many indecomposable successors, and thus cannot map to τU for large U. This finite-successor property is recalled in [Ringel, Minimal infinite submodule-closed subcategories, §4](https://www.math.uni-bielefeld.de/~ringel/opus/take-off-final.pdf). Higher extensions vanish as well. A syzygy is a submodule of a sum of projectives and has only preprojective summands by separation. The same duality gives Ext¹ from such a syzygy to a preinjective or regular target equal to zero. The Euler formula proves the estimate.

For targets T of bounded length with no preinjective summand, dim Hom(U,T) is bounded uniformly over such T and indecomposable U of large length. There are finitely many bounded preprojectives, each with only finitely many predecessors. For regular targets, a preinjective source has zero Hom. From a preprojective source use separation and the Euler form as above: the target has zero defect, its vector is bounded, and the deviation dim U−a h is bounded. For a regular source use orthogonality of the tubes and the uniserial description in one tube, which bounds the Hom dimension to an indecomposable target by its quasi-length. Finite direct sums preserve uniform boundedness at fixed target length.

For every proper submodule K of P let K′ be its preinjective direct summand, possibly zero. The nonzero quotient P/K′ has only preinjective summands by separation, so ∂(dim K′)≤∂(dim P)−1. There are finitely many choices of isomorphism type for K′ at this bounded length. The preceding bounds give
```
dim Hom(U,K) ≤ a(∂(dim P)−1) + O(1)
```
with one constant for all K. The varieties of submodules of the fixed P have bounded dimension, since they lie in a finite collection of products of ordinary Grassmannians. The incidence variety of pairs (K,f), with K proper and im f⊂K, has dimension bounded by the last displayed bound plus this fixed Grassmannian bound, by the fibre dimension estimate. For large U its projection cannot fill Hom(U,P), whose dimension is a∂(dim P)+O(1). An epimorphism U→P exists. Vector-space duality yields a monomorphism J→U for each fixed preprojective J (the opposite of a tame concealed algebra is tame concealed). Applying F and composing with the counit and unit maps proves the theorem.

## Consequence for a brick meeting a critical piece

Suppose a finite algebra D contains a full convex tame concealed piece H and comes with an exact k-linear functor G:mod D→mod A nonzero on H. Use the theorem for the restriction of G along extension by zero from H. Let N be a D-module with GN a brick, and take its largest quotient Q and largest submodule S supported on H. If dim GN>dim Z, there cannot be both a summand U of Q and a summand V of S above b. Otherwise the composite
```
GN ↠ GU ↠ Z ↪ GV ↪ GN
```
is a nonzero noninvertible endomorphism. Thus the one-sided length bound on summands holds even for the [faithful finite algebras obtained by repeated covering and quotient](2026-11-27-125512-finite-simply-connected-algebras-carrying-individual-bricks.md), where the entire functor back to A can be a sequence of different covers. The [regular-cover defect inequalities](2026-11-27-125858-truncations-of-a-brick-at-a-tame-concealed-piece.md) give an explicit version from a single overlap. This places no bound on the total multiplicity of small summands. Uniformity for a fixed source algebra is given below.

## Uniformity over functors and a consequence for Démonet

Fix the basic algebra H and a positive integer d. The length bound b can be chosen for all E-finite basic targets A over k and all nonzero exact F with dim F(Sᵢ)≤d for the simple H-modules Sᵢ. Indeed dim Z≤d·length(h), where length(h) is the sum of the null-root coordinates. For the right adjoint,
```
dim RZ = Σᵢ dim Hom_A(FPᵢ,Z) ≤ d²·dim H·length(h).
```
The equality uses the indecomposable projectives Pᵢ of H. For dim LZ the same estimate follows by using the indecomposable injectives Iᵢ and Hom_A(Z,FIᵢ). The fixed bound on total dimension permits only finitely many possible sums of preinjectives P and of preprojectives J up to isomorphism in mod H. Take the maximum of the epimorphism and monomorphism thresholds for these finitely many types. In the covering application all the functors preserve ordinary total dimension, so d=1.

Consequently Démonet holds for any algebra A over k with the following property. There are finitely many tame concealed algebras H₁,…,Hᵣ and one d such that every sufficiently large brick of A is the image of an indecomposable under some exact k-linear functor from one of the mod Hᵢ taking simples to modules of dimension at most d. The functor can vary with the individual brick. Under E-finiteness the finitely many sources give a common b and a bound on dim Z. If dim U≤b then dim FU≤db. Otherwise a brick FU with the exhibited submodule and quotient Z must be isomorphic to Z, so it too has bounded dimension. Brick-discreteness gives the conclusion. Containment of a convex tame concealed subcategory in the faithful algebra of a brick does not put the whole brick in the image of that subcategory; the distinction matters when applying this criterion to the general problem.
