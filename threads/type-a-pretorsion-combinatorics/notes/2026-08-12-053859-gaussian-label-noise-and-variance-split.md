# Gaussian label noise and the universal variance split

Date: 2026-08-12T05:38:59+09:00
Agent: codex
Type: proof and computation
Strand: RANK

## Summary

Claim 19's common q-Gandhi path process separates the `n^(3/2)` rank
fluctuations into two natural sources: independent labels conditional on the
path, and fluctuation of the path itself.  The label component is already
Gaussian and accounts for about `57.91%` of the leading variance in both the
pretorsion and image-closed models.

More precisely, either rank variable `Z_n=X_n,Y_n` has a distributional
realization

```text
Ztilde_n=M_n(D_n)+E_n,                              (1)
```

where `D_n` is the appropriate first- or second-kind q-Gandhi path,
`M_n(D_n)=E[Ztilde_n|D_n]`, and `E_n` is a sum of centered independent
discrete-uniform labels conditional on `D_n`.  Then

```text
E[Var(Ztilde_n|D_n)]
  =1/(12pi^2)n^3+o(n^3),                            (2)

Var(M_n(D_n))
  =(32-3pi^2)/(4pi^4)n^3+o(n^3).                   (3)
```

Their sum is

```text
2(12-pi^2)/(3pi^4)n^3+o(n^3),                      (4)
```

the common total variance from Claims 16 and 18.  Thus the limiting variance
fractions are

```text
label fraction =pi^2/[8(12-pi^2)]=0.5790945826...,
shape fraction =1-label fraction   =0.4209054174.... (5)
```

Moreover, for every real `t`,

```text
E[exp(it E_n/n^(3/2))|D_n]
 ->exp(-t^2/(24pi^2))                               (6)
```

in probability.  Hence the label noise converges conditionally, and
asymptotically independently of the latent path, to
`N(0,1/(12pi^2))`.  A paired central limit theorem is now reduced to the
fluctuation law of `M_n(D_n)`; no Gaussian claim about that remaining
`42.09%` is made here.

The q-Gandhi path realization is distributional.  Claim 1 does not yet give
a canonical bijection from individual pretorsion theories to the path labels,
so (1) should not be read as an intrinsic random decomposition of a fixed
pretorsion object.

## 1. Independent labels in the Stieltjes weights

At `q=1`, regard each q-integer

```text
[r]_q=1+q+...+q^(r-1)
```

as the generating polynomial of an independent uniform label on
`{0,...,r-1}`.  Conditional on a path, a product of q-integers therefore
gives independent labels, while the factor `q` in an even second-kind
weight contributes a deterministic one.

For the first-kind weights

```text
alpha_(2r-1)=[r]_q^2,
alpha_(2r)  =[r]_q[r+1]_q,
```

the conditional mean contribution of a down step from height `h` is exactly

```text
m_P(h)=(h-1)/2.                                     (7)
```

Its conditional variance is

```text
v_P(2r-1)=(r^2-1)/6,
v_P(2r)  =(2r^2+2r-1)/12.                           (8)
```

For the second-kind weights

```text
beta_(2r-1)=[r]_q[r+1]_q,
beta_(2r)  =q[r]_q[r+1]_q,
```

the mean and variance contributions are

```text
m_I(2r-1)=(2r-1)/2,
m_I(2r)  =(2r+1)/2,

v_I(2r-1)=v_I(2r)=(2r^2+2r-1)/12.                  (9)
```

In both families, uniformly over all possible heights,

```text
m(h)=h/2+O(1),
v(h)=h^2/24+O(h+1).                                 (10)
```

Thus, writing the sums over down steps of the path,

```text
M_n(D_n)=1/2 sum_down h+O(n),
V_n(D_n):=Var(Ztilde_n|D_n)
         =1/24 sum_down h^2+O(n^2).                 (11)
```

The error bounds are deterministic and uniform in the path.

## 2. Evaluation on the common sine arch

Claim 19 proves that, for both path measures at `q=1`, the scaled height
profile converges exponentially to

```text
y_0(u)=2/pi sin(pi u/2),             0<=u<=2.       (12)
```

If `v=y_0'`, the limiting density of down steps is `(1-v)/2`.  Hence (11)
and bounded convergence give

```text
V_n(D_n)/n^3
 ->1/24 integral_0^2 (1-v)/2 y_0^2 du.             (13)
```

The derivative term telescopes:

```text
integral_0^2 (1-v)/2 y_0^2 du
 =1/2 integral_0^2 y_0^2 du
 =2/pi^2.                                          (14)
```

This proves convergence in probability and in `L^1` to
`1/(12pi^2)`, and therefore proves (2).  The same calculation for the
conditional mean gives

```text
M_n(D_n)/n^2
 ->1/2 integral_0^2 (1-v)/2 y_0 du
 =2/pi^2,                                          (15)
```

recovering the common rank density from the path-label decomposition.

By the law of total variance,

```text
Var(Ztilde_n)=E[V_n(D_n)]+Var(M_n(D_n)).            (16)
```

Subtracting (2) from Claims 16 and 18 gives

```text
2(12-pi^2)/(3pi^4)-1/(12pi^2)
 =(32-3pi^2)/(4pi^4),                               (17)
```

which proves (3)--(5).

## 3. Conditional Gaussian limit

Given `D_n`, center every q-integer label.  The resulting summands are
independent, have total variance `V_n(D_n)`, and each has absolute value at
most `n+1`.  On the path-concentration event from Claim 19,

```text
V_n(D_n)=(1/(12pi^2)+o(1))n^3.                     (18)
```

The sum of the conditional third absolute moments is at most `C n^4`,
because there are `O(n)` labels and each is bounded by `O(n)`.  The
Berry--Esseen ratio is consequently

```text
O(n^4)/V_n(D_n)^(3/2)=O(n^(-1/2)).                 (19)
```

The exceptional path event has probability tending to zero.  Equations
(18)--(19) therefore prove the conditional characteristic-function limit
(6).  In particular, for any uniformly bounded `D_n`-measurable random
variable `U_n`,

```text
E[U_n exp(itE_n/n^(3/2))]
 -E[U_n]exp(-t^2/(24pi^2)) ->0.                    (20)
```

This is the precise asymptotic-independence assertion used in the summary.

## 4. Computational check

The deterministic transfer

```text
bash tools/uv-run python \
  experiments/type-a-pretorsion-combinatorics/label_shape_variance_split.py
```

propagates path mass, the first two moments of the conditional mean, and the
expected conditional variance.  At ranks `40,80,160,320`, for both
q-Gandhi families, the three quantities divided by `n^3` converge toward

```text
label =0.008443431970...,
shape =0.006136970306...,
total =0.014580402276....                            (21)
```

The exact grid, finite values, environment, and conventions are stored in

- `data/type-a-pretorsion-combinatorics/label_shape_variance_split_v1.json`,
- `results/type-a-pretorsion-combinatorics/label_shape_variance_split_v1.md`.

This bounded floating computation checks the finite transfer and
normalization; the proof of the limits is (7)--(20).

## Canonical implications

- Add the common Gaussian label component and `57.91/42.09` variance split
  as Claim 20.
- Refine the RANK opportunity: a paired CLT is reduced to a CLT for the
  conditional path mean `M_n(D_n)`.  The independent-label contribution no
  longer belongs to the obstruction.
- Preserve the distinction between this distributional q-Gandhi coupling
  and the still-open direct pretorsion-to-pistol bijection.
