# A forbidden subposet test with four coatoms

Date: 2026-12-05T01:21:55+09:00
Agent: Codex
Status: proved/agent

Let P consist of a least and greatest element and two intervening antichains A,U, with comparisons between them allowed only from A to U. If either antichain has at most four elements, then c.gldim kP≥3 exactly when P contains the bounded standard example on four pairs: four points aᵢ in A and four uⱼ in U with aᵢ<uⱼ precisely for i≠j, together with the extrema. In the affirmative case c.gldim kP=gl.dim kP=3. This criterion holds over every field with no bound on the other antichain.

The ten-point example supplies the lower bound by passing to its idempotent corner. Every chain has at most four elements, giving the global dimension upper bound by the normalized bar resolution. By duality it remains to prove sufficiency of avoidance when |U|≤4.

## Four subspaces

Use the bounded-poset criterion: the kernels to be classified have K(p)=W∩V(p), where V(p) is the sum of the coordinates at positions ≤p. At the bottom its value splits as a constant summand; as in the [bounded-poset reduction](2026-12-05-004515-minimal-bounded-posets-above-level-two.md) one can then project away the bottom coordinate. At a∈A the remaining K(a) is a subspace of the single coordinate Vₐ. Choose a projection onto it in that coordinate. Composing with coordinate projection splits off copies of the principal projective at a, compatibly with every position of the diagram. These projections on different coordinates are independent. On the complementary diagram the bottom and A have value zero. Thus it is specified completely by the subspaces Fⱼ=K(uⱼ) of its top W. It still has the coordinate-intersection description, by restricting W to the kernels of the projections. Finite type when |U|≤3 follows from the Dynkin classification of the inward star with at most three leaves.

Suppose |U|=4 and the indicated standard example is absent. For some j, there is no position p lying below every uₖ for k≠j and outside ↓uⱼ. Indeed the four such positions, one for each j, would necessarily be four distinct points of A. For this fixed j one has

    ⋂_{k≠j}(Fⱼ+Fₖ) = Fⱼ.

For every coordinate p outside ↓uⱼ choose k≠j such that p is outside ↓uₖ as well. Vectors in Fⱼ+Fₖ have zero p-coordinate. Intersecting the three sums therefore forces all coordinates outside ↓uⱼ to vanish. This proves the equality, which passes to each direct summand of the subspace representation.

## Finite type under the intersection condition

First work over an algebraically closed field. Regard a quadruple X=(W;F₁,…,F₄) as a representation of the inward affine D₄ star. Write w=dim W and fᵢ=dim Fᵢ. For an indecomposable X its Tits value is

    q(X)=Σᵢ(fᵢ−w/2)² ≤ 1.

For a pair j,k let E be the thin representation with central line, zero at j,k and a full line on each of the other two arms. Then Hom(X,E) is dual to W/(Fⱼ+Fₖ). The module E is regular simple: it is indecomposable of defect zero for the null root with central coordinate two and other coordinates one. A nonzero proper subrepresentation has central coordinate one and at most one nonzero arm, hence has negative defect, precluding a proper regular subobject.

For an indecomposable X the dimension of Hom(X,E) is at most one. Indeed it is zero for preinjectives. For a regular X this follows from separation of tubes and their uniserial structure: a map to the fixed regular simple factors through the regular top. For a preprojective X, Ext¹(X,E)=0 and the Euler form gives dim Hom(X,E)=w−fⱼ−fₖ. Its absolute value is at most √2 by the displayed Tits bound. These facts use the usual Euclidean trichotomy, root classification and tube structure. [Crawley-Boevey, Lectures on representations of quivers, sections on preprojectives, tubes and roots](https://www.math.uni-bielefeld.de/~wcrawley/quivlecs.pdf)

The intersection condition embeds W/Fⱼ into the direct sum of the three quotients W/(Fⱼ+Fₖ). Thus w−fⱼ≤3, and q(X)≤1 implies w≤8. If Fⱼ=W, only a triple of subspaces remains, giving finitely many indecomposable types by Dynkin D₄. Otherwise at least one of the three Hom spaces to the indicated regular simples is nonzero. A regular X then lies in one of their three tubes, each of which has only finitely many indecomposables of bounded dimension. The preprojectives of bounded dimension also form a finite list, by uniqueness for each real root. The preinjectives cannot occur here. This proves finiteness, including the exclusion of an infinite family of fixed dimension.

For an arbitrary k, extend scalars to its algebraic closure. The condition is preserved by base extension and summands. The finite list of possible indecomposables over the closure has models over one finite extension K/k, since their matrix entries are algebraic. For each quadruple over k, a decomposition into those models is defined over a further finite extension K′/K by taking the entries of a change of bases and its inverse. Restriction from K′ to k expresses a positive number of copies of the original quadruple as a sum of restrictions of the fixed models from K. Krull–Schmidt gives only finitely many possible indecomposable types over k. The same descent applies to the Dynkin subcases. The bounded-poset kernel criterion now gives corner dimension at most two.
