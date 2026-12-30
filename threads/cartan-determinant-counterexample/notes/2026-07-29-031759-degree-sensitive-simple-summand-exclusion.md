# Degree-sensitive simple-summand exclusion in rank two

Date: 2026-07-29T03:17:59+09:00

Agent: codex

Status: proved/agent; exact `GF(2)` D29/G6 leverage verified computationally

## Theorem

Let `A` be a nonsemisimple finite-dimensional split-basic algebra with two
simples and finite global dimension `g`. Work on either fixed module side and
use minimal projective covers. Label the simples so that

```text
pd S_r=g,       pd S_s=g-1,       s=1-r.
```

For every finitely generated module `N`,

```text
S_r does not divide Omega^n(N) for n>=1,
S_s does not divide Omega^n(N) for n>=2,
```

whenever the displayed syzygy is nonzero.

More generally, set `epsilon_r=0` and `epsilon_s=1`. If the indicated
syzygies are nonzero and

```text
Omega^q(S_i) divides Omega^n(S_k),
```

then necessarily

```text
q+epsilon_i >= n+epsilon_k.                         (1)
```

The theorem is characteristic-free and determinant-free.

## Proof

For a nonzero syzygy of a finite-projective-dimension module,

```text
pd Omega^n(N)=pd(N)-n<=g-n.
```

Projective dimension is monotone under direct summands. Thus the simple of
projective dimension `g` cannot split from any positive syzygy, while the
simple of projective dimension `g-1` cannot split from a syzygy of degree at
least two. For (1), compare

```text
pd Omega^q(S_i)=g-epsilon_i-q
```

with

```text
pd Omega^n(S_k)=g-epsilon_k-n.
```

The opposite module side is identical. No right- and left-side summand
relations are combined.

## Degree-one profile inequalities

Use the repository convention `C_ij=dim e_iAe_j`, and let `a_j` count arrows
from `j` to `1-j`. If `l,r` index the shorter left and right projectives,
put `t=1-l` and `s=1-r`. Claim 44 identifies `S_r` as the maximal-pd left
simple and the corresponding right simple at `l` as the maximal-pd right
simple.

For a loopless rank-two module with component dimensions `D_j`, top
multiplicities `b_j`, and no direct summand `S_j`, the combined outgoing
arrow map gives

```text
b_j <= a_j(D_(1-j)-b_(1-j)).                        (2)
```

Apply (2) to the first syzygy of the other simple. On the left and right,
respectively, finite global dimension forces

```text
a_r <= a_s(C_ss-1),                                 (L)
a_t <= a_l(C_tt-1).                                 (R)
```

Indeed, `Omega(S_s)` has `a_r` copies of the excluded maximal-pd simple
`S_r` at its top, while its component at `s` has dimension `C_ss-1`;
the combined arrow map on the left module side has `a_s` components. The
right-module assertion is the analogous statement for `Omega(T_t)`.
The crossing of indices is essential: the maximal-pd left simple is indexed
by the shorter right projective, and conversely. In the implementation,
source-indexed layers describe right projectives, so `(R)` is computed
directly and `(L)` from the opposite profile.

## Exact D29/G6 consequence

On the complete 6,004-profile D29/G6 one-or-two-arrow cover, exactly 67
profiles violate `(L)` or `(R)`. All were already closed downstream, so the
119-survivor frontier is unchanged. Placing the constant-time test before
the structural screens reattributes those 67 closures and reduces

```text
prescreens:                 2,440 -> 2,407
GLPK calls:                 2,305 -> 2,278
exact infeasibility audits:   993 ->   976.
```

The paired exact commands are

```bash
PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --pre-degree-one-simple-free \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-pre-degree-one-simple-free-control.json

PYTHONPATH=. uv run python tools/benchmark_cartan_route1_frontier.py \
  --output data/cartan-determinant-counterexample/\
cartan-route1-benchmark-d29-g6-degree-one-simple-free-production.json
```

Both computations used Python 3.12.11, `swiglpk` 5.0.13/GLPK exact rational
LP, Z3 5.0.0 `QF_LIA`, `GF(2)`, rank two, determinant `-1`, dimension 29,
and global-dimension bound six. The population, outcome partition, and work
counts are exact; concurrent machine load makes the wall times
non-evidentiary.

## Canonical implications

- Strengthen Claim 44 by the degree-sensitive simple-summand theorem and
  inequalities `(L)` and `(R)`.
- Route 1 applies the two profile inequalities before structural tensor
  screens.
- The current exact D29/G6 residual remains 119 profiles, with less
  downstream numerical work.
