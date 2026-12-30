# Rank-four valued patterns reduce to five terminal patterns

Date: 2026-08-18T12:17:04+09:00

Agent: codex; the valued pattern classification was supplied by internal
agent `sign_termination` and independently audited by lead codex

## Status

The ten pattern exclusions and the five-pattern frontier below are
proved/agent.  The valued translation-quiver identities are
proved/literature at the cited Iyama locator.  The result is not a complete
rank-four theorem and does not settle the Cartan determinant conjecture.

## 1. Setup and exact frontier

Retain the residue-normalized partial-Auslander factorization

```text
F>=0 nilpotent,             RD=I+F,
D>=0, D_ii>=1,             det R=det D=-1.            (1)
```

For the restricted action of `tau` on four omitted indecomposables, write
`C_m` for a closed omitted `tau`-cycle of length `m` and `L_m` for an
omitted chain of length `m` whose last `tau`-image lies outside the omitted
set.  There are fifteen patterns containing a distinct internal `tau`-pair.

Eight are impossible from valued determinant identities and the zero-column
sign test:

```text
C4, C3+C1, C3+L1, C2+C2, C2+L2,
C2+C1+C1, C2+C1+L1, L4.                              (2)
```

Two more are incompatible with the full factorization (1):

```text
L3+C1,                         L2+C1+C1.              (3)
```

Thus an unresolved rank-four counterexample must have one of exactly five
restricted-translation patterns:

```text
L3+L1,       L2+L2,       C2+L1+L1,
L2+C1+L1,   L2+L1+L1.                                (4)
```

Each pattern in (4) has an unvalued mesh block of determinant `-1` with a
nonnegative inverse column.  Hence (4) is sharp for the single zero-column
method, although no full `F,D` or module-category realization is known.

## 2. Valued mesh identities

For the AR sequence ending at `X_j`, let `q_ij` be the multiplicity of `X_i`
in its middle term, and let `P_ij=1` if `tau X_j=X_i`.  Then

```text
R=I+P-Q.                                               (5)
```

No irreducible endomorphism exists, so `q_ii=0`.  If
`c_i=dim_k(End(X_i)/rad)`, valued translation and admissibility give

```text
c_(tau j) q_(tau j,i)=c_i q_ij,                       (6)
```

and the residue weight is constant along a `tau`-orbit.  Nilpotence of `F`
gives a zero column `j`; hence

```text
D e_j=R^(-1)e_j>=0,          (R^(-1))_jj>=1.          (7)
```

A second screen will be used twice: if row `i` of `R^(-1)` is entrywise
nonpositive, then

```text
D_ii=row_i(R^(-1))(e_i+F e_i)<=0,                    (8)
```

contrary to (1).

## 3. Closed restricted orbits

If `tau` permutes the omitted set, put `W=diag(c_i)`.  Equation (6) gives

```text
W R=R^T W P.                                          (9)
```

For nonsingular `R`, determinants force `det P=1`.  This excludes the odd
permutations `C4` and `C2+C1+C1`, for which `det R=0`.

For `C3+C1`, exact mesh symmetry gives

```text
det R=(s+1)^2(4-2s-3ut).
```

Determinant `-1` would force `s=0` and `ut=5/3`, impossible for integer
middle multiplicities.

For `C2+C2`, let `(a,b)` and `(alpha,beta)` be the two proportional valued
pairs.  Then

```text
det R=delta(4-sigma),
delta=(a-b)(alpha-beta),
sigma=(a+b)(alpha+beta).                              (10)
```

Determinant `-1` would require `delta=1,sigma=5`.
Proportionality then makes the two pairs equal with difference one, so
`sigma` is an odd square rather than five.  These arguments close all four
full restricted permutations with a distinct pair; the all-fixed pattern is
already Claim 103's Z-matrix case.

## 4. Four partial patterns fail the zero-column test

For `L4`, the exact block has determinant

```text
det R=-(a^2-a+b-1)(ab-b^2+ac+2a-b+c+1).              (11)
```

The nonnegative integral solutions to `det R=-1` are exactly

```text
(a,b,c)=(0,2,6),                  (1,2,1).
```

Direct inversion gives respectively

```text
[ 1 -4   4 -2]                  [ 2 -4  3 -3]
[-3 11 -10  4]                  [-3  5 -4  3]
[ 3 -11 11 -4]                  [ 3 -6  5 -4]
[-1  3  -3  1]                  [-2  3 -3  2].
```

Every column has a negative entry, contrary to (7).

For `C3+L1`, with reverse cycle multiplicity `s`, proportional terminal
pairs `(u_i,w_i)`, and common positive ratio, determinant `-1` forces

```text
s=0,                            sum_i u_iw_i=3.       (12)
```

Up to cyclic rotation, the only cases are three `(1,1)` pairs or one
supported pair `(1,3)` or `(3,1)`.  Direct inversion in each normal form has
a negative entry in every column, excluding (7).

For `C2+L2`, the notation of (10) and terminal-chain multiplicity `c` gives

```text
det R=delta(3-c-sigma).
```

Determinant `-1` forces `{a,b}={0,1}` and `c=3`; both orientations again
have a negative entry in every inverse column.

For `C2+C1+L1`, let `a,t` be the paired multiplicities between the two-cycle
and fixed object, and let `(u,v),(u',v')` be proportional terminal pairs.
Then

```text
det R=(2-at)(u-v)(u'-v').                            (13)
```

Negative unit determinant forces `at=3`, equality of the terminal pairs,
and `|u-v|=1`.  If `v=u+1`, inverse columns `0,1,2,3` have negative entries
in rows `1,3,2,0`; if `v=u-1`, they have negative entries in rows `3,0,2,1`.
This completes the eight exclusions in (2).

## 5. Two weak survivors fail the full factorization

For `L3+C1`, mesh symmetry gives

```text
det R=-(a+1)(3atu-ctu+2a^2+2tu-2a+2c-2).            (14)
```

Determinant `-1` forces `a=0` and either `(c,tu)=(1,1)` or `(3,3)`.  Every
inverse column is negative somewhere in the second case.  In the first,

```text
R^(-1)=
[-1  1 -2 -u]
[ 0  1  1  u]
[-1  0 -1 -u]
[-t  t -t  0],                    tu=1.
```

The third row is entrywise nonpositive with negative diagonal, so (8)
excludes the full factorization.

For `L2+C1+C1`, let the paired products be `x=at`, `y=bu`, `z=vw`, and let
`h` be the common valued triple product.  Expansion gives

```text
det R=-(s+1)(2h+2x+2y+z-4).                          (15)
```

Thus `s=0` and `2h+2x+2y+z=5`.  Valued support makes `h>0` force
`x,y,z>=1`, which would make the left side at least seven; hence `h=0`.
If both `x,y` were positive, the equation would force `x=y=z=1`, whose full
support would in turn force `h>0`.  Thus at most one of `x,y` is nonzero.  If
both vanish, a decoupled fixed two-object block has `z=5` and a strictly
negative inverse row.  Otherwise, after swapping the fixed objects, `y=0`
and `(x,z)=(1,3)` or `(2,1)`; the relevant inverse row is

```text
[0,-2t,-2,-v],
```

again contradicting (8).  This proves (3), including the multiplicity-five
case invisible to a cap-three search.

## 6. Sharp weak templates for the surviving five

The following unvalued blocks have determinant `-1`, obey the named mesh
symmetries, and have a nonnegative inverse column `j` with diagonal at least
one:

```text
L3+L1:
[1 0 0 0; 1 1 0 0; 0 1 1 -1; 0 -1 -2 1],       j=1.

L2+L2:
[1 0 0 0; 1 1 -1 0; -1 -2 1 0; 0 -1 1 1],      j=3.

C2+L1+L1:
[1 1 -1 0; 1 1 0 -1; 0 -1 1 0; -1 0 -2 1],     j=0.

L2+C1+L1:
[1 0 0 -1; 1 1 0 -1; 0 0 2 -1; -1 0 -1 1],     j=1.

L2+L1+L1:
[1 0 0 0; 1 1 0 -1; 0 0 1 0; -1 -2 0 1],       j=0 or 2.
```

These are only AR-mesh templates.  They do not provide the remaining
columns of `D`, a nilpotent `F`, or a representation-finite host.

## Source and canonical implications

Iyama's valued translation and admissibility identities, and the
identification of `d` with AR middle multiplicity, are in Osamu Iyama,
*The relationship between homological properties and representation
theoretic realization of artin algebras*, arXiv:math/0307392v1, source
`TAU4new.tex`, lines 818--826.

- A rank-four partial-Auslander counterexample has one of the five patterns
  in (4).
- The single zero-column method is exhausted: every surviving pattern has a
  sharp weak template.
- The next theorem must use several columns of `RD=I+F` simultaneously in a
  topological order.  A host or QPA search is premature until a full formal
  factor passes that gate.
