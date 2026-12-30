# Ext interpolation is positive for finite-global-dimension Nakayama algebras

Date: 2026-07-24T03:23:48+09:00
Agent: codex, incorporating a proof attack by internal agent
`ext_interval_matrix_stability`

## Status

The Cartan determinant conjecture is not proved in general here.  It is proved,
with a stronger interval statement, for every split-basic
finite-dimensional Nakayama algebra of finite global dimension over an
arbitrary field.

For

```text
B_d(i,j)
 = multiplicity of P_i in degree d of a minimal resolution of S_j,

P_A(u)=sum_d (-u)^d B_d,
```

one has

```text
det P_A(u)>0                    for every real 0<=u<=1.       (0.1)
```

In particular, `det C(A)=1`.

## 1. A paired-functional-walk lemma

Let `X` be finite.  Let `T` be the permutation matrix of a permutation
`tau:X->X`, and let `F` be the functional matrix of a map `f:X->X`:

```text
T e_i=e_(tau(i)),       F e_i=e_(f(i)).
```

Suppose column `i` of a finite matrix polynomial `P(u)` is the paired walk

```text
e_i-u e_(tau(i))
 +u^2 e_(f(i))-u^3 e_(f(tau(i)))
 +u^4 e_(f^2(i))-u^5 e_(f^2(tau(i)))+...
```

truncated in degree `d_i`, and suppose its two formal branches coalesce at
the first omitted pair:

```text
d_i=2m-1:   f^m(i)=f^m(tau(i))=:t_i,
d_i=2m:     f^(m+1)(i)=f^m(tau(i))=:t_i.              (1.1)
```

Assume also that `P(1)` is nonsingular.  Then

```text
det P(u)>0                    for 0<=u<=1.             (1.2)
```

To prove this, put

```text
K(u)e_i=(-1)^(d_i+1)u^(d_i+1)e_(t_i).
```

Completing each column to the infinite paired walk and cancelling its
coalesced tail gives, in the two parities of (1.1),

```text
(I-u^2F)P(u)=I-uT-(1-u)K(u).                          (1.3)
```

For example, when `d_i=2m-1`, the missing tail is

```text
(1-u)(I-u^2F)^(-1)u^(2m)e_(t_i);
```

when `d_i=2m`, it is its negative with initial power `u^(2m+1)`.
These are exactly the two signs in (1.3).

The determinant of a functional matrix is controlled by its directed
cycles:

```text
det(I-zF)
 =product_(directed cycles gamma of f)(1-z^|gamma|).  (1.4)
```

Indeed, order every functional-graph component by putting its directed
cycle first and its in-trees afterward.  The cycle block is cyclic
permutation and every tree diagonal block is zero.  Thus

```text
det(I-u^2F)>0                  for 0<=u<1.             (1.5)
```

The analogous cycle decomposition of `T` gives

```text
det(I-uT)>0                    for 0<=u<1.             (1.6)
```

Factor the right side of (1.3) as

```text
(I-uT)(I-L(u)),
L(u)=(1-u)(I-uT)^(-1)K(u).                            (1.7)
```

On a `T`-cycle of length `ell`,

```text
(I-uT)^(-1)
 =(I+uT+...+u^(ell-1)T^(ell-1))/(1-u^ell).
```

Consequently the absolute sum of column `i` of `L(u)` is exactly

```text
(1-u)u^(d_i+1)(1+u+...+u^(ell-1))/(1-u^ell)
 =u^(d_i+1).
```

Hence

```text
||L(u)||_1=max_i u^(d_i+1)<1                  (0<u<1). (1.8)
```

The real determinant of `I-L(u)` is therefore nonzero throughout `[0,1)`
and equals one at zero, so it is positive.  Equations (1.3)--(1.8) imply
positivity of `det P(u)` on `[0,1)`.  Continuity and the assumed
nonsingularity of `P(1)` give positivity at the endpoint.

## 2. Application to Nakayama algebras

It is enough to treat connected algebras.  For a connected line Nakayama
algebra, order vertices along the line.  Every positive-degree projective
in the resolution of `S_i` occurs strictly farther along the line, so
`P_A(u)` is unitriangular and its determinant is one.

Now use right modules for a connected cyclic Nakayama algebra with Kupisch
series `(c_i)` and number vertices so that `P_i` has composition factors

```text
S_i,S_(i+1),...,S_(i+c_i-1).
```

Define

```text
tau(i)=i+1,       f(i)=i+c_i                         (mod n).
```

The standard uniserial syzygy calculation gives projective terms

```text
degree 2r:     P_(f^r(i)),
degree 2r+1:   P_(f^r(i+1))                          (2.1)
```

until the resolution terminates.  This formula is also stated in
Marczinzik,
`references/items/arxiv/1605.09634v3/source/arxiv-source.tex`, lines
220--241 and 259--283.

For the terminal condition, lift indices to `Z`, extend `c_(i+n)=c_i`, put

```text
F(x)=x+c_x,       a_m=F^m(i),       b_m=F^m(i+1),
```

and represent a uniserial module by its half-open composition-factor
interval.  Induction on projective covers and kernels gives

```text
Omega^(2m)(S_i)   =[a_m,b_m),
Omega^(2m+1)(S_i) =[b_m,a_(m+1)).                    (2.2)
```

If `pd S_i=2m-1`, the last interval in (2.2) is projective precisely when
its right endpoint is `b_m`, so

```text
F^m(i)=F^m(i+1).
```

If `pd S_i=2m`, its last interval is projective precisely when its right
endpoint is `a_(m+1)`, so

```text
F^(m+1)(i)=F^m(i+1).
```

After reduction modulo `n`, these are exactly the two coalescences in
(1.1).  Finite global dimension makes every column finite and gives

```text
P_A(1)=C(A)^(-1)
```

up to transpose, hence nonsingularity.  The paired-functional-walk lemma
proves (0.1).  Passing to the opposite algebra transposes the matrices and
gives the thread's left-module convention.  Disconnected Nakayama algebras
follow by block decomposition.

## 3. Countertests and exact verification

For the cyclic Kupisch series `(3,4,3,5,4)` from claim 10,

```text
det P_A(u)=1-u^3(1-u)^2.
```

The coefficientwise orientation from claim 10 fails, but the correction
operator above has

```text
||L(u)||_1=u^2<1.
```

Thus the proof genuinely uses the paired resolution walk rather than
coefficientwise positivity.

The exact identity (1.3) was checked on every finite-resolution Kupisch
series in

```text
2<=n<=6,       2<=c_i<=8,       min_i c_i<=n,
```

a total of `1,247` finite-global-dimension labeled series, including the
displayed example.  The verification command is

```text
uv run python \
  .research-scratch/cartan-determinant-proof/\
  ext-interval-matrix-stability/verify_nakayama_stability.py
```

This is a sanity check of the symbolic identity, not a substitute for the
proof.

## Canonical implications

- Ext interpolation is strictly positive on the full closed unit interval
  for every split-basic finite-global-dimension Nakayama algebra over any
  field.
- The paired-functional-walk lemma is a reusable sufficient criterion for
  interval positivity beyond the Nakayama class.
- Ext-interpolation positivity can survive failure of coefficientwise
  positivity; the terminal coalescence and the factored correction norm are
  the load-bearing data.
