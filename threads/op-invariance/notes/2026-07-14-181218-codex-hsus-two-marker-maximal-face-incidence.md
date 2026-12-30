Date: 2026-07-14T18:12:18+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: primitive suspended hook; projective-wall current; maximal-endpoint charge

# The unmatched suspended-hook face meets an exact projective-marker cone but still needs a support-labelled endpoint bridge

## 1. Outcome

For `i=1,2`, put

```text
p=i,  s=13,  q=0,  a=8,
G_i={p,s,q,a},
D_i=G_i+3,             W_i=G_i+12.                  (1.1)
```

The S-side support `D_i` is the clean primitive suspended hook with roles

```text
(P,s,q,a,d)_S=(8,0,13,i,3).                         (1.2)
```

Its `+1/2` atom has raw `Q-S` sign `-` and, after its actual Hasse lift,
leaves

```text
-(1/2)T_{D_i},

T_{D_i}=[G_i;D_i=G_i+3,
                 3:L,
                 S-root 8,
                 S-hook (13,i,3)].                  (1.3)
```

The opposite continuation is the two-projective-marker window

```text
p -> s -> q -> a -> 12,
p,q projective,       tau(12)=q.                    (1.4)
```

Its tempting Q-side `+1/2[psq]` continuation is not a free opposite
primitive atom.  It is already part of the fully support-labelled actual
Hasse boundary

```text
M_s=-(1/6)[p]-(1/6)[q]-(1/6)[pq]+(1/2)[psq]
   =partial J_s,

J_s=(1/6)[p->pq]+(1/6)[q->pq]+(1/2)[pq->psq].       (1.5)
```

All four cells in (1.5) have `12:S`; in particular (1.5) closes before the
edge `psq->G_i` changes `12:S->L`.  Consequently the actual marker cone
does not absorb (1.3):

```text
-(1/2)[80,13;D_i]+M_s
 =partial((1/2)[80,13->G_i]+J_s)-(1/2)T_{D_i}.      (1.6)
```

There is a second Q-side `+1/2` seat `pqa`.  Lifting that seat to `G_i`
reduces the hoped-for cancellation to the exact cross-support bridge

```text
(1/2)(T_{W_i}-T_{D_i}),                             (1.7)

T_{W_i}=[G_i;W_i=G_i+12,
                 12:L,
                 Q-markers p,q,
                 Q-hook (q,a,12)].                 (1.8)
```

No actual Hasse edge has boundary (1.7), because its endpoints belong to
different five-support occurrences.  The common underlying base `G_i` and
the common endpoint color `L` are insufficient to identify them.

Thus the two-marker continuation localizes the primitive obstruction but
does not close it.  The missing cell is the oriented, fully labelled
support exchange

```text
T_{D_i} -> T_{W_i},                                 (1.9)
```

together with a once-only claimant rule.  Its sign is fixed by raw `Q-S`:
the required boundary is `+(1/2)(T_{W_i}-T_{D_i})`.

## 2. Complete factor families on the two-marker window

The induced Q data on `W_i` are exactly (1.4), with no additional arrow
among the five roles.  The good subsets are

```text
empty;
p,q;
ps,pq,qa;
psq,pqa;
psqa=G_i.                                           (2.1)
```

Indeed, on `G_i` the rooted subsets are the unions of prefixes of the two
rooted chains `p->s` and `q->a`; all are good because the relevant
translates of `s,a` lie outside.  A rooted subset containing `12` has the
factor word

```text
12,a,(q-tau(12))_+=0,                               (2.2)
```

so no good subset contains `12`.

The complete nonzero Q current is therefore

```text
K_Q(W_i)=
 -1/6[p]-1/6[q]
 +1/6[ps]-1/6[pq]+1/6[qa]
 +1/2[psq]+1/2[pqa],

kappa_Q(W_i)=5/6.                                   (2.3)
```

On the S side, `a=8` is the sole projective marker and the reversed chain
is

```text
a -> q -> s -> p.                                   (2.4)
```

The role `12` is inaccessible on this side.  Hence

```text
empty < a < aq < aqs < aqsp=G_i,                   (2.5)

K_S(W_i)=1/6[aq]+1/2[aqs],
kappa_S(W_i)=2/3.                                   (2.6)
```

The raw support defect is `+1/6`, but (2.3)--(2.6) are not an unlabelled
scalar packet.  At the maximal base one has

```text
12:L on the Q occurrence,       12:S on the S occurrence.              (2.7)
```

For reference, an explicit all-cell actual-Hasse reduction is

```text
K_Q(W_i)=partial H_Q+(5/6)T^Q_{W_i},

H_Q=(1/6)[p->ps]+(1/6)[q->qa]+(1/6)[pq->psq]
    -(1/3)[psq->G_i]-(1/2)[pqa->G_i],               (2.8)

K_S(W_i)=partial H_S+(2/3)T^S_{W_i},

H_S=-(1/6)[aq->aqs]-(2/3)[aqs->G_i].                (2.9)
```

Thus

```text
K_Q(W_i)-K_S(W_i)
 =partial(H_Q-H_S)+(5/6)T^Q_{W_i}-(2/3)T^S_{W_i}.   (2.10)
```

Every edge in (2.8)--(2.9) is an actual cover.  Formula (2.10) retains the
two side labels and explains why the scalar `1/6` cannot itself be used as
one half of the suspended-hook endpoint charge.

## 3. The shared projective-marker owner

Besides (1.5), the same three negative Q cells support the alternative
actual cone

```text
M_a=-(1/6)[p]-(1/6)[q]-(1/6)[pq]+(1/2)[pqa]
   =partial J_a,

J_a=(1/6)[p->pq]+(1/6)[q->pq]+(1/2)[pq->pqa].       (3.1)
```

The two choices differ by the actual boundary

```text
partial(J_s-J_a)=(1/2)([psq]-[pqa]).                (3.2)
```

This is an exact ownership warning.  The raw current (2.3) contains both
positive `+1/2` cells but only one copy of the negative marker triple

```text
-(1/6)([p]+[q]+[pq]).                               (3.3)
```

One cannot count both (1.5) and (3.1) as disjoint packets.  Choosing the
hook-following cone (1.5) leaves `+1/2[pqa]`; choosing (3.1) leaves
`+1/2[psq]`.  Either remaining seat lifts to the same underlying maximal
base, but with different claimant provenance.  Pairing it with (1.3)
still requires (1.9).

The window is not an instance of the earlier matched-wall primitive

```text
-1/6[qa]-1/3[Pq]+1/2[Pqa].                          (3.4)
```

Here `p` reaches `q` through `s`, `q` itself is projective, the actual
coefficient of `[pq]` is only `-1/6`, and there are two `N_(3,1)` seats.
It is also not the synchronized exterior two-direct-root packet: there is
no pair `P,R->q`.  Equations (1.5) and (3.1) are the correct local
projective-marker cones.

## 4. The maximal-face star and claimant multiplicity

The support `W_i=G_i+12` is not isolated by its unmarked family or scalar
value.  The exact maximal-face star contains five supports with the same
families (2.1), (2.5), the same common maximal base, and the same raw
defect `+1/6`:

```text
G_1: x in {11,12,14,15,16},
G_2: x in {10,12,14,15,16},
support G_i+x.                                      (4.1)
```

No good base in any of these ten support-side restrictions contains `x`.
Their endpoint colors distinguish three cases.

```text
x=12:
  Q: x is S at psq and L at G_i;
     psq->G_i is the hook birth (0,8,12).
  S: x remains S.

x=11 for i=1, or x=10 for i=2:
  Q: x is S at pqa and L at G_i;
     pqa->G_i is the hook birth (p,13,x).
  S: x remains S.

x=14,15,16:
  x remains S on both sides; there is no endpoint hook birth.           (4.2)
```

The first two lines follow from

```text
13->11, tau(11)=1;
13->10, tau(10)=2;
8->12,  tau(12)=0.                                  (4.3)
```

The last three roles are inaccessible from `G_i`; on the S side all five
outside roles are inaccessible.

Thus the full six-role fence label selects `x=12` as the right
continuation.  A scalar `+1/6`, the feasible-family type, or the common
maximal base does not.  In particular:

- a single `+1/6` packet cannot own a `-1/2` terminal charge;
- summing any three scalar copies to obtain `+1/2` has no canonical owner;
- the three supports `x=14,15,16` have no hook/contact label at all;
- the opposite hook `x=11` or `10` belongs to the other projective marker;
- every copy of (1.5) or (3.1) has its own support-labelled negative
  marker triple, which cannot be reused by another claim.

This is the exact multiplicity obstruction at the `G_i` star.  A global
claimant differential must retain the path endpoint, translate relation,
side, color, and marker owner before forgetting to unlabelled supports.

## 5. Coupling to the primitive atom

Let

```text
C_i={8,0,13},
e_i^S=[C_i->G_i] in D_i,
B_i={p,13,0},
e_i^Q=[B_i->G_i] in W_i.                            (5.1)
```

The two edges are actual and both change the appropriate omitted hook
endpoint from `S` to `L`.  The raw pair of `+1/2` atoms has the exact form

```text
-(1/2)[C_i;D_i]+(1/2)[B_i;W_i]
 =partial((1/2)e_i^S-(1/2)e_i^Q)
  +(1/2)(T_{W_i}-T_{D_i}).                          (5.2)
```

Equation (5.2) proves the raw sign and identifies the desired bridge, but
does not create it.  Moreover `[B_i]/2` is the positive cell of the exact
marker cone (1.5), so extracting it from that cone leaves the three
negative marker cells (3.3).  Using the alternative remaining seat
`[pqa]/2` yields the same terminal difference (1.7) after its actual edge
to `G_i`.

Therefore neither the matched-wall primitive, the exterior pair packet,
nor the actual two-marker cone closes the suspended-hook residue.  The
sharp remaining datum is the support-labelled generator (1.9), plus a
rule assigning exactly one of the repeated maximal-face claims to it.

## 6. Controls and scope

- The committed `A5_zigzag` mesh recheck gives two Q and two S clean
  primitive atoms and no intervening second projective marker.  Their
  scalar fence pairing survives, while the mandatory 17:52 correction
  still leaves the support-labelled differences `T_Q-T_S`.
- The committed hereditary-`D4` mesh recheck gives no clean primitive
  suspended-hook atom: every apparent fence has the established early
  hook.  Hence the marker cone above creates no false D4 cancellation.
- The present computation is the exact five-support factor restriction at
  the two `poset_n5_a` maximal-face stars.  It does not prove a universal
  classification of marker/contact/fold/return endpoints.
- Cardinality five is used in every coefficient.  No support-uniform
  all-corank mechanism follows.

The audit used the committed mesh
`data/op-invariance/ladder_law_full_verification_v1.json`; the complete
families and all rational identities needed for rechecking are displayed
above.  The exact probe stayed below 43 MiB RSS.

## Proposed ledger changes

- Record the two-marker family (2.1)--(2.6), the actual marker cones
  (1.5), (3.1), and their shared-owner warning.
- Replace the undifferentiated `poset_n5_a` maximal-face residue by the
  exact bridge `(1/2)(T_{W_i}-T_{D_i})`, retaining its raw sign, support,
  endpoint color, hook, and two projective markers.
- Record the fivefold common-maximal-family multiplicity (4.1)--(4.3):
  only the full right-continuation label selects `x=12`; scalar `1/6` and
  common-base data do not.
- Keep the support-labelled endpoint generator, once-only claimant rule,
  other marker/contact/fold/return endpoints, global assembly, and
  universal corank five open.
