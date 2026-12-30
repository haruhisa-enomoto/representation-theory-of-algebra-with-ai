Date: 2026-07-13 07:52 JST
Agent: codex
Type: proof

# Two-branch flux propagation is local, and the first successor forces a fourth moment

## 0. Outcome

The apparent next obstruction in
`2026-07-13-0740-codex-two-branch-packet-independent-cross-audit.md`
was the possibility that two fan defects communicate through a long singleton
sigma segment while carrying unequal positive coefficients.  Exact translation
incidence rules out that nonlinear situation when there are exactly two
branching meshes.

Let a branch end at `b`, put `a=tau(b)`, and let `N=pred(b)`.  If `a` is
nonprojective and at least two arms in `N` are nonprojective, then the mesh
ending at `a` is itself branching.  Consequently, with only two branching
meshes, a wall-free fan can feed another wall-free fan only when the source of
one fan is exactly the endpoint of the other.  Arbitrarily long singleton
separations carry only direct old-wall Boolean data; they do not carry a
nonlinear fan coefficient.

For the remaining adjacent double fan, the complete flux reaching the old wall
is

```text
(ell-1)(k-1)-q,                                            (0.1)
```

where `k,ell` are the selected arm counts in the two fans and `q` is the
selected matched-rail overlap.  This is the `D_4` coefficient from the 07:35--
07:40 notes, now obtained without assuming equal incoming rail values.  The
unequal values are forced to be `ell-1` and `ell-2`; exact incidence does not
allow arbitrary independent coefficients.

The endpoint test in `(0.1)` closes through third moments.  The first immediate
successor of an outer arm tests `(0.1)` after deleting that distinguished arm.
This creates the first genuine fourth-order state.  In a symmetric `h`-rail
packet its coefficient is

```text
12 binom(h,4).                                              (0.2)
```

I give an exact sixteen-vertex witness below.  It is a full-coverage acyclic
exact multiplicity-free TQ satisfying the standard A0--A4 filters.  Deleting
its distinguished successor changes one good state into a bad state with
linear wall value zero.  Thus the order-three state of the bare alternating
fan is provably insufficient after the first legal sigma extension.

This is a bounded two-branch propagation law and a sharp next-moment
certificate.  It is not yet an aggregate reversal theorem for every decorated
two-branch packet.

## 1. Why a long nonlinear connector cannot occur

Let `Gamma` be a finite exact marked multiplicity-free translation quiver with
injective partial translation `tau`.  Suppose a nonprojective branching mesh
ends at `b`, and write

```text
a=tau(b),                     N=pred(b),
N^-=N-P.                                                   (1.1)
```

For every `y in N^-`, the translation `tau(y)` exists.  The fan arrow

```text
a -> y
```

and exact translation incidence give

```text
tau(y) -> a.                                               (1.2)
```

The vertices `tau(y)` are distinct because `tau` is injective.  Hence

```text
|pred(a)| >= |N^-|.                                       (1.3)
```

This proves:

> **Branch-source lemma.**  If `a` is nonprojective and `|N^-|>=2`, then the
> mesh ending at `a` is branching.

Now assume `Gamma` has exactly two branching meshes, ending at `b_1,b_2`.
For the second fan put `a_2=tau(b_2)`.  If

```text
a_2 notin P and a_2 != b_1,                               (1.4)
```

the branch-source lemma forces

```text
|pred(b_2)-P|<=1.                                         (1.5)
```

If no selected projective arm occurs, the first positive-part correction of
the fan is

```text
(|T|-1)a_2,                                                (1.6)
```

where `T` is the selected nonprojective arm set.  By `(1.5)`, `(1.6)` is zero.
Thus this fan cannot transmit wall-free flux through `a_2` to a remote first
fan.  If `a_2` is projective, the flux has already hit the old wall.  In both
cases the long connector carries only the ordinary direct-wall Boolean
condition.

Therefore the only nonlinear two-fan composition is

```text
a_2=b_1.                                                   (1.7)
```

This includes the alternating `D_4` packet.  The reciprocal branch-as-arm
packets of the 07:32 and 07:36 notes are the other possible short interface,
but their downstream source is an old projective or has at most one
nonprojective arm; their interaction is the already solved Boolean connector
flux rather than the nonlinear coefficient `(0.1)`.

This proves that an arbitrary string of singleton meshes does not require an
unbounded transfer state in exactly-two-branch scope.  The nontrivial state is
concentrated at the adjacent interface `(1.7)`.

## 2. The matched rails at an adjacent interface

Assume `(1.7)`.  Write

```text
a=tau(b_1),                N_1=pred(b_1),
b_1=tau(b_2),              N_2=pred(b_2).                 (2.1)
```

There is a canonical bijection

```text
N_2-P  ->  N_1-I,                  y |-> tau(y).           (2.2)
```

Indeed, if `y in N_2-P`, then `(1.2)` with `a_2=b_1` gives
`tau(y) in pred(b_1)=N_1`, and `tau(y)` is noninjective because `y` is its
tau-preimage.  Conversely, if `x in N_1-I`, let `y=tau^(-1)(x)`.  The arrow
`x->b_1` and exact incidence give `b_1->y`; since

```text
succ(b_1)=pred(b_2)=N_2,
```

we have `y in N_2-P`.  This proves `(2.2)`.

Thus every nonprojective outer arm has a unique inner matched rail.  No
equality of its eventual positive coefficient is assumed.

## 3. Exact unequal-coefficient propagation

Fix a deleted set and start the Q factor ladder at `b_2`.  If a selected arm
of `N_2 cap P` occurs, the old wall is reached in the first layer.  Exclude
those direct-wall states and put

```text
T_2=D cap (N_2-P),                    ell=|T_2|.
```

Let `T_1=D cap N_1`.  The first three nonwall layers are

```text
L_1=sum_(y in T_2) y,

L_2=(ell-1)b_1,

L_3=sum_(x in T_1)
       [ell-1-1_(tau^(-1)x in T_2)] x.                    (3.1)
```

Formula `(3.1)` is just the Euler mesh relation twice: the second branch
subtracts one copy of `b_1`, and each selected outer rail subtracts one copy
of its matched inner arm.  It exhibits the unequal incoming coefficients
exactly:

```text
ell-1 on an unmatched selected inner rail,
ell-2 on a matched selected inner rail.                   (3.2)
```

There are no arbitrary independent positive weights.

If a projective inner arm occurs with a positive coefficient in `(3.1)`, the
wall is reached.  In the remaining wall-free sector, let

```text
k=# selected nonprojective inner arms,
q=# selected matched inner/outer pairs.                   (3.3)
```

The branch-source lemma applied to the first fan shows that its translation
source `a` is projective whenever this sector can be nonzero.  The coefficient
of `a` in the next layer is

```text
sum_(nonprojective x in T_1)
  [ell-1-1_(matched outer selected)] -(ell-1)

=(ell-1)(k-1)-q.                                         (3.4)
```

This proves `(0.1)`.  Positive-part truncation causes no hidden term: for
`ell>=2`, every coefficient in `(3.1)` is nonnegative.

For a globally good base state the first fan itself is covered.  After the
direct-wall cases are removed, this forces `k>=2`.  Since `q<=min(k,ell)`, a
nonpositive value in `(3.4)` can occur only in the following small layers:

```text
ell=2, k<=3,
or ell=3, k=2 and q=2.                                   (3.5)
```

The eligibility constraints of the individual outer arms eliminate some of
these rows, as in the alternating-fan proof, but cannot introduce a larger
one.  Hence the branch endpoint itself needs moments only through order
three.  Hereditary `D_4` is the equal-three-rail control in which the sole new
surviving row is the familiar `(k,ell,q)=(3,2,2)` after reversing the two
letter names.

## 4. Immediate successors and the fourth moment

Let `y in N_2-I` and put

```text
s_y=tau^(-1)(y).
```

Because there is no third branching mesh, exact incidence gives

```text
pred(s_y)={b_2}.                                           (4.1)
```

Starting the ladder at `s_y`, the first layer is `b_2`.  If `b_2` is
selected, the next layer is exactly

```text
T_2-{y},                                                   (4.2)
```

where `{y}` is removed only when `y` was selected.  Therefore the complete
two-fan test for `s_y` is `(3.1)`--`(3.4)` with

```text
ell_y=|T_2-{y}|,
q_y=# matched pairs after removing y.                     (4.3)
```

The exceptional endpoint layers have `ell_y<=3`; a selected distinguished
arm can therefore make the original outer count equal to four.  The first
new state occurs in the alternating rail packet with

```text
|X|=3,
Y={two members of X} union {j},
j notin X,
y_j and s_j selected.                                    (4.4)
```

Here `X` is the selected inner-arm set and `Y` the selected outer-arm set.
The base endpoint `b_2` sees

```text
(|Y|-1)(|X|-1)-|X cap Y|=2*2-2=2>0,                       (4.5)
```

so it is good.  The successor removes `j`; then

```text
(|Y-{j}|-1)(|X|-1)-|X cap (Y-{j})|
  =1*2-2=0,                                               (4.6)
```

so `s_j` is bad.

Across a symmetric `h`-rail packet with a successor on every rail, the number
of states `(4.4)` is

```text
binom(h,3)(h-3)binom(3,2)=12binom(h,4).                   (4.7)
```

This proves both assertions promised in `(0.2)`:

- a fourth binomial moment is genuinely present;
- order four suffices for the first successor layer, because `(4.3)` changes
  an endpoint count by at most one.

Vertices farther down an ordinary singleton sigma string do not create a
fifth moment.  Their first two singleton layers make the usual exact
translation cancellation before reaching `b_2`; this is the rooted-star
clause already used in the one-branch reduction.  Thus, within exactly-two-
branch scope, the nonlinear transfer state is bounded by

```text
(k,ell,q; distinguished-rail membership),                (4.8)
```

and its aggregate Booleanization uses moments through order four.

## 5. A self-contained sixteen-vertex certificate

Take vertices `0,...,15`.  Put

```text
p_0=0,                  p_i=i                 (1<=i<=4),
x_i=4+i                (1<=i<=4),
b_1=9,
y_i=9+i                (1<=i<=4),
b_2=14,                 s_4=15.                              (5.1)
```

The arrows are

```text
p_i -> p_0 -> x_i -> b_1 -> y_i -> b_2       (1<=i<=4),
b_2 -> s_4,                                                   (5.2)
```

and the translation is

```text
tau(x_i)=p_i,            tau(b_1)=p_0,
tau(y_i)=x_i,            tau(b_2)=b_1,
tau(s_4)=y_4.                                               (5.3)
```

Equations `(5.2)`--`(5.3)` satisfy exact translation incidence.  The only
branching meshes end at `b_1,b_2`; every other nonprojective mesh is nonempty
and singleton.  Its walls are

```text
P={0,1,2,3,4},               I={10,11,12,14,15}.            (5.4)
```

Consider

```text
D={0,5,6,7,9,10,11,13,14,15}.                              (5.5)
```

This is `(4.4)` with `X={1,2,3}`, `Y={1,2,4}`, and distinguished rail `4`.
The triangular Q wall values on the selected vertices are

```text
g_0=1,
g_(x_1)=g_(x_2)=g_(x_3)=1,
g_(b_1)=2,
g_(y_1)=g_(y_2)=1,       g_(y_4)=2,
g_(b_2)=2,
g_(s_4)=g_(b_2)-g_(y_4)=0.                                (5.6)
```

Hence `D-{s_4}` is Q-good, while `D` is not.  This is an exact rational-free
certificate that the successor detects the fourth-order state.

As a hostile diagnostic, exact ladders on all `2^16` subsets give equal Q and
S kept-size profiles

```text
[1,13,64,182,350,495,547,497,389,
 274,179,110,63,32,14,5,1],                               (5.7)
```

with `3216` good sets on each side.  The TQ has full Q/S coverage and passes
the acyclic A0--A4 filters, but fails the positive-additive/H1 realizability
filters.  Thus `(5.7)` is a pure-TQ control, not an algebra theorem and not
proof input for the propagation lemmas.

## 6. The two compulsory controls

For the chiral reciprocal packet of the 07:32--07:40 notes, the downstream
branch source is an old projective and the only nonprojective connector arm is
the reciprocal endpoint.  The branch-source lemma therefore sends it to the
Boolean matrix flux

```text
(B-A)tr [[1,-r],[t,0]],
```

with no nonlinear moment beyond the already proved aggregate cancellation.

For hereditary `D_4`, the source of the second fan is the first branch
endpoint and there are three matched rails.  Formula `(3.4)` is exactly its
coefficient.  Since no fourth rail and no outer successor exist, `(4.7)`
vanishes and the third-moment correction of the alternating-fan theorem is
complete.

Thus the two controls occupy the two sides of the structural dichotomy, and
the sixteen-vertex packet is the first legal sigma extension that activates
the next moment.

## Proposed ledger changes

None without owner instruction.  The branch-source lemma, matched-rail
bijection, adjacent unequal-coefficient formula, and fourth-moment certificate
are proved/agent.  A general aggregate reversal theorem for all decorated
two-branch packets, any AR-realizability statement for the sixteen-vertex
control, and general OP remain open.
