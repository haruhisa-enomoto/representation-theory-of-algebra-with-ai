# Airy scaling and unit-lattice root dislocations

Date: 2026-08-12T13:27:42+09:00
Agent: codex
Type: proof and critical-window theorem
Strand: EAP-ROOT

## Summary

Claims 40--42 identify and control the root crystal strictly below the first
Fourier double saddle

```text
A=alpha_1=0.4344672564224433148165586511... .
```

The critical window has an explicit Airy law.  Let

```text
theta=0.2189795224756256823860841476...,
A=2sin theta,
cot theta+theta=3pi/2,

phi=pi/2+theta,
gamma=tan(phi/2)=sqrt((2+A)/(2-A))
     =1.2470127419367483969554997325...,

C=2^(1/3)gamma^(2/3)/A
 =3.3596977446986986109362175236... .                (1)
```

For integers `s=s_n` put

```text
lambda_n=(s-An)/n^(1/3).
```

There is an explicit positive normalization `B_(n,s)` such that, uniformly
for `lambda_n` in a fixed compact subset of the real line,

```text
J_(n,s)(1)
 =pi B_(n,s)n^(-1/3)(2/gamma)^(1/3)
   [Ai(-C lambda_n)+o(1)],                            (2)

(-1)^(s+1)F_n(-s)
 =2pi^2 B_(n,s)n^(-1/3)(2/gamma)^(1/3)
   [Ai(-C lambda_n)+o(1)].                            (3)
```

All higher Fourier modes are exponentially smaller than the normalization
in (2), uniformly in that critical window.

Let `-a_j` be the negative zeros of `Ai`, ordered by
`0<a_1<a_2<...`, and put `lambda_j=a_j/C`.  The first values are

```text
j       lambda_j
1       0.695927904273261071...
2       1.21676107637402436...
3       1.64317157304001492...
4       2.02003531442094010...
5       2.36453817896445674...
6       2.68555433820733229... .                     (4)
```

Thus the first local failure of the parity-normalized positive sign occurs
at

```text
s=An+lambda_1 n^(1/3)+o(n^(1/3)).                    (5)
```

More generally every fixed Airy zero produces a unit-lattice dislocation at

```text
s=An+lambda_j n^(1/3)+o(n^(1/3)).                    (6)
```

A dislocation means either a root lands exactly on a negative integer or one
unit cell has equal nonzero endpoint signs and hence contains no root.  This
is a deterministic Airy train at the edge of the root crystal, rather than
a single featureless cutoff.

Equations (1)--(6) are `proved/agent`.  Statement (5) is presently local to
the critical window: proving that it is the globally first sign failure also
requires the still-open theta crossover between Claim 33's sublinear window
and Claim 42's linear window.  The pretorsion-event interpretation remains
conditional on Claim 1.

## 1. Exact critical contour and normalization

Recall Claim 41's notation

```text
a=s+1,
W_(n,s)(x)=Gamma(s)[((a^2-x^2)/4)^(n+1)]/
 [Gamma((a-x)/2)Gamma((a+x)/2)],

I_(n,s)(k)=integral_(-a)^a xW_(n,s)(x)e^(-i pi kx)dx
           =-2iJ_(n,s)(k).                           (7)
```

Use Claim 42's conformal coordinate

```text
x=a tanh(w/2),            |Im w|<pi.                 (8)
```

The natural endpoint zeros make the transformed integrand analytic and
decaying in this strip, so its contour may be shifted horizontally.  The
macroscopic `k`th phase is

```text
Phi_(alpha,k)(w)
 =(alpha-2)log cosh(w/2)
  -alpha(w/2+i pi k)tanh(w/2),                       (9)
```

where `alpha=s/n`.  At the critical first-mode point put

```text
w_c=-i phi,               c=cos phi=-A/2.
```

Then

```text
x_c=x(w_c)=-ia gamma,
x'_c=a/(1+c)=a/(1-A/2).                              (10)
```

The gamma arguments at `x_c` are conjugate, so `W_(n,s)(x_c)>0`.  Define

```text
B_(n,s)=|x_c W_(n,s)(x_c)x'_c e^(-i pi x_c)|

 =a^2 gamma Gamma(s)e^(-pi a gamma)/(1-A/2)
  *[a^2(1+gamma^2)/4]^(n+1)
  /|Gamma(a(1+i gamma)/2)|^2.                        (11)
```

This is positive, and the exact transformed integrand at `w_c` is
`-iB_(n,s)`.  Using the exact value (11), rather than only its Stirling
equivalent, absorbs the large common exponential variation as `s` crosses
the `n^(1/3)` window.

## 2. Cubic normal form

The derivative of (9) can be written

```text
Phi'_(alpha,1)(w)
 =-[sinh w+alpha(w/2+i pi)]/(1+cosh w).              (12)
```

The defining equations in (1) give

```text
sinh w_c+A(w_c/2+i pi)=0,
cosh w_c+A/2=0.                                      (13)
```

Thus the first two `w`-derivatives vanish.  Direct differentiation of (12)
then gives

```text
Phi'''_(A,1)(w_c)=i gamma,
partial_alpha Phi'_(A,1)(w_c)=-i gamma/A,
Phi''''_(A,1)(w_c)=-(3+A)/(1-A/2)<0.                (14)
```

Take

```text
alpha=A+lambda_n n^(-2/3),
w=w_c+n^(-1/3)u.
```

Uniform Stirling expansion of the exact transformed integrand and (14) give,
for bounded `u` and compactly bounded `lambda_n`,

```text
log[H_(n,s)(w)/H_(n,s)(w_c)]
 =i gamma u^3/6-i(gamma/A)lambda_n u+O(n^(-1/3)),    (15)
```

where `H_(n,s)(w)dw` denotes the transformed first-mode integrand in (7).
The error and its required derivatives are uniform on such compact sets.
The negative fourth derivative in (14) supplies the local damping at the
coalescence.

The horizontal contour through `w_c` may be deformed locally to the two
cubic descent rays.  Outside a fixed neighborhood, Claim 42's global phase
inequality remains strict at equality `A=2(-c)`: in the only delicate range,
its estimate becomes

```text
sinh t(q_0-q)-(-c)t(1+cq)<0,
```

with strictness supplied by `sinh t<t cosh t`.  Thus `w_c` remains the unique
global maximizer of the real phase.  Integration by parts on the intervening
oscillatory pieces, or equivalently the cubic descent deformation, makes
their contribution negligible on the `n^(-1/3)` scale.  Hence (15) yields

```text
I_(n,s)(1)
 =-iB_(n,s)n^(-1/3)
   integral_R exp[i gamma u^3/6-i(gamma/A)lambda_n u]du
   +o(B_(n,s)n^(-1/3)).                              (16)
```

With

```text
v=(gamma/2)^(1/3)u,
```

the integral in (16) is the standard oscillatory Airy integral

```text
2pi(2/gamma)^(1/3)Ai(-C lambda_n).                   (17)
```

Combining (7), (16), and (17) proves (2).

## 3. Higher modes stay exponentially below the Airy scale

Keep the same critical contour `w=t-i phi`.  Claim 42 gives

```text
Im x(t-i phi)=-a sin phi/(cosh t+cos phi).
```

Relative to the first mode, frequency `k>=2` therefore subtracts

```text
pi A(k-1)sin phi/(cosh t+cos phi)                    (18)
```

from the limiting real phase.  The first-mode phase has its unique global
maximum at `t=0`, while (18) is strictly positive there.  Compactness and the
uniform tail decay consequently give an `eta>0`, uniform for bounded
`lambda_n`, such that

```text
sum_(k>=2)k|J_(n,s)(k)|
 =O(e^(-eta n)B_(n,s)n^(-1/3)).                      (19)
```

One can sum all modes before estimating: with

```text
q(t)=|e^(-i pi x(t-i phi))|<1,
sum_(k>=2)kq(t)^k=q(t)^2(2-q(t))/(1-q(t))^2.
```

On bounded `t`, (18) gives the exponential gap.  On the tails, the possible
quadratic growth of `(1-q)^(-1)` costs two endpoint powers, while the exact
transformed integrand has a zero of order `n+3`; hence the remaining majorant
is integrable and exponentially tight.  This is the critical analogue of
Claim 42's estimate, with the Airy normalization replacing a nondegenerate
Gaussian saddle.

Claim 41's exact Poisson formula is

```text
F_n(-s)=2pi sum_(k>=1)k(-1)^(k(s-1))J_(n,s)(k).      (20)
```

Equations (2), (19), and (20) prove (3), including uniformity on every compact
`lambda`-set.  At an Airy zero the conclusion is convergence to zero; away
from the zeros it gives the eventual sign

```text
sign[(-1)^(s+1)F_n(-s)]=sign Ai(-C lambda_n).        (21)
```

## 4. Airy sign bands and the first local failure

Let `-a_j` be the negative Airy zeros and `lambda_j=a_j/C`.  They are simple,
and the sign of `Ai(-C lambda)` alternates as `lambda` crosses them.  The
numerical values in (4) follow directly from (1).

Fix `M>lambda_1`, and define the first parity-sign failure seen from the left
edge of the critical window by

```text
s_n^loc(M)=min{s in Z:
 |s-An|<=M n^(1/3),
 (-1)^(s+1)F_n(-s)<0}.                               (22)
```

For every sufficiently large `n`, this set is nonempty.  Given any
`epsilon>0`, the Airy function is positive on the compact interval from
`-M` through `lambda_1-epsilon`, and negative immediately to the right of
`lambda_1+epsilon` if `epsilon` is small.  The uniform convergence in (3)
therefore brackets (22) between those two scaled locations.  Letting
`epsilon` tend to zero gives

```text
[s_n^loc(M)-An]/n^(1/3) ->lambda_1,                  (23)
```

which is (5).  The limit is independent of `M` once `M>lambda_1`.

## 5. Unit-lattice dislocations

Put

```text
S_(n,s)=(-1)^(s+1)F_n(-s).
```

Call an integer `s` a dislocation index if either

```text
F_n(-s)=0,
```

or

```text
S_(n,s)S_(n,s+1)<0.                                  (24)
```

In the second case the raw endpoint values satisfy

```text
F_n(-s)F_n(-s-1)>0.                                  (25)
```

Claim 36 says that the roots are simple and separated by at least one.
Thus the open unit interval `(-s-1,-s)` contains at most one root; (25) says
that it contains an even number, hence none.  In the first case a root has
instead landed exactly at the lattice endpoint.  Either event is a literal
defect in the one-root-per-open-cell crystal.

Fix `j`.  On two compact lambda-intervals immediately to the left and right
of `lambda_j`, equation (21) has opposite signs.  Moving through the
intervening integer indices must therefore encounter either a zero value or
an adjacent sign change as in (24).  Choosing the closest such index gives a
sequence `d_(n,j)` with

```text
[d_(n,j)-An]/n^(1/3) ->lambda_j.                     (26)
```

This proves (6).  The theorem locates every fixed dislocation on the
`n^(1/3)` scale, but does not yet resolve its `O(1)` lattice rounding; that
requires the next term in the uniform Airy expansion.

## Canonical implications

- Add the normalized Airy asymptotic (2)--(3) at the first Fourier
  coalescence.
- Add the Airy-zero sign bands, first local failure (5), and deterministic
  dislocation train (6).
- Replace O8's critical-window obstruction by the next-order Airy correction
  and the global theta crossover needed to identify (5) as the globally first
  failure.
