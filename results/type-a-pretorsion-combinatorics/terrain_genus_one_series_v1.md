# Terrain genus-one series certificate

Date: 2026-08-13T17:24:12+09:00
Agent: codex

## Scope and verdict

The deterministic Rust experiment exhausts every genus-one D-cycle terrain
graph on `[n]` for `4<=n<=11` by canonical growth from its unique one-cycle
theta core.  It separately counts the graphs whose two ambient endpoints
remain in the theta core.  The complete rows are:

| `n` | genus-one objects `[t]J_n(t)` | theta-outer objects |
|---:|---:|---:|
| 4 | 4 | 4 |
| 5 | 73 | 57 |
| 6 | 902 | 582 |
| 7 | 9459 | 5220 |
| 8 | 90860 | 43896 |
| 9 | 827756 | 356071 |
| 10 | 7285652 | 2826830 |
| 11 | 62628698 | 22143354 |

Let `B=B(x)` be the unique formal series satisfying

```text
B=x/(1-2B),
Q(B)=4-3B+5B^2+2B^3-B^5-B^6.
```

The experiment verifies through the complete stated range the candidate
identities

```text
C(x)=B^3 Q(B)/{(1-B)(1-2B)^4},
A_1(x)=B^3 Q(B)/{(1-B)^3(1-2B)^3(1-4B)},
```

where `C` is the theta-outer series and
`A_1(x)=sum_(n>=1)[t]J_n(t)x^(n-1)`.  These rational identities are an
all-rank conjecture; the finite computation does not prove them.

Equivalently, the conjectural theta-outer formula has the positive reduced
form

```text
(1-2B)^4 C(x(B))/B^3
 =4+B+6B^2+8B^3+8B^4+7B^5+6B^6/(1-B).
```

The first eight reduced coefficients `4,1,6,8,8,7,6,6` are certified by the
complete rows above.  Eventual constancy at six remains conjectural.

## Positive minimal-core coordinates

Put

```text
W=1/(1-2B),       Z=B^2 W.
```

The same complete run isolates three smaller closed strata and verifies the
following candidate positive formulas:

```text
triangle core:                  W^3(1+Z),
K_4-e, deleted diagonal:        W^5(1+Z)^2,
K_4-e, deleted boundary edge:   W^5(1+2Z).
```

The triangle profile, through eight off-core vertices, is

```text
1, 6, 37, 236, 1548, 10384, 70928, 491712, 3451136.
```

For each fixed four-vertex core, the two profiles through seven off-core
vertices are

```text
boundary: 1,10,82,632,4752,35360,262080,1940992,
diagonal: 1,10,82,632,4753,35382,262388,1944512.
```

The two types first separate when four off-core vertices are present.  The
difference is `W^5 Z^2`: simultaneous occupation of both prospective
triangle channels.  These formulas are all-rank conjectures; the finite run
certifies only the displayed scopes.

## Enumeration method

The program generates the complete one-cycle theta-core path templates from
Claim 32.  Every genus-one terrain graph has a unique such `2`-core.  Among
off-core leaves, delete the smallest label; repeating this gives a canonical
history.  Reversing the history inserts one leaf in every gap and at every
possible parent, checks all terrain implications involving the new bridge,
and retains the insertion precisely when the new leaf is canonical.  Hence
every graph in the stated closed strata is generated once.

The output retains the complete split by core size and by the eight stable
branch-position categories.  Formal-series arithmetic independently expands
both displayed candidate formulas and asserts their coefficientwise agreement
with the enumerated totals.

## Reproduction

From repository root:

```text
rustc -O \
  experiments/type-a-pretorsion-combinatorics/terrain_genus_one_series.rs \
  -o /tmp/terrain_genus_one_series

/tmp/terrain_genus_one_series \
  --through 11 \
  --output-json \
  data/type-a-pretorsion-combinatorics/terrain_genus_one_series_v1.json
```

The recorded run used `rustc 1.88.0 (6b00bc388 2025-06-23)` and took
`86.416` seconds.

Artifacts:

- `experiments/type-a-pretorsion-combinatorics/terrain_genus_one_series.rs`
- `data/type-a-pretorsion-combinatorics/terrain_genus_one_series_v1.json`
