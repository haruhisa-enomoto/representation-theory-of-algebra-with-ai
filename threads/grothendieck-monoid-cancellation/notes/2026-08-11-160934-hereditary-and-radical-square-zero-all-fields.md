# Hereditary and radical-square-zero cancellativity over all fields

Date: 2026-08-11T16:09:34+09:00
Agent: codex
Type: strengthened family theorems
Campaign: grothendieck-monoid-cancellation
Status: proved/agent

## Theorems

Let `k` be any field.

1. Let `H` be a representation-finite finite-dimensional hereditary
   `k`-algebra. If `E` is a full additive subcategory of `mod H` closed under
   direct summands and extensions, then the composition-dimension map induces
   an isomorphism

   `M(E) -> { dim X : X in E }`.

2. Let `A` be any representation-finite finite-dimensional `k`-algebra with
   `(rad A)^2=0`. For every torsion class or torsion-free class `E` in
   `mod A`, the composition-dimension map induces an isomorphism

   `M(E) -> { dim X : X in E }`.

In particular, all the displayed monoids are cancellative. No splitness,
perfectness, or algebraic-closure hypothesis is imposed.

## Unique rigid normal forms for hereditary algebras

The first new input is that, for an arbitrary finite-dimensional hereditary
algebra over any field, a rigid module is uniquely determined by its
composition-dimension vector.

For an infinite field, this is Igusa--Orr--Todorov--Weyman, Theorem 2.1.4 in
the arXiv source: the isomorphism class of a rigid module of vector `d` is an
open dense subset of their affine representation space `Rep(H,d)`. Two rigid
modules of vector `d` therefore have intersecting isomorphism loci and are
isomorphic.

For a finite field `k`, extend scalars to the infinite field `k(t)`. Hom and
Ext commute with this extension, so two same-vector rigid modules become
same-vector rigid modules and hence are isomorphic over `k(t)`. Every
indecomposable summand of a rigid hereditary module is exceptional: its
self-extension vanishes, and the Happel--Ringel lemma makes every nonzero
endomorphism invertible. Igusa--Orr--Todorov--Weyman, Theorem 1.4.4, says that
extension to `k(t)` gives a bijection on exceptional modules of each dimension
vector. Krull--Schmidt over `k(t)` therefore matches the scalar-extended
indecomposable summands, and the unique descent clause matches their original
summands over `k`. The two rigid modules were already isomorphic.

Thus, over every field,

`rigid H-modules with dimension d = either empty or one isoclass R_d`.   (1)

## Rigidification in a finite-type hereditary category

Now assume `H` is representation-finite hereditary and take `X in E`. Every
indecomposable `H`-module has vanishing self-extension: all indecomposables are
preprojective in finite hereditary type. If `X` is not rigid, its indecomposable
decomposition therefore admits a partition

`X=U direct-sum V` with `Ext_H^1(U,V) != 0`.

Choose a nonsplit sequence

`0 -> V -> X' -> U -> 0`.                                   (2)

Since `E` is summand-closed and extension-closed, `U,V,X'` belong to `E`.
Equation (2) gives `[X]=[X']` in `M(E)`. Auslander--Reiten--Smaloe, Chapter
VIII, Lemma 3.2, gives the strict inequality

`dim_k End_H(X') < dim_k End_H(X)`.                          (3)

Repeating (2) terminates at a rigid module of the same dimension and the same
monoid class. By (1), that endpoint is `R_dim X`. Consequently, if `X,Y in E`
have the same dimension vector `d`, then

`[X]=[R_d]=[Y] in M(E)`.

This proves the hereditary theorem. Notice that the proof applies to nonsplit
finite-type hereditary algebras and species, not only ordinary Dynkin path
algebras.

## The hereditary cut quotient of a radical-square-zero algebra

For the second theorem, Morita-reduce to a basic algebra and work with right
modules. Put `r=rad A` and choose primitive orthogonal idempotents
`e_1,...,e_n`, with corresponding simple modules `S_1,...,S_n`. For a
torsion-free class `F`, partition the indices as

`J={j : S_j in F}` and `I={1,...,n} minus J`.

If `M in F`, then `rad M` is semisimple because `r^2=0`, and all its simple
constituents lie in `J`: otherwise a forbidden `S_i`, `i in I`, would be a
submodule of `M`, contradicting submodule closure of `F`.

Let `top_J M` be the `J`-isotypic direct summand of the semisimple module
`top M`, and put

`K_M=ker(M -> top M -> top_J M)` and
`N_M=K_M direct-sum top_J M`.

Then `K_M,top_J M,N_M` belong to `F`, and the conflation

`0 -> K_M -> M -> top_J M -> 0`

gives

`[M]=[N_M] in M(F)` and `dim N_M=dim M`.                     (4)

The module `K_M` fits into

`0 -> rad M -> K_M -> top_I M -> 0`.

Since `r` annihilates `rad M`, the only radical bimodule blocks which can act
nontrivially on `N_M` go from an `I`-constituent of the top to a
`J`-constituent of the radical. In right-module notation these are

`B = direct-sum_{i in I, j in J} e_i r e_j`.

Because `r^2=0`, the sum `C` of all complementary blocks `e_p r e_q` is a
two-sided ideal. Set

`H=A/C`.                                                     (5)

The quotient `H` has semisimple diagonal and radical `B`. It is hereditary:
the radical of an indecomposable projective at an `I`-vertex is semisimple and
supported on the `J`-vertices, while the `J`-vertex simples are projective;
hence every projective radical is projective and `gl.dim H <= 1`.

Moreover, `H` is representation-finite. Inflation along `A -> H` is exact and
fully faithful, so an infinite family of pairwise nonisomorphic indecomposable
`H`-modules would give one for `A`.

By construction, every `N_M` in (4) is annihilated by `C`, so it is the
inflation of an `H`-module `X_M`. Define

`E_H={X in mod H : inflated X belongs to F}`.

This is full additive and closed under direct summands and extensions. The
hereditary theorem applies to `E_H`. If `M,M' in F` have the same dimension,
then `X_M,X_M'` have the same composition-dimension vector, and therefore

`[X_M]=[X_M'] in M(E_H)`.

Inflation transfers this equality to `M(F)`, and (4) yields

`[M]=[N_M]=[N_M']=[M']`.

Thus the dimension map on `M(F)` is injective. Duality applies the same result
to torsion classes over `A^op`. Morita equivalence restores the nonbasic case.

## Literature audit

The newly downloaded source is K. Igusa, K. Orr, G. Todorov, and J. Weyman,
*Modulated semi-invariants*, arXiv:1507.03051v2. The direct arXiv download was
unversioned, but its response header and TeX identify the bytes as v2. Local
source:

`references/items/arxiv/1507.03051/source/arxiv-source.tex`.

Exact locators:

- lines 500--572: exceptional sequences over arbitrary fields and uniqueness
  of exceptional modules by dimension vector;
- lines 591--621: Theorem 1.4.4, exceptional-module extension and unique
  descent between a finite field and `k(t)`;
- lines 629--710: representation spaces and Theorem 2.1.4, uniqueness of a
  rigid module of fixed dimension over an infinite field.

The strict endomorphism decrease and finite-type hereditary rigidity are in
Auslander--Reiten--Smaloe, *Representation Theory of Artin Algebras*, Chapter
VIII; local extraction
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
lines 13608--13665 and 14662--14704. The former was visually checked on PDF
pages 284--285 and the latter on pages 305--306.

No separated-quiver classification is needed for the strengthened
radical-square-zero proof: the cut algebra `H` is directly a hereditary quotient
of the representation-finite algebra `A`.

## Canonical implications

- Replace the Dynkin-path claim by the stronger representation-finite
  hereditary claim over arbitrary fields.
- Remove every field and splitness restriction from the
  radical-square-zero claim.
- The universal campaign remains open for representation-finite algebras of
  higher Loewy length and for other bound-algebra families.
