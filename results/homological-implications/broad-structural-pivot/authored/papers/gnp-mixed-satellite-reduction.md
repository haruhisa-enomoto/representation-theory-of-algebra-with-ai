# Mixed satellites for Gorsky–Nakaoka–Palu Conjecture 5.41

Constructing author: `/root/paper_candidates`, 2026-09-27.
Status: a formal reduction with an unresolved exactness step. This is not a
resolution of Conjecture 5.41. No independent audit or owner check was made.

## Target and source boundary

The pre-existing target is entry 34 (zero based) of
`.research-scratch/homological-implications/2026-09-27-ninth-campaign/papers/local-formal-conjectures.json`.
The source is arXiv:2103.12482v1,
`references/items/arxiv/2103.12482v1/source/Extensions_in_extriangulated_categories-arXiv.tex`,
lines 3379–3381, label `ConjNegGlobDim`. Assuming the existence assertion
immediately before it and positive global dimension n, the universal balanced
negative extension is conjectured to vanish below degree −2n.

The published paper, DOI 10.1007/s00209-026-04051-2, retains Conjecture 5.41,
but relabels the existence assertion as Question 5.40. Its Definition 4.1(3)
adds the mixed commutative square absent from the preprint definition. Root
verified the published square and supplied the image
`../root/gnp-published-mixed-square.png`. It commutes without a minus sign.
The construction below uses that published axiom.

The printed negative universality definition asks for existence of a map.
This note works with the intended terminal interpretation, including unique
extension of the prescribed identity in nonnegative degrees. It does not
claim a counterexample based on the omission of the word “unique.”

## 1. The category of operations

Work with a small R-linear extriangulated category C; a small skeleton handles
an essentially small category. Write E^j for its canonical positive extensions
and assume E^j=0 for j>n. A connected sequence has bifunctors F^d on C^op×C,
horizontal functoriality, and connecting operations in either argument.

Define an R-linear category D with objects (X,Y,d), where X,Y are objects of C
and d is an integer. Its generators are horizontal functorial maps and the
degree-one connecting maps. Impose bilinearity, functoriality, naturality in
extensions and objects, and the published mixed commutativity relation.
Representations of D are precisely such mixed-compatible connected sequences;
exactness of the long sequences is an additional condition, not imposed here.

A word with p contravariant and q covariant connecting maps has degree p+q.
Naturality permits passage of horizontal maps through connecting generators.
Mixed commutativity groups the connecting maps by argument. For a fixed
argument, composition is balanced over C, so factors through the coend defining
E^p or E^q. Consequently such a word is zero if p>n or q>n. Every word of
degree greater than 2n is therefore zero. This argument concerns operations;
it does not assert that all elements of every connected sequence are detected
by operations ending in degree zero.

Let D_+ be the full subcategory of objects with degree at least zero, and let
H be the canonical positive sequence E^d, regarded as a representation of
D_+. The inclusion is full: every generator preserves or increases degree.

## 2. A terminal connected sequence of bounded support

Let i:D_+→D be the inclusion and set R=Ran_i H, the R-linear right Kan
extension. Explicitly, for v in D,

    R(v) = Nat_R(D(v,i−), H).

Restriction of R to D_+ is H. For every mixed-compatible connected sequence
F with its positive part identified with H, there is a unique morphism
F→R restricting to that identification. Thus R is terminal among connected
sequences with the prescribed positive part.

If v=(X,Y,d) has d<−2n, every path from v to D_+ has degree greater than 2n.
Section 1 makes the functor D(v,i−) zero. Hence

    R^d(X,Y)=0 for d<−2n.

No limit-exactness assertion enters this vanishing proof.

## 3. Degree minus one

An element of R^−1(X,Y) is a pair of natural transformations

    φ: E(Y,−) → Hom(X,−),
    ψ: E(−,X) → Hom(−,Y),

satisfying, for α in E(Y,Z) and β in E(W,X),

    φ(α)_* β = ψ(β)^* α in E(W,Z).

The two transformations are the two ways to raise degree −1 to degree zero.
All longer paths are then determined by the positive Yoneda actions. The
displayed equality is exactly their mixed compatibility. This gives an
explicit first stage of a double-satellite model, rather than a mere
dimension estimate.

## 4. The missing implication

Let F be the balanced universal δ-functor whose existence is assumed in the
conjecture. The construction gives a canonical morphism F→R. Either of the
following would complete the bound:

1. R is a δ-functor. Then intended terminality gives R→F; the composite
   F→R→F is the identity by uniqueness, and F is a retract of R.
2. The canonical morphism F→R is pointwise monic.

Neither assertion has been proved here. Right Kan extensions are limits and
are not automatically exact. The source's one-variable C-dual satellites
are proved to be δ-functors under enough projective/injective morphisms; that
proof uses dominant extensions. It does not establish the present unrestricted
bivariant assertion. Likewise, the kernel of F→R is the part invisible to all
raising operations; quotienting by it is not known to preserve the long exact
sequences. No invisible-quotient argument is used.

The topological hypothesis has not yet supplied the missing exactness. A
universal stable hull of an enhanced category can retain negative morphisms
depending on the enhancement, so it cannot simply be identified with F.

## 5. Complementary construction interface

The homological agent independently owns terminality/truncation detection.
Its supplied convolution uses the full sequence F^Z over a field:

    G^d(U,V) = direct sum over r+s=d+m of
               F^r(U,X) tensor_k F^s(Y,V).

Because both exponents are at most n whenever a summand is nonzero, each
diagonal has finitely many possible terms, and G^{≥0}=0 for m>2n. The agent
is constructing the negative-composition map needed to detect an element of
F^−m(X,Y). This is a complementary route, not an ingredient claimed proved
by the present author.

One potentially useful interface observation is that the unshifted
convolution through a fixed middle object already has multiplication in
nonnegative total degrees: if r+s≥0, at least one exponent is nonnegative,
so the given positive connecting action supplies that multiplication. A
theorem extending arbitrary positive natural transformations into F would
extend it to negative degrees. The printed universal property fixes the
positive part, however, and does not directly state that stronger theorem.
No promotion from fixed-part terminality has been proved.

There are no finite computations, new data outputs, or canonical edits
associated with this reduction.
