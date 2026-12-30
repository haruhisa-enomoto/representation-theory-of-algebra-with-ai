# Which free CN endpoint is a proper kernel image?

Constructing author: `/root/homological_candidates`, 2026-09-27.
This is a disjoint construction of incoming D2 edges. It does not
independently recheck the outgoing-source or merger arguments assigned to
`/root/fresh_candidates`.

## Supplied setting and notation

Use the ordinary strip convention

    theta(a_i)=a_(i-1)+b_(i+1),
    theta(b_i)=b_(i-1)+a_(i+1),
    tau(a_i)=b_i, tau(b_i)=a_i.

At its right terminal column L put X=a_L,Y=b_L. The two CN fork arms are
(C1,D1),(C2,D2), with C1 selected and D1,C2,D2 unselected. Both X,Y are
unselected. Write

    p=a_(L-1), q=b_(L-1), r=a_(L-2).

The separate constructing author has established that global acyclicity
forces q unselected, and that X,Y,C2,D1 have no incoming kernel edges.
The case p selected has also been reduced separately to CC. Here p and q
are both unselected, and we determine when D2 is a kernel image.

The displayed strip convention makes I_X=q and I_Y=p at the boundary.
All sequences are y-coordinates in the clipped ladder recurrence. A
selected coordinate is zero at every nonnegative time, since all sources
considered here are unselected proper-approximation sources. Time -1
coordinates are zero. Kernel multiplicities are the negative residuals
before clipping.

## 1. Exact incoming-D2 residual, including all source impulses

The following derivation uses the CN recurrence, with all initial deltas
retained. Denote the initial values at X,Y,C2,D2,D1 by x,y,c,d,e,
respectively; at most one is 1 for a unit source. Initial p,q,r values
are likewise the source deltas in the strip.

Because C1 is selected,

    D1_(t+1)=X_t.

The Y-coordinate satisfies

    Y_1=p_0+e+d,
    Y_(t+1)=p_t+D2_t                 (t>=1).

All these residuals are nonnegative. Consequently the C2-coordinates are

    C2_0=c,
    C2_1=y,
    C2_2=p_0+e,
    C2_t=p_(t-2)                    (t>=3).

The free q-coordinate has residual r_t+Y_t-p_(t-1), giving

    q_1=r_0+y,
    q_2=r_1+e+d,
    q_(t+1)=r_t+D2_(t-1)            (t>=2).

Now the X residual is q_t+C2_t-Y_(t-1). Substitution gives the
nonnegative values

    X_0=x,
    X_1=q_0+c,
    X_2=r_0+y,
    X_3=r_1+e,
    X_t=r_(t-2)                     (t>=4).

The D2 residual at level n is X_(n-1)-C2_(n-2), with the negative-index
convention. At levels 1,2,3 it is respectively x,q_0,r_0 and has no
negative part. At every subsequent level it is

    raw_D2(t+4)=r_(t+1)-p_t,         t>=0.

Thus the exact D2 kernel multiplicity recorded at level t+4 is

    [p_t-r_(t+1)]_+.

This identity holds for every unselected unit source, including X,Y,D1,
C2,D2 sources, and includes their startup impulses. It is not restricted
to a source outside the fork.

## 2. Untwisted rows and exact deficit transport

Define new row names by parity relative to L:

    Z_i=a_i, W_i=b_i  when i=L mod2;
    Z_i=b_i, W_i=a_i  otherwise.

Then

    theta(Z_i)=W_(i-1)+Z_(i+1),
    theta(W_i)=Z_(i-1)+W_(i+1),
    tau(Z_i)=W_i.

In particular p=W_(L-1) and r=Z_(L-2). For every ordinary index i define

    delta_i(t)=[W_(i+1)(t)-Z_i(t+1)]_+,   t>=0.

When Z_i is unselected its recurrence is

    Z_i(t+1)=[Z_(i-1)(t)+W_(i+1)(t)-W_i(t-1)]_+.

The elementary identity

    [A-[A+B-C]_+]_+ = min(A,[C-B]_+)   (A,B,C>=0)

therefore gives exact transport:

    delta_i(t)=min(W_(i+1)(t), delta_(i-1)(t-1)).

At t=0 the rightmost deficit at time -1 means
`[W_i(-1)-Z_(i-1)(0)]_+=0`, so the formula remains valid at startup.
If Z_i is selected, instead

    delta_i(t)=W_(i+1)(t).

If W_(i+1) is selected, delta_i(t)=0 regardless of the selection of Z_i.
The incoming-D2 identity becomes simply

    kernel_D2(t+4)=delta_(L-2)(t).

## 3. Rightmost-selection criterion

Assume the ordinary prefix contains at least one occupied selected column,
and let h be its largest occupied index. Since columns L-1,L are free,
h<=L-2. No condition on selections or on the other endpoint strictly to
the left of h is required, apart from the ordinary-strip recurrence on
the displayed terminal interval.

**Claim.** D2 occurs in a proper kernel if and only if Z_h is selected.
Equivalently, when the separate maxima exist, the largest selected Z
index is at least the largest selected W index.

If Z_h is unselected, W_h is selected by the definition of h. Hence
`delta_(h-1)(t)=0` for all t. Every Z_i with h<=i<=L-2 is unselected,
so the transport identity propagates this zero to delta_(L-2) at every
time. Section1 then proves there is no D2 kernel output from any proper
source, including a fork source. Notice that this implication does not
require global acyclicity.

Conversely suppose Z_h is selected. Choose the unselected unit source
W_(h+1). At time0,

    delta_h(0)=W_(h+1)(0)=1.

All columns h+1,...,L are empty. Along the shortest right-going path from
this source,

    W_(i+1)(i-h)=1,                  h<=i<=L-2.

Indeed theta(W_j) contains W_(j+1), and before reaching the fork this is
the unique path that travels that far to the right in the stated number
of steps. No selected vertex lies on it and no translated subtraction
can reach its leading edge. Applying the transport identity inductively
therefore gives

    delta_i(i-h)=1,                  h<=i<=L-2.

The ladder of W_(h+1) has a D2 kernel term at level L-h+2. This is a
proper-source witness, because W_(h+1) is unselected. The criterion is
proved, again without using acyclicity.

## Scope and interface

This criterion applies after any independently justified left-boundary
transfer that gives an ordinary terminal prefix with a rightmost occupied
column. It also applies directly when such a selected column lies in the
physical strip. A case with no occupied ordinary column at all must be
handled by its left-boundary construction or the separate dimension
reduction; it is not silently included in the criterion.

The outgoing D2 kernel is the separate authored ray formula supplied by
`/root/fresh_candidates`: if j<L is the rightmost selected b-row vertex,
then K(D2) is the single vertex a_(j+1), discarded if selected. Combining
that outgoing formula with the present incoming criterion, and imposing
global acyclicity, is assigned to that agent. No height conclusion for
that combination is asserted in this note before its argument is complete.

The pure integer diagnostic that suggested the criterion was not used in
its proof. In particular, the argument above has no finite-n cutoff and
no computational certificate as a load-bearing premise.
