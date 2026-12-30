# Rank-two global-dimension-four filter through dimension 23

Date: 2026-07-24T16:11:08+09:00
Agent: codex, with independent proof and arithmetic audit by
`rank2_g4_independent_audit`
Status: exact arithmetic verified-computationally; structural exclusion
proved/agent

## Question and scope

The computation enumerates every necessary radical-layer profile for a
split basic two-simple algebra over an arbitrary field with

```text
det C(A)=-1,       dim_k A<=23,       gldim(A)<=4.
```

Claim 94 already excludes `gldim<=3`, so the only new hypothetical case is
`gldim=4`. The calculation uses dimensions of radical layers and
field-independent module inequalities. It does not enumerate presentations
or isomorphism classes.

## Conventions and obstruction

Repository Cartan rows index terminal simples and columns index projective
sources. For the alternating loopless quiver, `h_(n,i)` is the dimension of
the degree-`n` radical layer represented by paths starting at vertex `i`.

At global dimension four:

- the two indecomposable left projectives have unequal Loewy lengths;
- the two indecomposable right projectives also have unequal Loewy lengths;
- the left-long and right-long projectives lie at opposite vertices.

Relabel so that `P_1` is left-long and the right projective at vertex `2` is
right-long. Put

```text
C=[[a,b],[c,d]],       q=dim Ext^1(S_2,S_1),
y=dim Ext^2(S_2,S_2).
```

The short simple has projective dimension three, and its terminal resolution
has

```text
Q_2=P_1^(b+q) direct-sum P_2^y,
Q_3=P_2^(a+1+y).
```

Comparing the `S_1` multiplicities after shifting the terminal injection
from `Q_3 -> JQ_2` to `JQ_3 -> J^2Q_2` gives

```text
2b+qy <= q(a-1).                              (1)
```

If `p` is the opposite arrow count and

```text
kappa_i=pq-h_(2,i),
```

then `kappa_i` is the dimension of the initial quadratic self-relation
space at vertex `i`. Since relations generated from lower degrees begin in
degree three, the minimal-relation interpretation of `Ext^2` gives
`y>=kappa_2`. Hence (1) implies

```text
kappa_2 <= a-1-ceil(2b/q).                    (2)
```

Applying the same argument to the opposite algebra gives

```text
kappa_1 <= d-1-ceil(2b/q).                    (3)
```

The other Loewy orientation gives the symmetric pair of inequalities.
These bounds retain arbitrary filtered higher-degree tails.

The coarse parts of (1)--(3), together with the strict arrow/corner
inequalities in Claim 14, force `a,d>=4` and `b,c>=2`. Since
`bc=ad+1`, integer arithmetic then forces `dim_k A>=19`.

## Implementation

- Program:
  [`rank-two-gldim4-through-dimension23-profile-filter.py`](../../experiments/cartan-determinant-counterexample/rank-two-gldim4-through-dimension23-profile-filter.py)
- Maintained screen:
  [`gldim_four.py`](../../lib/cartan_rank_two/gldim_four.py)
- Backend: deterministic Python dimension arithmetic, Python `3.12.11`
- Nondeterminism: none
- Exact command from the repository root:

```text
uv run python \
  experiments/cartan-determinant-counterexample/rank-two-gldim4-through-dimension23-profile-filter.py \
  --output data/cartan-determinant-counterexample/rank-two-gldim4-through-dimension23-profile-filter.json
```

The profile generator exhausts the four Cartan corner budgets, requires a
nonzero fourth radical layer, and imposes every product-splitting bound
forced by degree-one generation. Cartan matrices, arrow pairs, and profiles
are normalized under opposition and simultaneous vertex interchange.

## Exact result

No determinant-minus-one Cartan matrix below dimension 19 has both diagonal
entries at least four. In dimensions 19--23, the exact normalized profile
partition is:

| Dimension | Cartan-arrow state orbits | Profiles | Loewy tie | Same long vertex | Quadratic failure | Survivors |
|---:|---:|---:|---:|---:|---:|---:|
| 19 | 10 | 100 | 29 | 37 | 34 | 0 |
| 20 | 6 | 131 | 43 | 49 | 39 | 0 |
| 21 | 6 | 68 | 18 | 35 | 15 | 0 |
| 22 | 3 | 10 | 0 | 10 | 0 | 0 |
| 23 | 15 | 196 | 47 | 84 | 65 | 0 |

Here a Loewy tie means equality on the left; in these exact frontiers every
such profile also ties on the right. A quadratic failure violates at least
one of (2)--(3); the independent audit found that every listed failure
violates both.

For dimension 21, retaining both ordered arrow pairs at the symmetric
Cartan matrix gives `96` profiles with partition `23+49+24`; the table uses
opposition-normalized arrow-state representatives and therefore records
`68` with partition `18+35+15`. The two counts describe the same exhaustive
frontier.

The machine-readable artifact is
`rank-two-gldim4-through-dimension23-profile-filter.json`.
It records every normalized state, profile, Loewy order, quadratic bound,
and exclusion status.

An independent implementation reconstructed the Cartan and arrow frontiers,
regenerated the dimension 21--23 profiles from weak compositions, checked
opposition and vertex symmetries, and reproduced the complete partitions.

## Result

Every split basic finite-dimensional algebra over any field with exactly two
simple modules, determinant `-1`, and dimension at most `23` has

```text
gldim(A)>4.
```

This is a strict global-dimension lower bound. It does not prove infinite
global dimension.

## Canonical implications

- The rank-two `gldim<=4` discovery lane is closed through dimension 23 over
  arbitrary fields.
- Any split-basic rank-two counterexample of global dimension four has
  dimension at least 24.
- Further bounded search should compare the dimension-24 rank-two box with
  the smaller surviving rank-three `gldim<=3` boxes rather than revisiting
  dimensions 16--23.
