# A factor-three transition in the logarithmic extreme-root density

Date: 2026-08-12T14:36:48+09:00
Agent: codex
Type: proof and spectral-limit theorem
Strand: EAP-ROOT

## Summary

Claims 48--49 solve the partial-theta zero pattern on the square-root saddle
scale.  Those zeros are actual root crossings.  Their change from three
classes to one becomes a discontinuous density transition for exponentially
large roots.

Order the root magnitudes of `Q_n` arbitrarily and define the locally finite
measure on `(0,infinity)`

```text
nu_n=1/sqrt(n) sum_(j=1)^n
 delta_(log(lambda_(n,j))/sqrt(n)).                  (1)
```

Put

```text
t_c=sqrt(kappa_c),
y_c=1/t_c,                                           (2)
```

where `kappa_c` is Claim 49's unique partial-theta transition.  Then

```text
nu_n ->nu                                             (3)
```

vaguely on `(0,infinity)`, where `nu` is absolutely continuous with density

```text
dnu/dy
 =1/y^2,                 0<y<y_c,
 =3/y^2,                 y>y_c.                      (4)
```

There is no atom at `y_c`.  Numerically,

```text
t_c approximately 0.207932126843027,
y_c approximately 4.80926163350854.                  (5)
```

Equivalently, for every `0<a<b<infinity` whose endpoints avoid `y_c`,

```text
1/sqrt(n) #{j:
 a<log(lambda_(n,j))/sqrt(n)<b}

 ->integral_a^b rho(y)dy,                            (6)
```

with `rho` given by (4).  Thus crossing `y_c` toward larger exponential root
scales triples the local spectral density.  The change is not probabilistic:
it is the deterministic birth of the two secondary zero classes in Claim 49.

Equations (1)--(6) are `proved/agent`.  They deliberately assert vague rather
than probability convergence: the measure has infinite mass near `y=0`,
where Claim 46's linear-scale law takes over, while fixed-index roots escape
to `y=infinity`.  The pretorsion-event interpretation remains conditional on
Claim 1.

## 1. The square-root saddle coordinate

Let `u` be Claim 46's real off-axis coordinate and put

```text
x=n/u,
kappa=x^2/n.                                         (7)
```

The corresponding negative-integral magnitude is

```text
s=n alpha(u),
alpha(u)=2sinh u cos y(u)/u,                         (8)
```

where `y(u)` satisfies Claim 46's saddle equation.  Uniformly when

```text
x/sqrt(n)
```

stays in a compact positive interval, `u=sqrt(n)/t` with
`t=x/sqrt(n)`, and Claim 46's large-`u` expansion gives

```text
log s/sqrt(n)=1/t+o(1).                              (9)
```

The factors `x`, `n`, and the `O(u^(-2))` correction in `alpha(u)` contribute
only `o(sqrt(n))` to the logarithm.

As the integer `s` decreases, `u` decreases and `x` increases.  The mesh in
the `x` coordinate tends to zero uniformly on every compact positive
`t`-interval, since differentiating (8) gives

```text
Delta x=O(x^2/(ns))=o(n^(-N))                        (10)
```

there for every fixed `N`: the magnitude `s` itself is exponential in
`sqrt(n)`.

## 2. Profile zeros are polynomial roots

Claim 48 gives, after a positive normalization,

```text
(-1)^(n+1)F_n(-s)
 =Psi_(x^2/n)(x)+o(1)                                (11)
```

uniformly when `t=x/sqrt(n)` lies in a compact subset of `(0,infinity)`.
The expansion is `C^1` in the local phase variable away from Claim 49's one
triple point.

If the right side crosses a simple zero as `s` changes through consecutive
integers, the two raw endpoint values of `F_n` have opposite signs.  Hence
there is a root of `F_n` in that unit interval.  Claim 36 says all roots are
real and mutually separated by at least one, so there is exactly one.  If an
integer sample is exactly zero, the root lies on the endpoint and is counted
once.  Conversely, away from a profile zero, uniformity in (11) fixes the raw
sign and excludes a root crossing.  Therefore roots in a compact positive
`t`-window are in one-to-one correspondence, up to `o(sqrt(n))` boundary and
critical errors, with zeros of the slowly varying profile

```text
x ->Psi_(x^2/n)(x).                                  (12)
```

The single phase cell containing the exact triple coalescence contributes only
`O(1)` roots.  A wider shrinking neighborhood contains `o(sqrt(n))` cells, so
the critical region creates no atom after division by `sqrt(n)`.

## 3. Adiabatic zero count

On one unit interval in `x`, the parameter

```text
kappa=x^2/n
```

changes by `O(n^(-1/2))` in a fixed positive `t`-window.  Claim 49 gives the
complete frozen zero count:

```text
zeta(t)=3,             0<t<t_c,
zeta(t)=1,             t>t_c.                        (13)
```

All these zeros are simple away from `t_c`; the implicit function theorem
tracks them under the adiabatic parameter change.  Partitioning a fixed
interval `[r_1sqrt(n),r_2sqrt(n)]` into unit cells and discarding an
`o(sqrt(n))` neighborhood of `t_c sqrt(n)` therefore gives

```text
1/sqrt(n) #{roots crossed for r_1<t<r_2}
 ->integral_(r_1)^(r_2)zeta(t)dt.                    (14)
```

The discarded neighborhood may first have width `epsilon sqrt(n)` and then
`epsilon` may decrease to zero; Claim 49 bounds the frozen number of zero
classes by three on both sides, so its normalized contribution vanishes.

## 4. Change from phase scale to logarithmic scale

By (9),

```text
y=log(lambda)/sqrt(n)=1/t+o(1).                      (15)
```

The change of variables has

```text
|dt/dy|=1/y^2.                                       (16)
```

Since `t<t_c` is equivalent to `y>y_c`, equations (13)--(16) turn (14) into

```text
rho(y)=zeta(1/y)/y^2,
```

which is exactly (4).  Approximation of compactly supported continuous test
functions by step functions proves vague convergence (3).  A single triple
zero at `y_c` carries mass `O(n^(-1/2))`, proving that the limit has no atom
there.

## 5. Interpretation and remaining scales

For `y>y_c`, the cumulative limiting mass in a bounded logarithmic window is
three times what a single phase branch would produce.  These three branches
are Claim 49's secondary--universal--secondary zero classes.  Below `y_c`,
only the universal class survives.

The theorem does not assign a global integer label to each branch, nor does
it describe the noncompact endpoints `y=0,infinity`.  Near zero, infinitely
many roots on the `sqrt(n)` normalization condense into Claim 46's linear
law.  Near infinity, a smaller-index modular regime must eventually connect
the three branches to Claim 37's fixed-index exponential staircase.  These
are distinct questions from the proved local density transition.

## Canonical implications

- Add the vague logarithmic root measure (1)--(4).
- Interpret Claim 49's zero transition as an exact factor-three density jump.
- Replace O8's generic square-root-index translation problem by branch
  labeling and the smaller-index modular endpoint.
