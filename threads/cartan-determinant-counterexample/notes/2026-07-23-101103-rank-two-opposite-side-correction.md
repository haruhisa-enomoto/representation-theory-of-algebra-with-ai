# Opposite-side correction and dimension-sixteen quadratic boundary

Date: 2026-07-23T10:11:03+09:00
Agent: codex
Status: proved/agent; verified-computationally for the stated finite audits

## Correction

Claim 14's original left-module calculation was correct, but the arrow lists
in claim 15 were formed without imposing the same second-syzygy inequalities
on `A^op`.  Passing to the opposite is not merely a symmetry quotient: finite
global dimension requires the inequalities for both `C` and `C^T`.

Write

```text
C = [[a,b],[c,d]],
p = dim Ext^1_A(S1,S2),  q = dim Ext^1_A(S2,S1).
```

Claim 14 gives

```text
dim Omega^2_A(S1) = (p*b-a+1, p*d-c),
dim Omega^2_A(S2) = (q*a-b, q*c-d+1).
```

For `A^op`, one has `C(A^op)=C^T`, `p_op=q`, and `q_op=p`, hence

```text
dim Omega^2_(A^op)(T1) = (q*c-a+1, q*d-b),
dim Omega^2_(A^op)(T2) = (p*a-c, p*b-d+1).
```

Positivity of all eight coordinates yields

```text
A:      p*b >= a,       p*d >= c+1,
        q*a >= b+1,     q*c >= d;

A^op:   q*c >= a,       q*d >= b+1,
        p*a >= c+1,     p*b >= d.
```

The corrected arrow-pair lists, up to opposite algebra, are therefore

```text
dimension 12, C=[[2,3],[3,4]]:  (2,2);
dimension 13, C=[[3,2],[5,3]]:  (1,2), (1,3), (1,4);
dimension 16, C=[[3,4],[4,5]]:  (2,2), (2,3), (3,3).
```

The dimension-12 closure remains valid.  Its certificate simply made the
overinclusive but harmless extra check that the former `(1,2)` and `(2,1)`
branches have no factorial normal language.  The Cartan, dimension, and
Loewy assertions in claim 15 are unchanged.  Historical notes retain their
original derivations and now point explicitly to this correction.

## Forced dimension-sixteen quadratic relations

For the dimension-16 target, label the diagonal corners by 3 and 5, let
`X` and `Y` be the two arrow spaces of dimensions `p` and `q`, and put
`N=pq`.  If

```text
R0 <= X tensor Y,  R1 <= Y tensor X
```

are the kernels of quadratic multiplication, and `h_i=N-dim R_i`, the
diagonal radical capacities give `1<=h0<=2` and `2<=h1<=4`.  The lower bound
`h1>=2` follows because if all quadratic paths at the large vertex spanned
one line, then the cap `J^7=0` would give diagonal corner dimension at most
four, rather than five.

Here `R_i` means the kernel of actual multiplication by chosen arrow lifts
into `A`, not the generally larger kernel into `J^2/J^3`.  The distinction
and its exact dimension-16 consequences are recorded in
[`2026-07-23-114646-dimension-sixteen-kernel-separation.md`](2026-07-23-114646-dimension-sixteen-kernel-separation.md).

Thus the forced ranges are

| Arrow pair | `dim R0` | `dim R1` |
|---|---:|---:|
| `(2,2)` | 2 or 3 | 0, 1, or 2 |
| `(2,3)` | 4 or 5 | 2, 3, or 4 |
| `(3,3)` | 7 or 8 | 5, 6, or 7 |

For a tensor subspace `R<=U tensor V`, define its full-factor spaces
`L_U(R)={u:u tensor V subset R}` and
`R_V(R)={v:U tensor v subset R}`.  Applying the top-summand argument at both
vertices and to both `A` and `A^op` gives four necessary vanishings:

```text
R0 intersect (X tensor L_Y(R1)) = 0,
R1 intersect (Y tensor L_X(R0)) = 0,
R0 intersect (R_X(R1) tensor Y) = 0,
R1 intersect (R_Y(R0) tensor X) = 0.
```

The maintained
[`quadratic nonforcing check`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension16-quadratic-top-nonforcing.py)
constructs over `GF(2)`, for every surviving arrow pair, abstract relation
subspaces of the universally minimal dimensions with no nonzero full-factor
slice.  These are not claimed to extend to algebras with the target Cartan
matrix; they establish the exact boundary that relation dimensions and these
four tests alone do not remove another arrow pair.

The separate
[`monomial audit`](../../../experiments/cartan-determinant-counterexample/rank-two-dimension16-monomial-quadratic-top-audit.py)
applies the four tests to the maintained monomial data:

| Arrow pair | Audited target orbits | Hit in `A` or `A^op` | Avoid all four |
|---|---:|---:|---:|
| `(2,2)` | 116 | 53 | 63 |
| `(2,3)` | 312 | 303 | 9 |
| `(3,3)` | 584 | 584 | 0 |

The `(2,3)` and `(3,3)` universes are complete within the maintained
monomial-language artifacts.  The `(2,2)` row is the earlier filtered
116-seed source and is not a complete language census.  In particular, the
quadratic-top argument excludes every monomial `(3,3)` target over every
field, but says nothing by itself about nonmonomial deformations.

The structural audit was first carried out by the internal
`rank2_dim16_structure` agent and independently checked by the lead before
canonicalization.  Both scripts passed their exact assertions, `py_compile`,
and Ruff.  No literature input was needed.

## Canonical implications

- Correct claims 14--15 and the present-facing rank-two frontier.
- Treat the former dimension-12 `(1,2)` branch as a redundant certificate
  check, not a live necessary case.
- Attack dimension 16 first through the small `(2,2)` quadratic/associativity
  classifier; forced quadratic dimensions alone are insufficient.
