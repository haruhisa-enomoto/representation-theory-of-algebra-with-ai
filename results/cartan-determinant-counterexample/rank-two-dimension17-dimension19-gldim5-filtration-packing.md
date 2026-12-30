# Rank-two dimensions 17 and 19 at global dimension at most five

Date: 2026-07-24T23:49:50+09:00
Agent: codex, with an independent mathematical audit by
`g5_polytope_audit`
Status: proved/agent (filtration-packing reduction);
verified-computationally (exact profile systems)

## Result and scope

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly two simple modules and `det C(A)=-1`.

- If `dim_k A=17`, then `gldim(A)>5`.
- If `dim_k A=19`, then `gldim(A)>5`.

These are bounded-global-dimension statements. They do not assert infinite
global dimension and do not cover nonsplit algebras.

At dimension 17 the exact direct-`(3,2)` radical-layer arithmetic has three
profiles; the new computation excludes all three. Claim 67 already makes
the other direct-`(4,2)` stratum impossible over every field.

At dimension 19 the computation starts from the complete exact census of
100 necessary profiles over all ten normalized arrow pairs. The new
filtration screen leaves eight profiles. Seven lie in direct `(3,1)` and
one in direct `(4,1)`; Claims 73 and 74 already make all eight impossible
over every field.

## All-stage radical-filtration packing

For a minimal projective resolution of a simple, write

```text
M_t=Omega^t(S),       Q_t=sum_v b_t(v)P_v,
w_t(j)=[M_t:S_j].
```

The exact Grothendieck-group recurrence is

```text
w_(t+1)=b_t C^T-w_t.
```

Let

```text
T_p(j,v)=[J^pP_v:S_j],
H_p=T_p-T_(p+1),
x_(t,p)(j)=[J^pM_t:S_j].
```

The projective-cover property and radical-layer quotients give

```text
x_(t,0)=w_t,                 x_(t,1)=w_t-b_t,
0 <= x_(t,p)-x_(t,p+1) <= b_t H_p.
```

For

```text
0 -> M_(t+1) -> Q_t -> M_t -> 0,
```

the kernel of `J^pQ_t -> J^pM_t` is the actual intersection
`M_(t+1) intersect J^pQ_t`. Minimality gives

```text
J^(p-1)M_(t+1)
  <= M_(t+1) intersect J^pQ_t
  <= M_(t+1).
```

Taking composition multiplicities yields the necessary packing interval

```text
b_t T_p-w_(t+1)
  <= x_(t,p)
  <= b_t T_p-x_(t+1,p-1).
```

The first syzygy and a terminal projective syzygy have known tails:

```text
x_(1,p)=T_(p+1)(-,S),        x_(d,p)=b_d T_p.
```

The maintained system combines these inequalities with nonnegative integral
Betti rows, exact termination, projective-cover bounds, the radical-profile
upper bound on `b_2`, forced diagonal quadratic relations, and every
radical-power inequality from the terminal injection. Feasibility is only a
necessary numerical condition; it does not construct a module.

## Exact computation

The exact scope contains 103 profiles: three at dimension 17 and all 100 at
dimension 19. Both module sides, both simples, and terminal degrees
`1,...,5` give 2,060 systems:

```text
constant pre-infeasibilities       412
solver calls per solver          1,648
GLPK infeasible                  1,528
GLPK feasible                      120
CBC status mismatches                 0.
```

No dimension-17 profile has a feasible degree for both left simples. At
dimension 19 the only profile-level filtration survivors are

```text
direct (3,1): P1, P3, P6, P7, P8, P10, P12
direct (4,1): P1.
```

Claims 73 and 74 close exactly these strata by field-independent structural
arguments. Hence no profile remains.

## Implementation and verification

- Reusable system:
  [`finite_pd.py`](../../lib/cartan_search/finite_pd.py)
- Program:
  [`rank-two-dimension17-dimension19-gldim5-filtration-packing.py`](../../experiments/cartan-determinant-counterexample/rank-two-dimension17-dimension19-gldim5-filtration-packing.py)
- Machine-readable result:
  `rank-two-dimension17-dimension19-gldim5-filtration-packing.json`
- Exact dimension-19 profile source:
  `rank-two-dimension19-profile-audit.json`
- Backend: Python `3.12.11`, GLPK `5.0`, CBC `2.10.7`
- Coefficient field: arbitrary; every constraint is integral and
  characteristic-free
- Nondeterminism: none in mathematical output

Exact command:

```text
/usr/bin/time -f 'external_wall=%e max_rss_kb=%M' \
  uv run python \
  experiments/cartan-determinant-counterexample/rank-two-dimension17-dimension19-gldim5-filtration-packing.py \
  --output \
  data/cartan-determinant-counterexample/rank-two-dimension17-dimension19-gldim5-filtration-packing.json
```

The canonical run took 35.70 seconds internally and 45.76 seconds
externally, with peak RSS 59,960 KiB. GLPK spent 6.80 seconds in solver
subprocesses; CBC independently solved the same 1,648 serialized integer
systems in 25.09 seconds and matched every status.

An independent audit checked the filtration-intersection lemma, all indices
and boundaries, and that only the terminal differential is treated
injectively. Maintained tests accept actual projective resolutions of
lengths one and three and reject a hand-checkable dimension-17 degree-five
system. A separate regression covers GLPK's integer-infeasibility status.
