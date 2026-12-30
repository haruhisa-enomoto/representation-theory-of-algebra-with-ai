# Cyclotomic balance and the terrain sign involution

Date: 2026-08-12T03:15:00+09:00
Agent: codex
Type: proof and computation
Strand: ROOT

## Summary

Let

```text
H_n(q)=sum_((T,F) in PT(kA_n)) q^|T intersect F|
      =B_(n+1)(1,q).
```

The middle-size distribution has unexpectedly exact cyclotomic balance.

### Theorem

For every `n>=1`,

```text
H_n(-1)=1,                                           (1)

H_n(q)=(1-nq)(1+q)^n       mod (q^2+q+1).           (2)
```

Thus the number of pretorsion theories with even middle size exceeds the
number with odd middle size by exactly one.  If `zeta` is a primitive cube
root of unity, then

```text
H_n(zeta)=(1-n zeta)(1+zeta)^n,
|H_n(zeta)|^2=n^2+n+1.                              (3)
```

If `C_(n,r)` counts middle sizes congruent to `r mod 3`, then the three
integers `C_(n,0),C_(n,1),C_(n,2)` have diameter exactly `n+1`.

Equation (1) has an explicit terrain-side cancellation.  On right-covered
terrain graphs, there is a sign-reversing involution for excess edges whose
unique fixed point is the path graph.

More generally, evaluation at any root of unity is finite-state.  If `zeta`
has order `d>=2`, then `(B_m(1,zeta))_(m>=0)` has a rational ordinary
generating function with denominator of degree at most `d-1`, and hence
satisfies a constant-coefficient recurrence of order at most `d-1`.

## 1. Han--Zeng path fibers

Put `[s]_q=1+q+...+q^(s-1)`.  Claim 6 and Han--Zeng's path construction give
the following weight for a Dyck path `delta`.  An up step ending at height
`e` contributes

```text
alpha_(2s-1)=[s]_q^2,
alpha_(2s)  =[s]_q[s+1]_q.                          (4)
```

The product is the `ine` enumerator of the Genocchi permutations in that
path fiber.  The individual q-integer factors come from ordered choices of
free objects and images in Han--Zeng's reconstruction, so their exponents
are actual path-label coordinates.

With the convention `B_0(1,q)=1`, first-return decomposition of Dyck paths
gives the Stieltjes fraction

```text
sum_(m>=0) B_m(1,q)t^m
 = 1/(1-alpha_1 t/(1-alpha_2 t/(1-alpha_3 t/(...)))). (5)
```

This is also the `x=y=1` specialization of Han--Zeng's continued fraction.

## 2. Roots of unity force bounded height

Let `zeta` have order `d`.  Then `[d]_zeta=0`, whereas `[s]_zeta!=0` for
`1<=s<d`.  In (4), the first zero weight is

```text
alpha_(2d-2)=[d-1]_zeta[d]_zeta=0.                  (6)
```

Every Dyck path reaching height `2d-2` contains the up step to that height
and therefore has zero weight.  Consequently only paths of height at most
`2d-3` survive.  Equation (5) truncates after `alpha_(2d-3)`.  A finite
Stieltjes fraction of that depth has denominator degree at most `d-1`,
proving the general finite-state assertion.

This mechanism is stronger than merely substituting a root of unity in the
q-Gandhi recurrence: it identifies exactly why the state space collapses.

## 3. Parity cancellation and its unique survivor

Take `q=-1`.  The first forbidden weight is

```text
alpha_2=[1]_(-1)[2]_(-1)=0.                         (7)
```

Hence only the unique zigzag path `(UD)^m` has nonzero signed fiber sum,
and its weight is one.  This already proves `B_m(1,-1)=1`, hence (1).

There is a canonical involution behind the evaluation.  For any nonzigzag
path, choose its first up step ending at height two.  Its fiber weight
contains the factor `[2]_q=1+q`.  In the Han--Zeng reconstruction, toggle
the corresponding two-valued coordinate between `0` and `1`, leaving all
other coordinates fixed.  This changes `ine` by one, is its own inverse,
and pairs the whole fiber with opposite signs.

Transport this involution through the bijections in Claims 5--6.  On a fixed
path, excess edges equal path area minus `ine`, so the transported map also
reverses excess-edge parity.

The zigzag path has the single Genocchi permutation

```text
theta_0=214365...(2m)(2m-1).                         (8)
```

Its right-covered terrain graph is the path `P_(m+1)`.  One direct check is
as follows.  Froese--Renken's permutation of `P_r` is given by

```text
sigma(2i-1)=2i+1  (1<=i<r),      sigma(2r-1)=2r,
sigma(2)=1,                       sigma(2i)=2i-2 (2<=i<=r).
```

The inverse `Gamma` accepts exactly the pairs `{i,i+1}`.  Deleting the two
forced entries and shuffling the rows as in Claim 5 gives (8).  Since the
zigzag fiber is a singleton, this proves uniqueness in every rank.

Therefore, for `r>=1`,

```text
sum_(G in RCT_r)(-1)^(|E(G)|-(r-1))=1,              (9)
```

with `P_r` as the unique unpaired graph.  The corresponding pretorsion
identity is (1).  A direct involution on pretorsion pairs would require the
still-open direct bijection of Opportunity O6; polynomial equality alone
does not supply it.

## 4. The cubic evaluation

Now work modulo `q^2+q+1`.  The nonzero weights below the first barrier are

```text
alpha_1=1,
alpha_2=1+q,
alpha_3=(1+q)^2=q,
alpha_4=[2]_q[3]_q=0.                               (10)
```

Thus (5) truncates at height three and simplifies to

```text
sum_(m>=0)B_m(1,q)t^m
 = (1-(1+2q)t)/(1-2(1+q)t+qt^2).                   (11)
```

With the harmless convention `H_0=1`, since `H_n=B_(n+1)(1,q)`, subtract
the constant term and divide by `t`:

```text
sum_(n>=0)H_n(q)t^n
 = (1-qt)/(1-2(1+q)t+qt^2).                        (12)
```

The denominator is `(1-(1+q)t)^2`, because `(1+q)^2=q` modulo
`q^2+q+1`.  Extracting coefficients from (12) yields

```text
H_n(q)=(1-nq)(1+q)^n,                               (13)
```

which proves (2).  Equation (3) follows from
`(1+zeta)(1+conj(zeta))=1` and

```text
(1-nzeta)(1-nconj(zeta))=n^2+n+1.
```

## 5. Exact residue-class balance

Write the remainder in (2) as

```text
u_n+v_n q.
```

Since `(1+q)^3=-1`, the pair `(u_n,v_n)` is

| `n mod 6` | `u_n` | `v_n` |
|---:|---:|---:|
| 0 | `1` | `-n` |
| 1 | `n+1` | `1` |
| 2 | `n` | `n+1` |
| 3 | `-1` | `n` |
| 4 | `-(n+1)` | `-1` |
| 5 | `-n` | `-(n+1)` |

On the other hand,

```text
H_n(q)=C_(n,0)+C_(n,1)q+C_(n,2)q^2
      =(C_(n,0)-C_(n,2))+(C_(n,1)-C_(n,2))q.
```

Therefore

```text
C_(n,0)-C_(n,2)=u_n,
C_(n,1)-C_(n,2)=v_n.                                (14)
```

The table shows in all six cases that the largest and smallest of the three
class counts differ by exactly `n+1`.  This proves the final assertion.

## 6. Exact audit and literature boundary

The deterministic verifier checks (1)--(2) against every stored exact
pretorsion polynomial through `A_12`.  It also enumerates every
right-covered terrain graph through six vertices and verifies (9) and the
unique path-graph survivor.

```text
bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/pretorsion_cyclotomic_balance.py --max-r 6
```

Evidence:

- `experiments/type-a-pretorsion-combinatorics/pretorsion_cyclotomic_balance.py`;
- `data/type-a-pretorsion-combinatorics/pretorsion_cyclotomic_balance_v1.json`;
- `results/type-a-pretorsion-combinatorics/pretorsion_cyclotomic_balance_v1.md`.

Han--Zeng's exact path map and fiber factors are at extracted lines 594--768
of `references/derived/text/han-zeng-q-polynomes-gandhi-denert.txt`.  A
targeted local and web search found no statement of (1), (2), (9), or the
general root-of-unity truncation for these first-kind q-Gandhi polynomials.
This is a search report, not an exhaustive novelty claim.

## Canonical implications

- Add the cyclotomic balance theorem and terrain sign involution as a new
  durable claim.
- The middle-size distribution is exactly balanced by parity and almost
  perfectly balanced modulo three, despite its Genocchi-scale total count.
- The next ROOT question is to factor the general finite continued-fraction
  denominator.  The natural candidate spectrum is
  `[j]_zeta[d-j]_zeta`, `1<=j<d`, but this note does not prove it.
