# The crossed second return is impossible

Date: 2026-08-26T02:53:22+09:00
Agent: codex
Status: proved/agent

## Result

Continue with the no-target-loop diamond of claims 50--51.  Products are
written left-to-right, and

```text
ab=gd=mu,       p=lambda b,       q=b lambda,
```

where `p,q` are the first radical parameters at `x,y`, respectively.  The
crossed alternative in claim 51 cannot occur:

```text
d lambda=m a,       m:z->t.                              (152.1)
```

Consequently there is a morphism `kappa:y->t` such that

```text
q=kappa a.                                                (152.2)
```

The proof uses no two-point list and no contour-classification conclusion.
Its only infinite-type inputs are the already reconstructed closed-ray-chain
theorem and one self-dual instance of the affine `D~5` source-factor
obstruction proved inside claim 50.

## 1. The crossed branch completes a bitransit square

Assume `(152.1)` and put

```text
s=gm in M(t,t),             r=mg in M(z,z).               (152.3)
```

Associativity and the two diamond relations give

```text
s mu=gmab=g(d lambda)b=gd(lambda b)=mu p !=0.             (152.4)
```

The argument of claim 50, Section 2, now applies before its contradiction:
because `mu` already allows transit, `(152.4)` makes `mu` bitransit and makes
`s` the first radical parameter at `t`.  Indeed, a proper power of the first
source parameter would transport to a proper power of `p`, not to `p`.

Expanding `(152.4)` through the upper arm and cancelling the common nonzero
suffix `b` gives

```text
s a=a q.                                                  (152.5)
```

Thus `a` transports first parameter to first parameter and is bitransit.
There is a symmetric completion at the lower arm.  Since

```text
g r d=gmgd=s mu=mu p=gd p,
```

cancellation of the common nonzero prefix `g` gives

```text
r d=d p.                                                  (152.6)
```

Claim 50 already makes `d` transit.  Equation `(152.6)` therefore makes `r`
the first parameter at `z` and makes `d` bitransit.  Finally `s g=g r` makes
`g` bitransit.  In particular the three paths

```text
mg=r,                gmg=sg=gr,                qb=bp
```

are all nonzero.

## 2. The morphism `m` is a quiver arrow

Claim 51 says that `d lambda=ma` is the full generator of `M(z,y)`.  This
first forces `m` itself to be full.  If `u` were the full generator above a
proper descendant `m`, endpoint-chain comparability would give, up to units,

```text
m=r^i u                 or                 m=u s^i,
```

with `i>=1`.  Multiplication by `a`, using `s^i a=a q^i` in the second case,
would make `ma` a proper endpoint descendant of `ua`.  That contradicts the
fullness of `d lambda=ma`.

Choose a stable quiver path for `m` and write its last arrow as

```text
m=eta phi,              phi:v->t.                       (152.7)
```

There are only four possible objects `v`.

- If `v=t`, `(152.7)` makes `m` a proper target-radical descendant.
- If `v=y`, then `phi a` is a nonzero radical endomorphism of `y`, hence has
  ray `q^j` for some `j>=1`; now `ma=eta q^j` is not full.
- If `v=x`, write `g eta=mu p^i` using `M(t,x)=mu M(x,x)`.  Bitransit
  transport through `mu` changes this to `s^i mu`, so
  `s=s^i mu phi`.  First-parameter valuation forces `i=0`; hence the first
  source parameter is `s=mu phi` and factors through `x`.  The opposite of
  claim 50, Section 2, gives its Hom-split affine `D~5` occurrence.  That
  source-factor argument uses bitransitivity of `mu` but not the no-loop
  hypothesis of claim 50, so it applies here verbatim.
- Hence `v=z`.  Fullness of `m` makes the prefix `eta` a unit, and `m=phi`
  is an arrow.

This is the only reuse of the first-return affine occurrence.

## 3. Four possible factor failures are four closed ray chains

Consider the eight-occurrence coefficient category

```text
 y1 --b--> x1 --lambda--> y0 --b--> x0
                              ^          ^
                              a          d
                              |          |
                              t0 --g--> z0 --m--> t1 --g--> z1,
```

with the central relation `ab=gd`.  All displayed paths survive by Section 1.
A first-divergence check at the four places where a tail meets the diamond
shows that an external factorization can spoil cleaving only in one of the
following ways:

```text
q through a,        qb through d,        mg through d,
gmg through a.                                             (152.8)
```

Every other first divergence would factor one of the six displayed quiver
arrows, while the two central paths have already been identified by
`ab=gd`.  We exclude the four entries of `(152.8)` in order.  Each
contradiction is a closed alternating chain of four rays, forbidden by claim
28.

### 3.1. The loop `q` cannot factor through `a`

Suppose `q=kappa a`.  The rays

```text
kappa, b, d, m
```

form the four sides of an alternating source/target cycle.  The arrows `b,d,m`
dispose of all comparisons except the following three.  If `kappa=b h`, then
cancelling `b` from `b h a=b lambda` gives `h a=lambda`, so
`p=lambda b=h mu` factors through `t`, contrary to claim 50.  If
`kappa=h m`, then `kappa a=h d lambda`; cancellation of `lambda` from
`q=b lambda` factors the arrow `b` through `d`.  If `m=h kappa`, the same
calculation factors the arrow `d` through `b`.  Thus all four adjacent pairs
are incomparable, a forbidden closed ray chain.

### 3.2. The path `qb` cannot factor through `d`

Suppose `qb=e d`.  The alternating cycle is

```text
a, q, e, g.
```

The first pair is incomparable by Section 3.1 and irreducibility of `a`.
If either of `q,e` factors through the other, cancellation in `qb=ed`
factors `b` through `d` or `d` through `b`.  The arrow `g` cannot factor
through `e`; if `e=h g`, then cancellation of `b` from
`qb=hgd=hab` gives `q=h a`, excluded in Section 3.1.  Finally `g,a` are
distinct arrows from `t`.  This is again a closed ray chain.

### 3.3. The loop `mg` cannot factor through `d`

Suppose `mg=d h`.  The alternating cycle is

```text
lambda, a, g, h.
```

The first three are quiver arrows.  If `h=u g`, cancellation of `g` in
`mg=d u g` factors the arrow `m` through `d`; the reverse factorization
would split the arrow `g`.  If `h=lambda u`, then

```text
mg=d lambda u=ma u
```

and cancellation of `m` factors the arrow `g` through `a`; the reverse
factorization would split `lambda`.  Hence this cycle is closed and
alternating as well.

### 3.4. The path `gmg` cannot factor through `a`

Suppose `gmg=a e`.  The alternating cycle is

```text
d, mg, e, b.
```

The pair `d,mg` is incomparable by Section 3.3 and irreducibility of `d`.
If either of `mg,e` factors through the other, cancellation in `gmg=ae`
factors `a` through `g` or `g` through `a`.  If `e=b h`, then

```text
gmg=ab h=gd h,
```

so cancellation of `g` makes `mg` factor through `d`, contrary to Section
3.3; the reverse factorization splits the arrow `b`.  The last pair `b,d`
consists of distinct arrows into `x`.  This excludes the final entry of
`(152.8)`.

## 4. The remaining coefficient category is representation-infinite

Kill the ideal generated by all length-four words in the six displayed
arrows.  None of the source paths above has length four, so all 23 source Hom
basis elements survive.  The resulting target coefficient skeleton has

```text
ab=gd,                  d lambda=ma
```

and dimension 22.  Section 3 makes the eight-occurrence functor
factor-closed.  The integral coefficient solver constructs a two-sided
retraction of its Hom-bifunctor map; it checks 164 naturality equations.

It remains only to see that the source itself has infinite type.  On its
eight vertices take dimension vector

```text
(2,3,3,2,1,2,2,1)
```

in the order `(t0,y0,z0,x0,y1,x1,t1,z1)`.  The base-change group has
dimension 36, while the eight arrow matrices have dimension 40.  The single
commutativity relation `ab=gd` imposes at most `2*2=4` equations, so the
representation variety has dimension at least 36.  Every orbit has dimension
at most 35 because scalar automorphisms stabilize every representation.
Over the algebraically closed field there are therefore infinitely many
orbits of this fixed dimension vector, and hence infinitely many
indecomposables.  The Hom retraction transfers this infinite type to the
quotient of the original ray category, contradicting representation-finiteness.

This proves that `(152.1)` is impossible.  Claim 51 now leaves only
`(152.2)`.

## 5. Exact certificate

The verifier is

```text
experiments/normalization-form-theory/
  simple_side_crossed_return_obstruction.py.
```

The exact command

```text
uv run python \
  experiments/normalization-form-theory/simple_side_crossed_return_obstruction.py
```

reports

```text
QPA {'field': 'GF(5)', 'dimension': 22}
crossed-return {
  'target_dimension': 22,
  'source_hom_dimension': 23,
  'naturality_equations': 164,
  'source_vertices': 8,
  'group_dimension': 36,
  'representation_variety_lower_bound': 36,
  'orbit_dimension_upper_bound': 35,
  'length_four_zero_words': 12}
```

The path normal forms, source dimension, Hom retraction, and dimension count
are integral and therefore characteristic-free.  QPA's Python binding over
`GF(5)` is only a presentation-dimension cross-check.  The session preflight
passed against the source-faithful Rust port at commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.

## Literature comparison

The eight-occurrence category is the configuration conventionally drawn as
BGRS Figure 36.  Here its occurrence retraction and infinite-type dimension
vector are independently certified, and all four external factor failures
are removed uniformly by the independently reconstructed closed-ray-chain
theorem.  No BGRS diamond or contour conclusion is imported.

## Canonical implications

- The second reverse morphism `kappa:y->t` now exists.
- Its irreducibility is not yet proved.
- Supplementary arrows and the final return relations in the clean diamond
  remain open.
