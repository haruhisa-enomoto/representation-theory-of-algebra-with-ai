# Rank-three dimension-21 global-dimension-three exclusion

Date: 2026-07-24T21:08:05+09:00
Agent: codex, with independent residual-proof and maintained-computation
audits by `rank3_d21_y2_structure`, `rank3_d21_y3_structure`,
`rank3_d21_y4_grading`, `rank3_d21_residual_proof_audit`, and
`rank3_d21_maintained_audit`
Status: proved/agent (structural reductions);
verified-computationally (exact dimension-21 census)

## Result and scope

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly three simple modules,

```text
dim_k A<=21,       det C(A)=-1.
```

Then

```text
gldim(A)>3.
```

The new computation treats the strongly connected dimension-21 case.
Claim 107 covers dimensions at most 20, and Claim 94 excludes a reducible
dimension-21 quiver through its determinant-minus-one rank-two component.
This is a bounded-global-dimension exclusion, not a proof that every
dimension-21 determinant-minus-one algebra has infinite global dimension.

## Exact numerical frontier

The direct dimension-21 pair census begins with

```text
Cartan weak compositions                         1,562,275
labeled determinant-minus-one Cartan matrices       14,946
labeled strongly connected Cartan-arrow pairs    2,729,868
labeled pairs with nonnegative second syzygies     801,486
labeled pairs with cubic capacity                  655,578.
```

After simultaneous vertex permutations and opposition, the last set has
54,927 pair orbits over 667 Cartan orbits. Exact radical-profile enumeration
then gives

```text
fixed-pair profile occurrences                     335,258
full profile orbits                                 333,500
labeled-profile checksum                          3,976,482
old-screen survivor profile orbits                      493.
```

The 493 survivors lie on 259 pair orbits. The terminal radical-tail screen
excludes 420 on the algebra side and 19 on the opposite side, leaving 54
profile orbits on 26 pair orbits and three Cartan orbits.

The maintained support-level grading test assigns a strictly positive
edge-type weight to 22 of those pairs, covering 42 profile orbits. Every
path that can occur in a relation is included in the grading equations, so
Claim 10 excludes finite global dimension for all 42. Exactly twelve profile
orbits remain.

## The twelve-profile family

All twelve residuals have

```text
C = [[1,1,2],
     [3,1,3],
     [3,2,5]]
```

and are parametrized by `x=0,1,2,3` and `y=2,3,4`:

```text
R_x = [[0,x,3],
       [0,0,1],
       [1,3,0]],

H_1=R_x^T,

H_2 = [[0,1,0],
       [3-x,0,0],
       [0,0,y]],

H_3 = [[0,0,1],
       [0,0,0],
       [0,1,0]],

H_4(2,2)=4-y,
```

with all other entries of `H_4` zero and terminal zero layers omitted.
Here `R_x(source,target)` is the arrow multiplicity and
`H_d(target,source)=dim e_target J^d/J^(d+1)e_source`.

### The four `y=2` profiles

Put `G=gr_J(A)` and write `e_tG_de_s` for the degree-`d` paths from `s`
to `t`. Set

```text
B=e_2G_1e_0,   kc=e_2G_1e_1,
D=kd=e_0G_1e_2, E=e_1G_1e_2.
```

The unique degree-two route from vertex 1 to vertex 0 gives an element
`t=dc` spanning `e_0G_2e_1`. If `W=e_2G_2e_2`, degree-one generation gives

```text
W=Bd+cE.
```

Since `e_0G_2e_0=0`, one has `dB=0`, and hence

```text
e_0G_3e_2=dW=tE.
```

This space is one-dimensional. Choose `e in E` with `t_0=te` nonzero.
The profile also makes `e_2G_3e_1=Bt` one-dimensional and forces

```text
e_2G_4e_2=Bt_0.
```

Associativity gives `b(te)=(bt)e` for every `b in B`, so

```text
dim e_2G_4e_2 <= dim Bt = 1,
```

contrary to the prescribed value two. Thus no algebra realizes any of these
four profiles. This argument takes place in the associated graded algebra,
so filtered relation tails do not affect it.

### The four `y=4` profiles

Here `J^4=0`. Direct path counting gives

```text
R_x^2 = [[3,9,x],
         [1,3,0],
         [0,x,6]].
```

The only nonzero cubic corners are `(target,source)=(0,2)` and `(2,1)`.
The corresponding quadratic-path counts are

```text
R_x^2(2,0)=0,       R_x^2(1,2)=0.
```

Thus a corner supporting a nonzero cubic class contains no quadratic path.
In every other corner all cubic paths already lie in the ideal. Since paths
of length at least four also lie in the ideal, every path-length component of
every relation belongs to the ideal separately. The ideal is therefore
path-length homogeneous. Giving every arrow weight one makes the radical the
positive part, and Claim 10 forces infinite global dimension because the
Cartan determinant is `-1`.

### The four `y=3` profiles

Consider the minimal projective resolution of the simple `S_1`. The sole
arrow leaving vertex 1 goes to vertex 2, so its first projective term is
`Q_1=P_2`. The Euler row is

```text
row_1(C^(-T))=(1,1,-1),
```

and therefore the second and third projective terms satisfy

```text
Q_2 is isomorphic, as a projective sum, to Q_3 plus P_0.       (1)
```

The projective Loewy lengths are

```text
(LL(P_0),LL(P_1),LL(P_2)) =
(3,4,5) for x<3,       (2,4,5) for x=3.
```

If `Q_3` were nonzero, choose a summand of maximal Loewy length `L`.
All summands of `Q_2` have Loewy length at most `L` by (1). The terminal
map `Q_3 -> JQ_2` is minimal, so it kills the nonzero deepest radical layer
of that summand, contradicting injectivity. Hence `Q_3=0` and `Q_2=P_0`.

Exactness would now require a radical injection `P_0 -> P_2`. With
`P_i=Ae_i`, every such map is right multiplication by some
`u in e_0Je_2`. But

```text
dim e_1Ae_0=C(1,0)=3,       e_1J^2e_2=0,
```

the latter because the three arrows `2->1` already exhaust the
three-dimensional corner `e_1Ae_2`. For every `z in e_1Ae_0`, both `z`
and `u` are radical, so `zu=0`. Every map `P_0 -> P_2` therefore has a
three-dimensional kernel and cannot be injective.

This closes all four `y=3` profiles over every field without enumerating
coefficients.

## Verification

The maintained program uses only the reusable rank-three frontier,
terminal-tail, and support-grading APIs. It records all 493 old-screen
survivors with their terminal screens, all 26 post-terminal pair grading
records, and the numerical proof certificate for each of the twelve
residuals.

- Program:
  [`rank-three-dimension21-gldim3-frontier.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension21-gldim3-frontier.py)
- Machine-readable result:
  `rank-three-dimension21-gldim3-frontier.json`
- Reusable frontier:
  [`rank_three_frontier.py`](../../lib/cartan_search/rank_three_frontier.py)
- Reusable terminal screen:
  [`profiles.py`](../../lib/cartan_search/profiles.py)
- Reusable grading screen:
  [`path_gradings.py`](../../lib/cartan_search/path_gradings.py)
- Backend: deterministic Python integer arithmetic and SymPy `1.14.0`,
  Python `3.12.11`
- Field scope: arbitrary

Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-three-dimension21-gldim3-frontier.py \
  --output data/cartan-determinant-counterexample/rank-three-dimension21-gldim3-frontier.json
```

The recorded run took 462.75 seconds internally and peaked at 600,636 KiB.
An independent set-level audit reproduced the exact 493, 54, and 12 profile
sets from the pilot, checked every count and convention, and verified the
three structural closures for all four values of `x`. The 42 support
gradings include the one profile previously separated by Claim 19; its
maintained certificate is the all-ones edge weight. Twelve focused reusable
tests, compilation, and Ruff all pass.

## Canonical implications

- Extend the arbitrary-field exactly-three-simple `gldim>3` boundary through
  dimension 21.
- Any split-basic exactly-three-simple determinant-minus-one algebra of
  global dimension three has dimension at least 22.
- Dimension 22 is the next exactly-three-simple bounded-global-dimension-three
  numerical target.
