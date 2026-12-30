# Exact controlled-depth recurrence on P9666 orbit 55

Date: 2026-07-30T07:34:37+09:00

Agent: codex, with independent proof and implementation audits by internal
agents

Status: proved/agent for the controlled-depth principle;
verified-computationally for the exact `GF(2)` orbit-55 family

## Exact scope

Work over `GF(2)`, with left-to-right path multiplication and right modules.
Consider the homogeneous orbit identified by
`P9666_ORBIT55_HOMOGENEOUS_SIGNATURE` in the profile

```text
D36-S042-(2,4)-P9666
Cartan matrix       ((8,9),(9,10))
radical layers      (2,4);(3,4);(3,2);(2,2);(2,2);(2,2);(2,1);(0,1).
```

The exact flat locus has `2^22` points.  Let

```text
M=M_x0,   dim M=(1,1),
x0=1, x1=0, y0=y1=y2=y3=0.
```

There is a Boolean coordinate `z7`, corresponding to physical tail direction
`2^18+2^26`, such that

```text
z7=0  =>  M | Omega^2(M),
z7=1  =>  M | Omega^3(M).
```

Each stratum has `2^21` points.  Thus every raw tail is nonflat or defines an
algebra of infinite global dimension.

## Exact symbolic certificate

The filtration-triangular quotient calculation checks all `157,271` relation
multiples through degree nine.  It selects `37,412` pivot rows; all `119,859`
dependent rows, including `9,218` nontrivial polynomial residuals, reduce to
zero.  The quotient has dimension `36`.

The displayed map

```text
e0A<2> direct_sum e1A<1> -> e0A,
e0 |-> x0 y2,             e1 |-> x1
```

has image dimension vector `(7,8)`.  Its generator images annihilate `M`,
and its polynomial kernel lies in the radical of its source.  Since
`dim(e0A/M)=(7,8)`, this is the minimal projective presentation of
`Omega(M)` on the whole flat chart.  Its kernel `Omega^2(M)` has dimension
vector `(10,11)`.

For Claim 57's coordinate matrices, exact Boolean unit reduction gives

```text
C2 ~ I7  direct_sum diag(z7,z7),
D2 ~ I8  direct_sum column(z7,z7),
T2 ~ I17 direct_sum [z7].
```

Consequently their ranks and pairing multiplicities are

```text
             rank C2   rank D2   rank T2   multiplicity
z7=0             7         8        17          2
z7=1             9         9        18          0.
```

On `z7=1`, the actual top of `Omega^2(M)` is `(2,1)`, not its homogeneous
top `(4,1)`.  Standard coordinate rows give the actual minimal cover

```text
2 e0A direct_sum e1A -> Omega^2(M)
```

of dimension vector `(25,28)`.  Its complete unit-pivot kernel is
arrow-stable and has dimension vector `(15,17)`, so it is `Omega^3(M)` in
every fiber.  On that kernel,

```text
C3 ~ I12,   D3 ~ I13,   T3 ~ I26.
```

Claim 57 therefore gives multiplicity `26-12-13=1` throughout the
`z7=1` stratum.

The top jump is load-bearing.  The particular fixed-common-symbol prefix
argument has two-dimensional homology at both vertices and cannot prove the
depth-three statement.  The actual-top construction above replaces it.

## Controlled-depth principle

Let `X` be a finite Boolean stratum and let an exact polynomial chart describe
a family of algebras and a family `N_x=Omega^r(M_x)`.  Suppose:

1. the rows spanning `N_x J_x` have a complete common unit-pivot reduction,
   and fixed standard coordinate rows complement them;
2. sending the generators of the corresponding vertex projectives to those
   complement rows defines a module map over the chart;
3. its vertex matrices have complete unit-pivot kernels, and the arrow
   matrices preserve the displayed kernel bases.

Then the specialized map is the actual minimal projective cover of `N_x` in
every fiber, and its displayed kernel is `Omega^(r+1)(M_x)`.

Indeed, the complement rows give a basis of `N_x/N_xJ_x`.  The module map is
therefore top-isomorphic and fiberwise surjective by Nakayama, hence a
projective cover.  Unit pivots make the kernels free with specialization
commuting with kernel formation; arrow preservation supplies their displayed
module matrices.  Claim 57 can then be applied fiberwise to those matrices.
Exact residual-rank strata may be treated successively.  A missing unit chart,
top complement, module-map check, kernel check, or positive rank excess gives
no conclusion and must fall through to QPA.

This principle does not assume that a homogeneous syzygy top survives a
filtered deformation.  Orbit 55 is an explicit case where it does not.

## Verification

The maintained phase is

```text
experiments/cartan-determinant-counterexample/
  p9666-orbit55-mixed-recurrence/symbolic_depth.py
```

and writes

```text
data/cartan-determinant-counterexample/
  p9666-orbit55-mixed-recurrence/symbolic_depth.json
```

The exact symbolic run took `49.37` seconds.  The maintained verifier audits
the symbolic certificate and the previous exact eight-point
filtered-action/QPA over-transversal:

```bash
PYTHONPATH=. uv run python \
  experiments/cartan-determinant-counterexample/\
p9666-orbit55-mixed-recurrence/verify.py --reuse --workers 4
```

The reusable Boolean arithmetic, quotient, unit-reduction, kernel, and
coordinate-block operations are in
`lib/cartan_rank_two/symbolic_recurrence.py`; focused tests and a full orbit-2
compatibility replay also passed.

The complete computational manifest is
[`p9666-orbit55-symbolic-depth-recurrence.md`](../../../results/cartan-determinant-counterexample/p9666-orbit55-symbolic-depth-recurrence.md).

## Canonical implications

- Strengthen Claim 56 from an eight-cell mixed-depth replay to a symbolic
  proof on all `2^22` flat tails of orbit 55.
- Extend Claim 58 by the actual-top, unit-pivot controlled-depth principle.
- Do not transport a fixed homogeneous projective cover across a filtered
  stratum when the actual syzygy top has changed.
