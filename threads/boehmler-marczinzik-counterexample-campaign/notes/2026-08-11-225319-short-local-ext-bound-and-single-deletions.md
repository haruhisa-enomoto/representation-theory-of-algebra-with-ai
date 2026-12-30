# A short-local Ext bound and the single-coordinate deletion census

Date: 2026-08-11T22:53:19+09:00
Agent: codex

## Purpose

The coordinate-pair deletions collapsed the Section 2 algebra to radical cube
zero and destroyed `Ext^1(DR,R)=0`.  This note closes the finer stratum formed
by deleting exactly one of the 18 degree-one coordinates.  It also records a
general lower bound explaining why high-type short local quotients cannot
retain the required dual-Ext vanishing.

## A general short-local obstruction

Let `A=A_0+A_1+A_2` be a finite-dimensional standard-graded commutative local
algebra over a field, with Hilbert function `(1,e,s)`, and suppose
`Soc(A)=A_2`.  Then

```text
dim Ext_A^1(DA,A) >= s*(e*(s-2)-1).
```

Here and below modules are right modules; commutativity makes the side
immaterial for the statement.

Indeed, `top(DA)=D Soc(A)` has dimension `s`, so a minimal projective cover is
`P_0=A^s -> DA`.  The degree-one multiplication map

```text
A_1 tensor D(A_2) -> D(A_1)
```

is surjective.  Its dual has kernel consisting of those `u in A_1` with
`u A_1=0`; this is `Soc(A) intersect A_1=0`.  Consequently the degree-one
part of `Omega(DA)` has dimension `es-e=e(s-1)`.  Those elements survive in
`top Omega(DA)`, because multiplication by the maximal ideal raises degree.
It follows that

```text
dim Hom_A(Omega(DA),A) >= s*e*(s-1),
```

using maps from `top Omega(DA)` to `Soc(A)`.  Similarly, the maps
`DA -> top(DA) -> Soc(A) -> A` give

```text
dim Hom_A(DA,A) >= s^2.
```

Applying `Hom_A(-,A)` to the minimal-cover sequence gives

```text
dim Ext_A^1(DA,A)
 = dim Hom_A(Omega(DA),A)
   - dim Hom_A(P_0,A)
   + dim Hom_A(DA,A)
 >= es(s-1) - s(1+e+s) + s^2
 = s*(e*(s-2)-1).
```

Thus every such algebra with `e(s-2)>1` has nonzero first dual Ext.

Status of this bound: proved/agent.

## Exact single-coordinate census

For each displayed Section 2 generator

```text
x_1,y_1,x_2,y_2,...,x_9,y_9,
```

the verifier substituted zero for that generator in the exact 144 source
relations, retained the other 17 loops, and added all commutator relations.
Over `GF(2)` the resulting 18 algebras are local, non-self-injective, have
radical cube zero, and have the following exact invariants.

| Deleted generator | `dim A` | Radical layers | `dim Soc(A)` | `dim Ext^1(DA,A)` |
|---|---:|---|---:|---:|
| `x_1` | 32 | `(1,17,14)` | 14 | 2856 |
| `y_1` | 30 | `(1,17,12)` | 12 | 2040 |
| `x_2` | 32 | `(1,17,14)` | 14 | 2856 |
| `y_2` | 32 | `(1,17,14)` | 14 | 2856 |
| `x_3` | 34 | `(1,17,16)` | 16 | 3808 |
| `y_3` | 34 | `(1,17,16)` | 16 | 3808 |
| `x_4` | 32 | `(1,17,14)` | 14 | 2856 |
| `y_4` | 34 | `(1,17,16)` | 16 | 3808 |
| `x_5` | 31 | `(1,17,13)` | 13 | 2431 |
| `y_5` | 33 | `(1,17,15)` | 15 | 3315 |
| `x_6` | 32 | `(1,17,14)` | 14 | 2856 |
| `y_6` | 31 | `(1,17,13)` | 13 | 2431 |
| `x_7` | 33 | `(1,17,15)` | 15 | 3315 |
| `y_7` | 30 | `(1,17,12)` | 12 | 2040 |
| `x_8` | 33 | `(1,17,15)` | 15 | 3315 |
| `y_8` | 34 | `(1,17,16)` | 16 | 3808 |
| `x_9` | 31 | `(1,17,13)` | 13 | 2431 |
| `y_9` | 33 | `(1,17,15)` | 15 | 3315 |

The computation uses the exact identity

```text
dim Ext_A^1(DA,A)
 = dim Hom_A(Omega(DA),A)
   - dim Hom_A(P_0,A)
   + dim Hom_A(DA,A).
```

For each observed socle dimension `s=12,13,14,15,16`, the three Hom
dimensions are respectively

```text
s=12: (2256,360,144)
s=13: (2665,403,169)
s=14: (3108,448,196)
s=15: (3585,495,225)
s=16: (4096,544,256).
```

Every computed value happens to satisfy
`dim Ext_A^1(DA,A)=17*s*(s-2)`.  This equality is a verified pattern for the
18-case census, not a theorem about arbitrary radical-cube-zero algebras.  The
general lower bound above already proves nonvanishing for every case because
`e=17` and `s>=12`.

The coefficient field is `GF(2)`, Python is 3.12.11, and the engine is `qpa`
0.1.0.  The exact arXiv:2608.09701v1 source TeX has SHA-256
`f392d335883016ee8ea07323a5ad867167f03fca82b3fc4454c313baf8e4ee3f`.

## Consequence for the hunt

Every tested coordinate quotient destroys the paper's dual-Ext mechanism by
collapsing to Loewy length three with high type.  The next construction stratum
must therefore preserve Loewy length four and the two-dimensional socle while
changing the quadratic multiplication tensor; further coordinate deletion is
closed as a route to the selected cluster-tilting target.

## Reproduction

```text
uv run python experiments/boehmler-marczinzik-counterexample-campaign/probe_cluster_candidates.py section2-single-deletions --prime 2 --output data/boehmler-marczinzik-counterexample-campaign/section2-single-deletions.json
```

The command checkpoints each completed generator and resumes missing cases.

## Canonical implications

- None of the 18 single-coordinate deletions preserves
  `Ext_A^1(DA,A)=0`.
- A standard-graded commutative local algebra of Hilbert function `(1,e,s)`
  with socle equal to its degree-two part satisfies
  `dim Ext_A^1(DA,A) >= s*(e*(s-2)-1)`.
- Coordinate deletion cannot supply the desired smaller type-two seed; if the
  owner resumes the campaign, the next route is Loewy-length-four, type-two
  deformations.
