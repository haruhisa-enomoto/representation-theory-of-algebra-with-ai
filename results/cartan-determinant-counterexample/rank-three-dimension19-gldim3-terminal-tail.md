# Rank-three dimension-19 terminal-tail closure

Date: 2026-07-24T19:00:03+09:00
Agent: codex, with independent proofs and exact arithmetic audits by
`rank2_g4_theory` and `rank3_terminal_tail_audit`
Status: proved/agent (terminal-tail reduction);
verified-computationally (exact profile census)

## Result and scope

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly three simple modules. If

```text
dim_k A <= 19,       det C(A) = -1,
```

then

```text
gldim(A) > 3.
```

This is a strict bounded-global-dimension exclusion. It does not assert that
`A` has infinite global dimension, and it does not include nonsplit basic
algebras.

## Terminal radical-tail obstruction

Claim 96 already closes dimensions at most 18 and reduces the strongly
connected dimension-19 case to 141 exact numerical radical-layer profiles.
For a simple `S_s`, write the terminal part of a hypothetical minimal
resolution of length at most three as

```text
0 -> Q_3 -> Q_2 -> Q_1 -> Q_0 -> S_s -> 0.
```

Let `b_v` be the multiplicity of `P_v` in `Q_2`. With repository conventions,
Euler gives the multiplicity of `P_v` in `Q_3` as

```text
b_v + sigma_v,       sigma_v=(I-R-C^(-T))(s,v).
```

Claim 96 supplies a nonempty integer box

```text
ell_v <= b_v <= u_v,       ell_v=max(0,-sigma_v).
```

The terminal differential is injective, and minimality places its image in
`JQ_2`. Restricting it gives an injection

```text
JQ_3 -> J^2Q_2.
```

For every simple `S_j`, comparison of composition multiplicities therefore
requires

```text
sum_v (b_v+sigma_v)[JP_v:S_j]
 <= sum_v b_v[J^2P_v:S_j].                       (1)
```

Since

```text
[JP_v:S_j]-[J^2P_v:S_j]=R(v,j),
```

the left side minus the right side in (1) is

```text
T_sj(b)
 = sum_v b_v R(v,j)
   + sum_v sigma_v(C(j,v)-delta_jv).              (2)
```

Every coefficient of `b_v` in (2) is nonnegative. Thus `T_sj` is smallest at
the coordinatewise lower bound `b=ell`. If `T_sj(ell)>0`, the entire Claim-96
Betti box is impossible. Conversely, `ell` itself passes this particular
tail test whenever every value is nonpositive. The screen therefore needs
one extremal evaluation per simple row, rather than enumeration of every
Betti vector.

## Exact dimension-19 census

The 141 Claim-96 profiles lie over 44 `(C,R)` pair orbits and three Cartan
orbits, with arrow distribution

```text
total arrows       7    8    9   10   11
profiles           8   38   54   33    8.
```

On `A` itself, the depth-one terminal-tail screen excludes 130 profiles and
leaves 11. On `A^op`, it excludes all 141 profiles. More precisely, in every
opposite profile the resolution row `s=0` violates the `S_1` coordinate:

```text
slack [J^2Q_2:S_1]-[JQ_3:S_1]     -1    -2
profile count                         65    76.
```

The slack depends only on `(C,R)`: among the 44 pair orbits, 22 have slack
`-1` and 22 have slack `-2`. Sequential two-sided screening gives

```text
excluded on A                         130
excluded on A^op after surviving A     11
not excluded                            0.
```

Finite left and right global dimensions of a finite-dimensional algebra
agree, so applying the same necessary test to `A^op` is legitimate. The
argument uses only integer Betti bounds, minimality, exactness, and radical
composition multiplicities; it is independent of the coefficient field and
allows arbitrary filtered higher relation tails.

## Verification and implementation

The maintained computation loads the exact 141-profile Claim-96 artifact,
rechecks both old module-side screens, evaluates the new extremal
terminal-tail inequalities independently on `A` and `A^op`, and stores every
profile-level certificate.

- Program:
  [`rank-three-dimension19-gldim3-terminal-tail.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension19-gldim3-terminal-tail.py)
- Machine-readable result:
  `rank-three-dimension19-gldim3-terminal-tail.json`
- Maintained screen:
  [`profiles.py`](../../lib/cartan_search/profiles.py)
- Backend: deterministic Python integer arithmetic, Python `3.12.11`
- Field scope: arbitrary
- Nondeterminism: none in mathematical output or ordering
- Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-three-dimension19-gldim3-terminal-tail.py \
  --output data/cartan-determinant-counterexample/rank-three-dimension19-gldim3-terminal-tail.json
```

Two independent implementations reconstructed the Claim-96 Betti boxes,
checked all matrix orientations, and reproduced the complete `130+11`
partition. One also exhaustively enumerated all 6,594 opposite-side Betti
vectors as a redundant check; none of the 846 vectors in the decisive
simple-zero rows passes.

## Canonical implications

- Extend the arbitrary-field exactly-three-simple `gldim>3` boundary through
  dimension `19`.
- Remove all 133 post-Claim-103 higher-arrow binary profiles from the live
  `G=3` search; the structural theorem is stronger and field-independent.
- Retain the terminal radical-tail extremal test as a rank-generic screen for
  the next three-simple bounded frontier.
