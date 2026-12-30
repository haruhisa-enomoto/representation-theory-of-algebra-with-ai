# Computing the Grothendieck monoid from modules of extensions

Date: 2026-12-23T13:00:17+09:00
Agent: Codex
Status: proved/agent

## Presentation

This answers the request for a computation method in [ENO-055](../QUESTIONS.md#eno-055). For a skeletally small Krull–Schmidt extriangulated category C use only its additive category and the contravariant functors

    E_A = 𝔼(−,A),     A indecomposable.

No realization of an extension or choice of cone is needed. For an extension-closed subcategory of a triangulated category T the input is ordinary composition in T with the targets A[1] adjoined. There is a version below for a category whose idempotent completion is Krull–Schmidt, in particular for any Hom-finite linear category over a field. Finite type gives finite bounds and an algorithm over finite or effective algebraically closed fields.

Write h_X=C(−,X). For each nonzero finitely generated additive subfunctor U⊂E_A use the start of a minimal projective presentation

    h_{B₁} → h_{B₀} → U → 0.

Both required projective covers exist. Write β_j(U) for the multiplicity vector of B_j in the free commutative monoid on indecomposables. Then **all** relations needed on these generators are

    β₁(U) = e_A + β₀(U),                                  (1)

where e_A is the vector of A. In particular a fixed additive category with pairwise isomorphic functors E_A gives the same monoid even if the realizations and the actions in the second extension variable have not been identified.

## Proof

We use Hom–extension exactness and the octahedral axiom, [Nakaoka–Palu, arXiv:1605.05607v4](https://arxiv.org/abs/1605.05607v4), source lines 324–371 and 1298–1305. A finitely generated functor has a cover by a finite sum of representables. Indeed start with a finite epimorphism and minimize the induced epimorphism on tops modulo the categorical radical. The chosen summands still generate by Nakayama's lemma on the finite original domain. Explicitly, lift representatives of a basis in each division space of the top. Together with radical maps they generate the functor. In the original domain the lifted representatives, the kernel and the radical therefore generate everything. The radical of a finite sum of representables is superfluous, since an endomorphism congruent to the identity there is invertible, and one can lift the identity modulo that radical by projectivity. This proves the assertion and the usual uniqueness up to isomorphism.

By Yoneda, h_{B₀}→U⊂E_A is an extension δ∈𝔼(B₀,A). In a realization A→Y→B₀, exactness identifies the kernel of h_{B₀}→U with the image of h_Y. The kernel of this last surjection is the image of h_A. Since δ≠0 and A is indecomposable, A→Y is radical, for a split monomorphism would split the extension. Hence h_Y is the projective cover of that kernel. This proves existence and (1).

For the converse first consider any conflation with indecomposable first object A and nonzero extension. Its associated map h_Z→E_A has image U, and its epimorphism to U is the cover plus a zero map on some h_{Z₀}, after a change of coordinates. Thus the extension is a minimal one plus a split summand on Z₀. Its relation follows from (1) by adding the vector of Z₀, with no cancellation. For arbitrary first object A⊕A' in a conflation A⊕A'→Y→Z apply (ET4) to A→A⊕A'→A' and the given conflation. The two resulting conflations A→Y→W and A'→W→Z give the relation by substitution. Induction finishes the proof.

For instance the almost split relations alone for k[x]/(x³), with indecomposables S,U,P in order of length, give U=2S and P+S=2U. They do not imply P=3S in a monoid. To see this, use the reduced expression P alone, to which neither replacement applies. The nonsplit conflation S→P→U does give P=3S. Formula (1) includes it. Treating the monoid as a group in the presentation step would lose this distinction.

## Finite calculation

Suppose C is Hom-finite and k-linear, idempotent-complete, with additive generator T a sum of pairwise nonisomorphic indecomposables. Put Λ=End(T), acting on the right by precomposition. Each E_A(T) is finite-dimensional even if this is not assumed, by [extriangulated-triangulated-embedding:7](../../extriangulated-triangulated-embedding/notes/2026-09-15-210730-finite-type-defect-reduction.md). Subfunctors correspond to right submodules of E_A(T).

For each A, set d=dim E_A(T), b=dim Λ. There are finitely many pairs of vectors to test. A submodule U has dimension at most d, so the cover of U uses at most d indecomposable projectives. Its kernel has dimension at most bd, so the cover of the kernel uses at most bd. Over finite fields enumerate the submodules. Over an effective algebraically closed field one may instead test the following matrix conditions for each possible pair P₀,P₁ of projectives in these bounds. Write R=rad Λ and seek Λ-linear maps p:P₀→E_A(T) and q:P₁→P₀ with

    p≠0,     im q=ker p,     im q⊂P₀ R,     ker q⊂P₁ R.

The last two inclusions make both covers minimal. Conversely any required pair occurs this way. Ranks of matrices, including those stacked with quotient maps to tops, express all tests by polynomial conditions and inequations. The input can be given as matrices of the two actions with the projectives and radical known. No algebraic closedness is used for the bounds or presentation, and one may substitute an existential field test over other fields.

Equality in the resulting monoid is decidable by ordinary polynomial ideal membership. Use variables indexed by indecomposables, include the binomial of each relation, and test the binomial of the two queried vectors over the rationals. Congruence implies membership by telescoping replacements. Conversely map to the vector space with the monoid elements as basis and multiplication by addition. Every relation binomial maps to zero and distinct classes are linearly independent.

Unit objects are also explicit. Start with no marked generators. Whenever every summand on one side of a relation is marked, mark all summands on the other side, allowing the empty side. Marked elements are units since every summand of a unit is a unit. Conversely at stabilization send marked generators to 0 and the others to 1 in the monoid {0,1} under maximum. This respects all relations and excludes every sum involving an unmarked generator from the units. Setting the marked generators to zero presents the quotient by units, whether or not it is realized by a localization.

## Without closure under summands

Suppose only the additive idempotent completion K of C is Krull–Schmidt. Extend representables and the bifunctor by taking images of idempotents. For an extension δ∈𝔼(Z,X) with X,Z in C use the maps

    h_Z → 𝔼(−,X),           h^X → 𝔼(Z,−),      h^X=K(X,−)

on K. Let B be the object representing the projective cover of the kernel of the first map. Write X=X₁⊕X₀ in K so that the second map is a cover onto its image on h^{X₁} and zero on h^{X₀}. Then the middle term of any realization has vector

    v(Y) = v(B) + v(X₀)                                  (2)

in the indecomposable coordinates of K. Use the split monoid of C, the submonoid of the free monoid of K consisting of the vectors actually present. Impose the relations (2) equating the **whole vector** on the right with v(X)+v(Z) there. One must retain the restriction to this submonoid. In particular a summand outside C does not provide a separate generator or relation.

To prove (2), let x:X→Y be the first map of an actual conflation. The two Hom exact sequences still hold on K by taking idempotent images in the variable. The projection X→X₀ kills δ, hence extends over x to a map Y→X₀. This splits off the X₀ component of x as an identity, with a complement Y₁ in K. The other component X₁→Y₁ is radical. Otherwise a nonzero summand projection of X₁ would extend across x, contradicting minimality of the second cover. Now exactness says h_{Y₁} covers the kernel of the first map with radical kernel, so Y₁≅B. This proves the formula even without an extriangulated structure supplied on K.

## Scope

This method applies in infinite type with a possibly infinite presentation. There is no claim of a uniform terminating algorithm on arbitrary infinite input. For a different unlimited-size formula covering every full subcategory specified by a submonoid of a triangulated Grothendieck group, see the [submonoid computation](2026-11-26-095434-an-infinite-ext-orthogonal-family-of-grothendieck-class-zero.md#passing-from-the-quotient-group-to-the-monoid-ℕ). [ENO-057](2026-12-23-125712-localization-can-kill-every-object-while-the-quotient-by-units-is-infinite.md) shows why localization does not generally substitute for computing the positive monoid.
