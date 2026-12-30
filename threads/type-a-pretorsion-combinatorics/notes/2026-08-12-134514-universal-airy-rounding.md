# Universal Airy centering and lattice rounding

Date: 2026-08-12T13:45:14+09:00
Agent: codex
Type: proof and second-order critical theorem
Strand: EAP-ROOT

## Summary

Claim 44 locates the globally first root dislocation to `o(n^(1/3))`.  The
next uniform Airy term resolves its bounded centering and simultaneously
refines every fixed dislocation in Claim 43.

Retain

```text
A=alpha_1=0.4344672564224433148165586511...,
gamma=sqrt((2+A)/(2-A)),
h=(2/gamma)^(1/3),
C=gamma h/A=3.3596977446986986109...,
G=1-A/2.
```

Put

```text
P_0=1/sqrt(1-A^2/4)+(5/2)gamma-gamma/A,
E=-(3+A)/(24G).                                      (1)
```

For fixed real `lambda,rho`, let integers `s=s_n` satisfy

```text
s=An+lambda n^(1/3)+rho+o(1),
x=-C lambda.
```

With Claim 43's exact positive normalization `B_(n,s)`, one has

```text
(-1)^(s+1)F_n(-s)/
 [2pi^2B_(n,s)n^(-1/3)h]

 =Ai(x)+n^(-1/3)P_(lambda,rho)(x)+o(n^(-1/3)),       (2)
```

uniformly for bounded `lambda,rho`, where

```text
P_(lambda,rho)(x)
 =[h(P_0-gamma rho/A)+2Eh^4]Ai'(x)
  +[Eh^4x^2-lambda h^2x/(2AG)]Ai(x).                (3)
```

At an Airy zero the second line in (3) vanishes.  Consequently every fixed
Airy dislocation has the same bounded centering

```text
rho_*
 =[hP_0+2Eh^4]/C
 =-1+(5/2)A+A(3-A)/[3(2+A)]
 =0.2387874282839427232009586336... .                (4)
```

If `lambda_j=a_j/C` is Claim 43's `j`th Airy offset, its lattice transition
is therefore centered at

```text
t_(n,j)=An+lambda_j n^(1/3)+rho_*.                   (5)
```

In particular, for Claim 44's first parity-sign failure,

```text
m_n=ceil(t_(n,1)+o(1)).                              (6)
```

Whenever the distance from `t_(n,1)` to the integers is bounded below along
a subsequence, the ambiguity disappears and

```text
m_n=ceil(t_(n,1))                                    (7)
```

eventually on that subsequence.  Near-resonant ranks require one further
term to decide which side of the nearby integer is taken; formula (6) is the
sharp uniform statement at this order.

Equations (1)--(7) are `proved/agent`.  The same universal `rho_*` applies to
every fixed later dislocation, not only the first.  The pretorsion-event
interpretation remains conditional on Claim 1.

## 1. Exact transformed integrand

Use Claim 43's coordinate

```text
x(w)=a tanh(w/2),             a=s+1,
w_c=-i phi,
phi=pi/2+theta,
tan(phi/2)=gamma.                                     (8)
```

Write the exact first-mode transformed integrand as

```text
H_(n,s)(w)
 =x(w)x'(w)W_(n,s)(x(w))e^(-i pi x(w)).              (9)
```

At `w_c`,

```text
H_(n,s)(w_c)=-iB_(n,s),
```

where `B_(n,s)>0` is Claim 43's explicit gamma product.  Normalizing by this
exact value absorbs all common exponential dependence on `lambda` and `rho`.

Let

```text
L_(n,s)(w)=log H_(n,s)(w)
```

on a fixed neighborhood of `w_c`, with the branch determined by (9).
The local correction is obtained from the first four derivatives of `L`.

## 2. The constant term in the first derivative

Put

```text
z_-=(a-x)/2,             z_+=(a+x)/2.
```

Direct logarithmic differentiation of (9) gives

```text
L'(w)
 =x'/x+x''/x'
  +(n+1)(z_-'/z_-+z_+'/z_+)
  -psi(z_-)z_-'-psi(z_+)z_+'-i pi x'.               (10)
```

At `w=w_c`, use

```text
x=-ia gamma,
x'=a/G,
z_-=a(1+i gamma)/2,
z_+=conjugate(z_-).
```

Equation (10) becomes

```text
L'(w_c)/i
 =1/sin(phi)+gamma+(n+1)gamma
  +a/[2G] *[psi(z_-)-psi(z_+)]/i
  -pi a/G.                                           (11)
```

The digamma expansion gives

```text
[psi(z_-)-psi(z_+)]/i
 =phi+2gamma/[a(1+gamma^2)]+O(a^(-2)).               (12)
```

Since

```text
1/[G(1+gamma^2)]=1/2,
pi-phi/2=sin(phi)/A=gamma G/A,
a=An+lambda n^(1/3)+rho+1,
```

equations (11)--(12) reduce to

```text
L'(w_c)
 =-i(gamma/A)lambda n^(1/3)
  +i[P_0-(gamma/A)rho]+o(1).                         (13)
```

The term `-gamma/A` inside `P_0` is exactly the contribution of the natural
endpoint shift `a=s+1`; the `5gamma/2` includes the two elementary Jacobian
terms and the half-log Stirling correction.

## 3. Remaining derivatives

Claim 43's macroscopic phase satisfies at `(A,w_c)`

```text
Phi'=Phi''=0,
Phi'''=i gamma,
partial_alpha Phi''=1/(AG),
Phi''''=-(3+A)/G.                                    (14)
```

Uniform polygamma expansion of the exact derivatives in (10) consequently
gives

```text
L''(w_c)=lambda n^(1/3)/(AG)+O(1),
L'''(w_c)=i gamma n+O(n^(1/3)),
L''''(w_c)=-(3+A)n/G+O(n^(1/3)).                     (15)
```

Higher derivatives have the bounds needed for one further uniform Taylor
term on the cubic descent contour.

Set

```text
w=w_c+n^(-1/3)u.
```

Equations (13)--(15) yield

```text
L(w)-L(w_c)
 =i gamma u^3/6-i(gamma/A)lambda u

  +n^(-1/3){
     i[P_0-(gamma/A)rho]u
     +lambda u^2/(2AG)
     +E u^4}
  +o(n^(-1/3)),                                      (16)
```

uniformly for bounded scaled variables.  Claim 43's cubic contour and global
tail bounds permit termwise integration of (16); all higher Fourier modes
remain exponentially below this algebraic correction.

## 4. Airy integration

Put

```text
v=u/h,                 x=-C lambda.
```

Then

```text
i gamma u^3/6-i(gamma/A)lambda u
 =i(v^3/3+xv),
```

and

```text
integral_R v^r e^[i(v^3/3+xv)]dv
 =2pi i^(-r)Ai^(r)(x).                               (17)
```

Expanding the braces in (16), applying (17), and using

```text
Ai''(x)=xAi(x),
Ai''''(x)=2Ai'(x)+x^2Ai(x),                          (18)
```

gives exactly (2)--(3).  Claim 41's Poisson formula supplies the positive
parity normalization in (2).

## 5. Universal centering at every Airy zero

Let `x=-a_j`, so `Ai(x)=0` and `Ai'(x) !=0`.  At

```text
lambda=lambda_j=a_j/C,
```

equation (3) reduces to

```text
P_(lambda_j,rho)(-a_j)
 =[h(P_0-gamma rho/A)+2Eh^4]Ai'(-a_j).               (19)
```

The bracket vanishes at the same value `rho=rho_*` for every `j`.  Since
`C=gamma h/A`, solving (19) gives the first expression in (4).  Substituting
`h^3=2/gamma`, `G=1-A/2`, and
`gamma^2=(2+A)/(2-A)` simplifies it to

```text
rho_*=-1+(5/2)A+A(3-A)/[3(2+A)],                     (20)
```

which proves the remaining expressions in (4).

More explicitly, if

```text
s=An+lambda_j n^(1/3)+rho+o(1),
```

then (2) and (19) give, up to a nonzero factor determined by the side of the
simple Airy zero,

```text
n^(1/3) normalized_value
 =(rho_*-rho)C Ai'(-a_j)+o(1).                       (21)
```

Thus the sampled sign agrees with the left Airy band for `rho<rho_*` and
with the right Airy band for `rho>rho_*`.

## 6. Lattice rounding

Fix `j`.  Uniformity of (21) supplies a sequence `epsilon_n->0` such that all
integer samples with

```text
rho<=rho_*-epsilon_n
```

have the left-band sign, while those with

```text
rho>=rho_*+epsilon_n
```

have the right-band sign.  For large `n`, the indeterminate interval has
length less than one, so it contains at most one integer sample.  Hence there
is exactly one local transition: either the indeterminate sample is zero, or
the adjacent samples on one of its sides have opposite parity-normalized
signs.  Its right-band threshold index is

```text
ceil(t_(n,j)+epsilon'_n),       epsilon'_n->0.        (22)
```

For `j=1`, Claim 44 proves that this local threshold is the globally first
failure, so (22) is (6).  If `dist(t_(n,1),Z)` is bounded below, the vanishing
perturbation cannot change the ceiling, proving (7).  The associated empty
unit cell has index one less, unless the exceptional integer sample itself
vanishes and the root lands on that lattice point.

## Canonical implications

- Add the full first Airy correction (2)--(3).
- Refine every fixed dislocation by the universal centering constant (4).
- Replace O8's bounded-rounding problem by the resonant next-order question
  and the growing-index/off-axis defect process.
