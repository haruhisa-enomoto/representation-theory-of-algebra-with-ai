# Second-order Genocchi core congruence and cubical evidence

Date: 2026-08-13T10:37:20+09:00
Agent: codex
Type: proof and computation
Strand: QNEG

## Summary

Let `P_(2r)(q)` be the edge-rank polynomial of path-edge-free terrain
graphs on `[2r]`, and let

```text
C_r(q)=q^(r-1) B_(r-1)(1,q^2)
```

be the rank polynomial of the canonical sparse lifts of right-covered
terrain graphs.  The ordinary signed Genocchi identity says
`P_(2r)(-1)=C_r(-1)`.  There is an all-rank second-order refinement:

```text
P_(2r)(q) = C_r(q)+(1+q)C_r'(q) mod (1+q)^2.       (1)
```

Here the prime is formal differentiation in `q`.  Consequently there is a
unique `D_r(q) in Z[q]` such that

```text
P_(2r)(q)=C_r(q)+(1+q)C_r'(q)+(1+q)^2D_r(q).       (2)
```

The term `C_r'` enumerates a canonical lift with one marked edge, graded one
lower.  Exact q-Gandhi computation proves

```text
D_r(q) in N[q]                     for 1<=r<=20.    (3)
```

Moreover, for `r=2,3`, (2) is realized by an embedded cubical partition of
the terrain class into canonical points, edges with rank distribution
`C_r'`, and squares with rank distribution `D_r`.  The all-rank positivity
and cubical partition remain open.

Status: (1)--(2) are `proved/agent`; (3) and the `r=2,3` cubical partitions
are `verified-computationally` in the stated closed scopes.

## 1. A first-jet extension of paired S-fraction contraction

Work coefficientwise with finite truncations of a Stieltjes fraction

```text
F(t,z)=1/(1-lambda_1(z)t/(1-lambda_2(z)t/(1-...))).
```

Fix `z=z_0` and suppose

```text
lambda_(2i-1)(z_0)=a_i,
lambda_(2i)(z_0)=-a_i.                              (4)
```

Put `kappa_i(z)=lambda_(2i)(z)lambda_(2i+1)(z)`, and let

```text
R(u,z)=1/(1-kappa_1(z)u/(1-kappa_2(z)u/(1-...))).    (5)
```

The following is the first-jet form of Han--Zeng's paired contraction.

### Lemma 1.1

At `z=z_0`, the odd part in `t` satisfies

```text
Odd_t F(t,z_0)/t = a_1 R(t^2,z_0),

d/dz [Odd_t F(t,z)/t]_(z=z_0)
 = a_1' R(t^2,z_0)+a_1 R_z(t^2,z_0).                (6)
```

Thus the entire first jet of the odd part factors through the first weight
and the contracted products `kappa_i`; perturbations transverse to these
data are invisible to first order.

### Proof

Let `X_i` be the tail beginning with `lambda_(2i-1)`, and write
`x_i=lambda_(2i-1)`, `y_i=lambda_(2i)`.  Eliminating the even tail gives

```text
X_i=1+x_i t/(1-(y_i X_(i+1)+x_i)t).                 (7)
```

Under (4), the ordinary paired contraction gives

```text
X_i=1+a_i t R_i,
R_i=1/(1-kappa_i t^2 R_(i+1)),
kappa_i=-a_i a_(i+1).                               (8)
```

Differentiate (7), take its odd part, and use (8).  The odd part of the
derivative of `y_i X_(i+1)+x_i`, divided by `t`, is

```text
kappa_i' R_(i+1)+kappa_i (R_(i+1))'.                (9)
```

Indeed this follows inductively from the second equality in (6) for the
next odd tail.  Substitution in (7) now gives

```text
Odd_t(X_i')/t
 =x_i'R_i+a_i t^2R_i^2
   {kappa_i'R_(i+1)+kappa_i(R_(i+1))'}
 =x_i'R_i+a_iR_i'.                                  (10)
```

The assertion follows at `i=1`.  The proof is valid for every finite
truncation, hence coefficientwise for the formal infinite fractions.
`square`

## 2. Application to the two q-Gandhi fractions

Han and Zeng's normalized second-kind fraction has paired weights

```text
lambda_(2i-1)(q)=a_i(q),
lambda_(2i)(q)=q a_i(q),                             (11)

a_(2j-1)(q)=[2j-1]_q [j]_(q^2),
a_(2j)(q)  =[j]_(q^2) [2j+1]_q.
```

Its moment of degree `m-1` is `P_m(q)`.  The first-kind fraction has weights

```text
beta_(2j-1)(q)=[j]_q^2,
beta_(2j)(q)  =[j]_q[j+1]_q.                         (12)
```

Therefore the fraction whose moments are `C_r(q)` has weights

```text
gamma_i(q)=q beta_i(q^2).                            (13)
```

Define the contracted second-kind weights

```text
kappa_i(q)=q a_i(q)a_(i+1)(q).                       (14)
```

At `q=-1`, the weights in (11) satisfy (4), and direct q-integer evaluation
gives

```text
kappa_i(-1)=gamma_i(-1),
kappa_i'(-1)=2 gamma_i'(-1).                         (15)
```

For completeness, the required first jets are

```text
a_(2j-1)(-1)=j,     a_(2j-1)'(-1)=-2j(j-1),
a_(2j)(-1)=j,       a_(2j)'(-1)=-j(2j-1).
```

For odd and even `i`, respectively, (15) becomes

```text
kappa_(2j-1)'(-1)=2j^2(2j-1)=2gamma_(2j-1)'(-1),
kappa_(2j)'(-1)=4j^2(j+1)=2gamma_(2j)'(-1).
```

Also `a_1(q)=1`.  Apply Lemma 1.1 to the odd powers of the normalized
second-kind fraction.  With `u=t^2`, it yields

```text
sum_(r>=1)P_(2r)(-1)u^(r-1)
 =sum_(r>=1)C_r(-1)u^(r-1),

sum_(r>=1)P_(2r)'(-1)u^(r-1)
 =2sum_(r>=1)C_r'(-1)u^(r-1).                        (16)
```

Let `A_r=(P_(2r)-C_r)/(1+q)`, which is integral by the first equality.
The second equality gives

```text
A_r(-1)=P_(2r)'(-1)-C_r'(-1)=C_r'(-1).
```

Hence `A_r-C_r'` is again divisible by `1+q`, proving (1)--(2).

Han--Zeng's original Lemma 4 is the value-level contraction in (8).  The
first-jet statement (6) is the new ingredient here.  The relevant source is
Han--Zeng, *On a q-sequence that generalizes the median Genocchi numbers*,
equations (17)--(21) and Lemma 4, locally extracted at
`references/derived/text/han-zeng-q-sequence-median-genocchi.txt`, lines
391--510.

## 3. Contracted Motzkin model

The standard even contraction of (11) also gives a useful positive model.
`P_(2r)(q)` is the weight sum of Motzkin excursions of length `2r-2` with

```text
up step from height k:       1,
level step at height k:      (1+q)a_(k+1)(q),
down step from height k>0:   q a_k(q)a_(k+1)(q).     (17)
```

Every Motzkin excursion of even length has an even number of level steps.
Consequently all paths having a level step contribute an element of
`(1+q)^2 N[q]`.  The subtle part of (2)--(3) lies entirely in comparing the
level-free Dyck paths with the canonical first-kind weights (13).

This also explains why the first-order congruence is clean but a naive local
proof of positivity fails.  Already at height one,

```text
{q a_1a_2-gamma_1-(1+q)gamma_1'}/(1+q)^2=q-1,       (18)
```

so the second-order correction is not locally nonnegative weight by weight.
Any all-rank proof of (3) must combine the negative level-free correction
with positive paths having at least two level steps, or use a different
global cancellation.

## 4. Exact positivity through rank twenty

The recurrence computation evaluates (2) exactly for `1<=r<=20`.  Every
coefficient of `D_r` is nonnegative.  For `r>=3`, every row has minimum
coefficient `1`; the `r=2` boundary is `D_2(q)=q`.  The first nontrivial row
is

```text
D_3(q)=1+4q+15q^2+12q^3+18q^4+9q^5+7q^6+2q^7+q^8.
```

Some exact signed second quotients are

```text
 r       D_r(-1)
 2             -1
 3             15
 4           -274
 5           6272
 6        -178551
 7        6237965
 8     -263671984.
```

These values are observations, not a proposed asymptotic or analytic route.

The computation uses independent first- and second-kind q-Gandhi
recurrences, checks the contracted Motzkin model through `r=8`, and checks
the local first-jet identities (15) through height `40`.  Full coefficient
rows through `r=20` are stored in the machine artifact.

## 5. Embedded cube partitions at r=2,3

Equation (2) suggests a literal terrain decomposition into Boolean cells:

```text
points with rank polynomial C_r,
edges with base-rank polynomial C_r',
squares with base-rank polynomial D_r.               (19)
```

After fixing the canonical lifts as the point cells, an exact binary
integer program over all embedded one- and two-cubes in the terrain flip
graph finds such a partition for `r=2,3`.  The verifier checks directly
that every noncanonical terrain graph occurs in exactly one selected cell
and that the base-rank distributions are the required ones.

The cell counts are

```text
 r    points    edges    squares
 2       1        1          1
 3       3        8         69.
```

For `r=3`, the selected edge bases have distribution `4q+4q^3`, exactly
`C_3'`, and the `69` selected square bases have polynomial `D_3` displayed
above.  These are existence certificates, not yet a canonical construction.
They show that the second-order positivity can have a literal cubical
meaning, while the failure of a fixed iterated greedy matching shows that
the two matching levels must be chosen jointly.

## 6. Evidence

- `experiments/type-a-pretorsion-combinatorics/terrain_second_order_core.py`;
- `data/type-a-pretorsion-combinatorics/terrain_second_order_core_v1.json`;
- `experiments/type-a-pretorsion-combinatorics/terrain_second_order_cube_tiling.py`;
- `data/type-a-pretorsion-combinatorics/terrain_second_order_cube_tiling_v1.json`;
- `results/type-a-pretorsion-combinatorics/terrain_second_order_core_v1.md`.

## Canonical implications

1. Add the all-rank congruence (1) as a reusable claim.
2. Raise the coefficientwise first-quotient boundary from `r<=8` to `r<=20`
   and record the stronger second quotient (3).
3. Refine QNEG from one half-cancellation to a possible two-dimensional
   Genocchi-core filtration; retain all-rank positivity and a canonical cube
   construction as open.
4. Use the Motzkin separation (17)--(18) as the primary algebraic route and
   avoid claiming local weightwise positivity.
