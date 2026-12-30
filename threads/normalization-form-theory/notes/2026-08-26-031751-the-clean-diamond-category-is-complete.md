# The clean diamond category is complete

Date: 2026-08-26T03:17:51+09:00
Agent: codex
Status: proved/agent

## Result

The four-object category in claims 50--54 has exactly the six quiver arrows

```text
t --a--> y --b--> x,          t --g--> z --d--> x,
x --lambda--> y --kappa--> t,                         (155.1)
```

and, after rescaling arrow representatives, is isomorphic to the category
presented by

```text
lambda kappa=0,          ab=gd,          b lambda=kappa a.  (155.2)
```

Thus the clean four-object diamond-window theorem is complete.  The proof
uses an exact six-case separated-graph census, two four-ray chains, one
transport-valuation contradiction, and a 21-element integral normal form.
It does not use the classical list of four-point quivers or the two-point
mild-category list.  Products are written left-to-right.

Put

```text
mu=ab=gd,       p=lambda b,       q=b lambda=kappa a,
s=a kappa.
```

Then `p,q,s` are first corner parameters, `mu,a,b` are bitransit, and
`mu p!=0`.

## 1. Exact census of possible extra arrows

The separated graph of `(155.1)` is the disjoint union of two `A4` paths.
Parallel arrows are impossible because their radical-square-zero quotient is
the Kronecker quiver.  Add one new ordered edge between the four objects and
require every component of the new separated graph to remain Dynkin.  Exact
positive-definite Cartan testing leaves only

```text
t->t,       x->x,       z->z,       x->t,
y->z,       z->y.                                         (155.3)
```

No pair of entries in `(155.3)` can coexist while preserving Dynkin type.
The loops at `x` and `t` are already impossible: there is no loop at `x` by
the orientation hypothesis, while the first parameter `s=a kappa` factors
through two arrows and therefore cannot itself be a loop arrow.  Up to the
opposite-category symmetry, it remains to exclude only

```text
theta:x->t,             rho:z->z,             epsilon:y->z.
```

The census is a complete finite calculation, not a sample.

## 2. An extra arrow `x->t` closes a four-ray chain

We first need the symmetric form of claim 50's nonfactorization.  The first
parameter `s` does not factor through `x`.  Indeed, suppose
`s=uv` through `x`.  Since `mu` is the full bitransit generator of `M(t,x)`,
write `u=mu p^i=s^i mu`.  First-parameter valuation forces `i=0`, so
`s=mu v`.  Cancelling `mu` from

```text
s mu=mu p
```

then gives `v mu=p`, contrary to claim 50.

Now suppose that `theta:x->t` is an arrow.  The four rays

```text
p, theta, s, mu                                          (155.4)
```

form an alternating source/target cycle.  The pair `p,theta` is incomparable
because `p` does not factor through `t` and `theta` is an arrow.  The pair
`theta,s` is incomparable because `s` does not factor through `x`.  Finally,
`mu` is full, while neither `s` nor `p` factors through the opposite endpoint.
Thus the remaining two pairs are incomparable as well.  The closed-ray-chain
theorem excludes `(155.4)`.

This replaces the classical two-point mild-category argument.

## 3. A loop at `z` closes another four-ray chain

Suppose next that `rho:z->z` is a loop arrow.  The census says that there is
then no other supplementary arrow.  In this quiver

```text
M(x,z)=0.                                                (155.5)
```

Indeed every path from `x` to `z` starts with `lambda`, eventually uses
`kappa g`, and between these pieces can only wind around the first corner
parameters.  The transport identities

```text
lambda q=p lambda,             q kappa=kappa s
```

reduce it to a path containing `lambda kappa=0`.

On the other hand `kappa g` is nonzero, since

```text
a(kappa g)d=s mu=mu p!=0.                               (155.6)
```

The four rays

```text
b, d, rho, kappa g                                      (155.7)
```

alternate by common target and common source.  The arrow pairs are
incomparable.  Equation `(155.5)` says that `kappa g` cannot factor through
`b`.  It remains only to exclude a factorization `kappa g=h rho`.

Such a factorization makes `rho d` nonzero.  Since `d` allows transit and
`rho` is the first parameter at `z`, write

```text
rho d=d p^n,               n>=1.
```

Also write `h d=b p^j`, with `j>=0`, using fullness and bitransitivity of
`b`.  From

```text
kappa g d=q b=b p=h rho d
```

we obtain `b p=b p^(j+n)`.  If `j=0`, the equality `hd=b` factors the arrow
`b` through `z`; if `j>0` or `n>1`, corner valuation is impossible.  Thus all
four pairs in `(155.7)` are incomparable, contradicting claim 28.

## 4. A cross-arrow raises the first-descendant order

Suppose finally that `epsilon:y->z` is an arrow.  The nonzero path
`kappa g` is a proper endpoint descendant of `epsilon`.  By one-port control,
one of the following ray equalities holds:

```text
kappa g=q^m epsilon             or
kappa g=epsilon r^m,             m>=1,                 (155.8)
```

where `r` is the first parameter at `z` in the second case.  Whenever the
composite `epsilon d` is nonzero, it is a proper descendant of the arrow `b`,
so bitransitivity gives

```text
epsilon d=q^n b=b p^n,           n>=1.                 (155.9)
```

In the first case of `(155.8)`, nonvanishing of `kappa g d` first shows that
`epsilon d!=0`, so `(155.9)` applies.  Equations `(155.6)` and `(155.9)` give

```text
mu p=a q b=a q^(m+n)b,
```

contradicting first-corner valuation because `m+n>=2`.  In the second case,
transit through `d` has some positive exponent `e`, so

```text
r^m d=d p^(em).
```

Thus `kappa g d=epsilon d p^(em)` is nonzero, which also proves
`epsilon d!=0` and makes `(155.9)` available.  Now `kappa g d=b p` becomes

```text
b p=epsilon d p^(em)=b p^(n+em),
```

again impossible.  The opposite-category argument excludes `z->y`.

Sections 1--4 prove that `(155.1)` is the entire quiver.

## 5. The three relations are complete

Choose arrow representatives so that the two nonzero equalities in `(155.2)`
hold literally; the zero equality already does.  Let `B` be the presented
category.  The completed monic system is

```text
gd -> ab,          kappa a -> b lambda,
lambda kappa -> 0, lambda b lambda -> 0.               (155.10)
```

The last relation is the unique overlap consequence of the first three.
The 21 normal paths are

```text
4 identities;
a,b,g,d,lambda,kappa;
ab, a kappa, b lambda, d lambda, lambda b, kappa g;
ab lambda, a kappa g, b lambda b, d lambda b;
omega=ab lambda b.                                     (155.11)
```

The ray `omega=mu p` is nonzero in the original category.  In `B` it is
annihilated on both sides by every composable radical arrow.  Moreover it
spans the unique minimal two-sided ideal.  The exact certificate checks all
13 nonzero Hom slots.  Five are one-dimensional and admit a context sending
their generator to `omega`.  Each of the other eight has a shallow/deep
basis `(u,u')`; the certificate exhibits one integral context sending
`u` to `omega` and `u'` to zero, and another sending `u'` to `omega`.
Consequently every nonzero element of every Hom slot generates `omega`, in
every characteristic.

The natural functor `B->M` is full because `(155.1)` is the whole quiver.  If
its kernel were nonzero, the unique-minimal-ideal property would put `omega`
in the kernel.  But its image is `mu p!=0`.  Hence the kernel is zero and the
functor is an isomorphism.  This proves `(155.2)` is the complete relation
set.

## 6. Exact certificate

The verifier is

```text
experiments/normalization-form-theory/simple_diamond_completion.py.
```

The exact command

```text
uv run python \
  experiments/normalization-form-theory/simple_diamond_completion.py
```

reports

```text
QPA {'field': 'GF(5)', 'dimension': 21}
separated-census {
  'single_edge_candidates': (
    ('t','t'), ('y','z'), ('z','y'), ('z','z'), ('x','t'), ('x','x')),
  'candidate_count': 6,
  'compatible_candidate_pairs': 0}
clean-presentation {
  'dimension': 21,
  'hom_slots': 13,
  'two_dimensional_hom_slots': 8,
  'radical_annihilation_checks': 2,
  'minimal_ideal_dimension': 1}
```

The separated-Cartan tests, path normal form, and minimal-ideal contexts are
integral and characteristic-free.  QPA's Python binding over `GF(5)` is only
the independent presentation-dimension cross-check.  The session preflight
passed against the source-faithful Rust port at commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.

## Literature comparison

The conclusion is the local category in BGRS Lemma 7.4.  The present proof
does not import that lemma.  Its supplementary-quiver list is regenerated by
an exact separated-graph census; its `x->t` case is replaced by the
independently reconstructed closed-ray-chain theorem rather than the
classical two-point list; and completeness of the relations is certified by
the explicit integral normal form and unique-minimal-ideal test.

## Canonical implications

- The clean four-object diamond-window theorem is complete in arbitrary
  characteristic.
- Claims 48 and 47 can now upgrade every distinct-endpoint simple-side
  contour to this exact length-two diamond category.
- The next campaign step is global: insert this completed local theorem into
  the nondeep-contour normalization and disjointness argument.
