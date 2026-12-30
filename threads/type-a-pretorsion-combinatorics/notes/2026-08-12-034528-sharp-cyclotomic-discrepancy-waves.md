Date: 2026-08-12T03:45:28+09:00
Agent: codex
Type: theory

# Sharp cyclotomic discrepancy waves

## Statement

For the linearly oriented algebra `A_n`, let

```text
H_n(q)=sum_((T,F) in PT(A_n)) q^|T intersect F|
```

and let `c_(n,r)^(d)` count the pairs for which `|T intersect F|` is
congruent to `r` modulo `d`.  Put `T_n=H_n(1)` and

```text
Delta_(n,r)^(d)=c_(n,r)^(d)-T_n/d.
```

Fix `d>=3`, put `zeta=exp(2 pi i/d)`, and define

```text
R_d = max_(1<=j<=d-1)
      (sin(pi j/d)/sin(pi/d))^2
    = csc^2(pi/d)                            if d is even,
      (cos(pi/(2d))/sin(pi/d))^2             if d is odd.       (1)
```

There is a nonzero constant `A_d in Q(zeta)` and a number
`sigma_d<R_d` such that, uniformly in `r`,

```text
Delta_(n,r)^(d)
 = (2/d) n R_d^n Re(zeta^(-r) A_d(-zeta^(-1))^n)
   +O_d(R_d^n+n sigma_d^n)                    if d is odd,       (2)

Delta_(n,r)^(d)
 = (2/d) R_d^n Re(zeta^(-r) A_d(-zeta^(-1))^n)
   +O_d(n sigma_d^n)                          if d is even.      (3)
```

Thus, along every congruence class of `n` modulo `2d`, the normalized
residue profile converges to a nonzero sampled cosine wave.  If

```text
D_n^(d)=max_r c_(n,r)^(d)-min_r c_(n,r)^(d),
```

then for `a in Z/(2d)` there is an explicit `kappa_(d,a)>0` such that

```text
D_n^(d)=kappa_(d,a)nR_d^n+O_d(R_d^n+n sigma_d^n)   (d odd),
D_n^(d)=kappa_(d,a) R_d^n+O_d(n sigma_d^n)         (d even),     (4)
```

whenever `n=a mod 2d`.  In particular,

```text
D_n^(d)=Theta_d(nR_d^n)   for odd d,
D_n^(d)=Theta_d(R_d^n)    for even d.                             (5)
```

This sharpens Claim 9's exponentially bounded error and reveals a parity
dichotomy: odd moduli acquire a linear factor because their largest
sine-square eigenvalue occurs twice, whereas even moduli have a unique
largest eigenvalue.

The representation-theoretic formulation retains Claim 1's conditionality.
The asymptotic statements are `proved/agent`.

## 1. An explicit transfer function

Retain Claim 9's upper-bidiagonal realization.  Its diagonal and
superdiagonal entries are

```text
lambda_k=[k]_zeta[d-k]_zeta,
b_k=zeta^(-k)[k+1]_zeta^2                         (1<=k<=d-2).
```

Writing `v=(1,...,1)^T`, the root evaluation is

```text
H_n(zeta)=e_1^T M^n v.
```

Solve `(I-tM)G=v` from the last coordinate upward.  With

```text
B_0=1,
B_s=product_(k=1)^s b_k,
```

one obtains the explicit rational function

```text
F_d(t)=sum_(n>=0)H_n(zeta)t^n
      =sum_(s=1)^(d-1)
         B_(s-1)t^(s-1)/product_(k=1)^s(1-lambda_k t).           (6)
```

This formula gives every pole residue as a finite q-product.  Let
`lambda_*=-zeta^(-1)R_d`.

- If `d` is odd, `lambda_*` occurs at the two central indices
  `(d-1)/2` and `(d+1)/2`.  Define

  ```text
  A_d=lim_(t->lambda_*^(-1))(1-lambda_*t)^2F_d(t).
  ```

- If `d` is even, `lambda_*` occurs only at `d/2`.  Define

  ```text
  A_d=lim_(t->lambda_*^(-1))(1-lambda_*t)F_d(t).
  ```

Claim 9 proves that the denominator in (6) is reduced.  Hence the indicated
highest pole is present and `A_d!=0`.

## 2. The dominant root

All characteristic roots of `H_n(zeta)` have common phase `-zeta^(-1)` and
absolute values

```text
(sin(pi j/d)/sin(pi/d))^2.
```

For even `d`, the maximum occurs uniquely at `j=d/2`; for odd `d`, it
occurs at the paired central indices.  Partial fractions in (6) therefore
give

```text
H_n(zeta)=A_d lambda_*^n+O_d(n tau_d^n)             (d even),
H_n(zeta)=A_d n lambda_*^n+O_d(R_d^n+n tau_d^n)     (d odd),      (7)
```

for some `tau_d<R_d`.

For a different Fourier character `zeta^s`, let `e` be its order.  Claim 9
shows that its spectral radius is

```text
max_j sin^2(pi j/e)/sin^2(pi s/d).
```

For `d>=4`, when `s` is neither `1` nor `d-1`, the denominator angle is at
least `2pi/d` after replacing `s` by its distance from `dZ`, while the
numerator is at most one.  The elementary comparison with (1) is strict;
the case `d=3` has no additional character to compare.  Hence the
two conjugate characters `zeta,zeta^(-1)` are the unique dominant Fourier
modes.  Taking `sigma_d` larger than all remaining spectral radii and
`tau_d`, but still less than `R_d`, is possible.

Fourier inversion now yields

```text
Delta_(n,r)^(d)
 = (1/d)sum_(s=1)^(d-1)zeta^(-rs)H_n(zeta^s)
 = (2/d)Re(zeta^(-r)H_n(zeta)) + lower modes.
```

Substitution of (7) proves (2)--(3).

## 3. Diameter and the periodic limiting profile

Since

```text
lambda_*^n=R_d^n(-zeta^(-1))^n,
```

the leading vector in (2) or (3) depends only on `n mod 2d`.  Define

```text
kappa_(d,a)
 =(2/d)(max_r Re(zeta^(-r)A_d(-zeta^(-1))^a)
        -min_r Re(zeta^(-r)A_d(-zeta^(-1))^a)).                  (8)
```

The `d` sampled real parts cannot all agree for a nonzero complex number;
their sum is zero, so `kappa_(d,a)>0`.  Taking the range of the profile in
(2)--(3) proves (4)--(5).

## 4. The first new case: modulus five

Let `q=exp(2 pi i/5)`, and put

```text
a=-q^(-1)=q^3+q^2+q+1,
c=[2]_q[3]_q=q^3+2q^2+2q+1.
```

The characteristic roots are `a,a,c,c`; moreover `|a|=1` and
`c=phi^2a`, where `phi=(1+sqrt(5))/2`.  Direct substitution in (6) gives

```text
F_5(t)= (q+q^2)/(1-ct)^2
       +(-q^3-4q^2-5q-3)/(1-ct)
       +(-q^3+q+1)/(1-at)^2
       +(2q^3+3q^2+3q+3)/(1-at).
```

Coefficient extraction gives the exact evaluation

```text
H_n(q)
 = ((n+1)(q+q^2)-q^3-4q^2-5q-3)c^n
   +((n+1)(-q^3+q+1)+2q^3+3q^2+3q+3)a^n.          (9)
```

In particular, the leading double-pole residue is

```text
A_5=q+q^2=phi exp(3 pi i/5).
```

The range of five cosine samples whose initial phase is an integral
multiple of `pi/5` is `1+phi/2`.  Equations (2) and (8) therefore simplify
to the phase-independent sharp asymptotic

```text
D_n^(5)=(n+1)phi^(2n+2)/sqrt(5)+O(phi^(2n)).       (10)
```

The exact diameters begin

```text
2, 7, 27, 110, 401, 1422, 4705, 14897, ...,
```

so modulus five does not continue the elementary exact laws `1`, `n+1`,
and `2^(n+1)-2` from moduli two, three, and four.  Its hidden law is instead
the Fibonacci-scale asymptotic (10), and (1)--(5) explain the corresponding
growth scale at every modulus.

## Canonical implications

- Claim 9's fixed-modulus upper bound is sharp up to its displayed parity
  factor.
- The residue imbalance has an asymptotically sinusoidal shape, not merely
  an exponentially bounded size.
- Odd and even moduli have different polynomial prefactors because of the
  multiplicity of the central sine-square eigenvalue.
- Modulus five has exact fifth-root formula (9) and diameter asymptotic
  (10).
- Modulus two remains Claim 8's exact parity identity `D_n^(2)=1`; it is
  excluded from (2)--(3) because its unique nontrivial character is
  self-conjugate rather than a two-element Fourier pair.
