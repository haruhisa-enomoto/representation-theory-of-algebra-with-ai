Date: 2026-07-13 17:43 JST
Agent: codex
Type: computation

# Four-arm double forks: a symmetric very-well-poised normalized profile and the first three carriers

## 0. Outcome and status

Consider the split gentle double fork with four equioriented exterior tails:

```text
x_a -> ... -> x_1 -> 2 -> v -> 3 -> z_1 -> ... -> z_b,
                              |
                              v
                              w
                             ^ \
                            /   -> 5 -> y_1 -> ... -> y_d,
t_c -> ... -> t_1 -> 4 ---

(2 -> v -> 3)=0,                 (4 -> w -> 5)=0.       (0.1)
```

Write its four tail lengths as `(a,b,c,d)`, in the endpoint order
`(2,3,4,5)`.  Total reversal followed by the usual relabeling sends

```text
(a,b,c,d) -> (d,c,b,a).                                  (0.2)
```

The exact four-line ORT contraction has exposed a sharp candidate formula.
Let

```text
P(a,b,c,d)
 =[a+d+5]![a+c+5]![b+d+5]![b+c+5]![3]!
   /([a+4]![b+4]![c+4]![d+4]!).                         (0.3)
```

This is the valued-nerve product.  Put

```text
F_x(k)
 =[x+1]![x+4]!/([x+1-k]![x+4+k]!)
 =Gauss(x+1,k)/Gauss(x+4+k,k),                           (0.4)

d_k(q)
 =[2k+3]/[3] Gauss(k+2,2)
 =Gauss(k+4,4)-q^4 Gauss(k+2,4).                         (0.5)
```

As usual `F_x(k)=0` when `k>x+1`.  The candidate normalized profile is

```text
R_Q(A_(a,b,c,d);q)/P(a,b,c,d)
 = sum_(k>=0) (-1)^k q^((5k^2+11k)/2)
       d_k(q) product_(x in {a,b,c,d}) F_x(k).           (0.6)
```

The sum terminates at `k=min(a,b,c,d)+1`.  Formula `(0.6)` is **not yet a
theorem**.  The terms `k=0,1,2` are verified at full `q` in the scope below;
the first genuinely new term `k=3` is verified at `q=1` for
`(a,b,c,d)=(2,2,2,2)`.  Higher terms remain conjectural.

If `(0.6)` holds, OP for every equioriented four-tail double fork is
immediate: the normalized sum is fully symmetric in the four arm lengths,
while `(0.3)` is invariant under `(0.2)`.  The prefactor is not fully
`S_4`-symmetric, so this observation claims total reversal, not arbitrary
arm-permutation invariance of the unnormalized profile.

## 1. Exact ORT model and conventions

The four maximal lines are obtained by combining the two left boundary
lines

```text
x_a-...-2-v-w,                   z_b-...-3-v-w
```

with the two right boundary lines

```text
v-w-5-...-y_d,                   v-w-4-...-t_c.          (1.1)
```

Each line is enumerated by its exact type-`A` ORT quotient-closed system.
The four line states are required to agree on their row, column, and common
`v-w` overlaps, and the rank counts every interval module once.  The
direct-sum-safe clean-tree argument in
`2026-07-13-1450-codex-uncrossed-double-fork-counterexample.md` identifies
this inverse limit with the actual `Fac(add C)` closure system; it is not a
single-indecomposable quotient approximation.

All ORT calculations use the algebraically closed type-`A` theorem and the
kept-set grading `q^{|C|}`.  The evaluations denoted `q=1`, `q=2`, or `q=3`
below are evaluations of that formal rank polynomial.  They are **not**
changes of the ground field to a field of that cardinality.

The generic square contraction has been promoted to

```text
lib/python/subcat/ort_square.py,                          (1.2)
```

with a minimal regression test.  The paired campaign artifacts are

```text
experiments/op-invariance/four_arm_double_fork_ort_probe.py
data/op-invariance/four_arm_double_fork_ort_probe.json
results/op-invariance/four_arm_double_fork_ort_probe.md. (1.3)
```

## 2. The first defect and its symmetric second ratio

The first correction to the nerve product is

```text
D_1
 =q^8[5][3]! product_x[x+1]
    product_(i in {a,b},j in {c,d})[i+j+5]!
    /product_x[x+5]!.                                   (2.1)
```

Equivalently,

```text
D_1/P=q^8[5] product_x [x+1]/[x+5].                     (2.2)
```

Thus the first two terms of `(0.6)` are `T_0=P` and `T_1=-D_1`.
The second correction satisfies the much cleaner normalized law

```text
T_2/D_1
 =q^13 [4][7]/([2][5]) product_x [x]/[x+6].             (2.3)
```

This was first found by comparing the exact full-`q` cases
`(1,1,1,1)` and `(2,1,1,1)`, then checked at `q=1` on every position
control listed in Section 4.  In particular

```text
T_2(1,1,1,1)=q^21[2]^4[3][4][7],                        (2.4)
```

and increasing any one arm from `1` to `2` multiplies this polynomial by
`[3][8]`.

An important correction occurred here.  Before division by `D_1`, the
scalar continuation based only on the total arm length fails:

```text
at q=1, (2,2,1,1):  actual T_2=774144,
                     total-only guess=870912;
at q=1, (2,1,2,1):  actual T_2=870912.                  (2.5)
```

This looked like a two-variable second-carrier anomaly.  It is not.  The
grouping dependence in `(2.5)` is exactly the grouping dependence already
present in `D_1`.  Formula `(2.3)` is symmetric in all four arms and gives
both values.  Consequently the preliminary table

```text
[[1,8],[8,72]]                                           (2.6)
```

obtained after dividing only by four arm Gaussians is a **pre-`D_1`
normalization artifact**, not evidence against a symmetric normalized
series.

## 3. Very-well-poised term form

Equations `(2.2)--(2.3)` have the unique natural very-well-poised
continuation

```text
T_k/T_(k-1)
 =-q^(5k+3) [k+2][2k+3]/([k][2k+1])
    product_x [x+2-k]/[x+4+k].                           (3.1)
```

Solving this recurrence gives exactly `(0.4)--(0.6)`.  The central
coefficient is the q-square-pyramidal number `(0.5)`; at `q=1`,

```text
d_k(1)=(k+1)(k+2)(2k+3)/6
      =binom(k+4,4)-binom(k+2,4).                        (3.2)
```

The first values are `1,5,14,30,...`.

There is an exact standard-series dictionary.  Put

```text
alpha=q^3,                 b_x=q^(-x-1),
S=a+b+c+d.                                                 (3.3)
```

Using the definition of very-well-poised series, the right side of `(0.6)`
is termwise

```text
lim_(f->infinity)
  _8W_7(alpha; b_a,b_b,b_c,b_d,f;
        q, q^(S+12)/f).                                  (3.4)
```

Indeed `q^(S+12)/f=alpha^2 q^2/(b_a b_b b_c b_d f)`, and the
`f->infinity` limit contributes the factor
`(-1)^k q^(binom(k,2))`; the remaining Pochhammer ratios are precisely
`d_k(q) product_x F_x(k)` with the monomial in `(0.6)`.

For terminology, `(3.4)` is safest called the natural Bailey-argument
`f->infinity` degeneration of `_8W_7`.  It should not be called a
"balanced `_8W_7`" without qualification: under the strict terminating
convention, balanced also imposes the Jackson specialization `z=q`, which
generic independent arm lengths do not satisfy.

Rosengren's *An elementary approach to 6j-symbols (classical, quantum,
rational, trigonometric, and elliptic)*, arXiv:math/0312310v1, defines
`q`-shifted factorials, basic hypergeometric series, and `_r+1 W_r` in

```text
references/items/arxiv/math-0312310v1/source/elsj.tex lines 289--320. (3.5)
```

That source is used only for the standard notation/dictionary, not as a
proof that the ORT contraction equals `(3.4)`.

## 4. Exact verified scope and the `k=3` correction

The exact full-`q` contraction verifies:

1. all `16` tuples `(a,b,c,d) in {0,1}^4`;
2. `(2,1,1,1)` and its total reversal `(1,1,1,2)`;
3. the reversal equality on every Boolean pair and on that non-Boolean
   pair.

Thus all cases in this full-`q` scope have no terms beyond `k=2`, and they
verify `(0.6)` coefficient by coefficient.

At `q=1`, the position/distribution controls are

```text
(1,1,1,1), (2,1,1,1), (1,1,2,1), (2,1,2,1),
(2,2,1,1), (2,1,1,2), (1,2,2,1), (3,1,1,1),
(2,2,2,2).                                               (4.1)
```

The last case is the first one with a nonzero `k=3` term.  Exact ORT gives

```text
P             =387144769536,
D_1           = 65303470080,
T_2           =   714256704,
T_3           =      -233280,
R_Q(A;1)      =322555322880.                             (4.2)
```

The initially guessed central ratio predicted `T_3=-217728` and is
refuted.  The exact value in `(4.2)` gives

```text
c_3(1)=T_3/(P F_2(3)^4)=-30,                             (4.3)
```

which forces the corrected square-pyramidal coefficient `(0.5)` and the
ratio `(3.1)`.  This is why no earlier total-length interpolation should be
used for `k>=3`.

Exact factorized evaluations of the formal profile at `q=2` and `q=3` for
`(2,2,2,2)` are included in `(1.3)` once regenerated; they test the full
polynomial value of the corrected `k=3` candidate without constructing the
global coefficient array.  They remain finite computational evidence, not
an all-arm proof.

## 5. Structural proof target

The promising proof target is now precise:

> **Arm-kernel diagonalization problem.**  Show that the normalized
> four-line ORT square contraction decomposes into common channels `k`,
> with one-arm eigenfactor `F_x(k)` from `(0.4)` and central signed weight
> `(-1)^k q^((5k^2+11k)/2)d_k(q)`.

This would prove `(0.6)` and hence total-reversal OP termwise.  The earlier
idea that the six quotient-closed states of the common `A_2` force only six
channels was too naive: spanning intervals make the effective channel
range grow with the arms, and `(4.2)` already required correcting that
heuristic.

Marco--Parcet, *Laplacian operators and Radon transforms on Grassmann
graphs*, arXiv:math/0404019v2, is a precise model for the desired
architecture:

```text
references/items/arxiv/math-0404019v2/source/Grassmann.tex
  lines 483--519   multiplicity-free channel decomposition,
  lines 1503--1519 normalized leading coefficient,
  lines 1532--1546 channelwise composition law,
  lines 1805--1818 weighted-adjoint reversal.             (5.1)
```

No identification of the ORT arm kernel with their finite-Grassmannian
Radon kernel has been proved.  Accordingly `(5.1)` is a proof model, not a
literature proof of `(0.6)`.  At `q=1`, `(3.2)` is also the dimension of
degree-`k` spherical harmonics on `S^4`, and `F_x(k)` has the form of the
normalized zonal eigenvalue for the kernel `(1+<u,v>)^(x+1)`.  This
spherical interpretation is likewise a structural dictionary awaiting an
exact ORT realization.

## Proposed ledger changes

- None without owner instruction.  Preserve `(0.3)--(0.6)` as a
  computationally supported four-arm conjecture, with `k<=2` verified at
  full `q` in the stated finite scope and `k=3` verified at `q=1` only for
  `(2,2,2,2)` (plus the `q=2,3` evaluations recorded by the paired
  artifact).  Do not record the general series or four-arm OP as proved.
- Record the pre-`D_1` grouping anomaly only together with its correction:
  `T_2/D_1` is fully symmetric in the four arms.
- Retain the `_8W_7` and Grassmann/Radon comparisons as candidate proof
  architectures, not literature results about quotient-closed
  subcategories.
