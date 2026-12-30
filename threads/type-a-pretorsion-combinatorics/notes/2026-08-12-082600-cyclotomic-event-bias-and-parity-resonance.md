# Cyclotomic event bias and parity resonance

Date: 2026-08-12T08:26:00+09:00
Agent: codex
Type: proof, asymptotic numerical theorem, literature boundary, and computation
Strand: EVENT

## Summary

Let `E_n` be Claim 26's event statistic on a uniformly random pretorsion
theory of `kA_n`, and write

```text
F_n(y)=D_(n+1)(1,y,1),
P_n=F_n(1)=#PT(kA_n),
A_n=2(n+1)/pi.
```

For a fixed modulus `d>=2`, put

```text
p_(n,d)(r)=Pr(E_n congruent r mod d),   0<=r<d.
```

Parity is exceptional.  Claim 27's identity `F_n(-1)=1` gives the exact
all-rank formula

```text
p_(n,2)(0)=1/2+1/(2P_n),
p_(n,2)(1)=1/2-1/(2P_n).                         (1)
```

Thus the even and odd event fibers differ by exactly one pretorsion theory,
and their probability discrepancy is factorially small.

Every modulus `d>=3` behaves on a radically larger scale.  Put

```text
theta_d=2pi/d,                 zeta_d=exp(i theta_d),
alpha_d=1-cos(theta_d),        omega_d=sin(theta_d),
rho_d=1/|Gamma(1+zeta_d)|,
phi_d=arg(1/Gamma(1+zeta_d)).
```

Then, uniformly for `0<=r<d`,

```text
p_(n,d)(r)
 =1/d+(2rho_d/d)A_n^(-alpha_d)
      cos(omega_d log A_n+phi_d-r theta_d)
   +o_d(A_n^(-alpha_d)).                            (2)
```

Consequently the maximum residue discrepancy is

```text
max_r |p_(n,d)(r)-1/d|=Theta_d(n^(-alpha_d)).       (3)
```

Each individual residue bias changes sign infinitely often on a logarithmic
rank scale.  The characteristic multiplicative spacing between successive
half-periods is `exp(pi/omega_d)`.  Since
`alpha_d=1-cos(2pi/d)~2pi^2/d^2`, equidistribution becomes very slow for
large fixed `d`.

Equations (1)--(3) are `proved/agent`; their module interpretation inherits
Claim 1's conditionality.  This is a numerical phase transition at modulus
two: parity has a factorially small exact imbalance, whereas every higher
modulus has a polynomially small rotating bias.

## 1. Root-of-unity extension of the event transform

Claim 26 proved locally near the real interval `[0,1]` that

```text
F_n(y)/P_n
 =A_n^(y-1)/Gamma(1+y)*(1+O(1/n)).                 (4)
```

The same estimate holds at every point of the unit circle except `y=-1`,
uniformly on compact subsets avoiding that point.  Here is the continuation
argument needed beyond Claim 26's local statement.

Set `N=n+1` and use the continuous-dual-Hahn parameters

```text
a=(3-y)/2,   b=(y-1)/2,   c=(y+1)/2,
d=-(y-1)^2/4=-b^2.                                 (5)
```

The normalized moment integral has shifted spectral variable `u^2+b^2` and
gamma product

```text
Gamma(a+iu)Gamma(a-iu)
Gamma(b+iu)Gamma(b-iu)
Gamma(c+iu)Gamma(c-iu)
/[Gamma(2iu)Gamma(-2iu)].                           (6)
```

On the unit circle away from `-1`, one has

```text
-1<Re(b)<=0,    Re(a)>=1,   Re(c)>0.                (7)
```

Continuing the standard contour from positive `y`, the only pole family that
can cross is the `k=0` pole associated with `b`.  Its unshifted spectral
point is `-b^2`, hence its shifted point is exactly zero.  It contributes
zero to every positive moment.  This is the complex continuation of the
real parameter crossing already isolated in Claim 26.  No other residue is
crossed under (7), so the continued integral computes `F_n(y)` throughout
any compact arc avoiding `-1`.

Uniform Stirling expansion in (6) is valid on such an arc and gives

```text
4pi/Gamma(y) u^(y+1)exp(-pi u)(1+O(u^(-2))).       (8)
```

The bounded part of the contour is only exponential in `N`, hence negligible
beside the factorial saddle at `u asymp N`.  Moreover,

```text
(u^2+b^2)^N=u^(2N)(1+O(N/u^2))                    (9)
```

on that saddle scale.  Comparing (8)--(9) with the gamma integral yields,
uniformly on the compact arc,

```text
D_N(1,y,1)
 =4 Gamma(2N+y+2)/[Gamma(y+1)pi^(2N+y+1)]
   *(1+O(1/N)).                                    (10)
```

Dividing by the value at `y=1` proves (4) on the asserted domain.  At the
excluded point `y=-1`, Claim 27 instead gives the exact exceptional value
`F_n(-1)=1`.  Claim 28 explains this failure of (4): the reciprocal-gamma
factor vanishes at negative integers and the surviving moment is only
exponential rather than factorial.

For a fixed `d>=3`, (4) therefore gives, whenever `zeta_d^k!=-1`,

```text
E[zeta_d^(kE_n)]
 =A_n^(zeta_d^k-1)/Gamma(1+zeta_d^k)*(1+O_d(1/n)). (11)
```

If `d` is even and `k=d/2`, the left side is exactly `1/P_n`, which is
smaller than every fixed power of `1/n`.

## 2. Fourier inversion and the dominant pair

The roots-of-unity filter gives the exact identity

```text
p_(n,d)(r)
 =1/d sum_(k=0)^(d-1)
       zeta_d^(-kr) E[zeta_d^(kE_n)].               (12)
```

For `d=2`, substitute `E[(-1)^E_n]=F_n(-1)/P_n=1/P_n` into (12) to obtain
(1).

Now let `d>=3`.  Among the nontrivial `d`-th roots, the unique conjugate
pair with largest real part is `zeta_d,zeta_d^(-1)`.  Its contribution to
(12), using (11), is

```text
2/d Re[
 zeta_d^(-r) A_n^(zeta_d-1)/Gamma(1+zeta_d)]

 =(2rho_d/d)A_n^(-alpha_d)
   cos(omega_d log A_n+phi_d-r theta_d).            (13)
```

Every other nonexceptional root has strictly smaller real part, while the
possible root `-1` is factorially negligible.  Hence their total is
`o_d(A_n^(-alpha_d))`, proving (2).

For any phase, one of the `d` equally spaced cosine values in (13) has
absolute value bounded below by a positive constant depending only on `d`.
This proves (3).  Finally, the phase
`omega_d log A_n+phi_d-r theta_d` is unbounded and has consecutive increments
tending to zero.  It therefore approaches both cosine maxima and minima
along infinite subsequences, proving the sign-reversal assertion.

## 3. Exact and high-precision verification

The durable program

```text
experiments/type-a-pretorsion-combinatorics/event_mod_poisson.py
```

now partitions the exact coefficient row of `F_n(y)` into event residue
classes for every reported rank

```text
n=10,20,40,80,160,320
```

and every modulus `2<=d<=12`.  It checks the parity count difference exactly
as an integer.  For `d>=3`, it evaluates the dominant Fourier transform at
80-decimal precision and normalizes it as in (11):

```text
E[zeta_d^E_n] Gamma(1+zeta_d) A_n^(1-zeta_d).
```

At `n=320`, the absolute error from one ranges from
`0.00407` for `d=3` down to `0.00195` for `d=12`, consistently halving as
the rank doubles.  The exact parity probability imbalance at the same rank
is

```text
Pr(E_320 even)-Pr(E_320 odd)
 =1/P_320
 =3.3267236396007153211... * 10^(-1212).            (14)
```

The machine-readable data and human-readable summary are

```text
data/type-a-pretorsion-combinatorics/event_mod_poisson_v1.json,
results/type-a-pretorsion-combinatorics/event_mod_poisson_v1.md.
```

The computation checks the exact residue partition and the analytic
normalization in its stated scope; it is not the proof of the asymptotic
theorem.

## 4. Literature boundary

Kowalski--Nikeghbali's arXiv:0905.0318v2, source lines 278--305, gives the
standard definition of mod-Poisson convergence through characteristic
functions.  Fourier inversion at roots of unity is classical.  Neither fact
alone proves (2), because Claim 26 originally established the needed event
transform only near `y=1` (and separately near `y=0`), not at all nontrivial
roots of unity.  The load-bearing step here is the global continuation in
Section 1, together with Claim 27's exceptional exact value at `-1`.

Han--Zeng's event/interpolation polynomial paper gives the recurrence,
continued fraction, and combinatorial statistic, but a targeted local and
public search on 2026-08-12 found no residue-class distribution, logarithmic
oscillation, or modulus-two phase transition for this event statistic.  The
general harmonic-analysis literature on mod-Poisson approximation studies
stronger local and approximation questions, but no matching specialization
was found.  This is a scoped literature boundary, not an exhaustive novelty
claim.

## Canonical implications

- Add the exact parity law and the higher-modulus log-periodic bias as the
  next event-statistic claim.
- Record the contrast between factorial parity cancellation and polynomial
  higher-modulus discrepancy in the thread summary.
- Retain the root-of-unity computation at its exact/high-precision finite
  scope and the module interpretation conditional on Claim 1.
