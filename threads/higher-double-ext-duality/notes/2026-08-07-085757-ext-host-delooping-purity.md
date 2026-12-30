Date: 2026-08-07T08:57:57+09:00
Agent: codex
Type: proof

# Ext hosts force higher evaluation injectivity and delooping purity

## Statement

Let `Lambda` be a two-sided Noetherian semiperfect ring and let `n >= 1`.
Modules are finitely presented.  For a right module `X` and a left module
`Y`, write

```text
E(X)  = Ext_Lambda^n(X,Lambda),
E'(Y) = Ext_{Lambda^op}^n(Y,Lambda).
```

Let `M` be a right module of grade `n`, put `N=E(M)`, and assume
`grade_{Lambda^op} N >= n`.  Let `i:L -> N` be a monomorphism from a
nonzero left module satisfying `grade_{Lambda^op} L >= n`.  Then:

1. the higher evaluation
   `sigma_n(L):L -> E(E'(L))` is a monomorphism;
2. `grade_{Lambda^op} L=n`; and
3. if

   ```text
   Ext_Lambda^{n-1}(E'(L),Lambda)=0,
   ```

   then `Sigma^n Omega^n L` is torsionfree and
   `dell_{Lambda^op}(L) <= n`.

Consequently, if `Lambda` is `n`-Gorenstein in Auslander's sense and `M`
has grade `n`, then every nonzero submodule `L` of
`Ext_Lambda^n(M,Lambda)` has grade exactly `n` and delooping level at most
`n`.  In particular, `Ext_Lambda^n(M,Lambda)` is pure of grade `n`.

## Proof

The proved higher double-Ext triangle identity
[`paper-conjecture-resolutions:2`](../../paper-conjecture-resolutions/CLAIMS.md)
gives

```text
E(sigma_n(M)) sigma_n(N) = id_N.
```

Thus `sigma_n(N):N -> E(E'(N))` is a split monomorphism.

The higher evaluations are the bottom-cohomology edge maps of the natural
derived biduality unit.  They are therefore natural on modules of grade at
least `n`; this is also the grade-`>=n` extension of the construction used
by Gelinas at arXiv:2004.04828v1, `depth.tex`, lines 1130--1136.  Naturality
for `i:L -> N` gives the commutative square

```text
L  ----------------sigma_n(L)---------------> E(E'(L))
| i                                           | E(E'(i))
v                                             v
N  ----------------sigma_n(N)---------------> E(E'(N)).
```

The composite along the lower-left route is a monomorphism because both
`i` and `sigma_n(N)` are monomorphisms.  Hence `sigma_n(L)` is a
monomorphism.  If `E'(L)` were zero, its target would be zero, contradicting
`L != 0`.  Therefore `Ext_{Lambda^op}^n(L,Lambda) != 0`; together with
`grade_{Lambda^op} L >= n`, this proves `grade_{Lambda^op}L=n`.

Gelinas's higher Auslander--Bridger sequence, applied to the left module
`L`, says that `Sigma^n Omega^n L` is torsionfree exactly when

```text
Ext_Lambda^{n-1}(E'(L),Lambda)=0
```

and `sigma_n(L)` is injective (arXiv:2004.04828v1, `depth.tex`, lines
1034--1044).  Both now hold, so `Sigma^n Omega^n L` is torsionfree.
Gelinas's torsionfreeness criterion then gives
`dell_{Lambda^op}(L) <= n` (`depth.tex`, lines 654--673).

Finally suppose that `Lambda` is `n`-Gorenstein.  Auslander's strong-grade
characterization gives

```text
s.grade_{Lambda^op} Ext_Lambda^n(X,Lambda) >= n,
s.grade_Lambda Ext_{Lambda^op}^n(Y,Lambda) >= n
```

for all finitely presented `X` and `Y`; see Huang,
arXiv:math/0409161v2, lines 65--90.  Thus every nonzero `L <= N` has
`grade_{Lambda^op}L >= n`, and `E'(L)` has grade at least `n`, which in
particular supplies the required degree-`n-1` vanishing.  The preceding
argument applies to every such `L`.

## Consequences and comparison

### 1. A hosted simple-module criterion

Let `S` be a nonzero simple left module.  It is enough for
`dell_{Lambda^op}(S) <= n` that:

- `S` embeds into `Ext_Lambda^n(M,Lambda)` for some grade-`n` module `M`
  whose Ext module has opposite grade at least `n`;
- `grade_{Lambda^op}S >= n`; and
- only the adjacent obstruction
  `Ext_Lambda^{n-1}(Ext_{Lambda^op}^n(S,Lambda),Lambda)` vanishes.

This replaces Gelinas's full first double-Ext grade condition on `S` by
an Ext-host condition plus one adjacent vanishing.  If the hypotheses can
be checked for every simple module, the supremum of the corresponding
integers `n` bounds the delooping level of the ring and hence its opposite
finitistic dimension.

More precisely, suppose every simple left `Lambda`-module `S` has finite
grade

```text
n_S = grade_{Lambda^op} S
```

and, whenever `n_S>=1`, satisfies the following two conditions:

1. there is a grade-`n_S` right module `M_S` with
   `grade_{Lambda^op} Ext_Lambda^{n_S}(M_S,Lambda) >= n_S` and an
   embedding

   ```text
   S -> Ext_Lambda^{n_S}(M_S,Lambda);
   ```

2. the adjacent obstruction

   ```text
   Ext_Lambda^{n_S-1}
     (Ext_{Lambda^op}^{n_S}(S,Lambda),Lambda)
   ```

   vanishes.

When `n_S=0`, the nonzero dual `Hom_{Lambda^op}(S,Lambda)` embeds the simple
module `S` into the left regular module, so `S` is torsionfree and
`dell_{Lambda^op}S=0`.  When `n_S>=1`, the Ext-host theorem gives

```text
dell_{Lambda^op} S <= n_S
```

Thus `dell_{Lambda^op}S<=n_S` for every simple `S`.  Taking suprema and using
Gelinas's general inequalities yields

```text
depth(Lambda^op) = findim(Lambda) = dell(Lambda^op).
```

If `Lambda` is Artinian, the big finitistic dimension lies between the
same lower and upper bounds, so

```text
depth(Lambda^op)
  = findim(Lambda)
  = Findim(Lambda)
  = dell(Lambda^op).
```

Unlike the first non-trivial grade condition, condition (2) asks only for
the outer Ext group in degree `n_S-1`; the host in condition (1) supplies
the missing injectivity of the higher evaluation.

### 2. Finite-level purity

Bjork--Ekstrom purity says that over an Auslander-Gorenstein ring the first
nonzero Ext module `Ext^{grade M}(M,Lambda)` is pure.  Huang records this as
Proposition 3.8 and asks whether it extends to left and right quasi
Auslander-Gorenstein rings (arXiv:math/0409161v2, lines 906--948).  The
argument above recovers the purity theorem conceptually and requires only
the finite `n`-Gorenstein condition at the relevant degree; it also adds
the uniform delooping bound for every nonzero submodule.  A broader novelty
claim remains subject to a dedicated audit of finite-level purity results.

Huang's companion paper *k-Gorenstein Modules*,
arXiv:math/0409177v2, Corollary 3.8 (TeX lines 819--842), characterizes the
`k`-Gorenstein condition by preservation of monomorphisms under the
double-Ext functors in degrees `0 <= i <= k-1`.  It does not include the
endpoint degree `i=k`.  The theorem here does not assert full endpoint
preservation.  Instead, for the structurally relevant monomorphisms
`L -> Ext^k(M,Lambda)` with `grade M=k`, it proves that the endpoint
evaluation map on `L` is monic.  This weaker but sufficient endpoint
phenomenon is exactly where the new triangle identity enters.  The purity
and delooping conclusions have no counterpart in that characterization.

For a left and right quasi `infinity`-Gorenstein ring, the available strong
grade bound for submodules of `Ext^n` is generally only `n-1`.  Therefore
Huang's question is reduced by this method to excluding submodules of grade
exactly `n-1`; the present proof does not silently assume that missing step.

## Computational reconnaissance

Disposable QPA searches looked for a strict hosted-simple example in which
the adjacent obstruction vanishes but a lower double-Ext group does not.
No example occurred among:

- all 178 ordered quadratic-monomial presentations on four vertices;
- 30,000 sampled ordered quadratic-monomial presentations on five vertices
  in degree two (3,976 hosted simples); or
- 30,000 sampled presentations on five vertices in degree three (316 hosted
  simples); or
- all 4,096 loopless quivers on four vertices with radical square zero,
  including oriented cycles, allowing every source module of length at most
  two (243 hosted simples).

These are bounded negative searches, not evidence that the hosted criterion
collapses to the old full grade condition.  The programs are disposable
scratch files under
`.research-scratch/higher-double-ext-duality/2026-08-07-ext-module/`.

## Canonical implications

- The finite-level Ext-host/delooping-purity theorem is durable claim 1 of
  this thread.
- The active theoretical obstruction for quasi-Auslander purity is the
  possible grade-`n-1` submodule of a degree-`n` Ext image.
