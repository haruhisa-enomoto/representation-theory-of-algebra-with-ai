Date: 2026-07-14T18:49:38+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: maximal-endpoint rank mixing; raw-current rank mixing; cap/contact ownership

# The unique unit-top contact packet explains the loop rank shift but cannot explain hereditary D4

## 1. Outcome

There is a smallest genuine rank-changing contact packet common to hereditary
`D4` and `loop_two_exits`.  In the three-arm notation below, its three full
supports are

```text
D_i={q,d,c_i,u_j,u_k},       {i,j,k}={1,2,3}.       (1.1)
```

Each `D_i` contains the two-middle contact at `tau(d)=q`.  Its Q and S raw
currents have two actual top Hasse edges, one adding `c_i` and one adding
`q`.  Removing the two top seats gives exact rank-four contact currents of
values `2/3` and `5/6`; the full currents have values `5/3` and `11/6`.
Thus the Q-minus-S defect `-1/6` can be located at rank four or transported
to rank five by an explicit pair of actual Hasse edges.

For one arm the endpoint-rank change is

```text
(rank 4,rank 5)=(+1/6,-1/6),                        (1.2)
```

and the three arms give

```text
(+1/2,-1/2).                                        (1.3)
```

This is exactly the maximal-endpoint rank vector of `loop_two_exits`.
It is not inferred from total equality: it is the sum of the three displayed
local `-1/6` packets.

The same three packets, with the same currents and signs, occur in hereditary
`D4`.  There the mandatory vector is instead

```text
(-3/2,+3/2).                                        (1.4)
```

Hence after the common packet a D4-only residual

```text
(-2,+2)                                             (1.5)
```

is forced.  An exact bounded exhaustion gives no other packet of the form
“identical lower current plus one top seat” in either control.  Therefore the
D4 residual cannot be a second unit-top support exchange.  It must use a
multi-seat terminal-contact/cap current, or cancel earlier cells whose lower
currents are not identical.

There are two further limitations.  First, the three-arm packet has a
twofold Q-side claimant ambiguity, so even its perfect loop scalar is not yet
a once-only global differential.  Second, its Q and S top seats have the same
raw rank and cancel in the raw-rank vector.  It therefore does not explain the
raw-current deltas from the 18:35 addendum.  The packet is a real local piece,
not the global claimant complex.

## 2. Common exact AR data

Write the two controls as three arms

```text
r_i -> q -> u_i -> d -> c_i -> h,                   (2.1)

tau(d)=q,        tau(c_i)=u_i.                      (2.2)
```

The exact labels are

```text
hereditary D4:
  q=0, d=8, h=4,
  (r_1,r_2,r_3)=(1,2,3),
  (u_1,u_2,u_3)=(9,10,11),
  (c_1,c_2,c_3)=(5,6,7);

loop_two_exits:
  q=0, d=7, h=6,
  (r_1,r_2,r_3)=(1,2,6),
  (u_1,u_2,u_3)=(8,9,10),
  (c_1,c_2,c_3)=(4,5,3).                            (2.3)
```

In D4 the three `r_i` are projective and `h` is a distinct injective
terminal contact.  In the loop, `r_3=h` and `tau(h)=d`; this is the folded
third arm.  Equations (2.1)--(2.2), including all valuations one, are the
only data used for the common current below.

For fixed `i`, let `{i,j,k}={1,2,3}` and define

```text
G_i^Q={q,d,u_j,u_k},
G_i^S={c_i,d,u_j,u_k},
D_i=G_i^Q+c_i=G_i^S+q.                              (2.4)
```

The internal Q contact on `D_i` is

```text
tau(d)=q,       pred(d) intersect D_i={u_j,u_k}.    (2.5)
```

It is a two-middle contact rather than a strict one-middle hook.  Dually,
the S orientation has the same two middle roles between `d=tau_S(q)` and
`q`.  This is why the ordinary strict-hook detector sees no hook on `D_i`
even though the contact is actual.

## 3. Complete currents and symmetric actual-Hasse reductions

Suppress the support label `D_i`.  Exact factor-ladder evaluation of its
32 subsets gives the complete nonzero currents

```text
K_Q(D_i)=
 -1/6[q]
 +1/6[qu_j]+1/6[qu_k]
 +1/2[qu_ju_k]
 +[qdu_ju_k],                                      (3.1)

K_S(D_i)=
 -1/6[c_id]
 +1/2[c_idu_j]+1/2[c_idu_k]
 +[c_idu_ju_k].                                    (3.2)
```

Consequently

```text
kappa_Q(D_i)=5/3,       kappa_S(D_i)=11/6.          (3.3)
```

Every displayed availability is an actual Hasse cover.  There is a
canonical arm-swap-symmetric reduction of the lower part.  Put

```text
A=q, B_j=qu_j, B_k=qu_k, C=qu_ju_k, G=G_i^Q,

H_i^Q=
  1/12(A->B_j+A->B_k)
 -1/12(B_j->C+B_k->C)
 -2/3(C->G).                                       (3.4)
```

With `partial[X->Y]=[Y]-[X]`, direct expansion gives

```text
partial H_i^Q=K_Q(D_i)-[G_i^Q]-(2/3)[G_i^Q].       (3.5)
```

On the S side put

```text
A=c_id, B_j=c_idu_j, B_k=c_idu_k, G=G_i^S,

H_i^S=
  1/12(A->B_j+A->B_k)
 -5/12(B_j->G+B_k->G).                             (3.6)
```

Then

```text
partial H_i^S=K_S(D_i)-[G_i^S]-(5/6)[G_i^S].       (3.7)
```

The two top edges

```text
e_i^Q=[G_i^Q->D_i],       e_i^S=[G_i^S->D_i]       (3.8)
```

are actual.  Equations (3.5)--(3.8) therefore give

```text
K_Q(D_i)=partial(H_i^Q-(5/3)e_i^Q)+(5/3)[D_i]_Q,
K_S(D_i)=partial(H_i^S-(11/6)e_i^S)+(11/6)[D_i]_S. (3.9)
```

Thus the rank change is implemented before maximal reduction by the
explicit covers in (3.4), (3.6), and (3.8).  No abstract network flow is
being inserted.

## 4. The lower contact occurrences

For `ell in {j,k}`, put

```text
E_{i,ell}=G_i^Q+c_ell.                              (4.1)
```

Its unique maximum is `G_i^Q`, the omitted endpoint `c_ell` has color `L`,
and

```text
tau(c_ell)=u_ell,
u_ell -> d -> c_ell,
pred(d) intersect E_{i,ell}={u_j,u_k}.              (4.2)
```

Hence (4.2) is a contacted hook: it has the translate-matched endpoint,
but the second middle prevents it from being a strict hook.  Its entire raw
current is

```text
K_Q(E_{i,ell})=K_Q(D_i)-[G_i^Q],
kappa_Q(E_{i,ell})=2/3.                             (4.3)
```

There is a third copy `E_{i,h}=G_i^Q+h`.  It has the same current and
maximum, but the omitted `h` has color `S`.

On the S side put

```text
F_i=G_i^S+u_i.                                     (4.4)
```

It has the strict hook

```text
(c_i,d,u_i)_S,                                     (4.5)
```

maximum `G_i^S`, omitted endpoint `u_i:L`, and

```text
K_S(F_i)=K_S(D_i)-[G_i^S],
kappa_S(F_i)=5/6.                                  (4.6)
```

The three supports `G_i^S+r_s`, `s=1,2,3`, have the same raw current and
maximum; their omitted root has color `S`.

Equations (4.3) and (4.6) give a lower rank-four defect

```text
2/3-5/6=-1/6.                                      (4.7)
```

Equations (3.1)--(3.3) give the same defect at rank five.  Passing from the
lower contact occurrences to `D_i` therefore makes the rank-vector change
(1.2).  Summing the three arms proves (1.3).

## 5. Exact bounded exhaustion and fold decoration

Call a **unit-top copied-current pair** a same-side pair `(D,E)` satisfying:

```text
|D|=|E|=5;
max(D)=D;
G=D-y is a good rank-four face with raw seat +[G];
E=G+x has max(E)=G;
K(E)=K(D)-[G] as an actual base-labelled current.   (5.1)
```

The exact Horn audit of every five-support in the two controls gives the
complete table

| side | full supports | top role | lower replacement roles | count |
|---|---|---|---|---:|
| Q | the three `D_i` | `c_i` | `c_j,c_k,h` | `3*3=9` |
| S | the three `D_i` | `q` | `r_1,r_2,r_3,u_i` | `3*4=12` |

There are exactly 21 pairs in each control and no others satisfying (5.1).
The currents in every row are the literal currents (4.3), (4.6), so the
table is also a compact certificate of the positive instances.

The folded loop changes hook ownership but not this table or any scalar.
Among the 21 replacement supports, the strict-hook counts are

```text
hereditary D4:   Q 0, S 3;
loop_two_exits: Q 2, S 6.                          (5.2)
```

The three hooks common to both controls are (4.5).  In the loop, the fold
`h=r_3` and `tau(h)=d` adds

```text
Q: (h,q,u_3) on the h-replacement for i=1,2;
S: (h,c_i,d) on the h-replacement for all i.        (5.3)
```

D4 has no counterparts because its terminal `h` is distinct and injective.
Thus strict-hook decoration detects the fold, but the five additional loop
hooks leave the unit-top current and its rank-transfer vector unchanged.
Counting visible hooks cannot supply the D4 residual (1.5).

## 6. Once-only ownership obstruction

For each arm the S lower current has one distinguished `L` owner, namely
`F_i` with hook (4.5); its other three copies have omitted color `S`.  The Q
lower current has two equally decorated `L` owners `E_{i,j},E_{i,k}` and one
`S` owner `E_{i,h}`.  The interchange `j<->k` fixes all semantic roles of
the desired output but swaps the two Q claims.

Therefore the local packet does not choose a once-only Q owner.  Taking
both doubles (1.2); averaging assigns half a support claim and recreates the
root-swap/orientation problem from the cap determinant audit.  The loop fold
adds the hook labels (5.3), but it does not distinguish the two `L` claims.

Consequently (1.3) is an exact candidate explanation of the loop scalar
rank shift, not yet a global claimant differential.

## 7. Raw-rank audit

For either the full supports `D_i` or a chosen pair of lower contact
supports `(E_{i,ell},F_i)`, the Q-minus-S raw current has rank vector

```text
rank 1: -1/6,
rank 2: +1/2,
rank 3: -1/2,
rank 4: 0.                                         (7.1)
```

Indeed the two top seats in (3.1)--(3.2) both have rank four and cancel.
The three-arm aggregate of (7.1) is

```text
(-1/2,+3/2,-3/2,0).                                (7.2)
```

This remains unchanged when the defect is lifted from rank-four endpoints
to rank-five endpoints.  By contrast, the exact complete-control raw-rank
deltas are

```text
D4:    (10,-18,6,2),
loop:  (11/2,-19/2,4,0).                           (7.3)
```

Thus the unit-top packet gives actual rank-changing Hasse incidence, but it
does not close or account for the global raw-rank current.  In particular,
avoiding maximal reduction does not turn the 21-pair table into a proof.

## 8. Exact scope

Closed here:

```text
the common three arm-cofactor supports and their complete Q/S currents;
the symmetric actual-Hasse reductions and the two top edges;
the contacted Q lower faces and strict-hook S lower faces;
the local (+1/6,-1/6) rank transfer and its three-arm sum;
the exact 21-pair exhaustion within the unit-top copied-current class;
the D4/loop strict-hook and fold-decoration table;
the Q two-owner obstruction;
the zero effect of the top lift on the raw-rank vector.
```

Not closed:

```text
a once-only owner even for the loop packet;
the D4-only (-2,+2) terminal-contact residual;
any multi-seat cap/contact classification beyond (5.1);
the remaining raw-rank current;
global occurrence-to-support assembly;
universal corank five or full OP.
```

The negative conclusion is bounded: it rules out only a second
same-lower-current, one-top-seat mechanism.  It does not rule out a larger
terminal contact cell, an earlier unequal-current cancellation, or a higher
claimant complex.

## Proposed ledger changes

- Record the three common arm-cofactor contact packets (1.1), their exact
  currents (3.1)--(3.2), and actual rank-changing Hasse edges (3.8).
- Record that the three packets have local endpoint transfer
  `(+1/2,-1/2)`, matching the loop rank vector but leaving a forced D4-only
  `(-2,+2)` residual.
- Record the bounded 21-pair exhaustion: no other unit-top copied-current
  packet occurs in either control; the D4 residual must be multi-seat or an
  earlier unequal-current cancellation.
- Retain the twofold Q claimant ambiguity and the raw-rank no-go; do not
  promote the loop scalar match to a global proof.
