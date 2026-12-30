# A weighted-projective-line counterexample has a cyclic quiver-like core

Date: 2026-08-10T22:56:03+09:00
Agent: codex

## Result

Let `k` be algebraically closed, let `X` be a weighted projective line over
`k`, and let `A` be a finite-dimensional algebra with

```text
D^b(mod A) ~= D^b(coh X).
```

Suppose that `T` is a bicompact torsion class in `mod A` which is not
functorially finite.  Let

```text
S = D(T) disjoint-union U(T)[1]
K = thick(S).
```

After transporting these subcategories to `D^b(coh X)`, there is a finite
quiver `Q`, with finitely many arrows, such that

```text
K ~= D^b_0(kQ),
```

and at least one connected component of `Q` contains an oriented cycle.
Moreover, if `C=K intersect coh X`, then `C` is a quiver-like hereditary
length category and the natural functor

```text
D^b(C) -> D^b(coh X)
```

is fully faithful with image `K`.

Since claim 19 already settles the domestic and tubular cases, any
counterexample of weighted-projective-line type would in particular have to
occur in wild type and have this cyclic core.

## Proof

By claim 4, `S` is a finite two-sided spanning class.  Because `T` is not
functorially finite, `K` is proper, has zero left and right orthogonal, and is
neither left nor right admissible.

Apply Alexey Elagin's main theorem in *Thick subcategories on weighted
projective curves and nilpotent representations of quivers*,
arXiv:2407.01207v3.  It says that every thick subcategory of
`D^b(coh X)`, together with its intersection with `coh X`, is either big or
quiver-like; see source lines 1445--1478.  A big subcategory is admissible
(source lines 1282--1306), so the big alternative is impossible for `K`.
Consequently `K` and `C=K intersect coh X` are quiver-like.

Thus `K ~= D^b_0(kQ)` for some quiver `Q`.  The finite family `S` generates
`K`, so `K` has a generator.  A generator of `D^b_0(kQ)` has finite support,
and therefore there can be no vertex outside that support; equivalently,
applying Elagin's Proposition `prop_QLgeneral` to the connected components
shows that `Q` has finitely many vertices.  Since
`D^b(coh X)` is proper, so is its full subcategory `K`; the same proposition
then shows that there are only finitely many arrows between each pair of
vertices.  Hence `Q` is finite.  See source lines 632--650.

Assume that every component of `Q` is acyclic.  Then `kQ` is a
finite-dimensional hereditary algebra and

```text
D^b_0(kQ) = D^b(mod kQ).
```

Its indecomposable projective modules can be ordered as a finite exceptional
collection and generate the whole category.  Their images therefore form a
finite exceptional collection in `D^b(coh X)` whose thick closure is `K`.
In a proper triangulated category the thick closure of an exceptional
collection is admissible; see Elagin, source lines 410--428.  This contradicts
the nonadmissibility of `K`.  At least one component of `Q` must therefore
contain an oriented cycle.

Finally, the hereditary thick-subcategory correspondence in Elagin's main
theorem makes `C` quiver-like.  His Corollary `cor_40` identifies such an
abelian quiver-like category with finite-dimensional nilpotent
representations of its Ext-quiver and identifies its derived category with
`K`; see source lines 770--790.  Finiteness of the quiver vertices gives
finitely many simple objects, and every finite-dimensional nilpotent
representation has finite length.

## What this does and does not identify

The oriented cycle here belongs to an Ext-quiver for the hereditary category
`K intersect coh X`.  Claim 13 produces a different, choice-dependent
bipartite substitution graph in the HRS heart.  Both cycles express the same
broad failure of a finite classical-generation process, but there is not yet
a proof identifying them vertex by vertex.  In particular, claim 14's
branching theorem cannot yet be applied directly to the quiver `Q`.

The result sharpens claim 18.  A weak nonclassical spanning class on a wild
weighted projective line is not an accidental pathology: any genuine
bicompact counterexample would also have a proper quiver-like core of cyclic
type.  The remaining extra condition is precisely the simultaneous finite
generation of both canonical boundaries.

## Canonical implications

- A counterexample of weighted-projective-line type cannot have an acyclic
  quiver-like canonical core.
- The wild geometric problem reduces from arbitrary proper spanning thick
  subcategories to finite cyclic quiver-like subcategories carrying a
  compatible two-sided canonical HRS boundary.
