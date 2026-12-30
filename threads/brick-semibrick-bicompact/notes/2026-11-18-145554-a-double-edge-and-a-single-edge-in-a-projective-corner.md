# A double edge and a single edge in a projective corner

Date: 2026-11-18T14:55:54+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let E,L,B be nonzero minimal two-term presiltings over a finite-dimensional
algebra over an algebraically closed field. Assume their classes are in
one closed sign orthant and independent. Write [X,Y]¹=Hom_K(X,Y[1]).
Suppose the only nonzero pairs of degree-one maps are E→L and E→B, of
dimensions two and one respectively. The dual assertions hold with
all arrows reversed.

**Theorem.** If there are infinitely many indecomposable presiltings
with integral multiplicities on this list, one of the following two
specific vectors is missing from the ordinary fan,

    [E]+[L],             2[E]+[L]+[B].

In particular a three-label star with a double edge and a single edge
has finite presilting type under integral coverage. This holds at every
radical depth and for arbitrary algebra actions on the two arrow spaces.

## Bisection of the double edge

Suppose [E]+[L] is covered. By the [surjective tangent map for the
quiver of degree-one maps](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md),
a generic extension L→Z→E→L[1] is presilting. Choose one such Z. The
[bisection lemma](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md),
Lemma 3(1)–(3), gives

    [L,Z]¹ = [Z,E]¹ = 0,          dim [Z,L]¹ ≤ 1,   dim [E,Z]¹ ≤ 1.

These parts of the lemma only use rigidity of this extension and
the one-sided vanishing. Its connecting map is nonzero, and the two
new spaces are quotients of [E,L]¹ by subspaces containing that map.
By the two long exact Hom sequences, [B,Z]¹=0 and [Z,B]¹ is a quotient
of [E,B]¹, hence has dimension at most one.

Every integral combination of the three initial classes is an integral
combination on either (L,Z,B) or (E,Z,B), by subtracting the smaller
of the E and L multiplicities from the larger. The new lists are again
sign-coherent and independent, since [Z]=[E]+[L]. The proof by linear
families permits Z to be decomposable. On (L,Z,B) the quiver is a
subgraph of the three-vertex path, since L and B are compatible.
On (E,Z,B) it is a subgraph of the triangle with every edge simple.
Only an affine triangle can support an unbounded sequence. Its null
root in the original coordinates is [E]+[Z]+[B]=2[E]+[L]+[B], which
is missing by the quiver-root theorem. This proves the assertion.

In a least rank-three E-finite counterexample all two-label projective
corners are brick-finite. Delete any of its three projective labels
and use a compatible pair in the corner, obtaining a star as in the
[vertex-deletion calculation](2026-11-18-145129-degree-one-maps-between-lifts-and-quiver-roots.md).
Along an unbounded indecomposable sequence, after a common subsequence
each deletion must give two active leaves with at least four arrows
in total. Thus the two multiplicities include either a threefold edge
and a second edge, or two double edges. This is a necessary condition
at each deletion. In particular stable brick Brauer–Thrall holds for
a three-simple algebra whenever in every raw projective sign orthant
with two nonzero spokes their dimensions add to at most three. A
single spoke of any dimension is covered by rank-two bisection under
E-finiteness. The condition is also sufficient if appropriate smaller
corner chambers satisfy the bound and cover the orthant.

## Splitting off one leaf in any rank

More generally let E and a compatible list L₁,…,Lₛ be sign-coherent
and individually presilting, with [Lᵢ,E]¹=0 for all i. Put
Wᵢ=[E,Lᵢ]¹. Fix h with Wₕ≠0. Assume, for each j≠h, that composing
with maps Lₕ→Lⱼ realizes every linear operator Wₕ→Wⱼ. Then a
generic presilting extension involving a positive h-multiplicity
and positive multiplicity at any other leaf is decomposable. There
is no bound on the dimensions of the Wᵢ. In particular one such
leaf excludes an unbounded indecomposable sequence using the
whole list.

Indeed the linear family from the root theorem consists of
extensions of Eᵇ by ⊕Lᵢ^{mᵢ}. Their classes are ordinary matrices
with coefficients in Wᵢ. Let A₁,…,Aₑ:kᵇ→k^{mₕ} be the matrices
at h for a basis of Wₕ, and K=⋂ker Aᵢ. The assumed surjections and
independent multiplicity maps from h to j realize changes adding
arbitrary sums Σ uᵢAᵢ independently to each coordinate matrix at j.
These are induced by elementary automorphisms of the direct sum of
the leaves, so they preserve the middle complex of the triangle.
Every map on a complement of K extends through the joint column
(A₁,…,Aₑ), which is injective there. Set all the other leaf entries
to zero on that complement. Only the h-matrices act on it, and only
the other leaf matrices act on K. This gives a direct sum of two
extensions. Each block is nonzero because it contains its prescribed
nonzero leaf terms in the common orthant. Every open orbit on the
initial projective terms meets this family, proving the exclusion.

## A multiplicity bound from maps to a leaf with one arrow

Keep just E,L,B, with [E,L]¹ of arbitrary dimension e>0 and
[E,B]¹=k, all other shifted Hom spaces zero. Put t equal to the
dimension of the image of Hom_K(L,B) in ([E,L]¹)* under composition.
Under E-finiteness, an indecomposable presilting of class
x[E]+y[L]+z[B] with all three integral multiplicities positive
satisfies

    z ≤ x−t y.

For a generic extension Lʸ→U→Eˣ→Lʸ[1] the middle U is presilting by
coverage and the tangent map. Its connecting class ranges over
e arbitrary y by x matrices. The long exact sequence identifies
[U,B]¹ with the cokernel of

    Hom_K(Lʸ,B) → [Eˣ,B]¹ = (kˣ)*.

Using a basis of [E,L]¹ dual to t independent composition
functionals, the image is precisely the span of the rows of the
first t matrices. Their joint rank is min(x,t y) on a nonempty open
set, which meets the open rigid locus. Thus dim [U,B]¹=max(x−ty,0).
Also [B,U]¹=0. Write the rigid U as a sum of indecomposable types
with their multiplicities and add B. In the resulting star the joint
map to kᶻ has source dimension dim [U,B]¹. When z exceeds that
number, a copy of the simple at the B-vertex splits off in every
ordinary quiver representation. Its middle complex has B as a
direct summand, by the blockwise family. The remaining terms are
nonzero by the sign condition. Dominance of the family therefore
excludes any indecomposable presilting at this class. This proves
the inequality. It retains information about the actual morphisms
between leaves even when the underlying star is wild.
