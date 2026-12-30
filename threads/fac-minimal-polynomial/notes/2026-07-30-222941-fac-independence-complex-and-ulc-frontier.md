Date: 2026-07-30T22:29:41+09:00
Agent: Codex
Type: theory-development checkpoint

# The Fac-independence complex and the ultra-log-concavity frontier

## 1. The polynomial is a face polynomial

Let `A` be representation-finite, put `E=ind A`, and write `q` for
quotient closure on `E`.  Define

```text
Delta_Fac(A)
  = {I subset E : x notin q(I-{x}) for every x in I}.
```

Thus `I` belongs to `Delta_Fac(A)` exactly when the basic module
`direct-sum_(X in I) X` is normal, equivalently Fac-minimal.

### Theorem 1

`Delta_Fac(A)` is a simplicial complex, and quotient closure restricts to
a bijection

```text
q : Delta_Fac(A) -> L_Q(A),
I |-> q(I),
```

whose inverse is `C |-> ex(C)`.  Consequently the Fac-minimal polynomial
is the face polynomial

```text
F_A(t)
  = sum_(I in Delta_Fac(A)) t^|I|
  = sum_(C in L_Q(A)) t^|ex(C)|.
```

The minimal nonfaces of `Delta_Fac(A)` are exactly the supports
`T union {x}` of rooted circuits `(T,x)` of the quotient convex geometry.
In module language, every minimally non-Fac-minimal basic module has a
unique dispensable indecomposable summand.

#### Proof

If `I` is Fac-minimal and `J subset I`, then an inclusion
`x in q(J-{x})` would also give `x in q(I-{x})`.  Hence every subset of
`I` is Fac-minimal, proving that `Delta_Fac(A)` is simplicial.

Let `C=q(I)`.  Every generating set of `C` contains `ex(C)`: if
`x in ex(C)` were absent from `I`, then `I subset C-{x}`, and the latter
is closed, contradicting `q(I)=C`.  Conversely `ex(C)` generates `C`.
If `I` is Fac-minimal, it cannot properly contain `ex(C)`, because any
element of `I-ex(C)` could then be removed without changing its closure.
Thus `I=ex(C)`.  The converse is immediate, so `q` and `ex` are mutually
inverse on the displayed sets.

Let `J` be a minimal nonface.  Some `x in J` lies in `q(J-{x})`, and
minimality says that `J-{x}` is inclusion-minimal with this property.
There cannot be two such elements `x,y`.  Indeed, with
`B=J-{x,y}`, minimality gives `x,y notin q(B)`, while the two
redundancies would give

```text
x in q(B union {y}),       y in q(B union {x}),
```

contrary to anti-exchange applied with the closed set `q(B)`.  Thus `J`
is the support of the rooted circuit `(J-{x},x)`.  The converse follows
from circuit minimality.

### Boolean-interval transform

Let `b_r(A)` be the number of Boolean intervals of rank `r` in `L_Q(A)`.
Then

```text
F_A(1+u) = sum_(r>=0) b_r(A) u^r.                       (1.1)
```

Indeed, if `C` has `e=|ex(C)|` extreme points, every subset
`S subset ex(C)` gives the Boolean interval `[C-S,C]`; conversely every
Boolean interval with top `C` arises uniquely this way.  Therefore

```text
b_r(A) = sum_(C in L_Q(A)) binom(|ex(C)|,r),
```

which is exactly the coefficient of `u^r` in `F_A(1+u)`.

In particular,

```text
F_A(1)  = |L_Q(A)|,
F_A'(1) = number of cover relations of L_Q(A),
deg F_A = max_(C in L_Q(A)) |ex(C)|.
```

The last number is the maximum down-degree of `L_Q(A)` and the maximum
size of a Fac-independent subset of `ind A`.

Because `F_A` is a simplicial face polynomial, its coefficients satisfy
all Kruskal--Katona shadow inequalities.  Explicitly, if

```text
a_k = binom(n_k,k)+binom(n_(k-1),k-1)+...+binom(n_j,j)
```

is the `k`-binomial expansion of the coefficient `a_k=[t^k]F_A(t)`,
then

```text
a_(k-1)
  >= binom(n_k,k-1)+binom(n_(k-1),k-2)+...+binom(n_j,j-1).
```

Also `a_0=1`, `a_1=|ind A|`, and there are no internal zero
coefficients.

The construction is Morita invariant.  For a direct product,

```text
Delta_Fac(A_1 x A_2)
  = Delta_Fac(A_1) * Delta_Fac(A_2),
F_(A_1 x A_2)(t)=F_(A_1)(t)F_(A_2)(t),
```

where `*` denotes simplicial join.

## 2. Distributive quotient closure and Nakayama algebras

Suppose `L_Q(A)` is distributive.  Define a partial order on `ind A` by

```text
X <=_Fac Y  iff  X in Fac(Y).
```

There are no junction circuits in the distributive case, so quotient
closure is the downset closure for this order.  Hence

```text
Delta_Fac(A) = {antichains of (ind A, <=_Fac)}
```

and `F_A(t)` is the antichain polynomial of the unary generation poset.

For a basic Nakayama algebra, let `P_1,...,P_r` be the indecomposable
projectives and let `ell_i` be the composition length of `P_i`.  The
indecomposables with top `S_i` are the `ell_i` uniserial quotients of
`P_i`; they form one chain under `<=_Fac`, and different tops give
different components.  Therefore

```text
F_A(t) = product_(i=1)^r (1+ell_i t).                    (2.1)
```

For the equioriented hereditary algebra of type `A_n`,

```text
F_A(t)=product_(j=1)^n(1+jt)
      =sum_(k=0)^n c(n+1,n+1-k)t^k,                     (2.2)
```

where `c(-,-)` denotes the unsigned Stirling number of the first kind.

Formula (2.1) proves the ultra-log-concavity conjecture below for Nakayama
algebras.  Newton's inequalities make
`a_k/binom(r,k)` log-concave, while

```text
binom(r,k)/binom(N,k),       N=sum_i ell_i,
```

is log-concave in `k`; their product is `a_k/binom(N,k)`.

## 3. Normal and conormal size distributions differ

Let `A=k(1 -> 2 <- 3)` over an arbitrary field.  Besides the simples,
write `X` and `Y` for the two length-two indecomposables and `Z` for the
indecomposable of dimension vector `(1,1,1)`.

The minimal nonfaces of `Delta_Fac(A)` are

```text
{X,S_1}, {Y,S_3}, {Z,S_1}, {Z,S_3}, {X,Y,Z}.            (3.1)
```

The four pairs come from the evident simple quotients.  The last support
is the collective epimorphism `X direct-sum Y ->> Z`; neither summand
alone maps epimorphically to `Z`.  More explicitly, the complete
generation table, omitting the target itself, is

```text
target S_1 : generated by X and by Z,
target S_2 : generated by no other indecomposable,
target S_3 : generated by Y and by Z,
target X   : generated by no other indecomposable,
target Y   : generated by no other indecomposable,
target Z   : generated minimally by X direct-sum Y.
```

This follows directly from the six thin representations: every nonzero
proper image has one of the evident supports, and the images of `X` and
`Y` in `Z` sum to all of `Z`.  Hence the table is valid over every field
and (3.1) lists all rooted circuits.  Counting faces gives

```text
F_A(t)=1+6t+11t^2+6t^3.                                 (3.2)
```

For `A^op=k(1 <- 2 -> 3)`, the unary generation poset is the diamond

```text
        Z
       / \
      X   Y
       \ /
        S_2
```

together with the two isolated elements `S_1,S_3`.  Its antichain
polynomial is

```text
F_(A^op)(t)
  =(1+4t+t^2)(1+t)^2
  =1+6t+10t^2+6t^3+t^4.                                 (3.3)
```

Since the conormal polynomial of `A` is `F_(A^op)`, (3.2)--(3.3) give a
field-independent refutation of normal/conormal equidistribution by
number of summands.  The total values at `t=1` both equal `24`, as
required by the known type-`A_3` OP equality.

## 4. The shape frontier

Simpliciality alone does not force a useful shape.  More strongly, even
distributive abstract convex geometries can have nonunimodal
extreme-basis polynomials.  Let `P` be the ordinal sum of a chain with
`100` elements and an antichain with `10` elements.  The ideal convex
geometry of `P` has extreme bases equal to the antichains of `P`, so its
polynomial is

```text
(1+t)^10+100t.
```

Its first coefficients are `1,110,45,120,...`; hence it is nonunimodal,
and it is not log-concave because `45^2<110*120`.  Any positive shape
theorem for `F_A` must therefore use representation theory.

Real-rootedness is already too strong on the module side.  For the
certified `GF(2)` bowtie control in
`lib/python/subcat/faithful_oracle.py`, the existing computation gives

```text
F_A(t)=1+11t+42t^2+59t^3+13t^4
      =(t^2+4t+1)(13t^2+7t+1).
```

The second quadratic has discriminant `-3`.

The surviving candidate is the following.

### Fac-minimal ultra-log-concavity conjecture

Let `A` be representation-finite, put `N=|ind A|`, and write

```text
F_A(t)=sum_k a_k t^k.
```

Then the normalized coefficient sequence is log-concave:

```text
(a_k/binom(N,k))^2
  >= (a_(k-1)/binom(N,k-1))
     (a_(k+1)/binom(N,k+1))                              (4.1)
```

for every internal `k`.

This is open.  It is an anti-exchange/module-category analogue of
ultra-log-concavity for matroid independence numbers, but abstract convex
geometry does not supply it.

The derived audit
`results/fac-minimal-polynomial/existing_profile_shape_audit.md` checks
(4.1) exactly for all `38` normal/conormal side profiles of the existing
nineteen-algebra `GF(2)` corpus.  Its source is the already certified
bivariate lower-cover dataset
`data/op-invariance/extreme_point_bivariate_profile.json`; the audit does
not rerun the legacy QPA computation.  The result is bounded evidence
only.  Formula (2.1) is the first uniform theorem supporting (4.1).

## Canonical implications

- The new thread should use the Fac-independence complex as its primary
  model and the Boolean-interval transform (1.1) as its lattice
  dictionary.
- The normal/conormal polynomial equality is refuted, independently of
  the level-polynomial OP question.
- Ultra-log-concavity, not real-rootedness, is the first live global shape
  conjecture.  It is proved here for Nakayama algebras and has exact
  bounded support on the existing nineteen-algebra corpus.
