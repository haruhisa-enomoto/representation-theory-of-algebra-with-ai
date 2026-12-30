# Exactly-three-simple global-dimension-three exclusion through dimension 20

Date: 2026-07-24T20:13:49+09:00
Agent: codex, with independent arithmetic, terminal-tail, grading, symmetry,
implementation, and theorem-scope audits by `rank3_d20_audit`,
`rank3_d20_maintained_audit`, and `rank3_d20_theory_scope_audit`
Status: proved/agent (structural reductions);
verified-computationally (exact dimension-20 census)

## Result and scope

Let `A` be a finite-dimensional split basic algebra over an arbitrary field
with exactly three simple modules. If

```text
dim_k A<=20,       det C(A)=-1,
```

then

```text
gldim(A)>3.
```

This is a strict bounded-global-dimension exclusion. It does not cover
nonsplit algebras or assert infinite global dimension.

## Why the enumerated universe is complete

Claim 104 covers dimensions at most 19. For dimension 20, Claim 2 makes the
ordinary quiver of a hypothetical finite-global-dimension algebra loopless.
If it is reducible, ordering its strongly connected components makes the
Cartan matrix block triangular. Singleton components contribute `[1]`, so
determinant `-1` forces a convex two-vertex component of determinant `-1`.
Its global dimension would be at most three, contradicting Claim 94.
Therefore it suffices to enumerate loopless strongly connected quivers.

For such a quiver the exact arithmetic pipeline enumerates every Cartan
matrix and every arrow-multiplicity matrix allowed by the Cartan corners,
then imposes:

- nonnegative second-syzygy composition vectors on both module sides;
- enough corner capacity for `J^3!=0`;
- every radical-layer corner budget and product-splitting bound;
- filtered relation-capacity upper bounds;
- Euler and maximal-projective terminal constraints on both sides.

All of these are necessary conditions over an arbitrary field. The
relation-capacity step is the Claim-96 radical-filtered argument, not a
realizability assertion for the numerical profiles.

## Exact dimension-20 census

The pair stage gives

```text
Cartan compositions                              1,081,575
labeled determinant-minus-one Cartans                9,456
strongly connected labeled Cartan/arrow pairs    1,324,692
two-sided nonnegative second syzygies               370,926
nonzero-J^3 corner capacity                          294,540
pair orbits                                           24,657
Cartan orbits represented after the pair filters         390.
```

The pair-orbit sizes are 24,433 of size 12 and 224 of size 6.

Profile enumeration has 119,365 occurrences over the fixed pair
representatives. These are not yet profile-orbit counts because some pairs
have stabilizers. Their screen partition is

```text
left Betti-capacity failure             117,627
left maximal-Loewy failure                1,430
right maximal-Loewy failure                 124
not excluded at this stage                  184.
```

After quotienting the stabilizers, there are 117,855 profile orbits:
116,281 of size 12 and 1,574 of size 6, representing 1,404,816 labeled
profiles. The 184 fixed-pair survivors become exactly 173 profile orbits on
69 pair orbits.

## Terminal tails

For a simple resolution, write `b` for the second projective Betti row and

```text
sigma=I-R-C^(-T).
```

Euler gives third Betti row `b+sigma`. Minimality and exactness give a
terminal injection `Q_3 -> JQ_2`, hence

```text
JQ_3 -> J^2Q_2.
```

In each simple-composition coordinate the slack
`[J^2Q_2]-[JQ_3]` is coordinatewise nonincreasing in `b`. Therefore its
maximum on the complete Betti box occurs at

```text
b_v=max(0,-sigma_v).
```

This one extremal test excludes 163 of the 173 profile orbits. Their unique
failed resolution rows split as 129 for simple zero and 34 for simple one.
Ten profiles on seven pair orbits pass the terminal test on both module
sides.

## The ten residual profiles are forced positively graded

All ten profiles have

```text
C=[[1,2,2],
   [2,3,2],
   [2,3,3]].
```

In the edge order

```text
(01,02,10,12,20,21),
```

their seven arrow signatures, profile multiplicities, and positive
edge-type weights are:

| Arrow signature | Profiles | Weight |
|---|---:|---|
| `(2,0,0,1,2,2)` | 1 | one on every supported edge |
| `(2,0,1,1,2,2)` | 1 | one on every supported edge |
| `(2,0,2,1,2,2)` | 1 | one on every supported edge |
| `(2,1,1,1,2,2)` | 2 | `(1,2,2,1,1,2)` |
| `(2,1,2,1,2,2)` | 2 | `(1,2,2,1,1,2)` |
| `(2,2,2,1,2,2)` | 2 | `(1,2,2,1,1,2)` |
| `(2,2,2,2,2,2)` | 1 | `(1,2,2,1,1,2)` |

Here the first three weight vectors are indexed only by their supported edge
types; parallel arrows of one type receive the same weight.

To see why this pair-level certificate covers every filtered realization,
put

```text
h(t,s)=C(t,s)-delta_(t,s)-R(s,t)=[J^2P_s:S_t].
```

Every path that can be nonzero has every contiguous subpath of length at
least two in a corner with `h(t,s)>0`. The certificate includes every such
support vertex path. A path failing this test already contains a zero
subpath and lies individually in the relation ideal. Also `dim J=17`
implies `J^18=0`, so paths longer than 17 lie individually in the ideal.

The recorded weights equalize all retained paths with fixed endpoints
through length 17. In fact the retained paths in these seven pairs occur
only in lengths two and three. After deleting monomial terms already in the
ideal, every relation is therefore weight-homogeneous. Thus every possible
realization is positively graded with its radical as the positive-degree
part. Claim 10 then forces Cartan determinant one at finite global dimension,
contradicting `det C=-1`.

No profile remains.

## Verification and maintained code

- Program:
  [`rank-three-dimension20-gldim3-frontier.py`](../../experiments/cartan-determinant-counterexample/rank-three-dimension20-gldim3-frontier.py)
- Machine-readable result:
  `rank-three-dimension20-gldim3-frontier.json`
- Rank-three arithmetic:
  [`rank_three_frontier.py`](../../lib/cartan_search/rank_three_frontier.py)
- Rank-generic terminal screen:
  [`profiles.py`](../../lib/cartan_search/profiles.py)
- Rank-generic grading certificate:
  [`path_gradings.py`](../../lib/cartan_search/path_gradings.py)
- Common exact weight solver:
  [`weights.py`](../../lib/cartan_search/weights.py)
- Backend: deterministic Python `3.12.11` integer arithmetic and SymPy
  `1.14.0` exact rational linear algebra
- Field scope: arbitrary

Exact command:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-three-dimension20-gldim3-frontier.py \
  --output data/cartan-determinant-counterexample/rank-three-dimension20-gldim3-frontier.json
```

The complete run took 162.31 seconds: 63.40 seconds for pairs, 94.94 for
profiles, 0.05 for terminal tails, and 3.91 for path gradings. No QPA
computation was needed.

The maintained and independent implementations agree on the exact set of all
173 old-screen survivors and all ten terminal survivors. Independent audits
also recomputed every terminal slack, all symmetry checks, and every
support-compatible path degree through length 17. A dimension-13
end-to-end regression checks the new reusable arithmetic boundary, while the
shared weight solver remains available through the prior rank-two API.

## Canonical implications

- Extend the arbitrary-field exactly-three-simple `gldim>3` boundary through
  dimension 20.
- Move the next rank-three global-dimension-three target to dimension 21.
- Keep the terminal-tail and pair-level forced-grading screens ahead of any
  coefficient enumeration.
