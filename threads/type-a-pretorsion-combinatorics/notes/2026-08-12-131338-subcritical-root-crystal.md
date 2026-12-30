# The subcritical unit-root crystal

Date: 2026-08-12T13:13:38+09:00
Agent: codex
Type: proof and asymptotic root theorem
Strand: EAP-ROOT

## Summary

Claim 41 left one precise analytic gap below the first Fourier critical
value: prove that its first sine transform is positive and exponentially
dominates all higher modes.  That gap is now closed.

Let `alpha_1=0.4344672564224433148...` be characterized by

```text
alpha_1=2sin(theta_1),
cot(theta_1)+theta_1=3pi/2,
0<theta_1<pi/2.
```

For every compact `K subset (0,alpha_1)`, uniformly over integers `s` with
`s/n in K`, there is `eta_K>0` such that

```text
J_(n,s)(1)>0,
sum_(k>=2)k|J_(n,s)(k)|
 =O_K(e^(-eta_K n)J_(n,s)(1)).                       (1)
```

Consequently, for all sufficiently large `n`, uniformly in the same range,

```text
sign F_n(-s)=(-1)^(s+1).                              (2)
```

Every interval `(-s-1,-s)` therefore contains exactly one root of `F_n`.
Equivalently, `(-s,-s+1)` contains exactly one root of
`Q_n(x)=F_n(x-1)`.  If `L_n` is the number of positive integers `s` for
which this latter unit interval contains a root, then

```text
liminf_(n->infinity)L_n/n >= alpha_1.                 (3)
```

Thus at least `43.4467...%` of all roots belong to a proved unit-lattice
crystalline phase.  The constant is not fitted: it is the exact first
double-saddle value from Claim 41.  Equations (1)--(3) are `proved/agent`.
The pretorsion-event interpretation remains conditional on Claim 1.

## 1. A conformal Fourier coordinate

Retain Claim 41's notation

```text
a=s+1,
W_(n,s)(x)=Gamma(s)[((a^2-x^2)/4)^(n+1)]/
 [Gamma((a-x)/2)Gamma((a+x)/2)],

J_(n,s)(k)=integral_0^a xW_(n,s)(x)sin(pi kx)dx.
```

It is convenient to use the full Fourier integral

```text
I_(n,s)(k)
 =integral_(-a)^a xW_(n,s)(x)e^(-i pi kx)dx
 =-2iJ_(n,s)(k).                                     (4)
```

Make the conformal substitution

```text
x=a tanh(w/2),             |Im w|<pi.                (5)
```

The real `w`-axis maps to `(-a,a)`.  As `Re w->+/-infinity`, `x` tends to
`+/-a`.  Claim 41's endpoint calculation says that `W` vanishes there to
order `n+2`; hence the transformed integrand in (4) tends to zero uniformly
on every closed substrip.  Cauchy's theorem therefore permits any horizontal
shift within (5), with no endpoint segment.

Put `alpha=s/n`.  Stirling's formula applied to the two gamma factors shows
that, up to a factor with subexponential variation, the transformed `k`th
integrand has phase

```text
Phi_(alpha,k)(w)
 =(alpha-2)log cosh(w/2)
  -alpha(w/2+i pi k)tanh(w/2).                       (6)
```

Indeed, if

```text
z_-=(a-x)/2=a/(1+e^w),
z_+=(a+x)/2=a-z_-,
```

then the `w`-dependent part of

```text
-z_-log z_- -z_+log z_+ +(n+1)log(z_-z_+)
```

is `n` times (6), up to `O(log n+|Re w|)`.  This form will also give the
uniform tail control in Section 4.

Differentiating (6) gives the saddle equation

```text
sinh w+(alpha/2)w+i pi alpha k=0.                    (7)
```

For `0<alpha<alpha_1`, let `phi=phi(alpha)` be the smaller positive solution
of

```text
sin phi=alpha(pi-phi/2).                              (8)
```

Then `w_0=-i phi` is the first-mode saddle.  The smaller-root condition is

```text
cos phi+alpha/2>0,                                   (9)
```

and direct differentiation gives

```text
kappa_alpha=-Phi''_(alpha,1)(w_0)
 =(cos phi+alpha/2)/(1+cos phi)>0.                   (10)
```

The equality case in (9) is exactly Claim 41's double saddle.  Writing
`phi=pi/2+theta` there recovers the displayed definition of `alpha_1`.

## 2. The first saddle is the unique global maximum

Shift (4) to the horizontal line `w=t-i phi`.  Put

```text
c=cos phi,             D=cosh t+c.
```

The real part of the first-mode phase is the even function

```text
R_alpha(t)=Re Phi_(alpha,1)(t-i phi)
 =(alpha-2)/2 log(D/2)
  -[(alpha/2)t sinh t+sin^2 phi]/D.                  (11)
```

It tends to minus infinity as `|t|->infinity`.  A direct differentiation,
using (8), gives

```text
2D^2 R'_alpha(t)
 =2sinh t(1-c^2-cosh t-c)-alpha t(1+c cosh t).       (12)
```

We prove that (12) is strictly negative for `t>0`.

If `c>=0`, both terms on the right are nonpositive, and at least one is
strict.  Suppose now that `c=-d<0`.  By (9), `alpha>2d`.  Moreover
`d<alpha_1/2<1/4`, so

```text
q_0=1+d-d^2 <1/d.
```

Writing `q=cosh t`, the right side of (12) becomes

```text
E=2sinh t(q_0-q)-alpha t(1-dq).                      (13)
```

There are three ranges.

- If `1<q<q_0`, then `1-dq>0` and `alpha>2d`, so

  ```text
  E<2[sinh t(q_0-q)-dt(1-dq)].
  ```

  Since `sinh t<t cosh t=tq`, the bracket divided by `t` is strictly less
  than

  ```text
  q(q_0-q)-d(1-dq)=-(q-1)(q-d)<0.                   (14)
  ```

- If `q_0<=q<=1/d`, both terms of (13) are nonpositive and their sum is
  strict.

- If `q>1/d`, then

  ```text
  q-q_0-(dq-1)=(1-d)(q-d)>0.                         (15)
  ```

  Since `sinh t>t` and `alpha<2`, equation (15) implies

  ```text
  2sinh t(q-q_0)>alpha t(dq-1),
  ```

  which is again `E<0`.

Thus `R'_alpha(t)<0` for every `t>0`.  By evenness, `t=0` is the unique
global maximum of (11).  This elementary inequality is the key point: the
imaginary saddle selected by (8) is not merely locally steepest.

## 3. Positivity of the first Fourier mode

At the saddle,

```text
x(w_0)=-ia tan(phi/2),
x'(w_0)=(a/2)sec^2(phi/2).                            (16)
```

The two gamma arguments in `W(x(w_0))` are conjugate, while
`(a^2-x(w_0)^2)/4` is positive.  Therefore

```text
W(x(w_0))>0,
e^(-i pi x(w_0))=e^(-pi a tan(phi/2))>0.             (17)
```

The transformed integrand at `w_0` is consequently `-i` times a positive
number.  Define its magnitude by

```text
B_(n,s)
 =|xW_(n,s)(x)x'(w)e^(-i pi x)|_(w=w_0)>0.           (18)
```

On any compact `K subset (0,alpha_1)`, equations (9)--(12) give a uniformly
nondegenerate saddle and a uniform global gap away from it.  Uniform
Stirling expansion in a fixed neighborhood of `w_0`, followed by the
Gaussian change `t=u/sqrt(n)`, yields

```text
I_(n,s)(1)
 =-i B_(n,s)sqrt(2pi/(n kappa_alpha))(1+o_K(1)).      (19)
```

The exact integral (4) is purely imaginary, so the relative error in (19)
may be taken real.  Equations (4) and (19) prove

```text
J_(n,s)(1)
 =B_(n,s)/2 sqrt(2pi/(n kappa_alpha))(1+o_K(1))>0.   (20)
```

## 4. Exponential domination of all higher modes

Use the same first-mode contour for every `k`.  Along it,

```text
Im x(t-i phi)=-a sin phi/(cosh t+cos phi),

q_(n,s)(t)=|e^(-i pi x(t-i phi))|
 =exp[-pi a sin phi/(cosh t+cos phi)]<1.             (21)
```

The limiting real phase at frequency `k` is therefore

```text
R_(alpha,k)(t)
 =R_alpha(t)-pi alpha(k-1)sin phi/D.                 (22)
```

In particular,

```text
sup_(t in R)R_(alpha,2)(t)<R_alpha(0).               (23)
```

To see strictness, a sequence approaching equality in (23) would first have
to approach the unique maximizer `t=0` of `R_alpha`; but the term subtracted
in (22) is strictly positive there.  Since (11) tends uniformly to minus
infinity on compact alpha-ranges as `|t|->infinity`, compactness makes the
gap in (23) uniform for `alpha in K`.

Let

```text
A_(n,s)(t)=|xW_(n,s)(x)x'(w)|_(w=t-i phi).
```

Shifting each integral in (4), applying the triangle inequality, and then
using Tonelli gives the exact majorant

```text
sum_(k>=2)k|I_(n,s)(k)|
 <=integral_R A_(n,s)(t)
      [sum_(k>=2)kq_(n,s)(t)^k]dt,

sum_(k>=2)kq^k=q^2(2-q)/(1-q)^2.                    (24)
```

For completeness, the noncompact estimate behind (24) is as follows.  On a
fixed bounded `t`-interval, uniform Stirling expansion gives

```text
1/n log[
 A_(n,s)(t)q_(n,s)(t)^k /
 (A_(n,s)(0)q_(n,s)(0))]
 =R_(alpha,k)(t)-R_alpha(0)+o_K(1).                 (25)
```

Here `q_(n,s)(t)<=e^(-c_K n)` on that interval.  Thus the denominator in
(24) is bounded and (23)--(25) give an exponential gap.

For large `|t|`, use the zero-frequency phase

```text
R_(alpha,0)(t)=R_alpha(t)+pi alpha sin phi/D
              =-|t|+O_K(1).                         (26)
```

The elementary bound

```text
(1-e^(-u))^(-2)<=C(1+u^(-2)),       u>0,
```

and (21) show that the kernel in (24) grows at most like
`C_K(1+e^(2|t|)/a^2)`.  In the intermediate region where both gamma
arguments have modulus at least one, sectorial Stirling estimates turn
(26) into an integrable bound `exp[-n|t|+O_K(n+|t|+log n)]`; after choosing
a fixed sufficiently large tail cutoff, this is exponentially below (18).

When one gamma argument has modulus below one, say
`z_-=a/(1+e^w)`, use

```text
1/Gamma(z_-)=O_K(|z_-|),
x'(w)=2z_-(1-z_-/a).                                 (27)
```

The transformed base integrand then has an endpoint zero of order `n+3`,
whereas the kernel in (24) costs only two powers of `|z_-|`.  Beyond the
interface `|z_-|=1`, at `t=t_0=log a+O_K(1)`, its majorant relative to the
interface bound therefore decreases as
`O_K(e^(-(n+1)(t-t_0)))`.  The other endpoint is symmetric.  This proves
uniform exponential tightness of (24).  Combining the bounded, intermediate,
and endpoint regions with (23) yields some `eta_K>0` for which

```text
sum_(k>=2)k|I_(n,s)(k)|
 =O_K(e^(-eta_K n)|I_(n,s)(1)|).                     (28)
```

Equations (4), (20), and (28) prove (1).

## 5. Alternating signs and the root crystal

Claim 41's exact Poisson formula is

```text
F_n(-s)=2pi sum_(k>=1)k(-1)^(k(s-1))J_(n,s)(k).      (29)
```

The first term is positive apart from its displayed parity factor, and (1)
makes the remaining terms exponentially smaller.  Thus

```text
sign F_n(-s)=(-1)^(s-1)=(-1)^(s+1),                 (30)
```

which proves (2).

Consecutive values `F_n(-s-1)` and `F_n(-s)` have opposite signs.  Claim 36
proves that all roots of `F_n` are simple, real, and mutually separated by at
least one.  Hence there is exactly one root in `(-s-1,-s)`.  Translating by
one gives the corresponding assertion for `Q_n`.

Finally, fix `epsilon>0`.  Applying the uniform theorem to a compact interval
inside

```text
[epsilon,alpha_1-epsilon]
```

places roots in `(alpha_1-2epsilon)n+O(1)` distinct unit intervals.  Therefore

```text
liminf L_n/n>=alpha_1-2epsilon.
```

Letting `epsilon` decrease to zero proves (3).  This density conclusion does
not yet prove that the occupied cells form one uninterrupted prefix from the
origin: Claim 33 covers a growing `sqrt(n/log n)` prefix, while the present
uniform saddle argument starts at a positive linear fraction.  The
intermediate sublinear crossover and the critical Airy window at `alpha_1`
remain open.

## Canonical implications

- Add the compact-subcritical first-mode dominance theorem (1).
- Add the uniform alternating sign law (2) and the root-cell density bound
  (3).
- Replace O8's subcritical Fourier-dominance obstruction by the two remaining
  boundaries: the sublinear crossover needed for a contiguous prefix, and
  the Airy/off-axis analysis at and above `alpha_1`.
