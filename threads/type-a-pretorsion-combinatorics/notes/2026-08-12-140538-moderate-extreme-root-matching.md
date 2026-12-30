# Moderate-extreme roots and overlap with the exponential staircase

Date: 2026-08-12T14:05:38+09:00
Agent: codex
Type: proof and scale-matching theorem
Strand: EAP-ROOT

## Summary

Claim 46 gives a logarithmically heavy tail for the limiting linearly scaled
root law, while Claim 37 gives every fixed far-left root an exponential
scale.  These descriptions overlap in a genuine growing-index regime.

Order the root magnitudes of `Q_n` decreasingly:

```text
lambda_(n,1)>lambda_(n,2)>...>lambda_(n,n)>0.
```

If `j=j_n` satisfies

```text
n^(2/3)=o(j),             j=o(n),                    (1)
```

then

```text
lambda_(n,j)~j exp(n/j).                             (2)
```

This is exactly the common asymptotic form of the two formerly disjoint
descriptions.  Claim 37's fixed-index formula is

```text
lambda_(n,j)
 ~[(j+1)^2/j](1+1/j)^n.                              (3)
```

In the overlap range (1), its right side satisfies

```text
[(j+1)^2/j](1+1/j)^n
 ~j exp(n/j).                                        (4)
```

Thus the logarithmic tail of Claim 46 does not merely resemble the bases
`2,3/2,4/3,...` from Claim 37: both mechanisms meet on the same root scale.
Equation (2) is `proved/agent`; equation (4) is an elementary asymptotic
comparison, not an assertion that Claim 37's fixed-`j` error estimate was
already uniform in growing `j`.  The pretorsion-event interpretation remains
conditional on Claim 1.

## 1. Large-saddle parameter

Use Claim 46's off-axis parameter `u`.  Its saddle equations give

```text
tan y=(pi+y)tanh u/u,
alpha(u)=2sinh u cos y/u.                             (5)
```

As `u->infinity`, Claim 46 proves

```text
y=pi/u+pi/u^2+O(u^(-3)),
alpha(u)=e^u/u[1+O(u^(-2))].                         (6)
```

Write

```text
q(u)=1-R(alpha(u)),                                  (7)
```

where `R` is the limiting root distribution.  The proof of Claim 46 can be
continued by two algebraic orders.  Since

```text
R(alpha)=alpha R'(alpha)+2eta/pi,
```

and the exponentially small difference between `eta` and `(pi-y)/2` becomes
algebraic after multiplication by `alpha`, substitution of (6) gives

```text
q(u)=1/u-pi^2/(3u^3)+O(u^(-4)).                      (8)
```

Only `q(u)=1/u+O(u^(-3))` is needed for (2); the displayed correction records
the exact cancellation of the apparent `u^(-2)` term.

## 2. Uniform phase count in a growing tail

Claim 46 states its two-saddle expansion on fixed compact alpha-intervals.
For the moderate tail, let

```text
1<<u=o(n^(1/3)).                                     (9)
```

The same proof is uniform in this range:

- the first-mode Hessian stays bounded away from zero and infinity;
- Stirling's expansion improves because the gamma arguments have size
  `asymp n e^u/u`;
- the real-action gap between Fourier modes one and two is `Theta(1/u^2)`:
  indeed Claim 46's envelope derivative is
  `-pi alpha sin y_q/(cosh u_q-cos y_q)`, while
  `y_q~(2q-1)pi/u`; hence their rank-`n` ratio is
  `exp[-Theta(n/u^2)]`;
- the phase correction from the exact prefactor and Gaussian Hessian is
  `O(u)`;
- the distance of the corrected phase increment from `pi` is positive, since
  its leading size is `asymp e^(-u)/u`, while the increment of the correction
  is smaller by a factor `O(u^2/n)`.

The phase-zero argument of Claim 46 therefore remains valid and gives the
uniform tail count

```text
#{r:lambda_(n,r)>n alpha(u)}
 =n q(u)+O(u+1)                                     (10)

 =n/u+O(n/u^3+u).                                   (11)
```

The implicit constant is uniform under (9).  The `O(u)` term is the bounded-
phase-count error together with the growing saddle-prefactor phase.  This is
the term that determines the lower threshold `j>>n^(2/3)` in (1).

## 3. Quantile inversion

Let `j` satisfy (1) and put

```text
u_0=n/j.                                             (12)
```

Then `u_0->infinity` and `u_0=o(n^(1/3))`, so (11) applies.  At `u=u_0`, its
right side is

```text
j+O(j^3/n^2+n/j).                                   (13)
```

The derivative of the leading tail count `n/u` has magnitude

```text
n/u_0^2=j^2/n.                                       (14)
```

Consequently the displacement in `u` needed to absorb the error in (13) is

```text
O(j/n+n^2/j^3)=o(1)                                 (15)
```

by (1).  Monotonicity of the root count and of `alpha(u)` now locates the
`j`th largest root at

```text
u=n/j+o(1).                                          (16)
```

Finally, equations (6) and (16) give

```text
lambda_(n,j)
 =n alpha(n/j+o(1))
 =j exp(n/j)[1+o(1)],                               (17)
```

which proves (2).

## 4. Match with the fixed-index staircase

The expression in Claim 37 satisfies

```text
[(j+1)^2/j](1+1/j)^n

 =j exp[n/j-n/(2j^2)+O(n/j^3)+O(1/j)].              (18)
```

Under (1), `n/j^2->0`, so (18) is asymptotic to `j exp(n/j)`.  This proves
(4).  The overlap is nonempty and broad: for example every power law
`j=n^beta` with `2/3<beta<1` lies in it.

The restriction `j>>n^(2/3)` comes from demanding multiplicative, rather than
only logarithmic, root asymptotics in the presence of the `O(u)` saddle-phase
correction.  Sharpening that correction, or deriving a separate uniform
coefficient argument, may lower the boundary toward `sqrt(n)`.

## Canonical implications

- Add the moderate-extreme quantile law (2).
- Record the genuine overlap (4) between Claims 37 and 46.
- Replace O8's leading extreme/bulk matching question by the sharper crossover
  below index `n^(2/3)` and orientation stability.
