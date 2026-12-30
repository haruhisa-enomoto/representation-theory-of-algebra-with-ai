# The unique partial-theta zero transition

Date: 2026-08-12T14:30:01+09:00
Agent: codex
Type: proof and complete zero-pattern theorem
Strand: EAP-ROOT

## Summary

Claim 48 proves that the square-root extreme-root crossover is governed by

```text
Psi_kappa(x)
 =sum_(m>=0)(m+1)e^(-2pi^2 kappa m(m+1))
   cos[(2m+1)pi x].                                  (1)
```

It also proves a change in its zero pattern but leaves uniqueness open.  The
profile is a one-dimensional heat flow, so Sturm's zero-number theorem closes
that gap completely.

There is a unique `kappa_c>0` such that:

```text
0<kappa<kappa_c:
  Psi_kappa has exactly one zero in (0,1/2);

kappa=kappa_c:
  x=1/2 is a zero of exact multiplicity three;

kappa>kappa_c:
  Psi_kappa has no zero in (0,1/2).                  (2)
```

Equivalently, `kappa_c` is the unique positive solution of

```text
sum_(m>=0)(-1)^m(m+1)(m+1/2)
 e^(-2pi^2 kappa m(m+1))=0.                          (3)
```

The corresponding root pattern on the whole real line follows from Claim
48's evenness and anti-periodicity.  Below `kappa_c`, every unit period has
the universal half-integer zero plus two translated/reflected secondary
zeros; above it, the half-integer zero is the only one.  At the transition,
the three coalesce.

The exact theorem (2)--(3) is `proved/agent`.  A high-precision foreground
evaluation gives the orientation value

```text
kappa_c approximately 0.0432357693734646,             (4)
```

with the left side of (3) having opposite signs at `0.0432357` and
`0.0432358`.  This decimal is a numerical locator, not proof of uniqueness.
The pretorsion-event interpretation remains conditional on Claim 1.

## 1. Heat equation

Put

```text
tau=2pi^2 kappa,
t=pi x,

U(tau,t)=sum_(m>=0)(m+1)e^(-tau m(m+1))cos[(2m+1)t]. (5)
```

For every `tau>0`, the series and all its derivatives converge locally
uniformly.  Since

```text
(2m+1)^2=4m(m+1)+1,
```

termwise differentiation gives

```text
partial_tau U=(partial_tt U+U)/4.                    (6)
```

On the half interval `0<=t<=pi/2`,

```text
partial_t U(tau,0)=0,
U(tau,pi/2)=0.                                       (7)
```

The harmless gauge transform

```text
V(tau,t)=e^(-tau/4)U(tau,t)
```

satisfies the ordinary heat equation

```text
partial_tau V=partial_tt V/4                         (8)
```

with the same zeros and separated Neumann--Dirichlet boundary conditions.
Equivalently, reflect evenly across zero and oddly across `pi/2`; this gives
an analytic heat solution on a circle and avoids any boundary version of the
zero theorem.

## 2. The small-time Dawson boundary layer

The initial series at `tau=0` is distributional.  Its interior Gaussian sum
is Claim 48's limit

```text
U(tau,t)->-cos t/[4sin^2t]                            (9)
```

locally uniformly on `0<t<pi/2`.  It is strictly negative.  At the Neumann
boundary, however,

```text
U(tau,0)~1/(2tau)>0.                                 (10)
```

The connecting scale is `t=sqrt(tau)z`.  Euler--Maclaurin summation in (5)
gives, locally uniformly for `z>=0`,

```text
tau U(tau,sqrt(tau)z)->H(z),                         (11)

H(z)=integral_0^infinity r e^(-r^2)cos(2zr)dr
    =1/2-zD(z),                                      (12)
```

where

```text
D(z)=e^(-z^2)integral_0^z e^(r^2)dr
```

is Dawson's integral.  It satisfies

```text
D'(z)=1-2zD(z)=2H(z).                                (13)
```

The function `H` has exactly one positive zero.  Indeed, `H(0)=1/2`, while

```text
H(z)=-1/(4z^2)+O(z^(-4))
```

as `z->infinity`.  At any zero, equation (13) gives `D'=0`, and direct
differentiation of (12) gives

```text
H'(z)=-D(z)<0.                                       (14)
```

Thus every zero crosses from positive to negative, so there can be only one.

The boundary and outer expansions match because both (9), with
`t=sqrt(tau)z`, and (12) have leading term `-1/(4z^2)`.  Their differentiated
Euler--Maclaurin remainders are uniform in an overlap
`1<<z<<tau^(-1/2)`.  Hence, for all sufficiently small positive `tau`, (5)
has exactly one zero in `(0,pi/2)`, and it is simple.

## 3. Large time

As `tau->infinity`, the `m=0` term dominates:

```text
U(tau,t)=cos t+O(e^(-2tau))                          (15)
```

in `C^1[0,pi/2]`.  Therefore `U` is strictly positive in the open half
interval and has negative derivative at the Dirichlet endpoint for all
sufficiently large `tau`.  There is then no interior zero.

## 4. Sturm monotonicity and uniqueness

For a nonzero one-dimensional heat solution, the number of spatial sign
changes is finite at every positive time and is nonincreasing in time; it
drops strictly whenever a multiple zero occurs.  Apply this Sturm zero-number
theorem to the reflected solution from Section 1, or equivalently to (8) with
the separated boundary conditions (7).

Sections 2--3 show that the number of interior zeros on `(0,pi/2)` starts at
one and eventually becomes zero.  It can never increase, so it must have the
form

```text
one       for 0<tau<tau_c,
zero      for tau>tau_c                              (16)
```

for one finite positive transition time `tau_c`.  The interior zero cannot
vanish at `t=0`, since (10) and the maximum principle keep the Neumann value
positive.  It therefore reaches the fixed zero `t=pi/2`.

The reflection symmetry is

```text
U(tau,pi/2+h)=-U(tau,pi/2-h),                        (17)
```

so the endpoint zero always has odd multiplicity.  Before `tau_c`, the
reflected solution has two simple zeros approaching the endpoint, one from
each side; after `tau_c`, both are absent.  The zero-number drop is exactly
two.  Therefore at `tau_c` the endpoint zero has exact multiplicity three.
In particular,

```text
partial_t U(tau_c,pi/2)=0,                           (18)
```

and no other positive time can satisfy (18), because another multiple zero
would force a second strict zero-number drop.  Differentiating (5) at the
endpoint turns (18) into (3), with `tau_c=2pi^2 kappa_c`.  This proves the
existence and uniqueness of `kappa_c` and all assertions in (2).

## 5. Whole-line zero pattern

Claim 48 proves

```text
Psi_kappa(-x)=Psi_kappa(x),
Psi_kappa(x+1)=-Psi_kappa(x).                        (19)
```

For `kappa<kappa_c`, let `z(kappa)` be the unique zero in `(0,1/2)`.
Reflection and anti-periodicity give, in every interval of length one, the
three zero classes

```text
z(kappa),             1/2,             1-z(kappa)    (20)
```

modulo integers.  At `kappa_c`, `z(kappa)` tends to `1/2` and the three
classes merge into the triple half-integer zero.  Above `kappa_c`, only the
simple half-integer class remains.  This proves the stated global pattern.

## Canonical implications

- Strengthen Claim 48's existence result to the unique critical parameter
  (2)--(3).
- Add the complete real zero pattern and triple coalescence.
- Replace O8's partial-theta zero-count problem by the translation from these
  zero classes to individual square-root-index root quantiles.
