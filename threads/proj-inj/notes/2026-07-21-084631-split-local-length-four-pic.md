# Split local algebras of length at most four satisfy PIC

Date: 2026-07-21T08:46:31+09:00
Agent: codex

## Statement

Let `k` be a field and let `A` be a finite-dimensional local `k`-algebra such
that

```text
A/rad(A) = k,          dim_k(A) <= 4.
```

Every self-orthogonal finite-dimensional right `A`-module is either projective
or injective. Consequently every basic self-orthogonal module has at most one
indecomposable summand, every basic Wakamatsu tilting module has exactly one,
and both the boundedness conjecture and `PIC(A)` hold.

This excludes, over a split base field, every local algebra of Cartan length
four from being the one-simple side of the natural `3`-versus-`1` candidate.

## A syzygy detector

Write `S=A/rad(A)`, the unique simple right module. If `M` is
self-orthogonal and some positive syzygy has `S` as a direct summand, then
dimension shifting gives

```text
0 = Ext_A^(n+1)(M,M) = Ext_A^1(Omega^n(M),M),
```

so `Ext_A^1(S,M)=0`. Induction on a composition series in the first Ext
variable gives `Ext_A^1(X,M)=0` for every finite-dimensional `X`. Thus `M` is
injective.

We use this detector repeatedly below.

## Reduction to the length-four two-loop case

If `rad(A)^2=0`, the result is `proj-inj:9`.

If `dim_k rad(A)/rad(A)^2=1`, then `A` is a local Nakayama algebra
`k[x]/(x^n)`. Its nonprojective indecomposables are

```text
M_l = A/(x^l),       1 <= l < n.
```

The standard two-periodic resolution has alternating differentials
`x^l` and `x^(n-l)`. After applying `Hom_A(-,M_l)`, the first coboundary is
zero and

```text
Ext_A^1(M_l,M_l) = ker(x^(n-l): M_l -> M_l) != 0.
```

Hence a self-orthogonal module over this algebra is projective.

It remains to take `dim_k(A)=4` with radical layers `(1,2,1)`. Put

```text
J=rad(A),       V=J/J^2,       W=J^2.
```

Here `dim V=2`, `dim W=1`, and `J^3=0`. Multiplication is a nonzero bilinear
form

```text
mu: V x V -> W.
```

If `mu` has rank two, it is nondegenerate on both sides. The functional that
extracts the coefficient of a fixed basis vector of `W` therefore makes
`(a,b) |-> lambda(ab)` a nondegenerate associative pairing on `A`. Hence `A`
is Frobenius, in particular local self-injective. Hoshino's theorem says that,
for a local self-injective Artin algebra with radical cube zero,
`Ext_A^1(M,M)=0` forces `M` projective. Thus this case is done.

Suppose `mu` has rank one. Up to a change of basis in `V` and rescaling a
basis `z` of `W`, there are two cases, according as the two rank-one factors
of `mu` are dependent or independent:

```text
(D)  x^2=z,       all other products in J are zero;
(I)  xy=z,        all other products in J are zero.
```

The letters stand for dependent and independent.

## The dependent rank-one form

In case `(D)`, as a right module,

```text
J = xA direct-sum yA = U direct-sum S,
```

where `U=xA` has length two and right multiplication by `x` maps its top
isomorphically to its socle. Every submodule of `J^t` is therefore, as an
`A`-module, of the form

```text
U^a direct-sum S^b.
```

Indeed the action on `J^t` factors through `k[x]/(x^2)`, and this is its
ordinary Jordan-block decomposition.

Let `M` be self-orthogonal. Its first syzygy is such a submodule. If `b>0`,
the syzygy detector makes `M` injective. If `b=0` and `a=0`, then `M` is
projective. Finally, the projective cover `A -> U`, `1 |-> x`, has kernel

```text
span_k{y,z} = S^2.
```

Thus if `b=0` and `a>0`, then `Omega^2(M)=S^(2a)`, and the detector again
makes `M` injective. This proves the assertion in case `(D)`.

## The independent rank-one form

In case `(I)` we again have

```text
J = xA direct-sum yA = U direct-sum S,
```

but now right multiplication by `y` gives the length-two block `U=xA`, and

```text
Omega(U) = U.
```

Indeed `A -> U`, `1 |-> x`, has both image and kernel `xA`. Every submodule
of `J^t` is again `U^a direct-sum S^b`, now by its Jordan decomposition for
right multiplication by `y`.

Let `M` be self-orthogonal. The cases with an `S` summand in `Omega(M)`, or
with `Omega(M)=0`, are already settled. Suppose therefore that a minimal
projective presentation has the form

```text
0 -> U^a -> A^t -> M -> 0,       a>0.
```

The period-one resolution of `U` has every differential given by left
multiplication by `x`. Applying `Hom_A(-,M)` gives

```text
Ext_A^1(U,M) = ker(X)/im(X),
```

where `X` is right multiplication by `x` on `M`. Self-orthogonality and
dimension shifting give `Ext_A^1(U,M)=0`, so

```text
ker(X)=im(X).
```

Choose top generators for the embedded `U^a` inside `J^t`. Their
`x`-coefficient matrix has rank `a`, because multiplication by `y` maps the
top of each `U` isomorphically to its radical. Hence `a<=t`. On the other
hand,

```text
dim_k(M)=4t-2a,       rank(X on M) <= t.
```

The equality `ker(X)=im(X)` and `X^2=0` imply

```text
rank(X on M)=dim_k(M)/2=2t-a.
```

Therefore `a>=t`, so `a=t`, and `rank(X)=t`.

Normalize the top generators of the kernel using their invertible
`x`-coefficient matrix. Their products by `y` span all copies of `z`, so
terms in `z` can be removed. The kernel then has generators

```text
v_j = x e_j + sum_i b_ij y e_i,       1<=j<=t,
```

for a matrix `B=(b_ij)`. The equality `rank(X)=t` forces `B` to be
invertible. In the quotient `M`, all `z e_i` vanish and

```text
x e_j = -sum_i b_ij y e_i.
```

Thus `M` has top with basis the images of the `e_i`, radical with basis the
images of `y e_i`, and `X` maps the first basis to the second by `-B`.

Now apply `Hom_A(-,M)` to the projective presentation. Since
`Hom_A(U,M)=ker(X)`, identify `Hom_A(U^t,M)` with `Mat_t(k)`. A homomorphism
`A^t -> M` has an arbitrary matrix `P` of top components. Restricting it to
the generators `v_j` gives the matrix

```text
PB-BP.
```

Consequently

```text
Ext_A^1(M,M) = Mat_t(k) / {PB-BP : P in Mat_t(k)}.
```

This quotient is nonzero: the trace annihilates every commutator and is a
nonzero linear functional on `Mat_t(k)`. This contradicts
self-orthogonality. Hence the independent case also leaves only projective
and injective self-orthogonal modules.

## Literature audit

The load-bearing external input is:

- Mitsuo Hoshino, *Modules without self-extensions and Nakayama's
  conjecture*, Archiv der Mathematik 43 (1984), 493--500, Theorem 3.4.
  The theorem states exactly that a module `X` over a local self-injective
  Artin algebra with radical cube zero is projective if
  `Ext_A^1(X,X)=0`. A prepared page-delimited derivative is
  `references/derived/text/hoshino-modules-without-self-extensions-1984.txt`,
  lines 375--396 (source pages 7--8); the source original is in the owner's
  Benson archive.

## Campaign consequence

For a split local algebra, Cartan entry four is now entirely excluded, not
only its radical-square-zero three-loop realization. Therefore the local side
of a split `3`-versus-`1` Wakamatsu witness must have composition length at
least five. Equivalently, the concrete Cartan-pencil match with a local
length-four algebra cannot be realized by a Wakamatsu bimodule.

## Canonical implications

- Add the theorem as `proj-inj:10`, status `proved/agent`.
- Strengthen the local candidate filter from radical-square-zero to all split
  local algebras of length at most four.
- Retain the field-splitting hypothesis: the rank-one bilinear-form and trace
  arguments above are stated over the residue field `k`.
