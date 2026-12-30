# Eleven omission-rank-five partial-Auslander patterns are impossible

Date: 2026-08-18T14:41:34+09:00

Agent: codex; analytic classification and proofs supplied by internal agent
`sign_termination`, independently audited against exact finite artifacts by
internal agent `counterexample_compiler` and by lead codex

## Status

The thirty-pattern classification and the eleven cap-free exclusions below
are proved/agent.  The determinant and adjugate identities are checked by a
durable exact symbolic verifier.  Separate cap-one and cap-two streams were
used only for discovery and are not part of the universal proof.  No
rank-five factorization or host realization is asserted.

## 1. Setup and exact column cone

Retain Claims 77, 81, 82, 103, and 104.  If five omitted indecomposables
produced a negative terminating partial-Auslander branch, then

```text
RD=I+F,              F>=0 nilpotent,
D>=0,                D_ii>=1,
det R=det D=-1.                                         (1)
```

For the AR sequence ending at `X_j`, let `q_ij` be the multiplicity of
`X_i` in its middle term and let `P_ij=1` when `tau X_j=X_i` remains omitted.
Then

```text
R=I+P-Q.                                                 (2)
```

There are no irreducible endomorphisms, so `q_ii=0`.  If `c_i` is the
residue-division-algebra dimension, valued translation symmetry gives

```text
c_j q_(tau j,i)=c_i q_ij,           c_(tau j)=c_j.       (3)
```

Conjugation by `diag(sqrt(c_i))` preserves signs, determinants, diagonal
entries, and nilpotence and changes (3) into

```text
q_(tau j,i)=q_ij.                                        (4)
```

The normalized variables are nonnegative reals.  Every product around a
closed valued path remains a nonnegative integer.  Thus the square and
cyclic-product expressions used below retain exact valuation-lattice
integrality.

The restricted translation is a disjoint union of cycles `C_m` and terminal
chains `L_m`.  Decorated partitions of five give 36 multisets.  The six
all-singleton patterns have no distinct internal translate and are already
the Z-matrix case of Claim 103.  The remaining thirty are the exact
rank-five pattern set.

Put `A=R^(-1)` and order the support of `F` topologically as
`j_1,...,j_5`, with targets earlier than sources.  Column `k` of (1) is

```text
D e_(j_k)=A e_(j_k)
 +sum_(ell<k) F_(j_ell,j_k) A e_(j_ell).                (5)
```

Consequently the first column must satisfy

```text
A e_j>=0,                    A_jj>=1.                   (6)
```

An entrywise nonpositive row of `A` contradicts `D_ii>=1` at every later
stage.  Conversely, a permutation and nonnegative coefficients satisfying
all five normalized equations assemble a nilpotent nonnegative real matrix
`F`.  Categorical realizability additionally requires the coefficients to
belong to the conjugated integral valuation lattice; unrestricted rational
or real cones are only necessary relaxations.

If an eligible first vertex is terminal and

```text
R e_j=A e_j=e_j,                                          (7)
```

then adjoining `X_j` to the generator is the categorical isolated-column
deletion of Claim 104 and reduces to the rank-four theorem.  A pure internal
AR column cannot be first because Claim 82 forces its transition to contain
`e_(tau j)`.

## 2. The eleven exclusions

No coefficient bound is used in excluding

```text
C5, C4+C1, C3+C2, C3+C1+C1, C2+C2+C1,
C2+C1+C1+C1,
C4+L1, L3+C2,
C2+C2+L1, C2+C1+C1+L1, L3+C1+C1.                       (8)
```

### All six closed patterns

When `tau` permutes all omitted objects, the weighted mesh identity is

```text
W R=R^T W P.                                             (9)
```

For nonsingular `R`, determinants force `det P=1`.  This immediately makes
the odd permutations

```text
C4+C1,             C3+C2,             C2+C1+C1+C1
```

singular.

For the three even permutations, normalized expansion gives

```text
det R(C5)=
 -(a+2b-2)(a^2-ab+a-b^2-3b-1)^2,                       (10)

det R(C3+C1+C1)=
 (a+1)^2(aw^2-4a-6u^2-6uv w-6v^2-2w^2+8),             (11)

det R(C2+C2+C1)=
 -2(x-y)^2((x+y)^2+2(x+y)uv+2u^2+2v^2-4).              (12)
```

All bracketed expressions are integers built from closed valued products.
In (10), determinant `-1` would give `a+2b=3`; the possibilities `(3,0)`
and `(1,1)` give square factors `11^2` and `(-4)^2`.  In (11), a unit
determinant forces `a=0`, after which the remaining factor is even.  Formula
(12) is always even.  This closes every fully closed pattern.

### Two determinant-level partial exclusions

For `C4+L1`, if `ell` is the alternating normalized cycle-to-terminal sum,

```text
det R=-(a-1)(a+1)^2 ell^2.                              (13)
```

The closed-path number `ell^2` is a nonnegative integer.  The value is
nonnegative at `a=0`, zero at `a=1`, and has magnitude at least nine for
`a>=2`.

For `L3+C2`, put

```text
delta=(x-y)^2,                 sigma=(x+y)^2.
```

Both are integral valued products, and

```text
det R=-delta(d+a+2)(a+sigma-3).                         (14)
```

The middle integer factor is at least two, so no nonzero value has magnitude
one.

### `C2+C2+L1`

Here

```text
det R=-delta K,
delta=(x-y)^2,
K=(x+y)^2+(x+y)uv+u^2+v^2-4.                           (15)
```

Determinant `-1` forces `delta=K=1`.  Valuation-lattice integrality after
`delta=1` makes `s=x+y` a positive odd integer, and

```text
s^2+suv+u^2+v^2=5.
```

Thus `s=1` and, for `X=u^2,Y=v^2,Z=uv`, the only solutions of
`X+Y+Z=4`, `Z^2=XY`, are `(0,4,0)` and `(4,0,0)`.  Up to symmetry the
remaining split parameter is `0<=t<=2`, and the inverse is

```text
[ -(t-1)(3t-5),  3(t-1)^2,  2t-3,       2(t-1), 3t-4;
   3(t-1)^2,    -(t-1)(3t-1), -2(t-1),  1-2t,   2-3t;
   2(t-1),       1-2t,       -1,         -1,     -2;
   2t-3,        -2(t-1),     -1,         -1,     -2;
   3t-4,         2-3t,       -2,         -2,     -3 ].  (16)
```

Columns `2,3,4` have negative diagonal.  Nonnegativity of column `0`
requires `3/2<=t<=5/3`, where its diagonal is at most `1/4`; column `1`
requires `1/3<=t<=1/2`, with the same bound.  No first column passes (6).

### `C2+C1+C1+L1`

The determinant is

```text
-(p-q)^2(2x^2+2xyz+2y^2+z^2-4).                        (17)
```

The unit equation reduces, up to swapping the fixed vertices, to exactly

```text
(x,y,z)=(0,0,sqrt(5)), (1,0,sqrt(3)), (sqrt(2),0,1).   (18)
```

In the first case only column `0` can possibly satisfy (6).  Its sign
conditions force the remaining terminal-to-fixed variables to vanish and
the split parameter to be zero, after which an inverse row is entrywise
nonpositive.  In the other two cases every candidate column has a negative
diagonal or an explicit negative entry.  Thus (5) cannot start.

### `L3+C1+C1`

The determinant first forces the reverse chain multiplicity `a=0`.  With

```text
T=u^2+uvw+v^2,                   W=w^2,
```

the remaining unit equation is

```text
2(d-2)T+(d-1)W-4(d-1)=-1.                              (19)
```

Its complete nonnegative integral solutions are

```text
d=0: (T,W)=(0,5) or (1,1);
d=2: W=3, with T arbitrary;
d=4: (T,W)=(2,1).                                      (20)
```

Selected adjugate entries with

```text
H=2T+W-4,        L=2u+vw,        M=uw+2v
```

exclude columns `0` and `1`.  Column `2` either fails or is the terminal
identity (7), reducing to Claim 104.  Columns `3,4` force `u=v=0` and the
single block form with `(d,T,W)=(2,0,3)`.  Its negative `L3` block has

```text
R_(L3)^(-1)=
[-1  2 -2;
  1 -1  2;
 -1  1 -1].                                            (21)
```

The first `L3` vertex in any global topological order has negative inverse
diagonal, and columns from the other direct block have zero projection to
those rows.  Hence (6) fails.  This closes the last pattern in (8).

## 3. Exact frontier

The nineteen patterns not decided by this theorem are

```text
L5;
L4+C1, L4+L1;
C3+L2, L3+L2;
C3+C1+L1, C3+L1+L1, L3+C1+L1, L3+L1+L1;
C2+L2+C1, C2+L2+L1, L2+L2+C1, L2+L2+L1;
C2+C1+L1+L1, C2+L1+L1+L1,
L2+C1+C1+C1, L2+C1+C1+L1,
L2+C1+L1+L1, L2+L1+L1+L1.                              (22)
```

This list is an exact analytic frontier, not a list of realizations.  Exact
bounded cap-one and selected cap-two streams found no full rational cone,
but multiplicity caps do not remove any member of (22).  No module or host
census is justified before a family passes the cap-free cone gate.

## Verification

Run

```bash
UV_CACHE_DIR=/tmp/cartan-uv-cache uv run python \
  experiments/cartan-determinant-counterexample/verify-rank-five-analytic-gate.py
```

to check all determinant, inverse, and selected adjugate identities used
above in exact symbolic arithmetic.

## Canonical implications

- Add the eleven cap-free exclusions and nineteen-pattern frontier as Claim
  105.
- Replace an undifferentiated rank-five screen with the exact column-cone
  problem (5); keep module enumeration parked.
- Prioritize `L3+L2` as the first genuinely nonisolated weak-column family
  and the terminal forests as candidates for an inductive deletion theorem.
