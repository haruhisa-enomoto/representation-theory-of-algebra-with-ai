Date: 2026-07-20T18:16:27+09:00
Agent: codex; core corner-cover proof by subagent `/root/alpha_probe`, audited by codex
Type: theorem
Strand: three-geometry interaction / TP-EX

# Exact tight-pair alpha defect for homogeneous Nakayama algebras

For a finite convex geometry, write `alpha` for the maximum size of the
extreme set of a closed set. For `L_Q,L_S,L_I`, write the corresponding
values as `alpha_Q,alpha_S,alpha_I`, and set

    delta = alpha_Q+alpha_S-alpha_I.                              (1)

This note determines all four quantities for homogeneous linear and cyclic
Nakayama algebras over an arbitrary field.

## 1. The formula

Let

    A_(n,r) = k(1->2->...->n)/J^r,       n,r>=1.                 (2)

For `r>=n`, this is the equioriented hereditary algebra. Let also

    C_(n,r) = k(1->2->...->n->1)/J^r,    n,r>=1.                 (3)

**Theorem NAK-alpha.** For both (2) and (3),

    alpha_Q = alpha_S = n,
    alpha_I = 2n-ceil(n/r),
    delta   = ceil(n/r).                                         (4)

Thus `alpha_I=2n-1` in the hereditary linear case `r>=n`; the defect need
not be one in truncated Nakayama families.

## 2. Linear corner-cover proof

The indecomposables of `A_(n,r)` are intervals

    [i,j],  1<=i<=j<=n,  j-i+1<=r.                              (5)

Regard `[i,j]` as the cell `(i,j)` in a truncated triangular band. An
epimorphism from a direct sum onto `[i,j]` has an epimorphic summand: the
target has simple top, so every proper image lies in its radical. The
epimorphic indecomposable sources are exactly `[i,j']` with `j'>=j`.
Therefore a member `(i,j)` of a set `F` is q-active, meaning
`(i,j) notin q(F minus {(i,j)})`, precisely when it is the rightmost
selected cell of row `i`. Dually it is s-active precisely when it is the
topmost selected cell of column `j`, i.e. has the smallest selected first
endpoint in that column.

A closure-independent set for q has at most one cell in each row, and the
simples attain `n`; hence `alpha_Q=n`. Dually `alpha_S=n`.

Write `R(F)` for the rightmost row cells and `C(F)` for the topmost column
cells. Since `h=q meet s`, a set `F` is h-independent precisely when

    F = R(F) union C(F).                                         (6)

Let `m_R,m_C` be the numbers of empty rows and columns, and let
`c=|R(F) intersect C(F)|` be the number of mutual corners. Then

    |F| = 2n-(m_R+m_C+c).                                        (7)

For every occupied row `i`, start at its rightmost cell `(i,j)`. If this is
not a corner, column `j` has a topmost cell `(i',j)` with `i'<i`; move to
the rightmost cell of row `i'`. The second endpoint weakly increases while
the first strictly decreases, so the process terminates at a corner `(a,b)`.
The interval `[a,b]` contains the original row index `i` and has length at
most `r`. Hence the corner intervals, together with the `m_R` singleton
indices of empty rows, cover `{1,...,n}`. Therefore

    n <= r*c+m_R <= r(c+m_R),
    c+m_R >= ceil(n/r).                                          (8)

Equations (7)--(8) give `|F|<=2n-ceil(n/r)`.

For equality, partition `{1,...,n}` into `ceil(n/r)` consecutive blocks
`[a,b]` of length at most `r`. In a block take the hook

    {[a,j] : a<=j<=b} union {[i,b] : a<=i<=b}.                   (9)

Every member is topmost in its column or rightmost in its row. A block of
length `d` contributes `2d-1`, so the union of the hooks is h-independent
of size `2n-ceil(n/r)`. This proves (4) for (2).

## 3. Cyclic corner-cover proof

The indecomposables of `C_(n,r)` are uniserial modules `M(i,l)` with top
`S_i` and length `1<=l<=r`; the socle is read cyclically. The simple-top
argument shows that q-active means longest among selected modules with a
fixed top. Dually, s-active means longest among selected modules with a
fixed socle. Thus `alpha_Q=alpha_S=n`, and (6)--(7) hold with cyclic top
rows and socle columns.

Starting at a row-longest module, failure to be column-longest supplies a
strictly longer selected module with the same socle. Passing to the
row-longest module with its new top weakly increases length again. Every
non-corner step strictly increases length, so the process terminates at a
corner. Successive longer modules contain the original top somewhere in
their cyclic composition series. A corner of length at most `r` contains at
most `min(r,n)` distinct simples. Corner supports together with missing-top
singletons therefore cover all `n` simple vertices, giving

    c+m_R >= ceil(n/min(r,n)) = ceil(n/r).                       (10)

The last equality uses that both values are one for `r>=n`. Consecutive
blocks around the cycle and the short-arc hooks (9) attain equality. This
proves (4) for (3), including `r>n`; no thin-module hypothesis is used.

## 4. Tight-pair interpretation

Claim 46 gives

    ex_h(X)=sp(qX) union si(sX).                                 (11)

Thus the corner count `c` in the proof is exactly the unavoidable overlap
of the two one-sided extreme sets, while empty rows and columns measure loss
from the one-sided maxima. Formula (4) says that the minimum total
compatibility defect is the block-cover number `ceil(n/r)`.

## Canonical implications

- O9's alpha-defect problem is solved for all homogeneous linear and cyclic
  Nakayama algebras over every field.
- The defect is unbounded: taking `n` large with fixed `r` gives
  `delta=ceil(n/r)`.
- The remaining hereditary problem is an arbitrary-orientation path
  statistic; it is not governed solely by rank.
