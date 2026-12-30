# Dimension-21 global-dimension-five frontier

Date: 2026-07-25T01:47:37+09:00
Agent: codex, with exact P9 computation by `d20_p4_p6_equality`
Status: proved/agent (filtration, tensor, top-socle, grading, and
syzygy-cycle implications); verified-computationally (complete finite
censuses)

Subsequent update: Claim 169 closes the three arbitrary-field profiles at
`gldim<=5` by all-degree left/right Ext transpose. The frontier reduction
and stronger binary conclusions below retain their original scope; see the
[`Ext-duality closure`](rank-two-dimension21-dimension23-ext-duality-closure.md).

## Result

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with two simple modules,

```text
dim_k A=21, det C(A)=-1, gldim(A)<=5.
```

Up to vertex exchange and opposition, Claim 87 reduces the Cartan and arrow
data to

```text
C=[[3,5],[5,8]],
(m,n) in {(2,2),(3,2),(4,2),(3,3),(4,3),(4,4)}.
```

Exact radical-layer enumeration, all-stage filtration packing, and
tensor-overlap bounds leave exactly three source-indexed profiles:

```text
direct (2,2) P2:
  (2,2);(1,2);(2,2);(1,4);(1,1);(0,1)

direct (2,2) P4:
  (2,2);(1,3);(2,2);(1,3);(1,1);(0,1)

direct (2,2) P9:
  (2,2);(2,3);(3,3);(0,4).
```

Terminal zero layers are omitted. Claim 95 already gives `gldim(A)>4`, so
any finite-global-dimension algebra in this frontier would have global
dimension exactly five.

## Exact reduction

The six arrow pairs have respectively

```text
(2,2)  10 profiles
(3,2)  14 profiles
(4,2)   4 profiles
(3,3)  21 profiles
(4,3)  10 profiles
(4,4)   9 profiles
total   68 profiles.
```

For both `A` and `A^op`, both simples, and every possible terminal degree
one through five, the maintained all-stage filtration system gives

```text
integral systems                 1,360
preinfeasible                      272
solver calls                     1,088
infeasible                       1,003
feasible                            85
GLPK/CBC status mismatches           0
two-sided profile survivors          7.
```

The odd-degree overlap capacity removes direct `(3,2)` P1 and direct
`(3,3)` P8. Applying the maintained adjacent overlap capacity in every
degree shows that direct `(2,2)` P1 and P3 are not realizable radical
profiles. The general two-window bound of Claim 128 removes no further
case, leaving P2, P4, and P9 above.

This is a field-independent necessary-profile reduction. It does not assert
that any of the three profiles is realizable.

## First binary reduction

Over `GF(2)`, exact homogeneous quotient-dual flag enumeration gives

```text
profile   raw flags   GL(2,2)^2 orbits
P2                0                   0
P4              279                  13
P9            3,321                 123.
```

For P2, 525 quadratic flags exist, but none admits its required
third radical layer. Thus P2 is impossible over `GF(2)` before filtered
tails. The binary dimension-21 frontier is P4 and P9.

## Complete binary P4 closure

The 13 P4 homogeneous orbits have six tail coordinates each, giving 832
representative raw tails. Exact two-sided filtered ideals leave exactly 200
dimension-21 tails; cubic arrow lifts reduce them to 32 cover classes.
Their exclusive structural classification is

```text
path-length graded       13
quadratic top-socle       7
positive arrow weight    10
QPA residual              2.
```

QPA verifies the two residuals as admissible dimension-21 quotients of
Loewy length seven with Cartan matrix `[[3,5],[5,8]]`. Each has a
reverified indecomposable syzygy-summand two-cycle. Hence every binary P4
algebra has infinite global dimension.

## Complete binary P9 closure

The 123 P9 homogeneous orbits have four tail coordinates each, giving 1,968
representative raw tails. Every tail is dimension-21 flat. Cubic arrow
lifts reduce the box to a sufficient 274-class cover, with exclusive
classification

```text
path-length graded              123
positive arrow weight           100
recursive Saorin guard only       9
QPA residual                     42.
```

QPA verifies all 42 residuals as admissible dimension-21 quotients of
Loewy length five with the target Cartan matrix. Reverified
indecomposable-syzygy-summand cycles have lengths one once and two in the
other 41 cases. Hence every binary P9 algebra has infinite global
dimension.

Together with the P2 homogeneous impossibility, this proves that no
split-basic two-simple dimension-21 determinant-`-1` algebra over `GF(2)`
has global dimension at most five.

## Artifacts and commands

The exact certificates are

- `frontier.json`;
- `odd-overlap.json`;
- `all-degree-overlap.json`; and
- `window-overlap.json`;
- `binary homogeneous flags`;
- `P4 census`;
- `P4 QPA audit`;
- `P9 final audit`.

The programs are in
[`rank-two-dimension21-gldim5`](../../experiments/cartan-determinant-counterexample/rank-two-dimension21-gldim5/).
The complete filtered-box programs are in
[`rank-two-dimension21-p4-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension21-p4-gf2/)
and
[`rank-two-dimension21-p9-gf2`](../../experiments/cartan-determinant-counterexample/rank-two-dimension21-p9-gf2/).
Run from the repository root:

```text
DIR=experiments/cartan-determinant-counterexample/\
rank-two-dimension21-gldim5

uv run python $DIR/frontier.py --output <frontier.json>
uv run python $DIR/odd_overlap_capacity.py \
  --frontier <frontier.json> --output <odd-overlap.json>
uv run python $DIR/all_degree_overlap.py \
  --overlap-frontier <odd-overlap.json> \
  --output <all-degree-overlap.json>
uv run python $DIR/window_overlap.py \
  --input <all-degree-overlap.json> --output <window-overlap.json>
uv run python experiments/cartan-determinant-counterexample/\
rank-two-gf2-homogeneous-flag-cost.py \
  --input <all-degree-overlap.json> --output <homogeneous-flags.json>

uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension21-p4-gf2/census.py \
  --source data/cartan-determinant-counterexample/\
rank-two-dimension21-gldim5-gf2-homogeneous-flags.json \
  --output data/cartan-determinant-counterexample/\
rank-two-dimension21-p4-gf2-census.json
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension21-p4-gf2/qpa_audit.py \
  --census data/cartan-determinant-counterexample/\
rank-two-dimension21-p4-gf2-census.json \
  --output data/cartan-determinant-counterexample/\
rank-two-dimension21-p4-gf2-qpa-audit.json

uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension21-p9-gf2/capacity.py
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension21-p9-gf2/census.py
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension21-p9-gf2/qpa_audit.py
uv run python experiments/cartan-determinant-counterexample/\
rank-two-dimension21-p9-gf2/final_audit.py
```

The run used Python 3.12.11, GLPK 5.0, and CBC 2.10.7. The integral
filtration computations use both GLPK and CBC as exact integer-feasibility
status oracles; all 1,128 paired calls in the main and overlap stages agree.
The computation is deterministic.

## Remaining scope

The binary dimension-21 `gldim<=5` box is closed. The three
arbitrary-field profiles remain separate scopes.
