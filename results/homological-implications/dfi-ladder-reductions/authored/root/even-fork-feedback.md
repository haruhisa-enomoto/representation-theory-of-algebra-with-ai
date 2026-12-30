# Scalar feedback at the selected even fork

Date: 2026-09-27. Constructing author: /root.
Status: local proved/agent recurrence identities. This extends the author's
transfer calculation; it is not an audit of another proof. The identities
below are for a source outside the fork and the zero past convention, with
both terminal strip vertices unselected. They do not prove the global bound.

Use the orientation and B,C,D,N arm-type notation in even-fork-elimination.md.
Choose the time phase so X_(r+4j)=x_j and Y_(r+2+4j)=y_j. Write

    a_j=I_X(r+4j−1),    b_j=I_Y(r+4j+1).

These are the incoming strip contributions before fork feedback. All other
phases are zero for one source. Sequences are zero sufficiently far in the
past. The formulas are valid for arbitrary nonnegative integer inputs, even
though actual strip inputs are constrained by the coupled global recurrence.

If one arm is B, remove that arm: all its y-coordinates are zero, and its
negative kernel coordinates are zero because their τ-mates also have y=0.
The remaining arm is precisely an ordinary extra strip column, with its
specified selected coordinates. This treats BB,BC,BD,BN on the relative
kernel graph. The NN case is excluded from finite global dimension by
our generic-rank lemma, apart from the separately trivial A-only case.

## The CC, DD, CD cases

The earlier transfer table gives, respectively:

    CC: x_j=[a_j−y_(j−1)]_+,  y_j=b_j+x_j;
    DD: x_j=a_j+y_(j−1),      y_j=[b_j−x_j]_+;
    CD: x_j=a_j,              y_j=b_j.

Consequently in CC the entire feedback is the scalar recurrence

    x_j=[a_j−b_(j−1)−x_(j−1)]_+,

and in DD it is

    y_j=[b_j−a_j−y_(j−1)]_+.

All omitted coordinates and kernel/middle multiplicities are recovered from
the one-arm transfer formulas. These identities include integer multiplicities.

## The CN case

Let c_j be the free N-arm C-coordinate at time r+3+4j and d_j its
D-coordinate at time r+1+4j. The C-type arm has selected C and a free
D-coordinate x_j at time r+1+4j. Thus the complete equations are

    x_j=[a_j−y_(j−1)+c_(j−1)]_+,
    d_j=[x_j−c_(j−1)]_+,
    y_j=b_j+d_j,
    c_j=[y_j−d_j]_+.

In particular c_j=b_j, and hence

    d_j=[a_j−b_(j−1)−d_(j−1)]_+,
    x_j=[a_j−d_(j−1)]_+,
    y_j=b_j+d_j,   c_j=b_j.

The nested-positive-part elimination uses
[[a−d]_+−b]_+=[a−d−b]_+ for a,b,d≥0.
The DN case is obtained by interchanging the two rows and shifting the
chosen phase by2; it has the corresponding DD-oriented scalar recurrence.

## Binary pulse consequence

When a,b are binary interval indicators, every scalar variable governed by
q_j=[a_j−b_(j−1)−q_(j−1)]_+ (or its row-swapped version) is binary.
It resets to0 whenever a_j=0 or b_(j−1)=1. On every consecutive run with
a_j=1 and b_(j−1)=0, it alternates 1,0,1,0,... starting at1. Thus all
these non-NN fork transfers turn a pair of primitive pulse windows into
bounded unions of interval-restricted mod2 patterns in j (equivalently
mod8 time patterns). The number of run boundaries is bounded by the four
input-window endpoints, independently of the width of the strip.

This gives a finite local response description. It does not prove that
coupled incoming a,b remain primitive pulse windows after repeated fork
encounters; that is an explicit remaining dependency.

## Terminal selections and fork-source exceptions

If either terminal vertex is selected, its corresponding x or y is forced
to0 after forming the residual. The original four-equation transfer system
remains valid with that mask; one must not apply the unmasked scalar formula.
For a fork source, the nonzero initial arm coordinate likewise must be kept
in the original recurrence. The preceding zero-past scalar formulas do not
claim to cover those source impulses.
