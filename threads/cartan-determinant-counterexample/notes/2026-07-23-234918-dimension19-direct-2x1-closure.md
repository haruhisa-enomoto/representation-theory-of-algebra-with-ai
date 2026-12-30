# Dimension-19 direct-`(2,1)` closure

Date: 2026-07-23T23:49:18+09:00
Agent: codex, with theory audit by `dim17_4x2_theory_audit` and exact
`GF(2)` reconstruction by `gf2_dim18_recon`
Status: proved/agent

## Outcome

Let `A` be a split basic algebra over an arbitrary field with repository
Cartan matrix

```text
C=[[4,3],[7,5]]
```

and two arrows `0->1` and one arrow `1->0`. Then `A` has infinite global
dimension.

The exact dimension-19 rank-two arithmetic has `100` necessary layer
profiles, distributed over the direct arrow pairs as follows.

| Direct arrows | Profiles |
|---|---:|
| `(2,1)` | 7 |
| `(3,1)` | 23 |
| `(4,1)` | 19 |
| `(5,1)` | 12 |
| `(6,1)` | 4 |
| `(2,2)` | 5 |
| `(3,2)` | 9 |
| `(4,2)` | 9 |
| `(5,2)` | 7 |
| `(6,2)` | 5 |

The first characteristic-free pass closes `33`, proves four profiles
impossible, and leaves `63` profiles outside the present arguments. In
particular, it closes all seven direct-`(2,1)` profiles.

## The seven profiles

Write successive radical layers by their two starting vertices. The direct
`(2,1)` profiles are

```text
A (2,1)|(1,2)|(2,1)|(1,1)|(2,1)|(1,1)|(1,0)
B (2,1)|(2,2)|(3,1)|(1,1)|(2,1)|(0,1)
C (2,1)|(2,2)|(3,1)|(1,2)|(2,1)
D (2,1)|(2,2)|(4,1)|(1,1)|(1,1)|(0,1)
E (2,1)|(2,2)|(4,1)|(1,2)|(1,1)
F (2,1)|(2,2)|(3,2)|(1,2)|(2,0)
G (2,1)|(2,2)|(4,2)|(1,2)|(1,0).
```

In quotient-dual notation, the degree-three spaces lie in

```text
H_XYX <= H_XY tensor H_YX,
H_YXY <= H_YX intersect H_XY.
```

For `A`, the cubic factors and the two quartic lines force the universal
vertex-zero quintic space to be at most one-dimensional, while the profile
requires dimension two. For `B`, the same contradiction follows from

```text
dim((k W_0 tensor V) intersect (V tensor k W_1)) <= 1.
```

Thus `A` and `B` are impossible over every field.

Let `T=S_1` be the simple at the source of the unique arrow and put

```text
K=Omega_A^2(T),             dim K=(1,3).
```

Two independent self-relation top vectors split `T` from `K`: their images
under the unique outgoing arrow lie in the one-dimensional other component,
so a nonzero top vector is radical-killed. A top relation ending at the
other vertex together with one self-relation gives the same conclusion.
The exact successive relation deficits apply these tests to `D`, `E`, and
`G`.

## Profile `C`

The cover `P_0 -> rad P_1` is strict for the radical filtrations because the
unique arrow generates `rad P_1`. Subtracting the layers gives

```text
gr K:
filtration 2: (1,0),
filtration 3: (0,1),
filtration 5: (0,2).
```

The one-dimensional `K e_0` has valuation two, whereas every element of
`K e_1` has valuation at least three. Hence `K e_0` cannot lie in
`(KJ)e_0=(K e_1)y`; it is a top at the other vertex and the map
`(K e_1)y -> K e_0` is zero. All three dimensions of `K e_1` are then in
the socle, while

```text
dim (KJ)e_1 = dim (K e_0)X <= 2.
```

A top-socle vector therefore splits, giving

```text
S_1 | Omega_A^2(S_1).
```

## Profile `F`

Here quotient-dual flag closure forces nonzero `a,b in V=X*` with

```text
W_0=k(a tensor b),
W_1=b tensor V,
U_0=a tensor b tensor V.
```

Write the cubic hyperplane as

```text
P^perp=k(c tensor d),       c spans ker(b).
```

The containment condition gives `a(c)b(d)=0`.

- If `a` and `b` are proportional, the lowest self-relation is killed by
  the unique arrow. The other-vertex top argument splits `S_1` from `K`.
- If `a` and `b` are independent, then `d` is proportional to `c`. The
  only possible inhomogeneity is the two-coordinate degree-five tail of
  the cubic relation `cyc`. In a dual basis normalized by
  `a(c)=b(u)=1` and `a(u)=b(c)=0`, the cubic arrow correction

  ```text
  alpha(c)=A(uyu)+B(uyc)+C(cyu)
  ```

  changes the tail by `(A,B+C)`. This map is onto over every field,
  including characteristic two. All tails can therefore be killed, giving
  a path-length-positive grading. Claim 10 then contradicts determinant
  `-1` at finite global dimension.

This closes `F` and completes the arbitrary-field direct-`(2,1)` proof.

## Independent exact `GF(2)` audit

An exact quotient-dual flag enumeration gives:

| Profile | Fixed-label graded flags | Arrow-change orbits | All tail assignments |
|---|---:|---:|---:|
| A | 0 | 0 | 0 |
| B | 0 | 0 | 0 |
| C | 9 | 2 | 16 |
| D | 3 | 1 | 4 |
| E | 9 | 2 | 4 |
| F | 15 | 3 | 12 |
| G | 207 | 37 | 37 |
| **Total realized** | **243** | **45** | **73** |

The `73` assignments form a redundant but exhaustive filtered cover before
arrow-lift gauge and residual stabilizers. QPA verifies all `73` have
dimension `19`, repository Cartan matrix `[[4,3],[7,5]]`, admissibility, and
a root simple splitting from its second syzygy. In `69` assignments this is
`S_1`; in the other four it is `S_0`. This computation is
`verified-computationally` over exactly `GF(2)` and independently checks,
but is not needed to enlarge, the arbitrary-field theorem.

The exact programs and certificates are:

- [`rank-two-dimension19-profile-audit.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension19-profile-audit.py)
- `rank-two-dimension19-profile-audit.json`
- [`rank-two-dimension19-2x1-graded-gf2.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension19-2x1-graded-gf2.py)
- `rank-two-dimension19-2x1-graded-gf2.json`
- [`rank-two-dimension19-2x1-complete-gf2-python-qpa.py`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension19-2x1-complete-gf2-python-qpa.py)
- `rank-two-dimension19-2x1-complete-gf2.json`

The QPA run records `qpa-rust 0.1.0`, `GF(2)`, right modules,
left-to-right path multiplication, and the repository Cartan transpose
convention.

## Canonical implications

- Close the complete dimension-19 direct-`(2,1)` arrow stratum over every
  field.
- Retain exactly `63` dimension-19 profiles as the present structural
  residual frontier.
- Continue the finite-field-first search with direct `(2,2)`, while using
  the characteristic-free unique-arrow filters on the remaining one-arrow
  branches.
