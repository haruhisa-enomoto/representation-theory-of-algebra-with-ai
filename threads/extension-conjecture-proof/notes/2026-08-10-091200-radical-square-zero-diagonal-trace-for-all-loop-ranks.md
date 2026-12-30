# The radical-square-zero diagonal trace works for every loop rank

Date: 2026-08-10T09:12:00+09:00
Agent: codex
Type: universal Euler obstruction for bounded marked self-Ext

## Statement

Let `A` be a finite-dimensional split basic algebra, let `p` be primitive,
put `f=1-p`, `J=rad(A)`, and let `S=S_p` be the corresponding right simple.
Write

```text
m=dim_k Ext_A^1(S,S)>0,
b_n=dim_k Ext_A^n(S,S).
```

If only finitely many `b_n` are nonzero, then

```text
sum_n (-1)^n b_n=0 in k.                                (1)
```

In characteristic zero this is an integer equality. Consequently

```text
sum_(n even) b_n=sum_(n odd) b_n,
sum_n b_n >= 2 floor(m^2/4)+4,                           (2)
```

and some odd `n>=3` has `b_n!=0`. This generalizes the one-loop Euler
obstruction in Claim 2 to arbitrary positive loop rank.

## The commutative marked quotient

Set

```text
B=A/(AfA+J^2)=k direct-sum V,       V^2=0.               (3)
```

Then `dim_k(V)=m` and `V^*=Ext_A^1(S,S)`. Crucially, `B` is commutative
even when `m>1`: products of any two radical elements vanish. Put

```text
R=B^e=B tensor_k B,
C=B tensor_A^L B.                                        (4)
```

Base-changing the standard minimal `A`-bimodule resolution on both sides
kills every vertex pair except `(p,p)`. The resulting minimal free
`R`-complex computing `C` has term

```text
C_n^min=R^(b_n).                                         (5)
```

Thus bounded self-Ext makes `C` a perfect `R`-complex.

## The diagonal-difference trace

For `v in V`, choose a lift `a in pJp`. Left multiplication by `v` on the
first factor of (4) equals right multiplication by `a` because `B` is
commutative. Derived balancing moves that action to left multiplication by
`a` on the second factor, which again equals right multiplication by `v`.
Hence

```text
delta_v=v tensor 1-1 tensor v in R                      (6)
```

acts null-homotopically on `C`.

Take the categorical trace on the finite free model (5). Since `R` is
commutative, its Hattori--Stallings trace takes values in `R`, and a
null-homotopic endomorphism has trace zero. Multiplication by `delta_v` has
supertrace

```text
(sum_n (-1)^n b_n) delta_v.                              (7)
```

Choose `v!=0`. The two direct summands `V tensor 1` and `1 tensor V` in
`R` show that `delta_v!=0`. A nonzero scalar in `k` is a unit in `R`, so
(7) proves (1).

## Numerical consequences in characteristic zero

Claim 5 gives

```text
b_2>m^2/4,
```

hence `b_2>=floor(m^2/4)+1`. The even side of (2) is at least
`b_0+b_2`, while (1) identifies the two parity sums. This proves the total
dimension bound in (2). Moreover,

```text
sum_(odd n>=3)b_n
 =sum_(even n)b_n-b_1
 >=1+b_2-m>0,
```

so a later odd return is forced for every `m>0`.

## Boundary exposed

The trace does not decide the campaign target. Finite rank vectors with
equal even and odd totals exist, and the radical-square-zero truncated
resolution in Claim 68 realizes the relevant endpoint homology patterns.
The new result removes every nonzero-Euler candidate at all loop ranks; the
remaining obstruction is uniformly a zero-Euler terminal bridge pattern.

## Canonical implications

- Bounded self-Ext at any loop vertex has zero Euler characteristic in the
  ground field.
- In characteristic zero every bounded pattern has a later odd marked
  return and total dimension at least `2 floor(m^2/4)+4`.
- The one-loop restriction in Claim 2 was needed for the full local quotient,
  but not after the canonical radical-square-zero quotient.
