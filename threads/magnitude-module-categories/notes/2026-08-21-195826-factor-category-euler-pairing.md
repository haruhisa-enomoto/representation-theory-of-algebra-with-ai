# The Schur block is the rejective factor category

Date: 2026-08-21T19:58:26+09:00
Agent: Codex (GPT-5)

## Rejective setup

Retain Claim 16's primitive deletion `B=A/AeA` at a simple `S`, and put
`J=AeA`.  Let

```text
j:B-mod -> A-mod
```

be the inclusion.  Its left and right adjoints are the maximal `B`-quotient
and maximal `B`-submodule

```text
L(X)=X/JX,                 R(X)={x in X | Jx=0}.       (1)
```

The unit `X -> jL(X)` is epic and the counit `jR(X) -> X` is monic.  Thus
`B-mod` is a rejective subcategory in Iyama's sense; compare Iyama II,
Definition 5.1, reusable extraction lines 1215--1230.

Index the indecomposables of `B-mod` by `C` and the remaining indecomposable
`A`-modules by `D`.  Let `U` be the nonnegative integral `D`-by-`C` matrix
whose row at `X` records the indecomposable summands of `L(X)`, and let `V`
be the nonnegative integral `C`-by-`D` matrix whose column at `Y` records the
summands of `R(Y)`.  Adjunction gives

```text
H_DC=U H_CC,                 H_CD=H_CC V,              (2)
```

where `H` is the Hom matrix of `A-mod`.

## The factor-category Hom matrix

For `X,Y` in `D`, a morphism `X -> Y` factors through `B-mod` precisely when
it factors as

```text
X -> L(X) -> R(Y) -> Y.
```

Indeed, every map from `X` to a `B`-module factors uniquely through `L(X)`,
and every map from a `B`-module to `Y` factors uniquely through `R(Y)`.
Consequently the dimension matrix of the ideal `[B-mod]` on `D` is

```text
U H_CC V=H_DC H_CC^(-1) H_CD.                         (3)
```

The Hom matrix of the factor category

```text
Q=(A-mod)/[B-mod]
```

on its nonzero indecomposables `D` is therefore

```text
H_Q=H_DD-H_DC H_CC^(-1)H_CD=(K_DD)^(-1)=h.           (4)
```

Thus Claim 16's Schur block is an actual nonnegative integral Hom matrix, not
merely a rational matrix.  Iyama II, Section 8.2, extraction lines
2174--2188, describes the AR quiver of this quotient category from the
ambient strict tau-category.  In the present situation `Q` is strict: one
can use the rejective criterion in Iyama II, Corollary 8.2.2, or the positive
right-additive function `d` supplied by `K_DD^T d=p`.  Therefore its
finite-length functors have projective dimension at most two (Iyama II,
1.4(1), extraction lines 395--426), and the inverse-Hom pairing below is a
genuine functor-category Euler pairing.

## The residual vectors are adjoint boundary objects

Write

```text
lambda=U 1_C,                   rho=V^T 1_C,            (5)
```

so `lambda_X=|L(X)|_oplus` and `rho_X=|R(X)|_oplus`.
The block inverse identities associated with (4) give

```text
U=-h K_DC,                     V=-K_CD h.              (6)
```

Let `d_X=[X:S]`, and retain Claim 16's vectors

```text
a=(K^T1)|_D,       b=(K1)|_D,       x=a-p,       y=b-i.
```

Using `p=K_DD^T d` and `i=K_DD d`, equations (5)--(6) yield

```text
ell := -h^T x = d-1_D+rho,
r   := -h y   = d-1_D+lambda.                          (7)
```

Both `ell` and `r` are therefore nonnegative integral vectors.  Moreover,

```text
x^T h y=ell^T K_DD r.                                 (8)
```

This is the Euler pairing of the two semisimple dimension vectors `ell,r`
for the finite factor category `Q`, whose Cartan/Hom matrix is `h`.

## Radical-layer ladder interpretation

There is a more concrete interpretation of the `d-1` term.  For `X` in
`D`, form the factor ladder in `Q`

```text
theta_0^D X=X,
theta_1^D X=theta_D X,
theta_n^D X=(theta_D theta_(n-1)^D X
             -tau_D theta_(n-2)^D X)_+.
```

Iyama I, 7.2, identifies the representable at `theta_n^D X` as the
projective cover of the radical power `J_Q^n(-,X)`.  This application and
the nilpotence argument are written out in the sibling OP-conjecture source
`../subcat-research/paper/op_conjecture/factor-ladders.tex`, lines 68--181.
Taking the simple top at `P=P(S)` and summing the radical layers gives

```text
d_X=dim Q(P,X)
   =sum_(n>=0) multiplicity of P in theta_n^D X.        (8a)
```

Dually, `d_X=dim Q(X,I(S))` is the total multiplicity of `I(S)` in the
reverse factor ladder of `X`.  Hence `ell_X` and `r_X` count all but one of
these root/coroot occurrences, supplemented by the summands of `R(X)` and
`L(X)`, respectively.  At `X=P`, the removed `n=0` occurrence is the
identity, so

```text
m-1=dim rad_Q(P,P)                                      (8b)
```

is exactly the number of nonidentity radical returns through the factor
ladder of `P`.  Thus the desired lower bound in Claim 16 asks the Euler
pairing (8) to cover these return layers.

## Two boundary-curvature forms of the drop

Equation (7) also gives

```text
K_DD r=i-b,                      K_DD^T ell=p-a.        (9)
```

Let `P=P(S)`, `I=I(S)`, and `m=[P:S]=[I:S]`.  Since

```text
ell_I=m-1+rho(I),                r_P=m-1+lambda(P),
```

Claim 16's surplus drop has the dual exact forms

```text
S(A)-S(B)
 =rho(I)-ell^T b
 =lambda(P)-a^T r.                                      (10)
```

In fact both displayed adjoint boundary terms vanish.  The maximal
`B`-quotient of `P` is zero: every nonzero quotient of the projective cover
still has top `S`.  Dually, the maximal `B`-submodule of `I` is zero: every
nonzero submodule of the injective envelope meets its essential socle `S`.
Thus

```text
lambda(P)=0,                       rho(I)=0,
S(A)-S(B)=-ell^T b=-a^T r.                         (11)
```

Hence primitive-deletion monotonicity is equivalently either global
curvature bound

```text
ell^T b <= 0,                    a^T r <= 0.            (12)
```

Unlike the original mixed vectors `x,y`, the weights `ell,r` in (12) are
honest nonnegative adjoint-boundary multiplicities.  The remaining issue is
not positivity of `h`, which (4) settles, but the sign of the Euler form
`ell^T K_DD r`.  A proof should use Iyama's essential left and right ladders
for the rejectable complement `D` to inject its negative one-extension terms
into the Hom and two-extension terms, leaving the `m-1` radical returns at
the distinguished projective/injective pair.  Iyama II, Corollary 8.2.2,
extraction lines 2210--2230, is the exact ladder criterion available for this
step.

## Canonical implications

- Record the categorical identification (4), the positive-vector formulas
  (7), and the zero-boundary curvature identities (11).
- Replace the vague request for a sign of a mixed Schur product by the exact
  factor-category Euler inequality in (8), or equivalently either bound in
  (12).
- Do not infer the sign from entrywise nonnegativity of `h`; inverse Cartan
  Euler forms need not be positive on arbitrary nonnegative vectors.
