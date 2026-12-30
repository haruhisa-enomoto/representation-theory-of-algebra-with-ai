# Frobenius avoidance extends non-open bricks over finite fields

Date: 2026-09-05T09:40:19+09:00
Agent: codex
Status: proved/agent

## Statement

Let `A` be a finite-dimensional algebra over `k=F_q`, and put
`K=bar F_q`. Suppose a finite semibrick `S` in `mod A` contains a brick
`B` such that some indecomposable summand `C` of `K tensor_k B` has a
non-open orbit in its variety of `A_K`-representations. Then `S` is
contained in an infinite semibrick in `mod A`.

Here a brick has a division endomorphism ring; it need not be absolutely
indecomposable. Each summand `C` above is an absolute brick. Non-open means
that an irreducible component containing `C` properly contains its orbit
closure. We use reduced representation varieties, not the tangent space
of the representation scheme. A self-extension alone is not the hypothesis.

Consequently, if `A` has no infinite semibrick, every geometric constituent
of every `A`-brick has an open orbit. If such an `A` is brick-infinite, then

```text
dim_k B / [End_A(B):k]
```

is unbounded among its bricks. In particular Enomoto's conjecture holds
over finite fields for brick-infinite algebras with bounded values of this
ratio. The theorem also extends to base fields algebraic over finite fields,
as explained below.

This does not resolve the case of unbounded open geometric brick orbits.

## Finite-field bricks and their geometric constituents

By Wedderburn, `E=End_A(B)` is a finite field `F_(q^h)`. Its action makes
`B` an `A_E`-module `C_E`, with `End_(A_E)(C_E)=E`. Thus `C_E` is
absolutely a brick: Hom commutes with field extension. Its restriction to
`A` is `B`, and separable scalar extension gives

```text
K tensor_k B = direct-sum_(i=0)^(h-1) F^i C,
```

where `F` applies `q`-th powers to representation matrices and `C` is the
geometric extension of `C_E`. Moreover

```text
End_(A_K)(K tensor_k B) = K tensor_k E = K^h.
```

It follows that these `h` constituents are pairwise nonisomorphic,
pairwise Hom-orthogonal absolute bricks. Choose matrices for `C` over `E`,
so `F^h C=C` as a point. The same discussion applied to every member of
`S` produces a finite, Frobenius-invariant geometric semibrick `S_K`.

Fix an irreducible component `Z` through `C` with
`closure(O_C) proper-subset Z`. Work in the affine variety of algebra
representations on `K^n`, where `n=dim_E C_E`; no splitness assumption on
`A` is needed. The connected group `GL_n` preserves every irreducible
component, so

```text
D:=dim Z > dim O_C = n^2-1.
```

The component is defined over a finite extension `F_(q^e)`. Enlarge `e`
to be divisible by `h`.

## The graph of each Frobenius power has a Hom-orthogonal open part

For every positive integer `s`, both closed sets

```text
H_s^+ = {X in Z : Hom(X,F^s X) != 0},
H_s^- = {X in Z : Hom(F^s X,X) != 0}
```

are proper subsets of `Z`.

If `h` does not divide `s`, the point `C` belongs to neither set, by the
geometric semibrick decomposition. Suppose instead that `h` divides `s`.
If, for example, `H_s^+=Z`, the Hom dimension is at least one everywhere
and equals one at `C`. On an open neighborhood `V` of `C`, the Hom spaces
therefore form a rank-one vector bundle: they are kernels of a matrix of
regular functions of constant rank. In its total space, the invertible
maps form an open set containing `(C,1_C)`. Projection of a vector bundle
is open. Thus a nonempty open subset of `Z` consists of representations
`X` isomorphic to `F^s X`.

Every such representation has a form over `F_(q^s)`. Indeed, if
`F^s X=g X g^-1`, Lang's theorem on `GL_n` supplies `u` with
`g=F^s(u)^-1 u`; then `u X u^-1` is fixed by `F^s`. There are only
finitely many representations on `F_(q^s)^n`. Hence the open subset is
contained in finitely many `GL_n`-orbits. All representations have scalar
automorphisms, so those orbits have dimension at most `n^2-1`, contrary
to `dim Z>n^2-1`. The proof for `H_s^-` is identical.

The equations give a uniform degree estimate. Choose finitely many algebra
generators for `A` and write the intertwining equations using `n^2`
unknown matrix entries. After substituting `F^s X`, each coefficient has
degree at most `q^s+1` in the coordinates of `X`. Properness of `H_s^+`
means that some full-column minor is nonzero on `Z`. Thus

```text
H_s^+ subset Z intersect V(f_s^+),
deg f_s^+ <= n^2(q^s+1),       f_s^+|Z != 0,
```

and likewise for `H_s^-`. No uniform choice of the minor is necessary.

## Simultaneous avoidance of a whole finite Galois orbit

We may also impose any fixed finite list of Hom-orthogonality constraints
whose loci are nonempty open subsets of `Z`, together with the brick
condition. Denote their intersection by `U`.

Let `r` tend to infinity through multiples of `e`, and set `Q=q^r`.
Lang--Weil, applied to the fixed geometrically irreducible variety `Z`,
gives

```text
|U(F_Q)| = Q^D + O_U(Q^(D-1/2)).                         (1)
```

For any nonzero-on-`Z` polynomial `f` of degree `a`, cumulative Bezout
and the affine point bound of Lachaud--Rolland give

```text
|(Z intersect V(f))(F_Q)| <= (deg Z) a Q^(D-1).           (2)
```

This bound is valid even if `f` is not defined over `F_Q`. We need only
exclude both `H_s^+` and `H_s^-` for `1<=s<=floor(r/2)`. Their union has
at most

```text
2(deg Z)n^2 Q^(D-1) sum_(s=1)^floor(r/2) (q^s+1)
    = O_Z,n,q(Q^(D-1/2))                               (3)
```

points. The constants are independent of `r`. Equations (1)--(3) leave
a point `X in U(F_Q)` for every sufficiently large admissible `r`.

All `r` conjugates of this point are pairwise Hom-orthogonal. For powers
at most `r/2` this is the chosen exclusion. If `r/2<s<r`, applying
`F^(r-s)` changes a map `X -> F^s X` into a map `F^(r-s)X -> X`,
and conversely for the other direction. These have already been excluded.
Applying Frobenius to both arguments reduces any pair of distinct
conjugates to these cases. In particular their orbit has exactly `r`
distinct isomorphism classes.

Let `X_Q` denote the module defined by the chosen matrices over `F_Q`,
and restrict scalars:

```text
B_r=Res_(F_Q/k) X_Q.
```

Its geometric extension is the direct sum of those `r` absolute bricks,
so its geometric endomorphism algebra is `K^r`. The scalar action already
embeds `F_Q` in `End_A(B_r)`, and Hom base change shows that the latter
has `k`-dimension `r`. Therefore

```text
End_A(B_r)=F_Q.
```

In particular `B_r` is a brick over the original field.

## Preserving an arbitrary finite semibrick containing the seed

Asai's fixed-brick open-locus argument gives nonempty open subsets
`Z intersect C^perp` and `Z intersect ^perp C`, because `C` has a
non-open orbit. For every other constituent `L` of `S_K`, the loci
`Hom(X,L)=0=Hom(L,X)` already contain `C` and are open in `Z`.
Intersect these loci with the open brick locus to define `U` above.

The resulting `X` is orthogonal to every member of `S_K`. Frobenius
invariance of `S_K` gives the same assertion for every conjugate of `X`.
After restriction and Hom base change, `B_r` is Hom-orthogonal to every
member of `S`. Thus `S union {B_r}` is a larger finite semibrick, still
containing `B`. The construction can be repeated with the original
component `Z` and original seed `C`. It produces a countably infinite
semibrick containing `S`.

## Consequences and scope guards

If there is no infinite semibrick, the preceding theorem forces every
geometric constituent of every brick to have an open orbit. In each fixed
dimension there are only finitely many such orbits: each is dense in an
irreducible component, and there are finitely many components. A finite
Frobenius orbit of absolute bricks determines at most one brick over `k`.
For example, Lang's theorem gives descent and uniqueness of a form for
its direct sum, whose automorphism group is a product of multiplicative
groups and is connected. Hence a bound on the dimensions of geometric
constituents would leave only finitely many bricks over `k`. Those
dimensions are precisely `dim_k B/[End_A(B):k]`, proving the stated
unboundedness and bounded-ratio corollary.

For `k` algebraic over a finite field, descend the algebra, a finite
semibrick, and its representation matrices to a common finite subfield
`k_0`. The descended modules are bricks: their endomorphism algebras
embed, by Hom base change, in division rings, and finite domains are
division rings. Orthogonality also descends. Apply the finite-field
theorem to a descended brick with the prescribed non-open geometric
constituent. On extending the resulting infinite semibrick to `k`, each
brick splits into finitely many pairwise orthogonal bricks, because its
finite endomorphism field is separable over `k_0`. Distinct original
members remain orthogonal after extension. Taking all these constituents
gives an infinite semibrick containing the prescribed one.

Scalar extension alone still does not reduce Enomoto to algebraically
closed fields, even when the original field is finite. For an explicit
guard, put `k=F_q`, `E=F_(q^2)`, and `sigma(a)=a^q`. Let

```text
A=E direct-sum (E_sigma)^2,
(a,u)(b,v)=(ab, a v + u sigma(b)).
```

The second summand is a square-zero ideal; this is a six-dimensional
local `k`-algebra. Its only brick is its simple module: any nonsimple
module has a nonzero noninvertible endomorphism factoring through the
unique simple, from its top to its socle. Over `K`, the two idempotents
of `K tensor_k E=K x K` are interchanged by the right twisting, so
`A_K` is the radical-square-zero algebra with two arrows in each
direction between two vertices. Setting one direction to zero gives a
two-Kronecker quotient. The dimension-`(1,1)` representations `(1,t)`
of that quotient, for `t in K`, form an infinite semibrick. The original
simple has two open simple geometric constituents, so it does not meet
the hypothesis of the theorem. In particular, replacing the constituent
hypothesis by non-openness of the orbit of the whole scalar extension
would be invalid.

## Source checks

- Sota Asai, *Maximal finite semibricks consist only of open bricks*,
  arXiv:2501.13476v3,
  `references/items/arxiv/2501.13476v3/source/max_semibrick4_arXiv3.tex`,
  lines 475--554: the rank-one Hom-bundle proof of the fixed-brick
  open loci and extension of a finite semibrick over an algebraically
  closed field. The Frobenius-graph and simultaneous counting argument
  above is an agent argument, not attributed to that paper.
- Serge Lang and Andre Weil, *Number of Points of Varieties in Finite
  Fields*, American Journal of Mathematics 76 (1954), 819--827,
  Theorem 1, p. 819. The affine estimate follows by projective closure
  and removal of its lower-dimensional boundary. Local derivative:
  `references/derived/text/lang-weil-number-points.txt`, PDF page 1;
  the theorem was checked against its rendered source image.
- Serge Lang, *Algebraic Groups Over Finite Fields*, American Journal of
  Mathematics 78 (1956), 555--563, Theorem 1 and its corollary, p. 557.
  We use the surjectivity of `u -> u^-1 F(u)` for connected groups,
  in particular `GL_n`, and its equivalent opposite convention.
  Local derivative:
  `references/derived/text/lang-algebraic-groups-finite-fields.txt`,
  PDF page 3; the corollary was checked against its source image.
- Gilles Lachaud and Robert Rolland, *On the Number of Points of
  Algebraic Sets over Finite Fields*, arXiv:1405.3027v2,
  `references/items/arxiv/1405.3027v2/source/arxiv-source.tex`,
  lines 211--222 (cumulative Bezout) and 245--259 (point bound, without
  a field-of-definition restriction). These supply the degree-uniform
  bound required when `s` grows with `r`.

## Canonical implications

- The non-open geometric-brick route to Enomoto now includes finite
  fields and their algebraic extensions, whenever the geometric brick
  occurs in the scalar extension of a brick over the original field.
- Over finite fields, an unresolved brick-infinite algebra without an
  infinite semibrick must have open geometric constituents of unbounded
  dimension. Growth of endomorphism-field degrees at bounded geometric
  dimension cannot account for a counterexample.
- The explicit local twisted square-zero algebra rules out unrestricted
  descent of infinite semibricks even from the algebraic closure of a
  finite field. The full Enomoto and Asai conjectures remain open here.
