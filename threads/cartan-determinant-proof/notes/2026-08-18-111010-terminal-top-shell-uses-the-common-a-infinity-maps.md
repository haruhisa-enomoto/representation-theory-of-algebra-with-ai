# Terminal top shells use the common `A_infinity` twisting maps

Date: 2026-08-18T11:10:10+09:00

Agent: codex; proof attack supplied by internal agent `minimal_cobar` and
independently audited by lead codex

## Status

The terminal-shell lemma and its rank-two consequences are proved/agent.  The
result is a multiplication-sensitive strengthening of Claims 39 and 41, not a
proof of the Cartan determinant conjecture.

## Setup

Let `E` be a proper minimal strictly unital positive augmented
`A_infinity` algebra over `S=k^n`, with

```text
E^0=S,       E^q=0 for q>D,       E^D!=0.
```

Assume that `S` is perfect and that its Koszul double dual is concentrated in
degree zero.  Claim 39 gives each augmentation simple a finite minimal
unshifted twisted resolution

```text
P_i=direct_sum_(p=1)^N x_p e_(j_p)E -> S_i
```

in a strict semifree order.  Its twisting entries have degree one and point
from a later cell to an earlier cell.  A differential block along a chain of
`s-1` twisting entries is a slice of the same operation `m_s`; this common-map
information is the new input below.

## Every terminal suffix is top-exact

Let `F_r` be the prefix of the first `r` cells and `Q_r=P_i/F_r` the terminal
suffix.  The long exact sequence of

```text
0 -> F_r -> P_i -> Q_r -> 0
```

and `H^D(P_i)=0=H^(D+1)(F_r)` give

```text
H^D(Q_r)=0.                                             (1)
```

As `Q_r^(D+1)=0`, its actual twisted differential

```text
d^(D-1):Q_r^(D-1) -> Q_r^D
```

is surjective for every terminal cut.

Define the first left top-active arity

```text
a_L=min{s>=2:
  m_s((E^1)^(tensor(s-1)),E^(D-1)) -> E^D is nonzero},  (2)
```

with compatible vertex corners understood.  It is finite by (1), applied to
a resolution whose root row meets `E^D`.

For every simple resolution, the last `a_L-1` cells have zero top Ext rows.
Indeed, a suffix with fewer than `a_L` cells contains too few twisting edges
to use a top-active operation, so its top differential is zero; (1) then
forces its degree-`D` term to vanish.  In the suffix consisting of the last
`a_L` cells, only its first top row can remain.  Its top differential is the
single chain through every later cell, hence one slice of `m_(a_L)`, and that
slice surjects onto the remaining top row.

The opposite algebra gives the corresponding right top-active arity and
column statement.

There is also a support version which does not assume one pure arity.  Put

```text
Z_L={j:e_jE^D=0},       e_Z=sum_(j in Z_L)e_j.
```

If `e_Z E^1 e_Z=0`, cut a resolution immediately before its last cell whose
type is outside `Z_L`.  Every longer twisting chain contains an internal
`Z_L`-to-`Z_L` degree-one edge and vanishes.  Top surjectivity is therefore
ordinary Yoneda multiplication, and

```text
E^D=E^1 E^(D-1).                                      (3)
```

The opposite condition gives `E^D=E^(D-1)E^1`.

## Rank two

Now take `E=Ext_A^*(A/J,A/J)` for a split-basic finite-global-dimension
algebra with two simples.  The last-cell lemma gives a zero row of `E^D`, and
its opposite gives a zero column.  Thus `E^D` is supported in one corner.
The strong no-loop theorem makes the diagonal corners of `E^1` zero, so the
zero-top-row and zero-top-column types satisfy the support hypotheses above.
Consequently

```text
E^D=E^1E^(D-1)=E^(D-1)E^1,                            (4)
```

and, for the Ext-dimension matrices `B_q`,

```text
B_D <= B_1 B_(D-1),       B_D <= B_(D-1) B_1          (5)
```

entrywise.  These inequalities are only the rank shadows of two actual
surjective Yoneda-product maps.

For `gldim A<=3`, this gives a short proof of the already known determinant
one boundary.  If a positive two-by-two Cartan matrix had determinant `-1`,
both diagonal entries of its inverse would be negative.  But

```text
C^(-1)=I-B_1+B_2-B_3
```

has diagonal `1+(B_2)_ii-(B_3)_ii`.  Negativity at both vertices would force
both diagonal entries of `B_3` to be nonzero, contradicting the one-corner
support of the top Ext matrix.

## Stress tests and exact obstruction

- Happel's two-simple global-dimension-three algebra has one-corner `B_3` and
  passes both product surjections.
- In the pure-`m_3` cyclic Nakayama example, the last two cells have zero top
  rows and the preceding top row is reached by the unique `m_3` slice.  This
  shows why the arity statement, rather than an `m_2` assertion, is needed in
  higher rank.
- The smooth negative tensor model has no finite top degree `D`, exactly the
  hypothesis where the argument stops.

The terminal suffix cannot be peeled inductively.  The next part of the long
exact sequence is

```text
H^(D-1)(Q_r) ~= H^D(F_r),                              (6)
```

and the right side need not vanish.  Thus (1) supplies top surjectivity but
does not identify its kernel with the next image.  A genuine advance now
requires a common left/right kernel theorem using the same Maurer--Cartan
data and the `A_infinity` associativity identities.  Independent dimension
bounds cannot supply it: the existing formal negative witnesses already
pass the two inequalities in (5).

## Canonical implications

- Every finite unshifted minimal resolution has an arity-controlled terminal
  top shell governed by one actual higher-product slice.
- In rank two the top Ext layer is generated on both sides by ordinary
  Yoneda multiplication.
- The minimal-cobar proof route has a precise next target: control the common
  kernels of these two top-product surjections.  Terminal-cell induction
  without such a theorem is invalid by (6).
