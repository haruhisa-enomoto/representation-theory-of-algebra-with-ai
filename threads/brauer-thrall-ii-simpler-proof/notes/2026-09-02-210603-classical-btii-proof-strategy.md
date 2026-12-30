Date: 2026-09-02T21:06:03+09:00
Agent: codex
Type: literature

# Classical Brauer--Thrall II: status and proof strategy

## Scope

This note records the factual discussion of classical Brauer--Thrall II (BTII),
the dependence of its accepted proofs on BGRS ray-category theory, and the
location of the main obstruction to a simpler proof.  It contains no new proof
and does not assess novelty.

The classical fixed-dimension statement considered here is: if `A` is a
representation-infinite finite-dimensional algebra over an algebraically
closed field, then some dimension supports infinitely many pairwise
nonisomorphic indecomposable `A`-modules.  The usual strongly-unbounded form
gives infinitely many such dimensions.  Bongartz's representation-embedding
form is stronger still.

## Result

### 1. Which Brauer--Thrall statement uses BGRS

BTI does not: Roiter proved the unboundedness theorem before BGRS, and
Auslander extended it to Artin algebras.

The statement associated with BGRS is classical BTII, formerly also called the
theorem of Nazarova and Roiter.  The accepted proofs of Bautista,
Fischbacher, and Bretscher--Todorov use multiplicative bases, ray categories,
coverings, and structure theory for simply connected algebras.  Bongartz says
this explicitly in *Representation embeddings and the second Brauer--Thrall
conjecture*, arXiv:1611.02017v5, TeX lines 716--742.

The same infrastructure also appears in Bongartz's BT0 no-gap theorem, but
BT0 is a different assertion and is recorded in the
[`no-gap-indecomposable-lengths`](../../no-gap-indecomposable-lengths/LEDGER.md)
thread.

### 2. Common outer reduction

Starting with a representation-infinite algebra `A`:

1. Pass to a basic Morita-equivalent algebra.
2. Choose a minimal representation-infinite quotient `B=A/I`, meaning that
   every proper quotient of `B` is representation-finite.
3. Inflate `B`-modules along `A -> B`; dimensions, indecomposability, and
   isomorphism classes are preserved.
4. Split according to whether the lattice of two-sided ideals of `B` is
   distributive.

The non-distributive case is comparatively direct.  Independent radical
directions between suitable projective layers give, through projective
presentations, a representation embedding from the relevant subcategory of
the Kronecker category.  Composing with

`mod k[T] -> rep' K_2`,  `(V,T) |-> (V,V;T,id)`,

produces a `k[T]`-family in `mod B`.

### 3. Distributive branch and the strong embedding proof

For a distributive basic minimal representation-infinite algebra `B`, the
load-bearing structural theorem gives

`B ~= kP`,  where `P=ray(B)`,

and a universal cover `P_tilde -> P` for which `P_tilde` is interval-finite and
the fundamental group is free.  The cover is not locally
representation-finite.

The proof then separates two cases.

1. **A finite representation-infinite convex subcategory exists.**  Choose one
   minimal in its number of objects.  Its linearization is critical and hence
   tame concealed.  It contains orthogonal bricks `S,V` with
   `dim Ext^1(V,S)=2`, producing a Kronecker representation embedding.
   Extension by zero and covering pushdown place the family in `mod B`.  The
   freeness of the fundamental group prevents two distinct finite-support
   modules in the constructed family from becoming isomorphic after pushdown.
2. **Every finite convex subcategory is representation-finite.**  The
   large-simply-connected structure theorem produces a sufficiently long line,
   which extends to a periodic line.  Downstairs this yields a special-biserial
   band configuration.  Its band modules again give a Kronecker or `k[T]`
   family.

This proves the stronger theorem that, for a basic representation-infinite
`k`-split algebra of dimension `d`, there is a representation embedding

`mod k[T] -> mod A`

given by a bimodule free over `k[T]`, with rank at most `max(30,4d)`.  The
distributive proof is at arXiv:1611.02017v5, TeX lines 841--916.

For each `n>=1` and scalar `lambda`, the modules

`k[T]/(T-lambda)^n`

are indecomposable.  Varying `lambda` gives infinitely many isomorphism
classes of the same dimension, and the representation embedding transports
them to `A`.  Varying `n` yields infinitely many such dimensions.

### 4. Bautista's mild-ghost contradiction

Bautista's 1985 proof assumes a minimal counterexample: a
representation-infinite algebra that is not strongly unbounded and all of
whose proper quotients are representation-finite.  BGRS standardness reduces
it to `kP` for a finite ray category `P`, called a mild ghost.

The proof assigns to `P` a depth and a bounded local multiplicity.  Auslander--
Reiten arguments, the critical-subcategory criterion, and covering pushdown
show that every ghost contains a nontrivial closed path whose length is bounded
in terms of these invariants.  Passing to the universal abelian cover and then
to a finite residue category produces a new mild ghost with no larger
invariants.  Iteration gives

`P_0 <- P_1 <- P_2 <- ...`.

König's lemma produces a compatible sequence of bounded closed paths.  Their
images are well-knotted; a BGRS lemma says that a well-knotted path in a mild
ghost cannot be simple.  At each step the number of self-intersections
strictly decreases, which is impossible indefinitely.  Therefore a mild ghost
does not exist.

The short final contradiction is in Bautista, *On algebras of strongly
unbounded representation type*, Comment. Math. Helv. 60 (1985), 392--399,
derived-text lines 185--204.  Its prerequisites occupy the BGRS theory recalled
and cited throughout the paper.

### 5. The precise simplification target

Classical BTII does not require the full representation embedding, an affine
bimodule, or a rank bound.  It is enough to show that a minimal
representation-infinite algebra has infinitely many nonisomorphic
indecomposables in one fixed dimension; the standard propagation theorem then
gives the strongly-unbounded form.

Thus the unresolved proof-design bottleneck is:

> Directly rule out a distributive minimal representation-infinite algebra
> having only finitely many indecomposables in each fixed dimension, without
> invoking the ray-category universal-cover dichotomy.

The non-distributive branch already has a short direct construction.  A
genuinely simpler proof would therefore have to replace the distributive
branch, rather than merely reorganize the final extraction of `k[T]`-families.

### 6. Bocs/ditalgebra qualification

Bautista--Perez--Salmeron, *A representation embedding for algebras of infinite
type*, arXiv:2406.03370v2; J. Pure Appl. Algebra 229 (2025), 107955, prove over
a perfect field a representation embedding from a bounded principal ideal
domain and an endolength version of BTII.  Their construction uses
differential tensor algebras, bocses, and reduction functors rather than ray
categories.

Their introduction first invokes Bautista--Salmeron (2005) for the equivalence
between representation-infinite and non-`e`-discrete over perfect fields.  In
particular, the starting input already supplies an infinite family of
indecomposables of one fixed endolength.  The 2025 paper strengthens this to a
controlled representation embedding and infinitely many endolengths; by
itself it is not a replacement derivation of the initial BTII-type input.

The 2005 dependency has not yet been audited from the full source.  The chapter
was identified as R. Bautista and L. Salmeron, *On discrete and inductive
algebras*, Fields Institute Communications 45 (2005), 17--35,
doi:10.1090/fic/045/03, but it was not available in the current local holdings.

### 7. Relation to the multiplicative-basis manuscript

The current manuscript
`paper/multiplicative-bases-away-from-two/main.tex`
assumes finite representation type in its introduction and proves
multiplicative-basis, ray-linearization, and mesh-standardness results in that
scope.  The accepted BTII arguments require additional results for mild
representation-infinite algebras, universal covers, critical/tame-concealed
subcategories, and large simply connected algebras.  Hence BTII is not a
corollary of the manuscript in its present form.

## Evidence

Primary sources used:

- R. Bautista, *On algebras of strongly unbounded representation type*,
  Comment. Math. Helv. 60 (1985), 392--399,
  doi:10.1007/BF02567422; local derivative
  `references/derived/text/bautista-strongly-unbounded.txt`.
- O. Bretscher and G. Todorov, *On a theorem of Nazarova and Roiter*, Lecture
  Notes in Mathematics 1177 (1986), 50--54, doi:10.1007/BFb0075257; local
  derivative
  `references/derived/text/bretscher-todorov-nazarova-roiter.txt`.
- K. Bongartz, *Representation embeddings and the second Brauer--Thrall
  conjecture*, arXiv:1611.02017v5; local source
  `references/items/arxiv/1611.02017v5/source/arxiv-source.tex`.
- K. Bongartz, *A journey into the representation theory of finite-dimensional
  algebras*, arXiv:2305.17418v1, especially TeX lines 3323--3347 and
  3513--3517.
- R. Bautista, E. Perez, and L. Salmeron, *A representation embedding for
  algebras of infinite type*, arXiv:2406.03370v2; local source
  `references/items/arxiv/2406.03370v2/source/arxiv-source.tex`.

## Canonical implications

This new thread owns the question of a simpler proof of classical BTII and the
associated proof-strategy map.  It records no new mathematical result and does
not activate a proof campaign or authorize manuscript edits.
