# Exact sine-arch Hessian and linear response

Date: 2026-08-12T05:46:43+09:00
Agent: codex
Type: proof and computation
Strand: RANK

## Summary

Claim 19's continuum q-Gandhi action has an explicitly invertible second
variation at its zero-tilt sine arch.  This gives the exact Gaussian
covariance candidate for path fluctuations and independently recovers Claim
20's path-shape contribution to rank variance.

Put `c=pi/2` and

```text
y_0(u)=c^(-1)sin(cu),                 0<=u<=2.      (1)
```

If `eta` is an endpoint-admissible perturbation, then

```text
-delta^2 Phi_0[y_0](eta,eta)
 =Q(eta)
 =integral_0^2 [eta'(u)^2+c^2eta(u)^2]/sin(cu)^2 du. (2)
```

Let `A` be the positive self-adjoint operator defined by this quadratic
form.  Its Green kernel is elementary.  For

```text
theta=cu,
ell(theta)=sin(theta)-theta cos(theta),
r(theta)=sin(theta)+(pi-theta)cos(theta),            (3)
```

one has

```text
A^(-1)(u,v)
 =2/pi^2 ell(min(cu,cv)) r(max(cu,cv)).             (4)
```

The leading conditional-path-mean functional is

```text
mathcal M(y)=1/4 integral_0^2 y(u)du.                (5)
```

Writing `f=1/4`, its linear response `z=A^(-1)f` is

```text
z(u)=[sin(theta)^2-2+2cos(theta)]/pi^2
     +4[sin(theta)-theta cos(theta)]/pi^3,
theta=pi u/2.                                       (6)
```

Consequently

```text
<f,A^(-1)f>
 =integral_0^2 z(u)/4 du
 =(32-3pi^2)/(4pi^4).                               (7)
```

This is exactly Claim 20's `42.09%` path-shape variance, previously obtained
by subtracting label variance from total variance.  Here it arises directly
as the susceptibility of the sine arch.  The other part comes from the
explicit second `s`-derivative of the local q-integer weight:

```text
partial_s^2 log w_s(y)|_(s=0)=y^2/24,

integral_0^2 (1-y_0')/2 * y_0^2/24 du
 =1/(12pi^2).                                       (8)
```

Thus the variational identity

```text
K''(0)=1/(12pi^2)+<f,A^(-1)f>
      =2(12-pi^2)/(3pi^4)                           (9)
```

recovers the complete leading variance and explains the law-of-total-
variance split geometrically.

Equations (2)--(4) do not by themselves prove that the discrete path
fluctuation field converges to the Gaussian field with covariance `A^(-1)`.
They identify the exact operator and covariance that a discrete saddle or
functional CLT must establish.

## 1. Second variation of the action

At zero tilt, Claim 19's continuum down-step weight is `w_0(y)=y^2/4`.
For `v=y'`, the action density is

```text
L(y,v)=h((1+v)/2)+(1-v)log(y/2),                    (10)
```

where `h(p)=-p log p-(1-p)log(1-p)`.  Its second derivatives are

```text
L_yy=-(1-v)/y^2,
L_yv=-1/y,
L_vv=-1/(1-v^2).                                    (11)
```

The sine arch (1) satisfies

```text
v_0=cos(cu),
1-v_0^2=sin(cu)^2,
y_0^2=c^(-2)sin(cu)^2.                              (12)
```

Substituting (11)--(12) into the second variation and integrating the mixed
term gives

```text
integral_0^2 -2eta eta'/y_0 du
 =-integral_0^2 v_0 eta^2/y_0^2 du.                 (13)
```

Together with the `L_yy` term, this leaves `-eta^2/y_0^2`; the `L_vv`
term supplies `-eta'^2/(1-v_0^2)`.  This proves (2), first for compactly
supported smooth perturbations and then on the closure of the quadratic-form
domain.  The `sin(cu)^(-2)` singularity selects perturbations vanishing
faster than linearly at the endpoints; this is the continuum counterpart of
the rigid microscopic entrance and exit layers of a Dyck excursion.

In differential form,

```text
A eta=-d/du(sin(cu)^(-2)eta')
       +c^2sin(cu)^(-2)eta.                          (14)
```

The form (2) is strictly positive, so the Friedrichs realization of `A` is
invertible.

## 2. The Green kernel

Change variables from `u` to `theta=cu`.  Apart from the factor `c^2`, the
homogeneous equation is

```text
-(csc(theta)^2 z')'+csc(theta)^2 z=0.               (15)
```

The two solutions in (3) are singled out by the endpoints:

```text
ell(theta)=theta^3/3+O(theta^5),
r(theta)=(pi-theta)^3/3+O((pi-theta)^5).            (16)
```

Their weighted Wronskian is constant:

```text
csc(theta)^2[ell(theta)r'(theta)-ell'(theta)r(theta)]
 =-pi.                                              (17)
```

The usual derivative-jump normalization therefore gives the Green kernel
for the theta-operator as `ell(theta_<)r(theta_>)/pi`.  Converting the
integration measure back from `dtheta` to `du` supplies the additional
factor `1/c=2/pi` and proves (4).

## 3. Linear response and variance

The conditional path mean in Claim 20 is

```text
M_n(D_n)=1/2 sum_down h+O(n).
```

In the continuum limit,

```text
1/2 integral_0^2 (1-y')/2 y du
 =1/4 integral_0^2 y du,                            (18)
```

because the `yy'` integral is an endpoint term.  Hence its first variation
is the constant source `f=1/4` in (5).

Solving `Az=f` by (4), or directly solving the theta-coordinate equation

```text
-z''+2cot(theta)z'+z=sin(theta)^2/pi^2,             (19)
```

with the endpoint conditions (16), gives (6).  Direct integration yields

```text
integral_0^pi z(theta)dtheta
 =-3/(2pi)+16/pi^3,                                 (20)
```

and, because `du=2dtheta/pi`, equation (20) is exactly (7).

There is also a direct tilted-shape interpretation.  If `y_s` is Claim 19's
unique arch at tilt `s`, differentiating its stationarity equation at zero
gives

```text
partial_s y_s|_(s=0)=A^(-1)f=z.                    (21)
```

Indeed, the local weight expansion is

```text
log w_s(y)
 =2log(y/2)+sy/2+s^2y^2/48+O(s^3),                 (22)
```

so the mixed path/tilt derivative is precisely `f`, while the negative path
Hessian is `A`.  Applying the second-order envelope formula to (22) proves
(8)--(9).

## 4. Computational check

The deterministic verifier

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/sine_arch_linear_response.py
```

compares (6) on a 21-point ascending-half grid with the centered difference
of Claim 19's exact tilted arch at `s=+-10^(-4)`.  The maximum discrepancy is
`2.7*10^(-11)`.  Numerical quadrature evaluates both sides of (7) and (9)
to agreement at the displayed fifteen decimal places.  The exact scope,
values, and environment are stored in

- `data/type-a-pretorsion-combinatorics/sine_arch_linear_response_v1.json`,
- `results/type-a-pretorsion-combinatorics/sine_arch_linear_response_v1.md`.

The computation is a normalization check; equations (10)--(22) prove the
identities.

## Literature boundary

A catalog search did not locate this weighted-Dyck-path Hessian.  General
functional central limit theorems exist for some random-walk/SOS path models
conditioned on macroscopic profiles or areas, but their hypotheses do not
immediately cover the present height-product weight and its logarithmic
endpoint singularity.  No such theorem is invoked here.

## Canonical implications

- Add the exact Hessian, Green kernel, and susceptibility identity as Claim
  21.
- Refine the CLT obstruction: the covariance calculation is closed.  What
  remains is tightness and convergence of the discrete centered path field
  to the Gaussian field with covariance (4), including control of the two
  singular boundary layers.
- Use (4) as the target covariance for future finite-dimensional and
  functional fluctuation tests.
