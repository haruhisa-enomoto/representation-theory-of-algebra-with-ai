# Dynkin cuts prove Asai for the homogenized Weyl and quantum-plane algebras

Date: 2026-11-18T11:39:41+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

**Theorem.** On the quiver with vertices 0→1→2 and arrows h,x,y on each cut, every bicompact torsion pair is functorially finite over every field for each of the following presentations, with paths written in traversal order.

- The homogenized Weyl algebra with relations hx=xh, hy=yh, xy−yx=h².
- The quantum-plane presentation hx=xh, hy=yh, xy=qyx for arbitrary q in the field, including parameters of infinite multiplicative order.
- More generally, the three-variable presentation with relations xᵢxⱼ=qᵢⱼxⱼxᵢ for i<j, with arbitrary field coefficients.

This resolves Asai on these finite three-vertex algebras, including all modules outside their localizations. It also gives positive cases beyond the representation-dimension-three theorem. In algebraically closed characteristic zero the Weyl example has representation dimension at least four, as does the quantum-plane example over any algebraically closed field when q has infinite multiplicative order. [The arithmetic lower bound](2026-11-18-113315-asai-in-representation-dimension-three-and-for-two-finite-quotients.md#the-limit-of-the-representation-dimension-bound)

## A criterion using two hereditary cuts

Let B be any split three-layer algebra, with adjacent arrows from s to m and from m to t. At each cut mark some arrows. Assume:

1. The unmarked arrows on the first cut form a disjoint union of Dynkin quivers; the same holds for the unmarked arrows on the second cut.
2. The projection of the quadratic relation spaces onto the span of paths in which both arrows are marked is zero. Equivalently each relation is a linear combination of paths with at least one unmarked arrow.

Then B admits a common arithmetic model whose representation schemes are universally open in all vertex dimensions. In particular it satisfies Asai over every field. Arrow bases may be chosen to exhibit the conditions.

To prove this, work over an algebraic closure. Specify the type L of the representation on the unmarked first cut and the type U on the unmarked second cut. Write L(a):Lₛ→Lₘ and U(b):Uₘ→Uₜ for their arrow maps. The two spaces at m have the same dimension. With these types fixed, choose the following maps:

    gₘ:Lₘ→Uₘ                         for each middle vertex,
    cₐ:Lₛ→Uₘ                         for each marked first arrow a:s→m,
    dᵦ:Lₘ→Uₜ                         for each marked second arrow b:m→t.

Require the gₘ to be invertible. Use Lₛ,Lₘ,Uₜ as the three sets of vertex spaces. A first arrow acts by L(a) if unmarked and by gₘ⁻¹cₐ if marked. A second arrow acts by U(b)gₘ if unmarked and by dᵦ if marked. The three possible products in a relation are therefore

    U(b)gₘL(a),              U(b)cₐ,              dᵦL(a).

Thus every equation is linear in the full list of unknown maps. This includes relations mixing all three types of terms. The invertibility of the gₘ is an open condition in the solution space. Conversely every B-module arises this way: identify its two restrictions with their chosen representatives and take the induced middle identifications and marked-arrow maps.

Spread the finitely many Dynkin indecomposables on each cut over a common finite-type integral base. After shrinking once they form complete lists in all geometric fibres by Gabriel's theorem and the endomorphism-rank argument. For each pair of indecomposables (Lᵢ,Uⱼ), with no equality of middle dimensions required yet, form the linear system above. There are only finitely many such systems. Localize so that their kernels are vector bundles with their prescribed fibres. For arbitrary sums L,U, the full linear system splits into copies of these pairwise blocks because the unmarked arrows act block diagonally. The invertible gₘ locus is open in the resulting vector bundle. Arbitrary frames of the vertex spaces give maps to Rep_B(d) covering every geometric point, including after all base changes. This proves universal openness and applies the [specialization theorem](2026-11-18-113109-specializing-three-layer-algebras-by-their-quadratic-relations.md#a-specialization-criterion). Free direct arrows s→t may be added.

## Integer gradings and finite intervals

Suppose B carries a grading in which all ordinary arrows have positive integer degree and the relations are homogeneous. For a finite integer interval I, the algebra for graded modules supported in I has vertices (v,j), j∈I, and an arrow (v,j)→(v′,j+deg a) for each arrow a whose endpoints are in I. Its relations are the translates of the original relations with endpoints in I. Positivity ensures every intermediate degree of such a path also lies in I. The [finite-window theorem](../CLAIMS.md#17-positive-gradings-reduce-asai-to-finite-acyclic-windows) shows that if B has a bicompact pair failing functorial finiteness over the algebraic closure, all sufficiently wide intervals starting at zero inherit a failing pair. Hence the two-cut criterion need only hold on every such interval; it need not hold on the original quiver.

For a single source, middle vertex and sink, if there are two unmarked arrows on a cut and their degrees differ, every finite lift of the unmarked cut is a disjoint union of Dynkin A quivers. Each vertex has degree at most two in the underlying undirected graph. On a hypothetical simple cycle the two edge types would alternate, and each pair traversed in the same direction from source row back to source row changes the grade by the same nonzero difference. The cycle cannot close. Zero or one unmarked arrow also gives Dynkin components. Mark the translates of the original marked arrows. A relation avoiding paths of two marked arrows continues to avoid those paths in every lift.

For the Weyl algebra give h,x,y degrees 2,3,1 respectively on both cuts. The degrees make xy−yx=h² homogeneous. Mark x on both cuts. The two remaining degrees differ and no relation uses x². Thus every finite interval satisfies the criterion. The same choices work for hx=xh, hy=yh, xy=qyx including q=0. For the multiparameter presentation give the three variables any three distinct positive degrees, the same on both cuts, and mark one variable on each cut with the same index. All the relations are homogeneous and use distinct variables. This proves the theorem over algebraically closed fields in every characteristic. Scalar extension of a hypothetical counterexample from any original field preserves bicompactness and reflects functorial finiteness, giving the stated arbitrary-field scope. [Scalar-extension theorem](2026-11-18-112632-scalar-extension-and-the-three-layer-test-over-each-field.md#changing-scalars-on-a-given-pair)

The earlier [Weyl localization theorem](2026-11-18-074019-weyl-localization-excludes-all-common-orthogonals.md) used the symmetries of the first Weyl algebra to exclude common orthogonals with invertible homogenizing arrows. Here the finite windows exclude every bicompact counterexample on the original three-vertex algebra, even though its own relative representation spaces fail the universal-openness test.

## A tensor without a distinguishing integer grading

The reduction to Dynkin paths does not apply to every balanced three-vertex tensor. For example, in characteristic zero take the relations yz+2zy+3x² and its two cyclic permutations. A pair of nonzero scalar arrow vectors, up to separate rescaling, is a point of a closed subset of two projective planes cut out by these three bilinear equations. Its projection to either plane is the smooth cubic x³+y³+z³−6xyz=0. Indeed the matrix on the second vector has rows (3x,2z,y), (z,3y,2x), (2y,x,3z). Its determinant is −6 times the indicated cubic; transposing the role of the vectors exchanges the coefficients 1 and 2 and gives the same determinant. The partial derivatives have no common projective zero on this curve.

An integer grading fixing the vertices gives a multiplicative-group action on the two arrow spaces preserving the bilinear equations. Each orbit of a point of either smooth cubic gives a map from the multiplicative group to that cubic. It extends to a map from the projective line by properness and is constant since a smooth plane cubic has genus one. Thus the induced projective transformations fix each cubic point. The cubic contains a projective frame, so each transformation on either arrow space is scalar. This excludes distinguishing two arrow degrees on either cut, in any choice of bases. It identifies a concrete obstruction to this particular grading argument without deciding Asai on the cubic example.
