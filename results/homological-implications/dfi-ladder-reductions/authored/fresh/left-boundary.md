# Left-fork parity compatibility and exact boundary transfer

Constructing author: `/root/fresh_candidates`, 2026-09-27.
This is a new symbolic construction from the supplied augmented AR data. It
uses no computational algebra operations and does not independently audit the
AR data, another agent's proof, or the DFI conjecture. In particular it does
not itself prove a bound on ladder height.

## Supplied left boundary

Write the strip as `a_i,b_i`, with `a_1=Y_1`, `b_1=X_1`,
`a_2=M_1`, `b_2=N_1`. At the left end attach four symbols `A,B,R,O`, where
`O` denotes the formal zero vertex. The formulas supplied for the augmented
recurrence are

```
τA=B, τB=A, τR=O, τO=R;
θA=θR=a_1,       θB=θO=b_1;
θa_1=b_2+B+O,   θb_1=a_2+A+R.
```

The formal symbol O is always selected. Its positive selected output and
negative kernel output are discarded. It is never an initial source. The
other vertices can be selected or unselected. The recurrence is

```
y_(-1)=0, y_0=e_v;
z_(t+1)=θ y_t−τ y_(t−1);
y_(t+1)=(positive part of z_(t+1) outside the selected set).
```

Selection does not delete a chosen source at level zero.

## Parity lemma

Assign column and row coordinates as follows:

```
a_i : (i,0),       b_i : (i,1);
A,R : (0,1),       B,O : (0,0).
```

There are two vertices with each row coordinate at column zero. This causes
no problem for the following support statement. If the initial source has
coordinates `(s,r)`, every possible nonzero coordinate `(i,u)` at level t,
including any raw, positive or negative output at that level, satisfies

```
i−s+t is even,
u+(i−s+t)/2 = r modulo 2.                   (1)
```

Indeed every θ-arrow moves one column left without changing row, or one
column right while changing row. This includes all eight arrows involving
the four arms. In either case the expression in (1) is unchanged when time
advances by one. Every τ-pair has the same column and opposite rows, so the
subtracted term `τ y_(t−1)` also satisfies (1) when placed at level `t+1`.
Taking coordinatewise positive or negative parts, deleting selected
coordinates, and discarding the formal outputs preserve the support
condition. Induction proves the lemma, including sources on A, B or R.

More explicitly, put `h=s+2r` modulo four. The only allowed time phases are

```
a_1 : t=h−1 mod4,       b_1 : t=h+1 mod4;
A,R : t=h+2 mod4,       B,O : t=h mod4.        (2)
```

Thus the fork's two row types alternate in time; they cannot mix the two
space-time colors used in the odd-terminal argument.

## Global odd-terminal unfolding with the left fork included

Let the odd right terminal be at `L=2m+1`, with a single vertex T. Its
operators are `τT=T`, `θT=a_(L−1)+b_(L−1)`, and the last ordinary strip
column has the right-neighbor T. Replace this terminal by an ordinary strip
running from columns 1 through `2L−1`. Keep the original four left arms at
column zero, and add four right arms `A',B',R',O'` at column `2L`. Give the
right arms the same row labels as their unprimed counterparts, and put

```
τA'=B', τB'=A', τR'=O', τO'=R';
θA'=θR'=b_(2L−1),     θB'=θO'=a_(2L−1);
θa_(2L−1)=a_(2L−2)+A'+R';
θb_(2L−1)=b_(2L−2)+B'+O'.
```

Select O and O', and select all reflected copies of selected original
vertices. Define an involution F on the doubled graph by

```
F(a_i)=τ^(L−i−1) a_(2L−i),
F(b_i)=τ^(L−i−1) b_(2L−i),
F(A)=A', F(B)=B', F(R)=R', F(O)=O',
```

with the primed symbols mapped back to their unprimed mates. This commutes
with θ and τ. On the strip this is the direct calculation in
`odd-boundary.md`; at the fork it follows from the displayed right-arm
formulas. The assumption that L is odd makes `L−1` even, so the arm row labels
are preserved under F, as required by the strip reflection at column zero.

All F-orbits have two members. The orbit quotient is the original left-fork
and odd-terminal graph: the orbit of `a_L,b_L` becomes T, and each primed arm
projects to its corresponding unprimed arm. Use only one chosen lift of the
source.

The parity lemma applies on the entire doubled finite graph. On ordinary
strip vertices F changes the congruence expression in (1) by
`2(L−i)−1`, which is odd. On an unprimed arm, F preserves its row but increases
its column by `2L`; the change in the expression is L, also odd. On primed
arms the change is −L. Hence at any level each F-orbit contains at most one
supported coordinate.

It follows that the orbit projection adds no two supported coefficients and
causes no cancellation. It therefore commutes with coordinatewise positive
and negative truncation, absorption on the invariant selected set, and the
retained recurrence. The two formal vertices project to the same formal
vertex O; their discarded outputs project to the discarded output downstairs.
Every real middle and kernel output projects exactly. Two consecutive zero
retained levels occur upstairs if and only if they occur downstairs.

This proves that the odd-terminal unfolding is globally compatible with the
supplied left fork, including arbitrary selection of A, B, R and arbitrary
real initial source. The previously stated left-compatibility dependency in
`odd-boundary.md` is now resolved for exactly this augmented model.

## Exact finite-memory left transfer

The same boundary can be eliminated algebraically without unfolding. This
also records what information an interior frontier argument has to retain.
Write `a_t,b_t,c_t,d_t` for the coefficients at `a_1,b_1,a_2,b_2` in `y_t`,
and write `A_t,B_t,R_t,O_t` for the arm coefficients. Let
`α,β,ρ` be one or zero according as A, B, R are unselected or selected, and
let `η_a,η_b` be the corresponding indicators for `a_1,b_1`. Set all
coefficients at time −1 to zero and initialize time zero by the chosen
single source. In particular `O_t=0` for all `t>=−1`.

Coefficient extraction gives the exact arm recurrences, for all `t>=0`:

```
A_(t+1)=α [b_t−B_(t−1)]_+;
B_(t+1)=β [a_t−A_(t−1)]_+;
R_(t+1)=ρ b_t;
O_(t+1)=0.
```

Here `[x]_+=max(x,0)`. The raw arm outputs before selection are

```
A: b_t−B_(t−1),   B: a_t−A_(t−1),
R: b_t,           O: a_t−R_(t−1).
```

Thus A and B have kernel outputs `[B_(t−1)−b_t]_+` and
`[A_(t−1)−a_t]_+`, respectively; R has no negative output. Selected real-arm
middle outputs are their positive raw outputs. Both signs at O are ignored.
These statements include sources on selected real arms; their time-zero
coefficients remain in the displayed formulas and are not silently deleted.

At the first strip column the exact recurrences are

```
a_(t+1)=η_a [c_t+A_t+R_t−b_(t−1)]_+;
b_(t+1)=η_b [d_t+B_t−a_(t−1)]_+.
```

For `t>=1`, the R equation gives the reduced transfer

```
a_(t+1)=η_a [c_t+A_t−(1−ρ)b_(t−1)]_+;
b_(t+1)=η_b [d_t+B_t−a_(t−1)]_+.
```

The first line at t=0 must retain any initial source on R through R_0; the
unreduced formula already handles it. This gives a uniform finite-memory
transfer for all eight choices of `(α,β,ρ)`, with no enumeration.

By (2), only one of the A/B phases can be active at a time. After omitting
forced zero phases, the nontrivial arm memory is a single scalar updated by
`x_new=ε[c−x_old]_+`, where incoming c alternates between the allowed b and a
coefficients and ε alternates between α and β. The exact two-step formulas
above should be used for initialization, in particular for arm sources. This
scalar description does not assert that the scalar is bounded independently
of the incoming coefficients.

## Scope and remaining issue

The color compatibility and doubled-graph quotient are exact for the entire
supplied augmented odd graph. The transfer formulas are exact local boundary
formulas for every selection pattern. Neither construction removes all fork
vertices: the doubled graph still has a left fork and its reflected copy.
The two arms at a given column-zero row have the same space-time color, so
the parity argument cannot identify those two arms with each other.

Consequently these results resolve the compatibility problem but do not
supply the missing uniform bound for the interior-plus-boundary recurrence.
No full DFI resolution is claimed.
