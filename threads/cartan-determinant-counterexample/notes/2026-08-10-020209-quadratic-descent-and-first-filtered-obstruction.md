# Quadratic descent and the first filtered obstruction

Date: 2026-08-10T02:02:09+09:00

Agent: codex

## Status

The quadratic-descent mechanism below is proved/agent.  Its exclusions for
positive gradings and left monomial rings use the cited proved/literature
results.  The explicit three-parameter filtered family is proved/agent to
have the stated basis, Cartan matrix, and a universal nonprojective syzygy
cycle.  It therefore does not contain a counterexample.

No counterexample to the Cartan determinant conjecture is obtained here.

## 1. Quadratic descent separates invariant and anti-invariant determinants

Let `L/k` be a quadratic separable extension, with nontrivial Galois element
`sigma`.  Let `A` be a split basic finite-dimensional `L`-algebra equipped
with a `sigma`-semilinear involutive automorphism `tau`.  Suppose that `tau`
acts freely on a complete set of primitive idempotents.  Choose one
idempotent in each orbit and order the idempotents as

```text
e_1,...,e_n,tau(e_1),...,tau(e_n).
```

Then the Cartan matrix of `A` has the block form

```text
C(A) = [ P  Q ].
       [ Q  P ]
```

Let `B=A^tau`.  Galois descent gives `L tensor_k B isomorphic_to A`.  The
primitive projective indexed by the orbit of `e_i` splits after scalar
extension into the two projectives indexed by `e_i` and `tau(e_i)`, and the
same statement holds for the corresponding simple module.  Base-changing a
composition series therefore gives

```text
C(B) = F := P+Q.                                      (1)
```

The other sector is

```text
D := P-Q,
```

and the elementary block determinant identity gives

```text
det C(A) = det(F) det(D).                              (2)
```

This identity is integral; it does not require dividing by two.

Global dimension is also preserved:

```text
gldim(B) = gldim(A).                                  (3)
```

For the first inequality, let `N` be a right `A`-module and restrict it to
`B`.  Inducing a projective `B`-resolution gives a projective resolution of
`N tensor_B A`.  Since `L/k` is separable, the extension `A/B` is separable,
so multiplication `N tensor_B A -> N` splits `A`-linearly.  Hence
`pd_A(N)<=pd_B(Res_B N)` and `gldim(A)<=gldim(B)`.

Conversely, for every right `B`-module `M`, the natural map

```text
M -> Res_B(M tensor_B A)
```

splits `B`-linearly: under `A isomorphic_to B tensor_k L`, choose a
`k`-linear map `lambda:L->k` with `lambda(1)=1` and use
`identity_M tensor lambda` as a retraction.  Restriction of an
`A`-projective is `B`-projective because `A` is free as a `B`-module.  Thus
finite projective resolutions over `A` restrict and split back to resolutions
over `B`, giving `gldim(B)<=gldim(A)`.

Consequently an equivariant split cover with

```text
det(F) = det(D) = -1
```

would have determinant-one split Cartan matrix upstairs and determinant
`-1` downstairs.  If the cover had finite global dimension, its fixed algebra
would be a genuine nonsplit counterexample.

A small numerical target is

```text
F = [2 3],    D = [0 1],
    [3 4]         [1 0]

P = [1 2],    Q = [1 1],
    [2 2]         [1 2]

C = [1 2 1 1]
    [2 2 1 2]
    [1 1 1 2]
    [1 2 2 2].
```

Here `det(F)=det(D)=-1` and `det(C)=1`.  The unresolved issue is not the
Cartan arithmetic but an equivariant finite-global-dimension realization.

## 2. Why graded and monomial descent cannot realize the target

Suppose the equivariant cover has a `tau`-stable positive grading

```text
A = direct_sum_(r>=0) A_r,
J(A) = direct_sum_(r>0) A_r.
```

The grading descends to `B=A^tau`; its positive part is `J(B)`.  Saorin's
Corollary 1.9 says that a positively graded left Artinian ring with radical
equal to its positive part has Cartan determinant one whenever it has finite
global dimension.  Therefore no such graded descent can produce the desired
`det C(B)=-1`.

Similarly, a `tau`-stable monomial quiver presentation descends to a species
with zero relations, hence to the left monomial class of
Burgess--Fuller--Green--Zacharia.  Their Corollary 2.4(iv) proves the Cartan
determinant conjecture for left monomial rings.  Thus monomial descent cannot
work either.

These are broad structural exclusions.  They do not close quadratic descent:
they say that a successful equivariant cover must use genuinely filtered,
non-gradable relations and must lie outside the left monomial class.

Literature locators:

- Manuel Saorin, *Monoid gradings on algebras and the Cartan determinant
  conjecture*, Theorem 1.8 and Corollary 1.9; local page-delimited derivative
  `references/derived/text/saorin-monoid-gradings-cartan.txt`, lines 235--259.
- W. D. Burgess, K. R. Fuller, E. L. Green, and D. Zacharia, *Left monomial
  rings---a generalization of monomial algebras*, Osaka J. Math. 30 (1993),
  543--558, Corollary 2.4(iv), pp. 549--550,
  DOI `10.18910/4666`.

## 3. A first genuinely filtered equivariant family

The next construction is defined over an arbitrary field `K`.  Its quiver has
vertices `0,1,2,3`, with the two vertex orbits

```text
X={0,2},  Y={1,3},
```

and one arrow `a_ij:i->j` for every ordered pair lying in opposite orbits.
Write `[i_0...i_m]` for the unique path following that vertex string.  Let
`q=(0 2)(1 3)`.

For parameters `a,b,d in K`, let `A_K(a,b,d)` have the following six
relations and their six `q`-translates:

```text
[010]       + a[01230]       = 0,
[030]       + b[01230]       = 0,
[032]       + d[0123012]     = 0,
[101]       + a[12301]       = 0,
[12303]     + b[1230123]     = 0,
[01230123]                   = 0.
```

Thus, for example, the translates include

```text
[232]+a[23012],  [212]+b[23012],  [210]+d[2301230],
[323]+a[30123],  [30121]+b[3012301],  [23012301].
```

These are inhomogeneous unless all parameters vanish.  Orient the twelve
displayed leading paths toward the longer tails.  The resulting normal paths
are the four vertices, the eight arrows, and the following paths:

```text
degree 2: 012, 103, 121, 123, 230, 301, 303, 321
degree 3: 0121, 0123, 1230, 2301, 2303, 3012
degree 4: 01230, 12301, 23012, 30123
degree 5: 012301, 123012, 230123, 301230
degree 6: 0123012, 1230123, 2301230, 3012301
degree 7: 12301230, 30123012.
```

For completeness, confluence is a finite coefficient-independent check.
There are 60 proper overlaps among the twelve leading paths.  Reducing from
the two sides agrees in `Z[a,b,d]` in every case.  Apart from zero, their
common normal forms are among

```text
-a[012301],       -a[230123],
-b[12301230],     -b[30123012],
a^2[12301230],    a^2[30123012].
```

Every one of the 1,024 quiver paths of length eight reduces to zero.  Hence
the displayed 40 paths form a basis over `Z[a,b,d]`, and after every field
specialization.  In particular this is a flat three-parameter family of
dimension 40.

Counting the basis paths by endpoints gives

```text
C(A_K(a,b,d)) = [2 3 2 2]
                  [3 3 2 3]
                  [2 2 2 3]
                  [2 3 3 3]

P = [2 3],   Q = [2 2],
    [3 3]        [2 3]

F=P+Q = [4 5],   D=P-Q = [0 1].
          [5 6]             [1 0]
```

Thus `det(F)=det(D)=-1` and the split determinant is one.  If `L/k` is
quadratic separable, base-changing the family to `L` and combining the quiver
involution `q` with the Galois involution gives exactly the descent setup of
Section 1.  Its fixed algebra has Cartan matrix `F`.

## 4. A universal four-step syzygy-summand cycle

Despite the correct Cartan arithmetic and genuinely filtered relations, the
entire family has infinite global dimension.  Work with right modules and set

```text
P_i=e_i A,                 S_i=P_i/P_i J,
x=[12],                    y=[30],
u=[10]+a[1230],            v=[32]+a[3012].
```

The normal basis gives direct decompositions

```text
Omega(S_1) = xA direct_sum uA,
Omega(S_3) = yA direct_sum vA.                         (4)
```

For the projective cover `P_2 -> xA`, multiplication by `x`, its kernel is
one-dimensional and generated by

```text
z=[2303]+b[230123].
```

Indeed,

```text
xz=[12303]+b[1230123]=0,
```

and the normal basis shows both that there is no other kernel vector and that
`zJ=0`.  Hence

```text
Omega(xA) isomorphic_to S_3.                            (5)
```

Likewise the projective cover `P_0 -> yA` has the
one-dimensional kernel generated by

```text
w=[0121]+b[012301],
```

because

```text
yw=[30121]+b[3012301]=0.
```

Again `wJ=0`, and therefore

```text
Omega(yA) isomorphic_to S_1.                            (6)
```

Equations (4)--(6) exhibit the summand cycle

```text
S_1 -> xA -> S_3 -> yA -> S_1,
```

where each arrow means that the target is a nonprojective direct summand of
the first syzygy of the source.  In particular

```text
S_1 is a direct summand of Omega^4(S_1),
```

so `pd(S_1)=infinity` over every field and at every parameter value.  By (3),
the descended fixed algebra has infinite global dimension as well.

The obstruction is informative: the principal right ideals generated by
`[12]` and `[30]` survive the filtered tails and carry the periodic summand.
Changing only coefficients on the same higher tails cannot remove it.  The
next descent construction must mix paths with different first arrows and
adjust the higher relation flags simultaneously, so that the decompositions
in (4) cease to exist while the invariant and anti-invariant Cartan sectors
remain negative.

## Canonical implications

- Quadratic Galois descent is a precise rank-unrestricted counterexample
  compiler: it reduces the problem to an equivariant split cover with
  `det(P+Q)=det(P-Q)=-1` and finite global dimension.
- Positive graded and left monomial realizations of that compiler are closed
  by literature theorems.
- The explicit dimension-40 flat filtered family realizes the desired Cartan
  sectors, but a parameter-independent four-step syzygy-summand cycle proves
  infinite global dimension.
- The live construction problem is to couple different first-arrow branches
  in the defining and higher relations without changing the two determinant
  sectors.
