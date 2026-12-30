# Same-color superposition and a selected-pair fork unfolding

Date: 2026-09-27. Constructing author: /root.
Status: proved/agent local deduction from the other constructing agent's
ordinary-strip frontier formula. No independent audit of that formula.
Scope: CC/DD right-fork segments bounded on their left by a fully selected
ordinary strip column. Coupled asymmetric forks are not covered.

## Sign coherence

Use the ordinary-strip lattice coordinates in strip-barriers.md. Sources
with the same space-time color, placed at initial time0, have origins on
one antidiagonal; relative to one origin0 the others are (d,−d), d∈Z.
Suppose a unit source has a negative residual at an adjacent frontier join
J=(a_Q,b_P), where P=(a_P,b_P), Q=(a_Q,b_Q), with a_P<a_Q and b_P>b_Q.
All four coordinates are nonnegative relative to this source.

Any other same-color source whose cone contains J has
−b_P≤d≤a_Q. The selected absorber P belongs to its cone when d≤a_P;
Q belongs when d≥−b_Q. These two alternatives cover the interval because
a_P≥0≥−b_Q. The eligible absorber is strictly southwest of J (P,Q≠J),
so the other source has no positive residual at J, even if J is selected.
Thus a negative residual from one source never coincides with a positive
residual from another same-color source.

It follows by induction on levels that the recurrence with a finite sum
of same-color unit initial sources is the sum of their unit recurrences:
positive and negative truncations commute with this sum, by the preceding
sign coherence at every negative unit residual. Selected-coordinate
truncation is linear. In particular both total kernels and middle terms
are additive for such sources. This statement uses the full supplied
frontier description of each unit recurrence; it is not a general claim
about arbitrary nonlinear recurrence initial data.

## Fixed-row reflection

Let the two-row strip end at a fork just beyond its terminal column. Denote
that fork column by L, with the original strip on i<L, and choose rowlabels
so its two arm pairs are (C+,D+),(C−,D−) in the transfer convention.
Consider a doubled ordinary strip and the involution

    R(i,s)=(2L−i, s+L−i mod2).

For interior θ(a_i)=a_(i−1)+b_(i+1),
θ(b_i)=b_(i−1)+a_(i+1), this involution commutes with θ and with the
row-swap τ. It fixes the two vertices at columnL individually. The
space-time color 2s−i mod4 is invariant under R.

For the CC case select the fixed C-row vertex, leave the fixed D-row
vertex unselected, and reflect every selected strip vertex across R.
The opposite boundary is a fully selected column and its reflected copy,
so this is an ordinary finite strip with selected walls.

In the R-invariant dynamics let each off-center orbit coordinate be the
common value at its two vertices, and let u be the value at fixed D.
The fixed C coordinate stays0. The fixed D coordinate receives two copies
of the original terminal X coordinate, giving u_(t+1)=2X_t. The terminal
Y residual is I_Y(t)+u_t−X_(t−1), and the terminal X residual is
I_X(t)−Y_(t−1). These are exactly the original CC equations after setting
u_t=D+_t+D−_t. For a source outside the fork, D+=D− and this identification
is immediate. For a source at either individual free fork D, u_0=1;
the two individual D-coordinates have identical later inputs, so their
sum obeys the same equation from time1 onward.

All residuals on the two unselected original D-vertices are nonnegative:
their τ-mates are selected. Thus they are never proper kernel outputs.
On strip vertices the invariant lift gives exactly the original residuals,
including their negative parts. Kernels on selected C-vertices may be
ignored for the relative kernel graph, so no assertion about matching those
selected multiplicities is needed.

An original strip unit source lifts to e_v+e_Rv. By same-color
superposition, its lifted kernel is K(v)+K(Rv). The reflected summands
agree orbitwise, so the kernel support of the original source is exactly
the reflection quotient of the ordinary unit-source kernel support.
An individual original fork D-source lifts to the fixed central unit and
has the same quotient description. The original two free D-source vertices
may therefore be identified for purposes of their outgoing relative kernel
supports; they have no incoming kernel edges.

The DD case interchanges rows. Consequently any uniform bound on heights
of the ordinary-strip relative kernel graph transfers to these CC/DD
fork segments. No unproved finite-state or bounded-gap reduction enters
this local transfer.

## Limits

This proof assumes the opposite boundary is a fully selected ordinary
column. To apply it with another physical fork on the opposite end requires
an additional compatible unfolding. The CN/DN asymmetric selection cases
and general terminal masks are not settled by this statement. The D_n
conjecture remains open until all boundary compatibility is supplied.
