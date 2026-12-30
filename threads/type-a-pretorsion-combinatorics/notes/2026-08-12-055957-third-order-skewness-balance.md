# Third-order path/label skewness balance

Date: 2026-08-12T05:59:57+09:00
Agent: codex
Type: proof and computation
Strand: RANK

## Summary

The positive leading skewness of the full q-Gandhi rank statistic conceals
two larger contributions of opposite sign.  At the level of the continuum
bulk action, the path-only third response is

```text
C_path=(480-49pi^2)/(6pi^6)
      =-0.000625937216... <0,                        (1)
```

whereas the mixed response between path mean and conditional label variance
is

```text
C_mix=1/(18pi^4)
     =0.000570332347... >0.                         (2)
```

The mixed term occurs with coefficient three in the law of total cumulance,
so

```text
C_path+3C_mix
 =8(10-pi^2)/pi^6
 =0.001085059826... >0.                             (3)
```

This is exactly the full third-cumulant constant proved in Claim 17 and
shared with the image-closed distribution by Claim 18.  Thus conditional
label variance does more than add Gaussian noise: its positive correlation
with the path mean reverses the sign of the first non-Gaussian correction.

For every finite rank, the path-label realization gives the exact identity

```text
kappa_3(Z_n)
 =kappa_3(M_n(D_n))+3Cov(M_n(D_n),V_n(D_n)),         (4)
```

for either full rank variable `Z_n=X_n,Y_n`.  Here
`M_n=E[Z_n|D_n]` and `V_n=Var(Z_n|D_n)`.  The conditional third cumulant
vanishes because every q-integer label is symmetric about its mean.

The continuum action proves (1)--(3) as response identities.  High-precision
path transfer through rank 320 verifies that the two individual finite-rank
terms in (4), divided by `n^4`, converge toward (1)--(2) in both q-Gandhi
families.  Promoting those two individual convergences from
`verified-computationally` to `proved/agent` still requires the discrete
second-order saddle or path-field CLT left open after Claim 21.  Their sum has
the proved asymptotic (3) already by Claims 17--18 and the exact identity (4).

## 1. Exact finite-rank cumulant decomposition

Use Claim 20's distributional realization

```text
Z_n=M_n(D_n)+E_n,
E[E_n|D_n]=0,
E[E_n^2|D_n]=V_n(D_n).                              (5)
```

Each random part of `E_n` is a centered uniform variable on
`{0,...,r-1}`; deterministic powers of `q` only translate the sum.  Hence

```text
E[E_n^3|D_n]=0.                                     (6)
```

Expanding the centered cube in (5) and conditioning on `D_n` gives

```text
E[(Z_n-EZ_n)^3]
 =E[(M_n-EM_n)^3]
   +3E[(M_n-EM_n)V_n].                              (7)
```

Since a third cumulant is a third centered moment, (7) is exactly (4), with
no asymptotic assumption.

## 2. Separating the two continuum perturbations

Claim 19's continuum q-integer weight has the expansion

```text
log w_s(y)
 =2log(y/2)+sy/2+s^2y^2/48+O(s^4).                 (8)
```

There is no cubic term, reflecting (6).  If `D=(1-y')/2` is the down-step
density, define

```text
mathcal M(y)=integral_0^2 D y/2 du
             =1/4 integral_0^2 y du,                (9)

mathcal V(y)=integral_0^2 D y^2/24 du
             =1/48 integral_0^2 y^2 du.             (10)
```

The derivative terms telescope because `y(0)=y(2)=0`.  Equation (8) says

```text
Phi_s(y)=Phi_0(y)+s mathcal M(y)
          +(s^2/2)mathcal V(y)+O(s^4).              (11)
```

Let

```text
P(r)=sup_y {Phi_0(y)+r mathcal M(y)}                 (12)
```

be the path-only response, and retain Claim 21's notation: `A` is the
negative Hessian of `Phi_0` at the sine arch, `f=mathcal M'=1/4`, and

```text
z=A^(-1)f=partial_r y_r|_(r=0).                     (13)
```

The first derivative of `mathcal V` at the sine arch is

```text
mathcal V'(y_0)=y_0/24.                             (14)
```

Differentiating the stationary equation and applying the third-order
envelope identity to (11) gives

```text
K'''(0)=P'''(0)+3<mathcal V'(y_0),A^(-1)f>.         (15)
```

This is the continuum counterpart of (4).  The coefficient three has the
same source in both formulas: one mean perturbation can be placed in any of
the three slots around a variance perturbation.

## 3. The mixed response

Substitute Claim 21's explicit formulas

```text
y_0(u)=2/pi sin(theta),

z(u)=[sin(theta)^2-2+2cos(theta)]/pi^2
     +4[sin(theta)-theta cos(theta)]/pi^3,

theta=pi u/2.                                       (16)
```

Then elementary sine integrals give

```text
<mathcal V'(y_0),z>
 =integral_0^2 y_0(u)z(u)/24 du
 =1/(18pi^4).                                       (17)
```

This proves (2).  In probabilistic language, (17) is the Gaussian
linear-response covariance between the path mean and the path-dependent
conditional label variance.

## 4. The negative path response

For completeness, the third derivatives of the zero-tilt action density

```text
L(y,v)=h((1+v)/2)+(1-v)log(y/2)
```

are

```text
L_yyy=2(1-v)/y^3,
L_yyv=1/y^2,
L_yvv=0,
L_vvv=-2v/(1-v^2)^2.                               (18)
```

Because `mathcal M` is linear, differentiating (12) three times gives

```text
P'''(0)=delta^3Phi_0[y_0](z,z,z).                   (19)
```

Equivalently, substituting (18),

```text
P'''(0)=integral_0^2 [
  2(1-y_0')z^3/y_0^3
  +3z^2z'/y_0^2
  -2y_0'z'^3/(1-y_0'^2)^2
]du.                                                (20)
```

One may evaluate (20) directly.  A shorter exact calculation uses Claim
19's already proved

```text
K'''(0)=8(10-pi^2)/pi^6                             (21)
```

together with (15) and (17).  It gives

```text
P'''(0)
 =8(10-pi^2)/pi^6-1/(6pi^4)
 =(480-49pi^2)/(6pi^6),                             (22)
```

which proves (1) and (3).  Direct numerical quadrature of (20) agrees with
(22), providing an independent sign and normalization check.

The standardized path-only skewness predicted by Claims 20--21 and (22) is

```text
C_path / [(32-3pi^2)/(4pi^4)]^(3/2)
 =-1.301966294...                                   (23)
```

times `n^(-1/2)`, more than twice the magnitude and opposite in sign to the
full rank's `+0.616310... n^(-1/2)`.

## 5. High-precision finite-rank check

The deterministic program

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/path_skewness_balance.py
```

uses 60-decimal normalized transfer to propagate the first three centered
moments of `M_n`, the first centered moment of `V_n`, and their covariance.
For both families and ranks `40,80,160,320`, it verifies (4) and convergence
toward (1)--(3).  At rank 320 the scaled values are

```text
                         path kappa_3     covariance       total kappa_3
pretorsion               -0.000642964     0.000585609      0.001113865
image-closed             -0.000639027     0.000581961      0.001106856
predicted limit          -0.000625937     0.000570332      0.001085060.
```

The exact scope, finite values, precision, and environment are stored in

- `data/type-a-pretorsion-combinatorics/path_skewness_balance_v1.json`,
- `results/type-a-pretorsion-combinatorics/path_skewness_balance_v1.md`.

## Canonical implications

- Record the exact finite cumulant decomposition and the proved third-order
  continuum response as Claim 22, while retaining the individual discrete
  limits as `verified-computationally` rather than proved.
- Refine the CLT route: conditional label noise is asymptotically Gaussian,
  but its path-dependent variance remains visible in the first Edgeworth
  correction and reverses skewness.  A second-order saddle must therefore
  retain this heteroscedastic coupling rather than replace labels by an
  independent fixed-variance Gaussian too early.
- Use the two constants (1)--(2) as separate tests for any proposed discrete
  path-field CLT or Edgeworth expansion.
