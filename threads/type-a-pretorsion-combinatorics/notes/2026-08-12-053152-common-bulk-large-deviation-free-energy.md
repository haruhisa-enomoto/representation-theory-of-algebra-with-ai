# Common bulk free energy and large deviations

Date: 2026-08-12T05:31:52+09:00
Agent: codex
Type: proof and computation
Strand: RANK

## Summary

The first- and second-kind q-Gandhi path models have different finite-rank
weights, different semilengths, and different total counts.  Nevertheless,
after the bulk tilt `q=exp(s/n)`, both have the same continuum down-step
weight

```text
w_s(y)=((exp(sy/2)-1)/s)^2,                         (1)
```

with `w_0(y)=y^2/4`.  This gives a common scaled cumulant generating
function for pretorsion middle size and image-closed size, for every real
tilt, and hence a common large-deviation principle.

Let `X_n` be the middle size of a uniformly random pretorsion theory of
`kA_n`, and let `Y_n` be the size of a uniformly random image-closed
subcategory.  Then, for every real `s`,

```text
lim_(n->infinity) (1/n) log E exp(sX_n/n)
 =lim_(n->infinity) (1/n) log E exp(sY_n/n)
 =K(s).                                             (2)
```

The function `K` has an explicit one-parameter description.  Put

```text
J(a)=integral_0^(pi/2) dtheta/(1+a sin(theta)),      (3)
```

and let `a=a(s)` be the unique element of `(-1,infinity)` satisfying

```text
s=2aJ(a).
```

Set `lambda(s)=1/J(a(s))`, so `lambda(0)=2/pi`.  Then

```text
K(0)=0,
K(s)=(2/s) integral_0^s log(pi lambda(u)/2) du       (s!=0).  (4)
```

Both `X_n/n^2` and `Y_n/n^2` therefore obey the large-deviation principle
at speed `n`, with the same good rate function

```text
I_bulk(x)=sup_(s in R){sx-K(s)}.                    (5)
```

This strengthens Claim 18's four-cumulant agreement to a common
macroscopic law at every real exponential tilt.  Under Claim 3 it says that
conditioning a random pretorsion theory on the event-free locus, an event
of probability asymptotic to `pi/(2n)`, is invisible even at the full
speed-`n` large-deviation scale.

The proof also gives a common latent q-Gandhi-path limit shape.  At zero
tilt it is the sine arch

```text
y_0(u)=2/pi sin(pi u/2)          (0<=u<=1),
y_0(u)=y_0(2-u)                  (1<=u<=2).          (6)
```

The limit (2) alone does not prove a central limit theorem, a local limit
theorem, or convergence of derivatives of all orders.  Its first four
Taylor coefficients do, independently, reproduce the exact leading
cumulants in Claims 16--18.

## 1. The two discrete path models

Write `[r]_q=(q^r-1)/(q-1)`.  The first-kind polynomial
`H_n(q)=B_(n+1)(1,q)` is the weighted sum over Dyck paths of semilength
`n+1` whose down-step weight from height `h` is

```text
alpha_(2r-1)(q)=[r]_q^2,
alpha_(2r)(q)  =[r]_q[r+1]_q.                       (7)
```

The second-kind polynomial `R_n(q)=C_(n+1)(1,q)` is the weighted sum over
Dyck paths of semilength `n` with down-step weights

```text
beta_(2r-1)(q)=[r]_q[r+1]_q,
beta_(2r)(q)  =q[r]_q[r+1]_q.                       (8)
```

Equations (7)--(8) are the Stieltjes-fraction path expansions used by the
exact verifiers for Claims 16--18.  Claims 1--2 identify their polynomials
with the pretorsion and image-closed rank enumerators.

Fix real `s` and put `q=exp(s/n)`.  Uniformly when `h/n` stays in a compact
subset of `(0,infinity)`, either choice `gamma=alpha,beta` satisfies

```text
gamma_h(exp(s/n))/n^2 -> w_s(h/n),                  (9)
```

where `w_s` is (1).  Parity, the shifts from `r` to `r+1`, the isolated
factor `q` in (8), and the semilength shift by one all contribute only
`exp(o(n))` to a complete path weight.  Near height zero there are uniform
bounds

```text
c_s(h/n)^2 <= gamma_h(exp(s/n))/n^2
             <=C_s((h+1)/n)^2                      (10)
```

for `1<=h<=n+1`.  These bounds control the logarithmic singularity of
`w_s` at zero.

## 2. A weighted-Dyck-path Laplace lemma

Scale horizontal and vertical coordinates by `n`.  The limiting path space
consists of nonnegative 1-Lipschitz excursions `y:[0,2]->[0,infinity)` with
`y(0)=y(2)=0`.  Put

```text
h(p)=-p log p-(1-p)log(1-p)
```

and define

```text
Phi_s(y)=integral_0^2 [
  h((1+y')/2)+(1-y')/2 log w_s(y)
]du.                                                (11)
```

The improper integral convention is used at the endpoints.  The standard
block-slope count gives, for either family,

```text
lim_(n->infinity) (1/n)[log Z_n(exp(s/n))-2N_n log n]
 =sup_y Phi_s(y),                                   (12)
```

where `N_n=n+1` for the first kind and `N_n=n` for the second kind.

Here are the details needed for the singular boundary.  Divide a path into
blocks of `o(n)` steps but length tending to infinity.  In a block with
average slope `v`, Stirling's formula gives the entropy
`h((1+v)/2)`.  On blocks with height at least `epsilon n`, (9) replaces the
discrete log weights uniformly by `log w_s`.  On the remaining blocks,
(10) bounds the total discrepancy by
`O(epsilon |log epsilon|)n+o(n)` for every path capable of contributing at
the exponential maximum.  A path spending a positive proportion of its
steps at microscopic height has `-Theta(n log n)` normalized weight and is
negligible.  First let `n` tend to infinity and then let `epsilon` tend to
zero.  This proves the upper bound.  Polygonal approximations with rational
block slopes, together with microscopic initial and final bridges, give the
matching lower bound.  Compactness of the 1-Lipschitz path space completes
the Laplace argument.

The same proof with paths restricted to a closed or open profile set gives
the corresponding profile large-deviation bounds.  In particular, a
unique maximizer implies exponential concentration of the weighted path
around it.

## 3. Solving the variational problem

On a positive arch, write the integrand in (11) as `L(y,v)`.  Its Beltrami
constant is

```text
L-v partial_v L=log(2 sqrt(w_s(y)/(1-v^2)))=log lambda.  (13)
```

Consequently the ascending and descending slopes satisfy

```text
v=+-sqrt(1-4w_s(y)/lambda^2).                       (14)
```

At the peak `Y`, equation (14) gives

```text
exp(sY/2)=1+s lambda/2.
```

Put `a=s lambda/2` and make the substitution

```text
x=(exp(sy/2)-1)/a.
```

The ascending half has duration one precisely when

```text
1=lambda integral_0^1 dx/((1+ax)sqrt(1-x^2))
  =lambda J(a).                                     (15)
```

Together with `a=s lambda/2`, this is exactly (3)--(4).  Moreover,

```text
d/da [2aJ(a)]
 =2 integral_0^(pi/2) dtheta/(1+a sin(theta))^2>0.  (16)
```

As `a` goes from `-1` to infinity, `2aJ(a)` goes from `-infinity` to
`infinity`.  Thus (15) selects a unique arch for every real `s`.

It remains to exclude a union of several arches.  Let `V(r)` be the
optimized action of one arch of duration two at tilt `r`.  By scaling, the
optimized action of an arch of duration `2ell` at tilt `s` is

```text
F_s(ell)=ell V(sell)+2ell log ell.                  (17)
```

The envelope theorem and the fact that a complete excursion has total
down-step density one give

```text
d/dell [F_s(ell)/ell]
 =[2+rV'(r)]/ell,

2+rV'(r)
 =integral_0^2 (1-y')/2
    [r y/(1-exp(-ry/2))]du >0,       r=sell.        (18)
```

The bracket is interpreted by continuity at `r=0`.  Hence
`F_s(ell)/ell` is strictly increasing.  Since the half-durations of all
arches sum to one, merging any two strictly increases the action.  The
global maximizer is therefore the unique single arch found above.  This
also justifies the regularity used in (13): any maximizer exists by the
truncation argument, cannot have an interior zero by (17)--(18), and the
entropy derivative keeps its slope strictly between `-1` and `1` away from
the two endpoints.

For reference, the tilted ascending profile can be written implicitly as

```text
u=lambda integral_0^x dt/((1+at)sqrt(1-t^2)),
y=(2/s)log(1+ax),                 0<=x<=1.           (19)
```

At `s=0`, (14)--(15) give `lambda=2/pi` and the sine arch (6).

## 4. The action and the explicit free energy

Let

```text
ell(x)=log((1+sqrt(1-x^2))/(1-sqrt(1-x^2))),
Q(a)=integral_0^1 ell(x)/(1+ax) dx.
```

Integrating the momentum around the ascending and descending branches in
(14) gives the maximized action

```text
V(s)=2log lambda-lambda Q(a).                        (20)
```

Since `Q(0)=pi`,

```text
V(0)=2log(2/pi)-2.
```

Equation (12) and division by the value at `q=1` now prove (2) with
`K(s)=V(s)-V(0)`.  Differentiating (20), using (15), and integrating from
zero gives the more economical identity

```text
d/ds [sK(s)/2]=log(lambda(s)/lambda(0)),             (21)
```

which is (4).

Expanding

```text
J(a)=sum_(j>=0)(-a)^j integral_0^(pi/2)sin(theta)^j dtheta
```

near zero, reverting `s=2aJ(a)`, and substituting in (4) gives

```text
K(s)= 2/pi^2 s
 +(-1/(3pi^2)+4/pi^4)s^2
 +(-4/(3pi^4)+40/(3pi^6))s^3
 +(-20/(3pi^6)+1/(10pi^4)+56/pi^8)s^4
 +O(s^5).                                           (22)
```

Thus `K'(0),K''(0),K'''(0),K''''(0)` are exactly the four leading
cumulant constants proved independently in Claims 16--18.  This agreement
is both a check on the variational normalization and an explanation of why
the two distinct finite-rank distributions share those constants.

## 5. Large deviations and rare conditioning

The map `a->s` is a real-analytic increasing bijection by (16), so `K` is
differentiable on all of `R`.  Both scaled random variables are supported
in a common compact interval tending to `[0,1/2]`.  The
Gartner--Ellis theorem applied to (2) therefore gives, for every Borel set
`A`,

```text
-inf_(x in interior(A)) I_bulk(x)
 <=liminf (1/n)log P(X_n/n^2 in A)
 <=limsup (1/n)log P(X_n/n^2 in A)
 <=-inf_(x in closure(A)) I_bulk(x),                (23)
```

and the identical statement with `Y_n`.  The rate function is (5), is good,
and has its unique zero at

```text
x=K'(0)=2/pi^2.                                     (24)
```

Relative to the total number `binom(n+1,2)` of interval modules, this is
Claim 18's density `4/pi^2`.

Claim 3 identifies `Y_n` in distribution with `X_n` conditioned on the
event-free locus, while Claim 18 gives

```text
P(event-free)~pi/(2n).
```

Equations (2) and (23) prove that this particular subexponentially rare
conditioning preserves the entire speed-`n` bulk rate function.  That
conclusion is special to the common continuum path weights (7)--(9); it
does not follow from the conditioning probability alone.

## 6. Computational check

The deterministic verifier

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/bulk_variational_free_energy.py
```

computes both finite weighted-path partition functions at
`s=-1,-1/2,1/2,1` and ranks `40,80,160`.  Every row approaches (20), with
errors approximately halving when rank doubles.  It independently evaluates
(20) and (4); their maximum discrepancy on the grid is
`3.1*10^(-16)`.  The exact scope, values, environment, and conventions are
stored in

- `data/type-a-pretorsion-combinatorics/bulk_variational_free_energy_v1.json`,
- `results/type-a-pretorsion-combinatorics/bulk_variational_free_energy_v1.md`.

This bounded floating check is a normalization audit, not the evidence for
the all-rank limit.

## Canonical implications

- Add the common scaled free energy and large-deviation principle as Claim
  19.
- Upgrade the RANK opportunity: macroscopic bulk shape is now controlled;
  the next genuinely open scale is the second-order saddle expansion needed
  for a paired central or local limit theorem.
- Retain Claim 18 because its exact finite-rank moment formulas and certified
  first four cumulant asymptotics are not consequences of real-axis
  large-deviation convergence alone.
