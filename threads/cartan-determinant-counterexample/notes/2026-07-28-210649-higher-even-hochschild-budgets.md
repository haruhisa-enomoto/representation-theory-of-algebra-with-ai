# Higher even Hochschild budgets and their onset

Date: 2026-07-28T21:06:49+09:00
Agent: codex
Status: proved/agent

## Outcome

Claim 46's quartic cyclic-trace budget extends to every even degree over
every field. The extension also has a sharp limitation: in the rank-two
determinant-`-1` search, the resulting cumulative cyclic-trace screen in its
universal-child Grassmann form cannot close a sextic or higher profile of
algebra dimension at most `33`.

Thus this valid higher-degree cyclic-trace hierarchy should not be
implemented at the current frontier. A stronger screen there would need
additional input such as multiplication, minimal-relation templates, or
actual tail coefficient spans.

## Setup

Let `A` be a finite-dimensional split-basic loopless rank-two algebra of
finite global dimension. Let the two arrow dimensions be `p,q`, put
`r=pq`, and write

```text
h_d(s)=dim H_d^s
```

for the source-`s` quotient-dual degree-`d` radical layer.

Each source-indexed closed-path space in degree `2j` has dimension `r^j`.
The cyclic-trace space in that degree has the characteristic-free necklace
dimension

```text
nu_j(r)=(1/j) sum_(d|j) phi(d) r^(j/d).
```

This is characteristic-free because the coinvariants of the cyclic
permutation representation have a basis indexed by its orbits; no division
in the ground field is involved.

After rotating the source-one dual layer into the source-zero closed-path
space, let `F_j` be the fixed space of two-step rotation and set

```text
c_j=dim(H_(2j)^0 intersect H_(2j)^1 intersect F_j),
```

where the second layer is understood in the rotated convention. Equivalently,
`c_j` is the cokernel dimension of the homogeneous degree-`2j` cyclic-trace
map on the leading ideal.

## Cumulative cyclic-trace budget

For `m>=1`, define

```text
B_(m-1)
 = sum_(j=1)^(m-1)
     (2r^j-h_(2j)(0)-h_(2j)(1)-nu_j(r)).
```

Then finite global dimension forces

```text
0 <= c_m <= B_(m-1).                                  (1)
```

To prove (1), truncate the path algebra through degree `2m`. Odd paths are
commutators with primitive idempotents, so only the even closed endpoint
blocks contribute. Let `K_j` be the degree-`2j` leading ideal space and
`Z_j` the degree-`2j` cyclic-trace space. Then

```text
dim K_j=2r^j-h_(2j)(0)-h_(2j)(1),
dim Z_j=nu_j(r).
```

Row-echelon filtered lifts of the `K_j` give a block-upper-triangular map

```text
Phi_(<=m): direct-sum_(j<=m) K_j
            -> direct-sum_(j<=m) Z_j.
```

Claim 46 gives `HH_0(A)=k^2`. Every radical truncation is a quotient of
`A`, hence receives a surjection on `HH_0`; its two primitive idempotents
remain independent. Therefore every lower prefix `Phi_(<m)` is surjective,
and

```text
dim ker Phi_(<m)=B_(m-1).
```

The diagonal degree-`2m` map leaves exactly `c_m` trace classes. Only a
combination in the lower-prefix kernel can acquire a degree-`2m` tail while
keeping all lower trace coordinates zero. Such tails can kill at most
`B_(m-1)` independent classes, proving (1). Dualizing the diagonal cokernel
gives the displayed three-space intersection defining `c_m`.

## Universal-child form

Suppose a prefix through degree `2m-1` has universal degree-`2m`
quotient-dual child spaces `U_0,U_1`, and prescribed child dimensions
`d_0,d_1`. Rotate `U_1` into the source-zero convention and put

```text
A_0=U_0 intersect F_m,
A_1=U_1 intersect F_m,

m_s=max(0,d_s-dim U_s+dim A_s),
e_m=max(0,m_0+m_1-dim(A_0+A_1)).
```

Two Grassmann inequalities show that every pair of such children has
`c_m>=e_m`. Consequently

```text
e_m>B_(m-1)                                             (2)
```

closes every filtered completion before its degree-`2m` child subspaces are
enumerated. At `m=2`, quadratic transversality identifies `B_1` with the
quadratic trace-map kernel, so (2) is exactly Claim 46's existing quartic
prefix theorem.

## Onset obstruction

Put

```text
C_(m-1)(r)=sum_(j=1)^(m-1)(2r^j-nu_j(r)),
t=min(h_(2m)(0),h_(2m)(1)),
D=dim A.
```

Because `c_m<=t`, a cyclic-trace closure of the universal-child form (2) can
occur only if `B_(m-1)<t`. On the other hand, the total algebra dimension
gives

```text
B_(m-1)
 >= C_(m-1)(r)-D+2+p+q+2t.
```

Therefore such a closure is possible only if

```text
D>C_(m-1)(r)+2+p+q+t.                                 (3)
```

At sextic degree, `m=3` and

```text
C_2(r)=(3r^2+r)/2.
```

A nonzero obstruction has `t>=1`. The first possible algebra dimensions
from (3) are therefore

| Arrow dimensions | First possible dimension |
|---|---:|
| `(2,2)` | `34` |
| `(2,3)` or `(3,2)` | `66` |
| `(3,3)` | `136` |

Claims 10 and 46 force `p,q>=2` in the determinant-`-1`
finite-global-dimension branch. Since `C_(m-1)(r)` only increases with
`m`, every sextic or higher cyclic-trace screen of the displayed cumulative
universal-child form is vacuous through dimension `33`.

The budget is optimal for abstract filtered trace linear algebra: an
arbitrary higher triangular block can map the lower-prefix kernel onto any
complement of the next diagonal image, so `c_m<=B_(m-1)` is also sufficient
for a surjective abstract filtered trace map. Stronger ideal-theoretic
obstructions must restrict those higher blocks using additional
multiplicative information.

## Canonical implications

- Extend Claim 46 by the cumulative budget and universal-child theorem.
- Record dimension `34` as the first possible onset of this cumulative
  sextic cyclic-trace screen in the target branch.
- Do not add this higher-even cyclic-trace hierarchy to the current runner;
  below that onset it would perform work with no possible closure.
