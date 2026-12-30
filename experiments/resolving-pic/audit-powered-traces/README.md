# audit-powered-traces

Independent exact test (2026-12-27) of two "powered trace" congruences for
bimodules over a finite-dimensional algebra A over F_p. Written from the bare
definitions only, without reading the repository's notes on the proof.

## Files

- `audit_powered_traces.py` — the test. Exact arithmetic only.
- `summarize.py` — prints compact tables from `results/results_*.json`.
- `results/` — JSON and logs written by the runs.

## Rerun

From the repository root (each run takes about 2 minutes on 20 cores):

```
uv run python experiments/resolving-pic/audit-powered-traces/audit_powered_traces.py --p 2
uv run python experiments/resolving-pic/audit-powered-traces/audit_powered_traces.py --p 3
uv run python experiments/resolving-pic/audit-powered-traces/audit_powered_traces.py --p 5
uv run python experiments/resolving-pic/audit-powered-traces/summarize.py
```

Optional larger Identity 2 cases (measured 1.5 and 2.5 minutes; memory-heavy,
dense matrices of size about 12500):

```
uv run python experiments/resolving-pic/audit-powered-traces/audit_powered_traces.py --p 2 --alg A2 --M A+AA --n 4 --skip-id1 --dcap 13000 --tag big_id2_A2_p2_n4
uv run python experiments/resolving-pic/audit-powered-traces/audit_powered_traces.py --p 5 --alg A3 --M A+AA --n 5 --skip-id1 --dcap 13000 --tag big_id2_A3_p5_n5
```

The seed is fixed (`--seed`, default 20261227), so runs are reproducible.

## What is tested

Notation: `[Y] = Y/span{ay - ya}`; `t_n(F) = trace(Fhat^n) mod p^(r+1)` for
`n = p^r` and an integer lift `Fhat`; `T(f)` the left partial trace on `[X]`
defined with left coordinates `(m_i, f_i)` of M; `tau_n(f)` on `[M^n (x)_A X]`
(apply f to the last two factors, rotate the last M to the front); `rho_j` the
rotation on `[M^j]`.

- Identity 1: `t_n(T(f)) = t_n(tau_n(f)) mod p^(r+1)` for every bimodule map
  `f: M(x)X -> X(x)M` factoring through a projective bimodule.
- Identity 2: for `M = A + P`, `P` a nonzero projective bimodule,
  `t_n(L) = dim[M] + t_n(rho_n) - t_n(rho_{n+1}) mod p^(r+1)`, `L = T(id_M)`.

Algebras: `A1 = F_p[x]/(x^2)`; `A2` = quiver `1 <-> 2` with rad^2 = 0 (basis
e1, e2, a, b); `A3` = upper triangular 2x2 matrices.
Bimodules M: `AA = A(x)_k A`; `A+AA`; `A+P(e,e') = A + Ae(x)_k e'A`; `tw` =
regular bimodule with right action twisted by an automorphism (A1: x -> 2x,
only p > 2; A2: swap of the two vertices); `tw+AA`.
X is `A` or `M`. (p, n) in {(2,1), (2,2), (2,4), (3,1), (3,3), (5,1), (5,5)}.

Test maps for Identity 1: half of the trials draw f uniformly from the whole
space of maps factoring through a projective bimodule (a sum of dim(X(x)M)
composites `MX -> A(x)A -> XM`); the other half are sums of 1–4 random
composites.

Negative controls (f not required to factor through a projective): the
canonical isomorphism `M(x)A -> A(x)M`, and random bimodule maps `MX -> XM`.
Sensitivity control: `T(f)` paired with `tau_n(f')` for a different `f'`.

Identity 2 is also evaluated for M outside its hypothesis (`AA`, `tw`,
`tw+AA`); these rows are informative only.

## How it is computed

- Bimodules are F_p^d with matrices for left and right multiplication.
- Two constructions of `Y (x)_A Z`:
  - `lit`: the literal quotient of `Y (x)_k Z` by the balancing relations.
    Used whenever one tensor step has k-level dimension at most 3000.
  - `free`: for Z left-free with left basis `m_1..m_r`, `Y^r` via
    `y(x)z -> (y f_i(z))_i`. Used only for larger cases. Every `free` tensor
    product with k-level dimension at most 2600 is checked against the
    quotient definition (kernel = balancing relations, induced actions).
- `tau_n` and `rho_j` are computed through "prepend" maps on left-nested
  tensor powers. For every case with k-level dimension at most 4200 the result
  is compared with a brute-force evaluation on the plain tensor power
  `M^{(x)_k n} (x)_k X` (this also proves well-definedness on the quotient).
- Asserted or counted on every trial: T(f) and tau_n(f) are well defined on
  the commutator quotients; f is a bimodule map; t_n does not depend on the
  integer lift or on the basis; T(f) does not depend on the left coordinates.

## Size limits

A case is skipped when a tensor product would exceed dimension 4100 (`free`)
and one literal step would exceed k-level dimension 3000. Skipped cases are
listed as `skip` by `summarize.py`. All skipped cases have plain k-level
tensor dimension far above 10^5.
