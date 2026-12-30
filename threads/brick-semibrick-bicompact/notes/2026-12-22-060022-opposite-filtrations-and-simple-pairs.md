# Opposite filtrations and the simple objects among equal-class pairs

Date: 2026-12-22T06:00:22+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field. Use finite
modules, with [X] the ordinary composition class. Consider the full
subcategory

    D(A) = { (X,Yᵒᵖ) in mod A × (mod A)ᵒᵖ : [X]=[Y] }.

Write pairs without the op below. This extension-closed subcategory
has the inherited exact structure, with length of either coordinate
strictly increasing under proper admissible inclusions. A cut in
(X,Y) consists of U⊆X and Y↠V with [U]=[V]. The subpair is (U,V),
the quotient pair (X/U,ker(Y→V)). Exchange of the two entries is an
exact duality.

## Opposite flags

The following are equivalent.

1. A is E-finite.
2. The simple objects of D(A) are precisely the diagonal bricks (B,B).
3. Every pair in D(A) admits a filtration by diagonal bricks. Thus
   X has an ascending filtration and Y a descending filtration with
   isomorphic brick factors in the same order.
4. Every simple pair is isomorphic to its exchange.

Indeed, by [Claim 9](../CLAIMS.md#9-the-fixed-algebra-equivalences-and-equal-class-extraction),
in E-finite type a nonzero (X,Y) has a nonzero map Y→X. Its image
gives a nonzero diagonal subpair. For a simple pair this identifies
the coordinates, and any nonzero endomorphism has to be invertible.
Conversely, a nontrivial cut in (B,B) would give a nonzero nonunit
endomorphism of B by using the same equal-class criterion on the cut.
This proves 2. A simple pair with isomorphic entries always has
brick entries by the image argument. Every pair admits a finite
composition series in the exact structure. Finally a first nonzero
diagonal cut gives Hom(Y,X)≠0, hence 3 implies 1. This also proves
the equivalence with 4.

In E-finite type **every** cut of (X,Y) lies in any wide subcategory
W containing X and Y, in both coordinates and in both the subpair
and the quotient pair. Refine the cut to a composition series. Its
first diagonal factor is an image of Y→X. It and the remaining
coordinates belong to W. Continue and use extension closure. In
particular any two submodules U⊆X, K⊆Y with [U]=[Y/K] give
[U]_W=[Y/K]_W and [X/U]_W=[K]_W. Thus D(W) is a Serre subcategory
of D(A), using injectivity on composition classes also to identify
the objects.

This argument explains why the factors need not be unique for
arbitrary X,Y. For example let B be a nonsimple brick, T the sum of
its ordinary simple factors with multiplicity. The pair (B⊕T,B⊕T)
admits the factor B and the factors of T diagonally. It also admits
only ordinary simples in a second flag, by pairing a series of B in
the first coordinate with summands of T in the second and then
reversing the roles.

## Distributive coordinates

Assume A E-finite and both X and Y distributive, as in
[the common-section formula](2026-12-22-055144-hom-between-distributive-modules-and-common-sections.md). Then the cuts of the
pair, ordered by subpair inclusion, form a finite distributive
lattice. In this case **all** composition series of the pair have
the same multiset of diagonal bricks, and there is a canonical
partial order on these occurrences describing the possible orders.

Here are explicit instructions. For each ordinary simple i of
multiplicity d_i take d_i labels (i,1),…,(i,d_i). A submodule U
of X marks the first m_i(U) labels at i. A quotient V of Y marks
the first m_i(V) labels, now counting from the top of Y. Both
families of subsets are closed under intersections and unions by
the corner chains. They contain the empty set and the whole set
and each is the family of ideals of a partial order. Indeed define
a≤b if every member containing b contains a. Intersect all members
containing b to get its principal ideal, and take unions. A
composition series separates any two labels.

The common subsets are exactly the cuts. Take the transitive
closure of the union of the two orders, and collapse its strongly
connected components. The cuts are the ideals of the resulting
poset. Every maximal chain therefore adjoins one component at a time,
and all linear extensions work. For an individual component, its
two associated subquotients are independent of the chosen step.
For either of the two original orders the component is a difference
J−I of nested ideals, hence convex. Replace J by the ideal generated
by the component and I by its intersection with that smaller ideal.
The second isomorphism theorem preserves the subquotient. The dual
argument works for quotients. The two modules are isomorphic bricks
by the first part. This proves the assertion including repeated
ordinary simple factors.

For instance, on multiplicity-free modules the two orders used here
are the subobject order of X and the reverse subobject order of Y.
The conclusion also works internally to a wide subcategory of an
E-finite module category, using the finite module model of the wide
subcategory and E-finite descent.
