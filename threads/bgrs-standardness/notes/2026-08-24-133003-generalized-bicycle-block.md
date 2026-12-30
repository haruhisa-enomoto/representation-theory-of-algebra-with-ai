# The generalized bicycle correction block

Date: 2026-08-24 13:30:03 JST

Agent: codex

## Purpose

The initial deformation model isolated the Riedtmann penny-farthing as a
coupled two-equation correction block of determinant two.  Bautista and
Salmerón's later notion of a bicycle shows that this is the order-two member
of a family.  Thus determinant two is not forced by the algebra of admissible
changes alone: the finite-representation-type geometry must exclude the
higher-order members.

## Literature input

Let `p` be prime.  In R. Bautista and L. Salmerón, *On non-standard algebras
and their representations*, Arch. Math. **56** (1991), 16--34, section (1.6),
pp. 18--19, a bicycle of order `p` has an oriented cycle

`z -alpha_1-> x_1 -> ... -> x_{n-1} -alpha_n-> z`

and a loop `rho` at `z`.  In their left-to-right composition convention its
support has relations

```text
alpha_n alpha_1 = c alpha_n rho alpha_1,
alpha_1 ... alpha_n = rho^p,
alpha_n rho^2 = rho^2 alpha_1 = rho^(p+2) = 0,
```

with `rho^(p+1) != 0 != alpha_n rho alpha_1`.  They prove that this support is
nonstandard exactly when `c != 0` and `char(k) = p`.  They also state that the
Riedtmann contours are special bicycles of order two.  The displayed
relations were checked against the source image; the reusable OCR derivative
is at
`references/derived/text/bautista-salmeron-non-standard-algebras.txt`,
lines 127--147.

Evidence status for this paragraph: **proved/literature**.

## Uniform algebraic calculation

Replace `p` temporarily by an arbitrary integer `q >= 2`, and retain the same
relations with `rho^q` and `rho^(q+2)`.  Change the representative of the
outgoing arrow by

```text
alpha_1' = alpha_1 - c rho alpha_1.
```

Then the short zero relation becomes exact:

```text
alpha_n alpha_1' = 0.
```

The same change creates one residual term in the long contour:

```text
alpha_1' alpha_2 ... alpha_n
  = rho^q - c rho^(q+1)
  = rho^q(1-c rho).
```

If `q` is invertible in `k`, the nilpotent unit `1-c rho` has a unique
`q`-th root with constant term one.  Setting

```text
rho' = rho (1-c rho)^(1/q)
```

therefore gives `(rho')^q = rho^q(1-c rho)` and standardizes both primitive
relations simultaneously.  This argument is finite: the binomial/root series
is evaluated in the truncated local algebra.

At the first nontrivial layer, write `z` for the short-zero residual and `t`
for the long-contour residual.  An arrow correction with parameter `a` and a
loop correction `rho -> rho + d rho^2` act, up to harmless choices of signs in
the two residual coordinates, by

```text
(z,t) -> (z-a, t-a-q d).
```

Thus the coupled Fox block is equivalent over the integers to

```text
[ 1  0 ]
[ 1  q ]
```

and has determinant `q`.  For `q=2` this is exactly the previously recorded
penny block; the square-root correction is its exact nonlinear integration.

If `char(k)=p=q` is prime, a change `rho' = a rho + b rho^2 + ...` cannot
produce a `rho^(p+1)` coefficient in `(rho')^p`: in the truncated commutative
loop algebra the Frobenius identity makes every nonconstant contribution have
degree at least `2p`, and `2p >= p+2`.  This is the infinitesimal determinant
obstruction in exact form and agrees with Bautista--Salmerón's nonstandardness
criterion.

Evidence status for this section: **proved/agent**.

## Consequence for the campaign

The desired statement "all reduced correction cycles are unit-pivot forests
except for a determinant-two penny" cannot be a purely formal statement about
primitive Fox corrections.  Higher determinant blocks occur in distributive
fitting categories.  The proof must use representation-finiteness at the
geometric step.

A sharper target is now:

1. a minimal self-overlapping port cycle produces a bicycle block of some
   order `q >= 2` (or produces a genuine closed ray chain directly);
2. for `q >= 3`, the bicycle has an explicit representation-infinite
   two-object residue, and is therefore incompatible with representation
   finiteness;
3. the only folded cycle not caught by that argument is `q=2`, whose block is
   invertible precisely when `char(k) != 2`.

Here is a concrete reduction for step 2.  In the full subcategory on `z` and
`x_1`, put

```text
gamma = alpha_1 : z -> x_1,
nu    = alpha_2 ... alpha_n : x_1 -> z.
```

Its paths satisfy

```text
gamma nu = rho^q,       nu gamma = c nu rho gamma,
nu rho^2 = 0,           rho^2 gamma = 0.
```

(In the standard form `c=0`; in the nonstandard support the second equality
is precisely the short bicycle defect.)

For `q >= 3`, quotienting by `rho^3` and `nu rho gamma` gives the fixed
two-object bound quiver

```text
x --nu--> z --gamma--> x,       rho : z -> z,

rho^3 = gamma nu = nu gamma = nu rho^2
      = rho^2 gamma = nu rho gamma = 0.                 (E)
```

The path basis in the displayed bicycle relations shows directly that this
is the indicated residue, not merely a further unidentified quotient.  The
two-point list used in BGRS records `(E)` as representation-infinite (their
item 22), but that list is unnecessary here.

Indeed, the universal bound-quiver cover of `(E)` contains the following
finite convex subcategory `K` (the arrow labels indicate their images in
`(E)`):

```text
                  a --nu--> c --gamma--> b
                            |            
                            |rho         
                            v            
                  f --nu--> e

                  d --rho--> c
                  d --gamma--> g
```

Thus the underlying tree has the six arrows

```text
a -> c -> b,    d -> c -> e,    f -> e,    d -> g,
```

and its only relation is the zero path `a -> c -> b`.  Concretely, this is
the radius-two subtree of the universal cover consisting of one lift `c` of
`z`, its four neighbors, and the indicated outer neighbors of the two
`rho`-neighbors.  The other defining zero paths of `(E)` leave this subtree;
the path `d -> c -> e` is `rho^2` and remains nonzero.  This verifies both
convexity and the asserted presentation of `K`.

Give the vertices `(c,d,e,a,b,f,g)` dimensions

```text
(3,2,2,1,1,1,1).
```

The six arrow-matrix spaces have total dimension

```text
3 + 3 + 6 + 6 + 2 + 2 = 22.
```

The single relation is one scalar equation, so every irreducible component
of the representation variety has dimension at least `21`.  The base-change
group has dimension

```text
3^2 + 2^2 + 2^2 + 1 + 1 + 1 + 1 = 21.
```

Because the diagram is connected, the diagonal scalar subgroup fixes every
representation; hence every orbit has dimension at most `20`.  The variety
therefore has infinitely many base-change orbits.  If there were only
finitely many indecomposable `K`-modules, there would be only finitely many
modules of this fixed dimension vector, so `K` is representation-infinite.

The covering projection is cleaving, as is its restriction to the convex
subcategory `K`; the standard cleaving lemma therefore implies that `(E)` is
representation-infinite.  Equivalently, this last inference follows from the
restriction/coinduction splitting attached to the locally injective subtree
map.  Consequently no order-`q` bicycle with `q >= 3` can occur in a
representation-finite category: full subcategories and their residue
categories preserve representation-finiteness.

Evidence status for the higher-bicycle exclusion: **proved/agent**.

The earlier suggestion that every higher bicycle must itself unfold to a
closed ray chain is not needed and should not be used.  A critical residue is
a distinct representation-infinite obstruction; absence of infinite chains
alone does not characterize finite representation type.

## Canonical implications

- Replace the campaign's provisional "cycle or penny" assertion by "closed
  ray chain or bicycle; higher bicycles have a fixed critical residue, and
  the surviving order-two bicycle is the penny."
- The occurrence of the coefficient two has a conceptual interpretation: it
  is the power-map derivative for the only folded bicycle compatible with
  finite representation type, not a universal feature of Fox incidence.
