# Nonsplit descent does not beat the cyclic-cover dominant-dimension cap

Date: 2026-08-05T09:17:20+09:00
Agent: codex

Status: `proved/agent` for forms and descent of the recorded cyclic-cover
family.

## The proposed shortcut

The YamDom cover family starts from

```text
Lambda_r = k<x,y>/(x^(r+1),y^2,yx-qxy),
deg(x)=1, deg(y)=0 in Z_r,
```

and its smash-product cover
`B_r=Lambda_r # (k Z_r)^*`.  Its marked lift `M_r` has no self-extensions in
degrees `1,...,2r-2` and first returns in degree `2r-1`; see the
[`cover-family theorem`](../../yamdom-counterexample/notes/2026-07-21-152013-cover-family-theorem.md)
and its source-level calculation in the
[`proof sketch`](../../yamdom-counterexample/notes/2026-07-21-150351-cover-family-proof-sketch.md).

The tempting shortcut was to choose a nonsplit field and hide the `r` cover
vertices in a small number of Galois orbits.  If the Ext-free window remained
of order `r` while the number of simple modules became fixed, the resulting
Mueller endomorphism algebras would violate any simple-count bound on dominant
dimension.  Two independent facts prevent this.

## The cover uses the dual Hopf algebra

The grading cover is a smash product with `(k Z_r)^*`, not with the group
algebra `k Z_r`.  As an algebra of functions,

```text
(k Z_r)^* = k^(Z_r) ~= k^r
```

over every field.  Thus a factorization such as
`F_q Z_l ~= F_q direct-product F_(q^(l-1))` concerns the wrong Hopf side and
does not merge any cover idempotents.  Any actual reduction of the simple
count must be genuine semilinear descent of the quiver algebra.

## Cross-Ext formula under descent

Let `L/k` be a splitting extension and suppose a descended module `X` splits
as

```text
X tensor_k L ~= direct-sum_(s in S) M_s,
```

where the `M_s` are grading translates of the marked cover module.  Faithful
flatness and finite-dimensional base change give

```text
Ext_A^i(X,X) tensor_k L
  ~= direct-sum_(s,t in S) Ext_(B_r)^i(M_s,M_t).       (1)
```

There is no cancellation between different pairs: the left side vanishes if
and only if every summand on the right does.

The graded resolution of the base module has one nonzero internal Ext colour
in each degree.  Up to reversing the cyclic grading, its colours are

```text
degree 2j:     j,
degree 2j+1:  -j-1.                                  (2)
```

Formula (2) is the sign convention compatible with the certified first
return `2r-1`; only membership in a subgroup is used below, so reversing all
colours changes nothing.  Consequently (1) is nonzero precisely when the
colour in (2) belongs to the difference set `S-S`.

## Every quiver form is translational

The cover quiver has, at every vertex `i`, a unique nonloop arrow
`i -> i+1`.  Hence any vertex permutation `pi` induced by a semilinear quiver
form satisfies

```text
pi(i+1)=pi(i)+1.
```

It is therefore a translation.  If the descent group generates the
translation subgroup

```text
H = n Z_r <= Z_r,
```

then there are exactly `n` vertex orbits, and a marked orbit has
`S-S=H`.  Equations (1)--(2) now give

```text
Ext_A^i(X,X)=0     for 1 <= i <= 2n-2,
Ext_A^(2n-1)(X,X) != 0.                              (3)
```

Indeed, the first odd index with `-j-1 in n Z_r` is `j=n-1`; the first
positive even one occurs later, at `2n`.  Thus the self-orthogonality window
is controlled by the number of vertex orbits, not by the hidden splitting
degree.

When the descended marked module is indecomposable, the corresponding
generator-cogenerator endomorphism algebra has `n+1` simple modules and,
by Mueller's formula and (3),

```text
domdim = 2n = 2(n+1)-2.
```

This is exactly the old cover cap.  In the transitive case `n=1`, the marked
module already has nonzero `Ext^1`.

The superficially attractive Frobenius orbit `{0},F_l^*` does not evade the
translation lemma.  Multiplication by `q` sends the distinguished step-one
arrow to a step-`q` arrow, so it is not an automorphism of this one-arrow
cyclic cover unless `q=1` in `Z_l`.  Even abstractly, a large orbit with full
difference set would make `Ext^1` nonzero by (1).

## Canonical implications

- Nonsplit factorization of the group algebra cannot change the simple count
  because the cover uses the split dual Hopf algebra.
- Every genuine quiver-form descent of this exact one-arrow cyclic cover
  trades Ext-window length for vertex-orbit count at the same rate and cannot
  exceed `2n-2` dominant dimension.
- This closes only forms of the recorded cyclic-cover construction.  A new
  rational mechanism could still use several arrow colours with a nontranslation
  Galois action, or leave the cover framework entirely.
