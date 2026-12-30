# Factorial crystallization of the roots at nonpositive integers

Date: 2026-08-12T12:05:35+09:00
Agent: codex
Type: proof and numerical-structure theorem
Strand: EAP-ROOT

## Summary

Put

```text
Q_n(x)=D_(n+1)(1,x-1,1),
N=n+1.
```

Claim 36 proves that `Q_n` has `n` simple negative roots.  Order their
magnitudes increasingly:

```text
0<rho_(n,0)<rho_(n,1)<...<rho_(n,n-1),
Q_n(-rho_(n,j))=0.                                    (1)
```

For every fixed `j>=0`,

```text
rho_(n,j)=j+delta_(n,j),
delta_(n,j)>0,
delta_(n,j)->0.                                       (2)
```

Thus the fixed roots nearest zero crystallize at

```text
0,-1,-2,-3,...                                        (3)
```

from the left.  Their displacement has the sharp asymptotic

```text
delta_(n,j)
 ~pi^(2N-j)|Q_n(-j)|/[4 j! Gamma(2N-j+1)].            (4)
```

Claim 28 makes the numerator in (4) explicit.  In particular, put

```text
B_j=floor((j+2)^2/4).
```

Then

```text
delta_(n,j)/delta_(n-1,j)
 ~pi^2 B_j/(4n^2).                                    (5)
```

The convergence in (2) is therefore factorial, not merely exponential.
It also gives ordinary consecutive-rank interlacing in every fixed window
from the right: for every fixed `R`, all sufficiently large `n` satisfy

```text
rho_(n,j)<rho_(n-1,j)<rho_(n,j+1)
       for 0<=j<=R.                                   (6)
```

Together, Claims 37 and the present theorem prove ordinary interlacing in
every fixed window at both ends of the root set.  The remaining issue is
uniform control when the root index and rank grow together.

The theorem for `Q_n` is `proved/agent`.  For
`F_n(y)=Q_n(y+1)`, it describes roots crystallizing at
`-1,-2,-3,...`; the pretorsion interpretation of `F_n` remains conditional
on Claim 1.

## 1. Compact gamma limit

The load-bearing analytic statement is the following extension of Claim
32's local mod-Poisson asymptotic:

```text
G_n(x):=pi^(2N+x)Q_n(x)/[4 Gamma(2N+x+1)]
        ->1/Gamma(x)                                  (7)
```

locally uniformly for `x` in the complex plane.  More precisely, on every
fixed compact set `K`,

```text
G_n(x)=1/Gamma(x)+O_K(1/N).                           (8)
```

Claim 26 proved (8) in the parameter window needed for event mod-Poisson
convergence.  The same continuous-dual-Hahn contour argument extends it to
an arbitrary fixed compact set, as follows.

Write `y=x-1` in Claim 26's shifted continuous-dual-Hahn parameters.  On a
parameter region avoiding pole crossings, the large-`u` part of the contour
has the uniform Stirling expansion used there.  Its saddle at `u` of order
`N` gives

```text
Q_n(x)
 =4 Gamma(2N+x+1)/[Gamma(x)pi^(2N+x)]
  +O_K(Gamma(2N+Re(x)+1)/(N pi^(2N+Re(x))))           (9)
```

after the harmless compact-dependent rescaling needed when `x` is complex.

Crossing a pole of one of the continuous-dual-Hahn gamma factors adds only
finitely many residue terms on a fixed compact parameter set.  Each residue
is a meromorphic coefficient times the `N`th power of a shifted atom whose
modulus is bounded on that compact set.  It is therefore `O_K(C_K^N)`.
After the normalization in (7), this is smaller than every inverse power of
`N`.  There are only finitely many crossing loci on `K`.

Finally, both `G_n(x)` and `1/Gamma(x)` are entire in `x` once `N` is large
relative to `K`; possible singularities in the contour decomposition are
removable in their sum.  Apply the maximum-modulus principle on small fixed
circles around the finitely many crossing parameters.  The uniform estimate
from their boundaries fills the omitted disks and proves (8) on all of `K`.
This is the same atom-versus-factorial separation used in Claim 26, now
iterated across finitely many crossings.

Notice what (7) says at a nonpositive integer.  The factorial saddle term
vanishes because `1/Gamma(x)` does, and Claim 28's exponentially sized
negative-integral value is precisely a subdominant atom contribution.

## 2. Integer crystallization

The reciprocal gamma function has simple zeros at `0,-1,-2,...`, with

```text
(1/Gamma)'(-j)=(-1)^j j!.                             (10)
```

By local uniform convergence in (7), Hurwitz's theorem, or equivalently
Rouche's theorem on a small circle, gives one zero of `G_n`, counted with
multiplicity, near every fixed `-j`.  The normalizing factor in (7) is
nonzero there, so this is a zero of `Q_n`.  Claim 36 makes it simple and real.
Taking disjoint circles for `0<=j<=R`, and then letting their radii shrink,
proves

```text
rho_(n,j)->j                                          (11)
```

with the indexing in (1).

Claim 28 gives the eventual sign

```text
sign Q_n(-j)=(-1)^j.                                  (12)
```

The normalizing factor in (7) is positive on the real line near `-j`, and
(10) has the same sign as (12).  Therefore the nearby zero lies to the left
of `-j`, proving the positivity assertion in (2).

## 3. Sharp displacement

Differentiate (7).  Local uniform convergence and Cauchy's formula give

```text
G'_n(-j)->(-1)^j j!.                                  (13)
```

The second derivatives are uniformly bounded in a fixed disk around `-j`.
Taylor expansion at `-j`, together with the simple nearby zero, gives

```text
-delta_(n,j)
 =-G_n(-j)/G'_n(-j)(1+o(1)).                         (14)
```

Using (12)--(13) and the definition (7), equation (14) becomes exactly (4).

For a more explicit parity split, Claim 28 says

```text
Q_n(-(2h-2))
 =F_n(-(2h-1))
 ~binom(2h-2,h-1)h^(2n+2)             (h>=2),        (15)

Q_n(-(2h-1))
 =F_n(-2h)
 ~-binom(2h-1,h-1)n[h(h+1)]^n         (h>=1),        (16)
```

while `Q_n(0)=F_n(-1)=1` is the `h=1` instance adjoining (15).
Thus the exponential base in the numerator of (4) is

```text
B_(2h-2)=h^2,
B_(2h-1)=h(h+1),
B_j=floor((j+2)^2/4).                                (17)
```

The ratio of the gamma factors in two consecutive ranks is

```text
pi^2 Gamma(2N-j-1)/Gamma(2N-j+1)
 =pi^2/[(2N-j)(2N-j-1)].                             (18)
```

Equations (15)--(18), including the harmless factor `n/(n-1)` in the odd
case, prove (5).

## 4. Right-edge rank interlacing

Equation (5) implies

```text
delta_(n,j)<delta_(n-1,j)                             (19)
```

for every fixed `j` and all sufficiently large `n`.  Hence

```text
rho_(n,j)<rho_(n-1,j).
```

On the other hand, (2) gives

```text
rho_(n-1,j)->j,
rho_(n,j+1)->j+1,
```

so `rho_(n-1,j)<rho_(n,j+1)` eventually.  Taking the maximum of the finitely
many thresholds for `0<=j<=R` proves (6).  In terms of the actual negative
roots, this is

```text
-rho_(n,j+1)<-rho_(n-1,j)<-rho_(n,j),
```

the ordinary interlacing order at the right edge.

## 5. Interpretation

The two edges of the same root set have radically different scales.
Claim 37 shows that the fixed roots at the far left escape exponentially,
with bases `2,3/2,4/3,...`.  The present theorem shows that the fixed roots at
the right do not escape at all: they crystallize at the gamma zeros, with
factorial displacements controlled by the quadratic negative-fugacity
spectrum `B_j`.

This also explains two earlier numerical observations simultaneously:

- Claim 32's gamma residue was not only a probability correction; its zeros
  are the limiting right-edge roots.
- Claim 28's exponentially small signed evaluations measure the tiny
  displacement away from those limiting gamma zeros.

## Canonical implications

- Add the compact gamma limit (7)--(8).
- Add integer crystallization and the sharp displacement formula (2)--(5).
- Record ordinary consecutive-rank interlacing in every fixed right-edge
  window, complementing Claim 37's fixed left-edge theorem.
