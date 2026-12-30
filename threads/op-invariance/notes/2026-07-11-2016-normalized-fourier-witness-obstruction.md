Date: 2026-07-11 20:16 JST
Agent: codex
Type: proof

# Normalized Fourier witnesses fail; Gaussian inversion is uniquely forced

## Outcome

The universal trace-top/joint-kernel Moebius expansion in
`2026-07-11-1523-horn-witness-mobius-transfer.md` is exact, so a genuinely
different finite-field possibility remained: average over actual nonzero
additive Fourier characters/vectors first, use MacWilliams orthogonality, and
hope that Hom duality transports the resulting positive aggregate before any
alternating inclusion-exclusion.

This note closes that natural version precisely.

For each omitted indecomposable, choose independently a uniformly random
nonzero character of its top on the quotient side, or a uniformly random
nonzero vector of its socle on the submodule side.  The probability that all
chosen witnesses annihilate the relevant trace/joint-kernel obstruction gives
a normalized Fourier-witness polynomial.  It is **not** OP-invariant:

```text
A3 fork:
F_Q-F_S = -2 K Z^2(1+Z)^2/(K+1),

x^3 lollipop:
F_Q-F_S = -K Z^2(1+Z)
  [2K(Z^2+Z+1)+2Z^2+3Z+3]/(K+1)^2,
```

where `K=|k|` and `Z` is the rank variable.  These identities hold over every
finite field.  Hereditary A2 passes because all local witness spaces are
one-dimensional; the A3 fork is the first branching control and already
kills the positive Fourier average.  The lollipop is an independent
nonhereditary mandatory control with two two-dimensional top states.

There is also a uniqueness theorem.  Any `GL`-invariant local signed sum over
nonzero witness **subspaces** which equals the existential predicate
`1[K_witness != 0]` has the uniquely forced weights

```text
(-1)^(j+1) K^(j choose 2)
```

on `j`-dimensional subspaces.  These are exactly the subspace-lattice Moebius
weights already used in the universal expansion.  Thus the local Fourier
route has a sharp dichotomy:

1. positive normalized character averaging is genuinely finer and fails on
   A3 and the lollipop;
2. exact full-subspace Gaussian inversion is unique, but after it the two
   global sums are literally `R_Q` and `R_S`, so their equality is OP itself.

This does not rule out a context-dependent signed transform mixing several
targets.  It rules out a standard independent local MacWilliams/Fourier
transport and identifies the only exact local repair as the already-known,
target-strength Moebius normal form.

## 1. Kernel form of the two closure criteria

Let `k=F_K`, let `E=ind A`, and let `C subset E`.  For `X in E`, put

```text
T_X = X/rad X,
W_X^Q = D_k(T_X),
K_C^Q(X) = annihilator(image(t_C(X) -> T_X)) in W_X^Q,

W_X^S = soc X,
K_C^S(X) = r_C(X) intersect soc X.
```

Here `t_C(X)` is the sum of the images of **all** maps from objects of
`add C` to `X`, and `r_C(X)` is the intersection of the kernels of **all**
maps from `X` to objects of `add C`.  Hence direct sums are built into the
definition.

Write

```text
n_X^Q = dim W_X^Q,     d_C^Q(X)=dim K_C^Q(X),
n_X^S = dim W_X^S,     d_C^S(X)=dim K_C^S(X).
```

Nakayama and the elementary fact that every nonzero finite-length module
meets its socle give

```text
C in L_Q  <=>  d_C^Q(X)>0 for every X notin C,
C in L_S  <=>  d_C^S(X)>0 for every X notin C.        (1.1)
```

Choose a nontrivial additive character of `k`.  The additive characters of a
finite `k`-space `V` are then parametrized by `D_k(V)`.  Therefore

```text
eta(n,d)=(K^d-1)/(K^n-1)                              (1.2)
```

is both:

- the probability that a uniformly chosen nonzero character of an
  `n`-space lies in a prescribed `d`-dimensional annihilator; and
- the probability that a uniformly chosen nonzero vector of an `n`-space
  lies in a prescribed `d`-subspace.

Define the two normalized witness polynomials by

```text
F_Q(A;Z,K) = sum_(C subset E) Z^|C|
              product_(X notin C) eta(n_X^Q,d_C^Q(X)),

F_S(A;Z,K) = sum_(C subset E) Z^|C|
              product_(X notin C) eta(n_X^S,d_C^S(X)). (1.3)
```

If one local kernel is zero, its factor in (1.3) is zero.  Thus only closed
sets contribute, but a closed set is weighted by the probability of its
actual nonzero witness spaces rather than by one.  Equation (1.3) is the
positive, normalized Fourier/MacWilliams candidate tested below.

## 2. Unique Gaussian repair

### Proposition 2.1 (uniqueness of invariant local inversion)

For each ambient dimension `n`, suppose scalars `a_(n,j)`, `1<=j<=n`, have
the following property for every `n`-dimensional `k`-space `V` and every
subspace `K_0 <= V`:

```text
1[K_0 != 0] = sum_(0 != L <= K_0) a_(n,dim L),         (2.1)
```

so the weight is invariant under `GL(V)` but is even allowed to depend on the
ambient dimension.  Then uniquely

```text
a_(n,j)=(-1)^(j+1) K^(j choose 2).                     (2.2)
```

#### Proof

Fix `n`.  If `dim K_0=d`, the number of its `j`-subspaces is the Gaussian
coefficient `Gauss(d,j)_K`.  Hence (2.1), as `d` ranges from `1` to `n`, is
the triangular system

```text
1[d>0] = sum_(j=1)^d Gauss(d,j)_K a_(n,j).            (2.3)
```

It has at most one solution because the diagonal coefficients are one.  The
finite q-binomial theorem gives

```text
sum_(j=0)^d (-1)^j K^(j choose 2) Gauss(d,j)_K
 = 1 if d=0, and 0 if d>0.                            (2.4)
```

Moving the `j=0` term to the other side proves that (2.2) solves (2.3), and
therefore is the unique solution.  QED.

The full subspace-lattice Moebius function is

```text
mu(0,L)=(-1)^j K^(j choose 2),    j=dim L.
```

Thus (2.2) is exactly `-mu(0,L)`.  Applying Proposition 2.1 independently at
every omitted object gives an exact expansion over the **full** subspace
lattices of the witness kernels.  This is the Gaussian full-lattice analogue
of the generated-lattice expansion in
`2026-07-11-1523-horn-witness-mobius-transfer.md`; the state sets need not be
identical, because the full lattice also contains subspaces not generated by
trace contributions.  After evaluating the local sums, however, the Q-side
global sum is exactly `R_Q` and the S-side sum is exactly `R_S`.  No equality
between those two sums follows from local inversion: asserting it is OP.

There is an even simpler obstruction to a vector-only repair.  In a
two-dimensional ambient space, a one-dimensional nonzero kernel has `K-1`
nonzero vectors while the full kernel has `K^2-1`.  No single invariant
weight per nonzero vector can give total weight one in both cases.  The A3
and lollipop computations below exhibit both kernel dimensions inside one OP
calculation, forcing higher-subspace alternating terms.

## 3. Hereditary A2 passes

For `k(1->2)`, all three indecomposables have one-dimensional top and
one-dimensional socle.  Every nonzero local kernel therefore has dimension
one and normalized weight

```text
eta(1,1)=1.
```

Consequently

```text
F_Q=R_Q=R_S=F_S=1+2Z+2Z^2+Z^3.                       (3.1)
```

This explains why a positive character average looks plausible before the
first branching top appears.

## 4. Mandatory control: hereditary A3 fork

Use

```text
a=S1, b=S2, c=S3, x=M12, y=M23, t=M123
```

for `1->2<-3`.  The exact nontrivial Horn rules are

```text
Q: x->a, y->c, t->a, t->c, {x,y}->t;  b isolated,
S: t->x, t->y, x->b, y->b;             a,c isolated. (4.1)
```

All socles are simple.  On the Q side, only `t` has a two-dimensional top;
`x` and `y` hit its two coordinate axes.  If `t` is omitted from a Q-closed
set, its witness kernel has dimension two when neither arm is selected and
dimension one when exactly one arm is selected.  Both arms cannot be selected
because `{x,y}->t`.

Enumerating the fixed points of (4.1) gives the following exact table.  The
last two columns count Q-closed sets whose omitted two-dimensional target is
respectively not partial (normalized factor one) or partial (factor
`1/(K+1)`).

| rank | common closed-set count | factor-one Q states | factor-`1/(K+1)` Q states |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 |
| 1 | 3 | 3 | 0 |
| 2 | 5 | 3 | 2 |
| 3 | 6 | 2 | 4 |
| 4 | 5 | 3 | 2 |
| 5 | 3 | 3 | 0 |
| 6 | 1 | 1 | 0 |

Therefore

```text
F_Q = 1+3Z +(3K+5)/(K+1) Z^2 +2(K+3)/(K+1) Z^3
        +(3K+5)/(K+1) Z^4 +3Z^5+Z^6,

F_S = 1+3Z+5Z^2+6Z^3+5Z^4+3Z^5+Z^6,

F_Q-F_S = -2K Z^2(1+Z)^2/(K+1).                     (4.2)
```

The defect is nonzero for every finite field.  Notice that the ordinary OP
profiles in (4.2) do agree; what fails is exactly the positive witness-size
refinement which a normalized Fourier transport would preserve.

## 5. Mandatory control: the lollipop

Let

```text
A=k(1 -a-> 2, x:2->2)/(ax,x^3).
```

Use the seven modules and exact Horn systems of
`2026-07-11-1925-lollipop-leaf-boundary-rotation.md`:

```text
P1, P2, I1, I2, S2, P2B, I2B.
```

I independently recomputed the trace/joint-kernel spaces over `GF(2)` during
this audit; they agree with those Horn systems.  The string graph maps show
that the following coordinate data are field-independent:

- every indecomposable socle is one-dimensional;
- the only two-dimensional tops are those of `I2` and `I2B`;
- on `top(I2)`, one axis is hit by `{P1,I2B}` and the other by `{P2}`;
- on `top(I2B)`, one axis is hit by `{P1}` and the other by
  `{P2,I2,P2B}`.

For a Q-closed set, each omitted two-dimensional top therefore contributes
either factor one (two-dimensional witness kernel) or `1/(K+1)`
(one-dimensional witness kernel).  Exact enumeration of the Horn fixed points
gives:

| rank | exponent 0 | exponent 1 | exponent 2 |
|---:|---:|---:|---:|
| 0 | 1 | 0 | 0 |
| 1 | 2 | 0 | 0 |
| 2 | 1 | 1 | 1 |
| 3 | 0 | 2 | 2 |
| 4 | 0 | 3 | 1 |
| 5 | 1 | 2 | 0 |
| 6 | 2 | 0 | 0 |
| 7 | 1 | 0 | 0 |

Here exponent `e` means total normalized factor `(K+1)^(-e)`.  Hence

```text
F_Q = 1+2Z +(K^2+3K+3)/(K+1)^2 Z^2
        +2(K+2)/(K+1)^2 Z^3 +(3K+4)/(K+1)^2 Z^4
        +(K+3)/(K+1) Z^5 +2Z^6+Z^7,

F_S = 1+2Z+3Z^2+4Z^3+4Z^4+3Z^5+2Z^6+Z^7,

F_Q-F_S = -K Z^2(1+Z)
  [2K(Z^2+Z+1)+2Z^2+3Z+3]/(K+1)^2.                 (5.1)
```

Again the defect is nonzero coefficientwise in the middle ranks for every
finite field, while the unweighted OP profiles agree.

## 6. Reproducible certificate and route verdict

The exact fixed verifier is

```text
experiments/op-invariance/normalized_fourier_witness_obstruction.py
```

with paired outputs

```text
data/op-invariance/normalized_fourier_witness_obstruction.json
results/op-invariance/normalized_fourier_witness_obstruction.md
```

and command

```bash
bash tools/uv-run python experiments/op-invariance/normalized_fourier_witness_obstruction.py
```

The script embeds the exact Horn implications and coordinate top-cover data,
enumerates their fixed points, forms the rational functions symbolically in
`K`, and asserts (4.2) and (5.1).  It uses no floating-point arithmetic and is
a fixed killer battery, not a census.

The precise route verdict is:

1. Orthogonal-complement/Fourier duality within each local vector space is
   valid, but the resulting kernel-dimension aggregates on the Q and S sides
   are different.
2. Uniform nonzero-character or nonzero-vector averaging, even normalized by
   the ambient witness-space size, fails already at the A3 fork and again at
   the lollipop.
3. A positive `GL`-invariant single-witness average cannot forget the
   distinction between one- and two-dimensional nonzero kernels.
4. The unique invariant signed full-subspace correction is Gaussian Moebius
   inversion.  After that correction the global comparison is exactly OP,
   not a smaller Hall/MacWilliams identity.
5. A surviving transform must therefore mix several target objects or use
   category-specific higher-extension data.  This calculation does not rule
   out such a nonlocal construction.

## Proposed ledger changes

None without owner instruction.  If recorded, add the normalized
Fourier-witness transform to the exact dead ends: it passes A2 but has defects
(4.2) and (5.1) on the mandatory A3 and lollipop controls.  Add Proposition
2.1 as a `proved/agent` uniqueness lemma: every `GL`-invariant exact local
subspace repair is the existing Gaussian Moebius expansion, so its aggregate
comparison remains OP-strength.
