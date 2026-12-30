# Stable Newton-positive top diagonals

Date: 2026-08-12T02:08:39+09:00
Agent: codex
Type: proof and computation
Strand: RANK

## Summary

Let

```text
H_n(q)=sum_((T,F) in PT(kA_n)) q^|T intersect F|,
N_n=binom(n+1,2),
c_(n,k)=[q^(N_n-k)]H_n(q),
```

where a coefficient below degree zero is understood to be zero.  The earlier
fixed-defect theorem showed that `c_(n,k)` is eventually polynomial in `n`.
The exact q-Gandhi state recurrence gives an explicit early stabilization
range and a positive integral basis.

### Theorem

For every `k>=1`, there are nonnegative integers
`a_(k,0),...,a_(k,k)` such that, for every `n>=max(1,k-1)`,

```text
c_(n,k)=sum_(j=0)^k a_(k,j) binom(n-k+1,j).          (1)
```

Moreover `a_(k,k)=2^k`.  Thus the stable polynomial begins already at
`n=k-1`, has degree `k`, and has leading coefficient `2^k/k!`.
For `k=0`, one has `c_(n,0)=1`.

The first new rows of the Newton triangle are

```text
k=3: 5, 30, 28, 8
k=4: 45, 153, 169, 84, 16
k=5: 330, 853, 1012, 654, 224, 32
k=6: 2268, 5001, 6134, 4619, 2136, 560, 64.          (2)
```

This is stronger than polynomiality alone: every forward difference at the
first stable rank is nonnegative, and the last one is a power of two.

## 1. Reversing the q-Gandhi state recurrence

Claim 1 gives

```text
B_(t+1)(x,q)=Delta_q(x^2 B_t(x,q)),
H_t(q)=B_(t+1)(1,q),                                 (3)
```

with `B_1=1`.  Put `N_t=binom(t+1,2)` and define

```text
C_t(k,s)=[x^(t-s) q^(N_t-k)] B_(t+1)(x,q).           (4)
```

The state defect is `s`, while `k` is the q-degree defect.  The elementary
difference-of-powers identity is

```text
Delta_q(x^(a+2))
  =sum_(i=0)^(a+1) x^i(1+qx)^(a+1-i).                (5)
```

Suppose the old state defect is `s`, the new one is `s'`, and the new step
adds q-defect `delta`.  In (5), the chosen q-degree and x-index must be

```text
j=t-delta,
i=delta-s'.                                          (6)
```

The admissibility conditions and multiplicity become

```text
0<=s<=s'<=delta<=t,
binom(t-delta+s'-s,s'-s).                            (7)
```

Consequently the exact reversed recurrence is

```text
C_t(k,s')
 =sum_(s=0)^s' sum_(delta=s')^min(k,t)
    binom(t-delta+s'-s,s'-s) C_(t-1)(k-delta,s).     (8)
```

Finally,

```text
c_(t,k)=sum_s C_t(k,s).                              (9)
```

Two monotonicities in (7) drive the theorem: the state defect never decreases,
and a positive state defect forces at least one unit of q-defect at every
subsequent step.

## 2. The zero-state prefix

Write `A_t(k)=C_t(k,0)` and

```text
A_t(z)=sum_(k>=0) A_t(k)z^k.
```

Putting `s=s'=0` in (8) gives

```text
A_t(z)=product_(i=1)^t (1+z+...+z^i).                (10)
```

For fixed `p>=1`, the coefficient `A_u(p)` is polynomial in `u` from
`u=p-1` onward; `A_u(0)=1` separately.  More precisely, put `u=p-1+X`.
In a sequence counted by (10), the bounds on the last `X` coordinates are
irrelevant to total weight `p`.  Splitting before these coordinates gives

```text
A_(p-1+X)(p)
 =sum_(e=0)^p A_(p-1)(e) binom(X+p-e-1,p-e).         (11)
```

The term with `p=e` is interpreted as one.  Formula (11) is a nonnegative
integral combination of the binomial polynomials `binom(X,j)`, by
Vandermonde's identity.  Its degree is `p`, with leading coefficient `1/p!`.

## 3. Why stabilization starts at n=k-1

Consider a state path contributing to `c_(n,k)`.  If it never leaves state
zero, its contribution is `A_n(k)`.  Otherwise let its positive-state suffix
have length `l`.  Write

```text
s_0=0< s_1<=...<=s_l,
delta_j>=s_j,
d=delta_1+...+delta_l<=k.                            (12)
```

The prefix has length `n-l`, remains in state zero, and has defect `k-d`.
The contribution of the fixed suffix data (12) is

```text
A_(n-l)(k-d)
 product_(j=1)^l
 binom(n-l+j-delta_j+s_j-s_(j-1),s_j-s_(j-1)).      (13)
```

Since every `delta_j>=1`, one has `d>=l`.  If `n>=k-1`, then

```text
n-l >= (k-d)-1,                                     (14)
```

so the prefix is already in the stable range (11).  There are only finitely
many suffix data with `d<=k`, independently of `n`.

For `n>=k`, the original constraints `delta_j<=n-l+j` are automatic.  At the
borderline `n=k-1`, the only possible violation is
`j=1`, `delta_1=k-l+1`; its first binomial factor in (13) is
`binom(s_1-1,s_1)=0`.  Thus the same finite formula (13) is valid starting at
`n=k-1`, proving the stated stable range.

## 4. Newton positivity

Put

```text
L=n-k+1.
```

Thus `L>=0` in the stable range.  In (13), put `p=k-d`.  The prefix length is

```text
n-l=p-1+(L+d-l),
```

and `d-l>=0`.  Formula (11), followed by Vandermonde, shows that the prefix is
a nonnegative integral combination of `binom(L,j)`.

For the `j`-th suffix transition, put `r_j=s_j-s_(j-1)`.  Its binomial factor
has the form

```text
binom(L+c_j,r_j),
c_j=k-1-l+j-delta_j+r_j.                             (15)
```

All other suffix increments are at least one, so
`delta_j<=d-l+1<=k-l+1`.  Hence

```text
c_j>=j-2+r_j.
```

For `j>=2` this is nonnegative; for `j=1`, one has `r_1=s_1>=1`, so it is
again nonnegative.  Vandermonde therefore makes every factor (15)
binomial-positive in `L`.

Products preserve this property: `binom(L,a)binom(L,b)` counts pairs of
subsets of `[L]`, and grouping them by the size of their union expands the
product as a nonnegative integral combination of `binom(L,h)`.  Thus every
term (13), and their sum, has the form (1).

The degree of (13) is at most

```text
(k-d)+sum_j r_j = k-d+s_l <= k.                      (16)
```

Equality in (16) requires `d=s_l`.  Besides the zero-state term, this can
happen only for a suffix of length one with `delta_1=s_1=d`.  The leading
coefficient is consequently

```text
1/k! + sum_(d=1)^k 1/((k-d)!d!) = 2^k/k!.           (17)
```

Since the leading coefficient of `binom(L,k)` is `1/k!`, equation (17) gives
`a_(k,k)=2^k` and completes the proof.

## 5. Further explicit diagonals

The first fixed-defect note gave the formulas through `k=3`.  The stable
recurrence now gives, in their proved stable ranges,

```text
c_(n,4)=n(2n+3)(2n^2+3n-17)/6,                     n>=3;

c_(n,5)=(n+2)(2n+3)(2n^3+3n^2-29n+15)/15,          n>=4;

c_(n,6)=(n-1)(8n^5+68n^4+58n^3
                 -617n^2-1515n-720)/90,             n>=5.    (18)
```

Because the theorem bounds the degree by `k`, each formula in (18) is proved
by evaluating the exact recurrence at `k+1` consecutive stable ranks.  Their
Newton coefficients are the corresponding rows in (2).

## 6. Computational and literature audit

The deterministic verifier implements (8), checks it against every stored
full first-kind q-Gandhi row through `n<=12`, and verifies the stable Newton
expansions for every `k<=12` and `n<=30`.  It also checks (18) and all lower
explicit formulas.  The exact command is

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_top_stability.py --max-n 30 --max-k 12
```

Evidence files:

- `experiments/type-a-pretorsion-combinatorics/pretorsion_top_stability.py`;
- `data/type-a-pretorsion-combinatorics/pretorsion_top_stability_v1.json`;
- `results/type-a-pretorsion-combinatorics/pretorsion_top_stability_v1.md`.

Han--Zeng's q-Gandhi recurrence is the literature input already matched in
Claim 1.  A targeted search of the local catalog and web literature found the
standard recurrence and its established combinatorial interpretations, but
no statement of the fixed-top stabilization, the Newton-positive triangle,
or the rows (2).  This is a search report, not an exhaustive novelty claim.

## Canonical implications

- Strengthen Claim 7 from eventual polynomiality to stabilization at
  `n=k-1` with the nonnegative integral Newton expansion (1).
- Add (18) to the explicit top-diagonal formulas.
- The Newton triangle is a new numerical object attached simultaneously to
  first-kind q-Gandhi polynomials and type-A pretorsion theories.  A direct
  combinatorial interpretation of `a_(k,j)` remains open; the present proof
  explains positivity through the alive-state recurrence rather than by an
  object-level decomposition.
