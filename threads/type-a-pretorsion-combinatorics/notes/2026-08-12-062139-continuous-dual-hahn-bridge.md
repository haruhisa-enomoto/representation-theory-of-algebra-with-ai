# Continuous-dual-Hahn bridge and Gaussian Markov target

Date: 2026-08-12T06:21:39+09:00
Agent: codex
Type: proof, literature synthesis, and computation
Strand: RANK

## Summary

Pairing consecutive steps in the two zero-tilt q-Gandhi Dyck paths turns
both measures into classical continuous-dual-Hahn Jacobi paths.  The exact
parameter pair is

```text
pretorsion:   (a,b,c)=(0,1,1),             d=0,
image-closed: (a,b,c)=(1/2,1/2,3/2),       d=-1/4,       (1)
```

where `d` means that the monic continuous dual Hahn polynomial is evaluated
as `p_r(x+d;a,b,c)`.  This is not a new scalar realization of Genocchi-type
moments: Gessel--Zeng place Genocchi and median Genocchi moments inside the
continuous-dual-Hahn family.  What is useful here is the simultaneous exact
realization of the two *latent q-Gandhi paths*, and hence of their finite
bridges, by the two parameter sets in (1).

The image-closed spectral measure has a particularly clean relation to the
usual median-Genocchi measure.  It is its `x`-size-biased (Christoffel)
transform.  On the gamma-density side this is simply

```text
|Gamma(3/2+iy)|^2
 =(y^2+1/4)|Gamma(1/2+iy)|^2.                       (2)
```

Thus the index shift in the image-closed median-Genocchi count is the
spectral size bias that increments one parameter from `1/2` to `3/2`.

The contraction also gives an exact spectral formula for every paired-time
bridge marginal and transition.  If `J` is the relevant Jacobi matrix,
`P_r` its monic orthogonal polynomials, `mu` its probability measure, and

```text
I_(m,r)=integral x^m P_r(x) mu(dx),
h_r=lambda_1...lambda_r,
```

then a path of `N` paired steps satisfies

```text
Pr(R_k=r)
 =I_(k,r)I_(N-k,r)/(h_r I_(N,0)),                   (3)

Pr(R_(k+1)=s | R_k=r, R_N=0)
 =J_(r,s) I_(N-k-1,s)/I_(N-k,r).                   (4)
```

Equations (3)--(4) replace an unspecified discrete saddle by one precise
asymptotic target: continuous-dual-Hahn transition coefficients with degree,
moment order, and time all proportional to `N`.

Finally, Claim 21's Green kernel is exactly the covariance of the Gaussian
Markov bridge

```text
dXi_u=b(u)Xi_u du+sigma(u)dW_u,
sigma(u)=sin(pi u/2),
b(u)=d/du log rho(pi u/2),                            (5)

rho(theta)=sin(theta)+(pi-theta)cos(theta).
```

The discrete Doob bridges through semilength `1600` converge on a fixed bulk
grid to the sine arch, the diagonal of this covariance, and the local drift
coefficient `b(u)`.  This is verified-computationally, not a functional CLT.
The analytic gap is now a uniform asymptotic for (3)--(4), followed by
control of the singular entrance and exit layers.

## 1. Exact two-step contraction

At `q=1`, Claim 20's Dyck paths have unit up-step weight and down-step weight
`alpha_h` from height `h`.  For `r>=1`, these are

```text
                 alpha_(2r-1)       alpha_(2r)
pretorsion             r^2             r(r+1)
image-closed          r(r+1)           r(r+1).       (6)
```

Observe the path only at even times and divide its height by two.  A pair of
steps becomes a Motzkin step.  From level `r`, the four possibilities are

```text
UU: r -> r+1,   weight 1,
UD: r -> r,     weight alpha_(2r+1),
DU: r -> r,     weight alpha_(2r),
DD: r -> r-1,   weight alpha_(2r)alpha_(2r-1).
```

After aggregating the two horizontal colours, the transfer matrix `J` has

```text
J_(r,r+1)=1,
J_(r,r)=beta_r=alpha_(2r)+alpha_(2r+1),
J_(r,r-1)=lambda_r=alpha_(2r)alpha_(2r-1),           (7)
```

with `alpha_0=0`.  Substitution in (7) gives

```text
pretorsion:
 beta_r=(r+1)(2r+1),       lambda_r=r^3(r+1),

image-closed:
 beta_r=2(r+1)^2,          lambda_r=r^2(r+1)^2.      (8)
```

In the convention of Gessel--Zeng, monic continuous dual Hahn polynomials
satisfy

```text
p_(r+1)(x)=(x-B_r)p_r(x)-L_r p_(r-1)(x),

B_r=(r+a)(r+b)+(r+a)(r+c)+(r+b)(r+c)-r(r+1),
L_r=r(r-1+a+b)(r-1+a+c)(r-1+b+c).                  (9)
```

For `(a,b,c)=(0,1,1)`, equation (9) is the first line of (8).  For
`(a,b,c)=(1/2,1/2,3/2)`, it gives

```text
B_r=2(r+1)^2-1/4,
L_r=r^2(r+1)^2.
```

Therefore `P_r(x)=p_r(x-1/4;1/2,1/2,3/2)` has exactly the second recurrence
in (8).  This proves (1) in every level, not merely by matching moments.

## 2. Literature boundary and the Christoffel relation

Gessel and Zeng, *Moments of Orthogonal Polynomials and Exponential
Generating Functions*, arXiv:2107.00255v3, define the monic continuous dual
Hahn family and its moment measure at

```text
references/items/arxiv/2107.00255v3/source/arxiv-source.tex:601-632,
```

give its moment J-fraction and identify the `(0,1,1)` Genocchi specialization
at lines `679-723`, and record the recurrence (9) and shifted family at lines
`811-872`.  Their median-Genocchi continuous-dual-Hahn specialization is at
lines `924-943`.  Thus the scalar Genocchi/continuous-dual-Hahn connection is
proved/literature and is not claimed as new here.  The parameter matching in
(8), the simultaneous path interpretation, and the bridge use below are
proved/agent.

For completeness, let `mu_M` be the canonical median-Genocchi spectral
measure corresponding to

```text
p_r(x-1/4;1/2,1/2,1/2).
```

Its spectral variable is `x=y^2+1/4`.  Multiplying its density by `x` and
using (2) changes one of its three parameters from `1/2` to `3/2`.  Its first
moment is one, so no further normalization is needed.  Hence

```text
mu_I(dx)=x mu_M(dx),                                (10)
```

where `mu_I` is precisely the image-closed measure in (1).  Consequently the
image-closed total at semilength `N` is the next canonical median-Genocchi
moment.  Equation (10) conceptually accounts for the familiar index shift;
it is not an object-level bijection between subcategories and spectral
objects.

The printed contraction displayed in arXiv v3 equation (4.31) is not used
here: its coefficients correspond to the shifted moment tail rather than the
unshifted sequence stated on the left.  Equations (8)--(10) were checked
directly from the recurrence (9) and the gamma identity (2).

## 3. Exact spectral bridge

Let `mu` be the probability measure of either recurrence in (8), and let
`P_r` be its monic orthogonal polynomials.  In the polynomial basis,

```text
xP_r=P_(r+1)+beta_rP_r+lambda_rP_(r-1),             (11)
```

so `J` is multiplication by `x`.  Orthogonality gives

```text
h_r=integral P_r(x)^2 mu(dx)=lambda_1...lambda_r.   (12)
```

Expanding `x^mP_r` in the same basis and integrating yields

```text
(J^m)_(r,0)=I_(m,r).                                (13)
```

Since `J_(r,s)h_s=J_(s,r)h_r`, equation (13) also gives

```text
(J^m)_(0,r)=I_(m,r)/h_r.                            (14)
```

A paired q-Gandhi path starts and ends at level zero.  Multiplying its
forward and backward weights and dividing by `(J^N)_(0,0)=I_(N,0)` proves
(3).  Dividing the weight of the first next step by the backward completion
weight proves (4).  At the original one-step resolution, if

```text
B_t(h)=total weight of completions from (t,h) to (2N,0),
```

then the exact Doob transition is

```text
Pr(up | t,h)=B_(t+1)(h+1)/B_t(h),
Pr(down | t,h)=alpha_h B_(t+1)(h-1)/B_t(h).         (15)
```

This proves the finite bridge formulas without asymptotics.

There is also a useful exact finite-difference expression for the transition
coefficients.  The hypergeometric definition of `p_r` and the shifted-moment
identity following from the gamma density give

```text
I_(m,r)
 =(a+b)_r(a+c)_r Delta_a^r mu_m^d(a,b,c),           (16)
```

where `Delta_a f(a)=f(a+1)-f(a)` and
`mu_m^d(a,b,c)` is the moment of `(y^2-d)^m` in the unshifted
continuous-dual-Hahn measure; `d` is held fixed under `Delta_a`.  Indeed,
expand `p_r` in the Newton factors
`(a+iy)_k(a-iy)_k`; integration sends such a factor times `y^(2m)` to
`(a+b)_k(a+c)_k mu_m^d(a+k,b,c)` (with `(y^2-d)^m` in place of
`y^(2m)` when `d` is nonzero), and the remaining terminating coefficient sum
is `Delta_a^r`.  Equation (16) is exact, but it is not yet an asymptotic: a
usable CLT still needs uniform control when both `m` and `r` grow linearly.

## 4. The Gaussian Markov bridge behind Claim 21

Put `theta=pi u/2` and, as in Claim 21,

```text
ell(theta)=sin(theta)-theta cos(theta),
rho(theta)=sin(theta)+(pi-theta)cos(theta).          (17)
```

The identities

```text
ell'(theta)rho(theta)-ell(theta)rho'(theta)
 =pi sin(theta)^2,

d/du [ell(theta)/rho(theta)]
 =pi^2/2 sin(theta)^2/rho(theta)^2                  (18)
```

show that the solution of (5) with `Xi_0=0` has, for `u<=v`, covariance

```text
Cov(Xi_u,Xi_v)
 =rho(theta_u)rho(theta_v)
   integral_0^u sin(theta_s)^2/rho(theta_s)^2 ds
 =2/pi^2 ell(theta_u)rho(theta_v).                  (19)
```

This is exactly Claim 21's Green kernel.  Moreover, its Cameron--Martin
quadratic form factors as

```text
integral_0^2 [eta'(u)-b(u)eta(u)]^2/sin(theta)^2 du
 =integral_0^2 [eta'(u)^2+(pi/2)^2eta(u)^2]
                    /sin(theta)^2 du.               (20)
```

To see (20), expand the square and integrate its cross term.  The required
Riccati identity is the homogeneous equation for `rho` under Claim 21's
precision operator.  Endpoint-admissible functions make the boundary term
zero.  Thus the variational Hessian and the Gauss--Markov bridge are not two
different guesses: they are the same Gaussian field in precision and
transition coordinates.

## 5. Exact discrete criterion for the path-field CLT

Let `H_t` be an original-step bridge of length `2N`, let

```text
y_0(u)=2/pi sin(pi u/2),
Xi_N(u)=[H_(floor(Nu))-Ny_0(u)]/sqrt(N),             (21)
```

with parity-preserving interpolation, and let `m_N(t,h)` be the conditional
mean of `H_(t+1)-H_t` from (15).  A direct martingale-array argument reduces
the interior functional CLT to the following uniform estimates.  For every
`epsilon>0` and bounded `x`, with `theta=pi u/2`, one needs

```text
m_N(Nu,Ny_0(u)+sqrt(N)x)
 =cos(theta)+b(u)x/sqrt(N)+o(N^(-1/2)),             (22)

Var(H_(t+1)-H_t | H_t)
 =sin(theta)^2+o(1),                               (23)
```

uniformly on `epsilon<=u<=2-epsilon`, together with compact containment.
Because each original increment is `+1` or `-1`, equation (23) follows from
the zeroth-order part of (22).  After subtracting the deterministic arch,
(22) gives conditional drift `b(u)Xi_N/N`, while (23) gives conditional
quadratic variation `sin(theta)^2/N`.  The martingale problem therefore has
the unique limit (5).

This is a sufficient criterion, not a proof that (22) holds.  Equations
(3)--(4) identify the exact ratio asymptotic that would prove it.  Extending
the result to the closed interval requires separate entrance and exit
estimates.  Near `u=2`, `rho(pi u/2)` is cubic and

```text
b(u)=-3/(2-u)+O(2-u),                              (24)
```

while the diffusion coefficient vanishes linearly.  This is the precise
source of the singular endpoint layer.

## 6. Finite bridge computation

The deterministic program

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/discrete_bridge_linearization.py
```

checks the contraction identities exactly through `r=100`, constructs the
Doob bridge by normalized float64 forward/backward transfer, and evaluates
both families at semilengths `N=400,800,1600` on

```text
u=0.25,0.50,0.75,1.00,1.25,1.50.
```

At `N=1600`, the maximum absolute errors over this grid are

```text
                         drift derivative     mean/N      variance/N
pretorsion                    0.008329       0.000095      0.000226
image-closed                  0.005353       0.000209      0.000290. (25)
```

Here the drift column compares

```text
N[m_N(t,h+2)-m_N(t,h-2)]/4
```

at the nearest typical height with `b(u)`.  At the midpoint, standardized
height skewness is `-0.008258` and excess kurtosis is `-0.001208` for both
families to the displayed precision.  The exact scope, all grid values, and
environment are stored in

- `data/type-a-pretorsion-combinatorics/discrete_bridge_linearization_v1.json`,
- `results/type-a-pretorsion-combinatorics/discrete_bridge_linearization_v1.md`.

These values verify the finite scope only.  They support (22)--(23) but do
not promote them to an all-rank theorem.

## 7. A closed shortcut and the remaining route

Real-rootedness cannot supply the rank CLT by a Pólya-frequency shortcut.
Already at quiver rank two,

```text
H_(A_2)(q)=5+7q+4q^2+q^3
```

has cubic discriminant `-23`, hence one real root and a nonreal conjugate
pair.  The continuous-dual-Hahn structure belongs to the latent *path*
transfer, not to real-rootedness of the q-rank polynomial.

The best current route is therefore:

1. derive uniform bulk asymptotics for `I_(m,r)` in (16), or equivalently
   for the ratios in (4), when all indices are proportional to `N`;
2. obtain (22) uniformly for bounded fluctuation coordinate `x` and use the
   martingale criterion above;
3. control the entrance and cubic exit layers using the exact recurrence,
   rather than a nonsingular continuum theorem;
4. combine the path CLT with Claim 20's conditional label CLT.  Claim 22
   shows that a later Edgeworth refinement must retain the path dependence
   of conditional label variance.

## Canonical implications

- Add the exact continuous-dual-Hahn contraction, spectral bridge, and
  Gauss--Markov identification as Claim 23.
- Refine O5: the CLT is now reduced to a specific uniform asymptotic for
  continuous-dual-Hahn transition coefficients and endpoint control, rather
  than an unspecified discrete saddle.
- Record the exact rank-two discriminant `-23` as the obstruction to a
  real-rooted/Pólya-frequency shortcut.
