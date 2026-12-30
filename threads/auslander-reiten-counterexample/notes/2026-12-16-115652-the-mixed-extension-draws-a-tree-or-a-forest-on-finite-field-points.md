# The mixed extension draws a tree or a forest on finite-field points

Date: 2026-12-16T11:56:52+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let C be the graded mixed coordinate ring of an exceptional extension of polynomial endpoints as in the [classification](2026-12-16-115321-polynomial-endpoints-force-small-projective-schemes-and-linear-resolutions.md). For any field extension K, use the bipartite graph with disjoint vertex sets V(K), W(K) and an edge x—y for each (x,y) on the affine cone Z(K) of C. Include both zero vertices and their edge.

This graph has no cycles. Over an algebraic extension of a finite field there is a dichotomy.

* If all geometric components are linear, the graph is a spanning **tree** over every extension, even infinite ones. Its diameter is at most 3^(q+1)−1 with p=dim V≥q=dim W.
* With an irreducible quadric, necessarily p=q, the graph over 𝔽_Q has exactly

      1 + Q · #{u∈𝔽_Q^(p−1) : D(u)≠0}                                    (1)

  connected components for a nonzero homogeneous quadratic form D in p−1 variables. Here the base is a finite field and 𝔽_Q is any finite extension. Every such form D occurs. Thus this case already allows the arithmetic of arbitrary quadrics.

The dichotomy concerns successful extensions. There is also a converse for the tree case in §4.

## 1. Why there are no cycles

A finite alternating cycle of edges would give a nonzero linear functional on functions of the edges by alternating summation, also in characteristic two. It kills every f(x)−g(y). All polynomial functions on Z are of this form by separation including constants. On the other hand polynomials interpolate arbitrary values on the finite set of distinct edges by the Chinese remainder theorem. This contradiction proves the assertion over every field extension.

## 2. The linear components

First, all the steps of the [classification](2026-12-16-115321-polynomial-endpoints-force-small-projective-schemes-and-linear-resolutions.md#2-the-classification-for-reduced-cones) descend over a field algebraic over a finite field. In the graph case the first plane can be chosen over the field. If it were exchanged with a conjugate, both top planes would have p=q and dominate V. At least one dominates W, so both would also dominate W. The transition between two invertible graph maps is then invertible, which is impossible since the first linear step requires a nonidentity T with T^(r+1)=T^r. In the quadric case the top component is unique and the two common coordinate subspaces descend. Each subsequent component is the unique top remaining one, hence descends. For linear spaces this can also be seen by uniqueness of row reduction, and for the quadric by normalizing one nonzero coefficient in its span.

Starting with a graph y=Lx, the first components of the bipartite graph are stars indexed by W(K), including singleton vertices. Their index at x is Lx and at y is y, exactly the two maps β,α of the classification. Suppose at a later stage the connected components are indexed by R(K) through the current maps β,α. If the next linear component has dimension r, it contributes one new edge between w and Tw in this contracted graph for each nonfixed w∈R(K). Indeed one restriction to that component is an isomorphism and the old edges on it are exactly the equalizer.

The new edges form trees directed toward the fixed points, since T^r is idempotent with image ker(1−T). Its fibres are the cosets of (1−T)R. All these statements persist under scalar extension. Hence the new indices are the quotient required in the classification and the induction continues. At the terminal quotient there is only one connected component. This proves connectivity as well as the tree description.

For the diameter let r′ be the next dimension. On the nilpotent summand of dimension r−r′ the nilpotence index is at most r−r′. The diameter of the tree of old components just joined is therefore at most 2(r−r′). If each old component has diameter ≤b, the new bound plus one is at most (2(r−r′)+1)(b+1). Start with b=2 and use 2a+1≤3^a and the telescoping sum of dimension drops. This gives the stated bound independently of the size of the field.

## 3. The quadric and its missing edges

In the initial quadric u=u′, F(u,v,w)=0, the binary form at u=0 has a nonzero vw term and at least one zero square coefficient. Interchange v,w if necessary. Translating the variable whose coefficient multiplies w by a linear form in u, and scaling, writes the equation as

    v w = H(u,v),                 D(u)=H(u,0).

The change preserves the count for each u. Irreducibility gives D≠0, since otherwise the equation would factor by v. Above fixed u there are Q−1 choices with v≠0, each giving one w. There are Q more edges at v=0 exactly if D(u)=0. Thus the initial count is 2Q^p−Q^(p−1)−Q N, where N counts u with D(u)≠0. Every further component adds Q^r−Q^r′ edges by its intersection condition, a total of Q^(p−1)−1. Since this is a forest on 2Q^p vertices, (1) follows. A nonzero homogeneous quadratic has a nonzero value already on a basis vector or a sum of two basis vectors, also over 𝔽₂.

Every nonzero D is realized by u=u′, vw=D(u), together with v=w=0, u′=0. The same primitive linear-in-w argument and separation proof as in [the nonlinear example](2026-12-16-115321-polynomial-endpoints-force-small-projective-schemes-and-linear-resolutions.md#8-two-examples-beyond-the-axes) apply. By [ordinary realization](2026-12-16-115551-ordinary-realization-of-every-mixed-coordinate-ring-at-polynomial-endpoints.md) these examples are actual mixed extension rings of marked finite modules over finite-dimensional algebras.

More generally, the counting proof works in the Grothendieck ring of varieties whenever the component description is split and has this binary form. With ℒ the class of the affine line, the class of Z is ℒ^p+ℒ^q−1 in the linear case and 2ℒ^p−1−ℒ[𝔸^(p−1)∖{D=0}] in the quadric case. Indeed subtract the linear equalizers when adding each component and use the two strata v=0, v≠0 above.

## 4. A converse by interpolation

Over a finite field let a homogeneous quotient C have the Hilbert function (3) of the classification with C₀=k. Then the following are equivalent.

1. Separation holds and all geometric components are linear.
2. The incidence graph is a tree over every finite extension.
3. The incidence graph is connected over the algebraic closure.

We proved the first implication above. Any two points over the algebraic closure belong to a common finite extension, proving the second. For the last, a relation f(x)=g(y) of positive weight in C gives a common constant on every connected component. Connectivity forces this constant to be zero by the value at the origin. The algebraic closure is infinite, so f and g vanish as polynomials. The prescribed dimensions give separation. To exclude a quadric even over the algebraic closure, take a finite extension with two vertices lying in distinct components. Any path joining them over a larger field would need further justification for an arbitrary forest. Here one can instead use the descent observation that follows.

Over a finite field, **if a forest on geometric points is connected, it is connected on rational vertices over every finite extension**. The unique simple path between two rational vertices is fixed pointwise by the Frobenius of that extension, by uniqueness and the ordering from the first vertex. Therefore it consists of rational vertices and edges. This contradicts (1) in the quadric case, finishing the proof.

Polynomial separation alone can thus hold on a disconnected point graph. The quadric records exactly how this can happen in the finite-field classification.
