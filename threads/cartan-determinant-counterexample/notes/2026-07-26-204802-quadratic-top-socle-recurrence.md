# Exact quadratic top-socle recurrence

Date: 2026-07-26T20:48:02+09:00

Agent: codex

Status: proved/agent

## Statement

Let `A=kQ/I` be a finite-dimensional split-basic algebra whose loopless
ordinary quiver has vertices `0,1`. Write

```text
X = kQ_1(0,1),       Y = kQ_1(1,0),
R0 = I intersect kQ_2(0,0) <= X tensor Y,
R1 = I intersect kQ_2(1,1) <= Y tensor X.
```

Define the full-factor spaces

```text
L_X(R0) = {x in X : x tensor Y <= R0},
R_Y(R0) = {y in Y : X tensor y <= R0},
L_Y(R1) = {y in Y : y tensor X <= R1},
R_X(R1) = {x in X : Y tensor x <= R1}.
```

If any one of

```text
R0 intersect (X tensor L_Y(R1)),
R1 intersect (Y tensor L_X(R0)),
R0 intersect (R_X(R1) tensor Y),
R1 intersect (R_Y(R0) tensor X)
```

is nonzero, then a vertex simple is a direct summand of its own second
syzygy on the right or left. Consequently `gldim(A)=infinity`.

## Proof

Consider first a nonzero

```text
rho in R0 intersect (X tensor L_Y(R1)).
```

Choose a basis `(x_a)` of `X` and write

```text
rho = sum_a x_a rho_a,       rho_a in L_Y(R1).
```

Because `I` is admissible, a nonzero pure quadratic relation cannot lie in
`JI+IJ`; hence `rho` is a minimal relation. In the minimal right-projective
resolution of `S0`, its relation vector

```text
v=(rho_a)_a in Omega^2(S0)
```

is therefore nonzero modulo `Omega^2(S0)J`. For every `x in X`,

```text
rho_a x in R1 <= I,
```

so `vJ=0`. Thus `kv` is a copy of `S0` contained in the socle but not in the
radical of `Omega^2(S0)`. A simple submodule not contained in the radical
splits: take the inverse image of a complementary summand in the semisimple
top. Therefore

```text
S0 | Omega^2(S0).
```

Finite projective dimension is impossible, since a finite value `n` would
give

```text
n = pd(S0) <= pd(Omega^2(S0)) = n-2.
```

The second displayed intersection gives the same right-module argument at
vertex `1`. The last two are the corresponding first two intersections for
`A^op`, so they give the left-module recurrences. In every case the global
dimension is infinite.

## Runner certificate

For a filtered minimal relation basis over `GF(2)`, the pure quadratic spaces
`R0,R1` are recovered exactly as the kernels of all higher-tail coefficient
maps. Tail coordinates retain their target degree, so components in
different radical layers cannot cancel spuriously. The four intersections
are then exact binary linear algebra.

The autonomous runner applies the positive-weight screen first. On each
remaining filtered-isomorphism representative it stores the recovered
quadratic spaces and all four intersection bases; artifact validation
recomputes the certificate from the serialized relations.

On the maintained `D=20` presentation/QPA benchmark, the screen closes 25 of
236 representatives before QPA. Thirteen of those would otherwise reach
bounded homology and twelve would close only after QPA Gröbner reduction.

Evidence:

- [`filtered.py`](../../../lib/cartan_rank_two/filtered.py)
- `cartan-hunt-medium-theory-screen-benchmark.json`

## Canonical implications

- Add the general recurrence as Claim 42.
- Use it as a bound-independent pre-QPA closure in the binary rank-two runner.
