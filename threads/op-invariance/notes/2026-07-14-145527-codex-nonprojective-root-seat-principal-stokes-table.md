Date: 2026-07-14T14:55:27+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry

# The nonprojective root seat: an exact principal Stokes table

## 1. Outcome

The localized-curvature coordinate reduces every hook-preserving
nonprojective root seat to one four-row table.  Let `B` be the relevant good
two-base, let `x,y` be the two possible next good extensions inside the
five-support, and let `d` be the visible-hook endpoint, which belongs to no
good set in the principal interval above `B`.  Put

```text
r=#{z in {x,y}: B+z is good},
u=[B+x+y is good].                                    (1.1)
```

Accessibility and union closure leave exactly

```text
(r,u)=(0,0),(1,0),(1,1),(2,1).
```

The complete contribution to the localized `kappa_5` current from good
bases in this principal interval is

```text
kappa_B=(r+3u)/6.                                     (1.2)
```

Relative to the incoming strict-endpoint seat of weight `1/6`, the exact
Stokes boundary is therefore

| `(r,u)` | principal current | outgoing minus incoming |
|---|---:|---:|
| `(0,0)` | `0` | `-1/6` |
| `(1,0)` | `1/6` | `0` |
| `(1,1)` | `2/3` | `+1/2` |
| `(2,1)` | `5/6` | `+2/3` |

For a strict two-step stem this table is completely labelled by two
translate contacts.  The `-1/6` row is the early spaced-hook corner, the
zero row is the late consecutive-hook corner, and the `+1/2` row is the
clean primitive `H_sus` endpoint.  For a direct root, the same rows are,
respectively, a failed seat, an exact or switched seat, a one-sided
activation/repair, and a coavailable square.

This is a finite signed identity in the established `N_(e,r)` and `S/L/A`
coordinates.  It is not yet a cancellation theorem: the three nonzero
boundary charges still need sigma pairing with the spaced-pair exchange,
`H_sus`, activation/repair, and coavailability components.  Contacts which
destroy the shifted hook leave this table and remain a separately identified
boundary.

## 2. Edge form of the localized curvature

For a five-set `S`, the localization proved in
`2026-07-14-143813-codex-five-set-curvature-localization-and-endpoint-seat.md`
is

```text
kappa_5(S)
 =N_(4,1)+(1/2)N_(3,1)+(1/6)N_(2,1)
  -(1/6)N_(2,2)-(1/6)N_(1,2).                         (2.1)
```

Equivalently, a good base contributes according to its size and its number
of available extensions inside `S` as follows:

| base size `e` | available degree | contribution |
|---:|---:|---:|
| 4 | 1 | `1` |
| 3 | 1 | `1/2` |
| 2 | 1 | `1/6` |
| 2 | 2 | `-1/6` |
| 1 | 2 | `-1/6` |
| otherwise | any | `0` |

In particular a unique-available base of size `e=1,2,3,4` has weight

```text
binom(e,2)/6.                                         (2.2)
```

The incoming endpoint seat is the `e=2`, degree-one instance.

## 3. The universal two-coordinate principal interval

Let `B` be a good two-subset of a five-set `S`, and write

```text
S=B disjoint_union {x,y,d}.                           (3.1)
```

Assume that no good set containing `B` contains `d`.  This is exactly the
hook-preserving root-seat situation: before the hook middle is present,
`d` is inaccessible, and once the hook core is present its distinguished
ladder dies.

Define `r,u` by (1.1).  If `r=0`, augmentation in the antimatroid interval
forbids `u=1`: a good `B+x+y` would have a good one-point extension of `B`.
If `r=2`, union closure forces `u=1`.  Hence only the four rows in Section 1
occur.

Now sum (2.1) only over the good bases `C` satisfying

```text
B subset C subset B+{x,y}.                            (3.2)
```

- At `B`, the contribution is `0,1/6,-1/6` for
  `r=0,1,2`, respectively.
- If `u=1`, each good singleton extension of `B` which lies below
  `B+x+y` is a good three-base with the other coordinate as its unique
  available extension.  There is one such base when `r=1` and two when
  `r=2`, each of weight `1/2`.
- The good four-base `B+x+y`, when present, has `d` unavailable and hence
  available degree zero; it contributes nothing.

This gives

```text
(0,0):0,
(1,0):1/6,
(1,1):1/6+1/2=2/3,
(2,1):-1/6+1/2+1/2=5/6,
```

which proves (1.2).  No formal face or pair generator is used; every term
is an actual good base and actual Hasse availability degree.

## 4. Strict two-step root stem

Let the shifted hook be

```text
h^+=(q,a,d),       q->a->d,       tau(d)=q,            (4.1)
```

and suppose its root access is the strict two-step stem

```text
P->s->q,                                               (4.2)
```

where `P` is projective, neither `P->q` nor an additional predecessor of
`a,d` is present, and the induced root path is

```text
P->s->q->a->d.                                        (4.3)
```

Take

```text
B={P,s},       x=q,       y=a.                         (4.4)
```

The vertex `a` is inaccessible over `B`, so it is initially `S`.  The set
`B+q` is good exactly when

```text
tau(q)!=P.                                             (4.5)
```

Indeed its ladder from `q` is `q,s,P` unless `tau(q)=P`, in which case
`(P,s,q)` is a hook and the ladder is `q,s,0`.  No other internal value of
`tau(q)` cancels `P`: `tau(q)=s` would be the forbidden arrow
`tau(q)->q`, while an outside translate is absent in the restricted factor
ladder.

Assume (4.5).  Then adding `q` changes `a` from `S` as follows:

```text
a : S->L    iff tau(a)=s,
a : S->A    iff tau(a)!=s.                            (4.6)
```

The ladder from `a` is `a,q,s` unless `tau(a)=s`, when
`(s,q,a)` is the late consecutive hook.  Again the other internal values
do not cancel the `s` layer.  Thus

| translate state | `(r,u)` | principal current | full-support boundary |
|---|---:|---:|---|
| `tau(q)=P` | `(0,0)` | `0` | early hook `(P,s,q)`, spaced from `h^+` |
| `tau(q)!=P`, `tau(a)=s` | `(1,0)` | `1/6` | late hook `(s,q,a)`, consecutive with `h^+` |
| `tau(q)!=P`, `tau(a)!=s` | `(1,1)` | `2/3` | clean root stem |

In the contact-free last row, `S-d={P,s,q,a}` is the unique rooted
four-face and is good, so the full path (4.3) is precisely primitive
`H_sus`.  If both hook equalities occur, the early hook stops the good
chain and the full support is the three-window hook strip; it remains in
the first row.

Consequently the two-step sigma-seat identity is

```text
kappa_B
 =1/6 +(1/2)[clean H_sus]-(1/6)[tau(q)=P].             (4.7)
```

The late consecutive-hook contact has zero scalar boundary in (4.7).  The
early term is the exact spaced-pair/tau-corner boundary, not an arbitrary
failed root witness.

## 5. Direct root and its satellite

Now suppose

```text
P->q                                                     (5.1)
```

is a direct projective root and let `s` be the second outside vertex in the
rooted five-extension.  Put

```text
B={P,q},       x=a,       y=s.                         (5.2)
```

The base `B` is good.  The shifted middle `a` has the exact initial color

```text
a in L(B)  iff tau(a)=P,   with hook (P,q,a),
a in A(B)  iff tau(a)!=P.                              (5.3)
```

The satellite has one of the actual colors `S,L,A` at `B`, determined by
root access and its factor ladder.  The hook endpoint `d` is `S` before
`a` becomes available and is `L` after a good `a` edge:

```text
d : S->L,                                               (5.4)
```

because the resulting rooted support contains the visible hook
`(q,a,d)`.  The satellite transition along an available `a` edge is one of

```text
A->A, S->S, S->L, S->A, L->L, L->A,                   (5.5)
```

with no `L->S`, exactly as in the established two-color theorem.

Let `r` count which of `a,s` are initially `A`, and let `u` record whether
the pair `B+a+s` is good.  The principal table has the following exact
interpretation.

| `(r,u)` | root-seat meaning | boundary charge |
|---|---|---:|
| `(0,0)` | both candidate seats fail; in particular `(P,q,a)` is a consecutive-hook boundary when `a` is the intended seat | `-1/6` |
| `(1,0)` | the unique available seat persists and the other coordinate remains `S/L`; if it is `a`, transport is exact, while if it is `s`, the occurrence seat has switched | `0` |
| `(1,1)` | the unique first seat activates or repairs the other coordinate | `+1/2` |
| `(2,1)` | `a,s` are coavailable; union closure gives the full good square | `+2/3` |

This includes the multiple-direct-root correction.  If `s` is a second
projective direct root and `tau(a)=P`, then `s` is the unique initial
available coordinate and adjoining it repairs the hook `(P,q,a)` by adding
the second predecessor of `q`; this is the `(1,1)` row.  If `s` is an
independent projective or a clean branch and `a` is also good, it is the
coavailable `(2,1)` row.  Thus the binomial subtraction for two direct
roots is not lost: it is the negative degree-two base term inside the last
row.

The scalar zero in `(1,0)` must not be mistaken for occurrence transport
when the unique available coordinate is `s`; that row still carries a
seat-switch label.  Likewise the `+1/2` row distinguishes `S->A` access
from `L->A` repair even though their localized scalar is the same.

## 6. Hook-destroying contacts and the precise residual

Sections 3--5 assume that `h^+` remains visible.  An outside root or
satellite leaves that sector exactly by entering one of the forbidden
predecessor sets:

```text
c->a       middle-feeder contact,
c->d       endpoint-branch contact.                   (6.1)
```

The same `c` cannot make both contacts, because
`c->a->d` together with `c->d` is a forbidden transitive triangle.  These
are precisely the existing one-hook contact rows; their factor words are
the middle-feeder corridor and endpoint branch already reduced to the
finite `R=z`, `R=b`, `R=b+z`, lifted-`T/F`, wall, and fold packets.  The
principal assumption that `d` is never good can fail after such a repair,
so (1.2) must not be applied across (6.1) without recomputing the actual
good bases.

Within the hook-preserving sector, the remaining unsigned support count of
the old `Ext_2(h^+)` formula has now been replaced by the finite signed
boundary list

```text
-1/6 : failed/early spaced seat;
  0  : exact, late-consecutive, or occurrence-switched seat;
+1/2 : H_sus or one-sided activation/repair;
+2/3 : coavailable square.                            (6.2)
```

What remains open is the sigma-compatible pairing of these decorated
charges and the separate local-curvature computation at the two contacts
in (6.1).  In particular, the clean `H_sus` charge `+1/2`, the direct-root
activation/repair charge `+1/2`, and the fork charge `+2/3` are not proved
to cancel merely because they now have explicit weights.

## 7. Strength and adversarial audit

- Every base in (1.2) is an actual good deleted subset checked by the
  factor-ladder criterion.  Rootedness of a two-step stem is not identified
  with goodness; the early hook row is exactly the correction required by
  `2026-07-14-144135-codex-root-seat-good-base-scope-correction.md`.
- The principal contribution is a summand of the supportwise curvature,
  indexed by actual bases containing `B`.  Good bases outside that principal
  interval, for example an independent satellite root, remain separate
  occurrence components and are not silently discarded from the full
  `kappa_5(S)`.
- The four-row identity is local combinatorics, not the target-equivalent
  assertion that the sum of all boundary charges vanishes under reversal.
- The hook-destroying contacts are not forced into the table after its key
  hypothesis fails.  Their existing morphology is cited only as a boundary
  list; their localized weights remain open.
- No synthetic translation-quiver realization or nonsectional-bypass
  exclusion is used.  Cardinality five is essential in the two-coordinate
  interval and coefficient table.

## Proposed ledger changes

- Add the exact principal root-seat identity (1.2) and its four signed
  boundary rows as `proved/agent`.
- Replace the nonprojective `Ext_2` count gate by the direct-root table of
  Section 5 and the complete strict two-step translate table (4.5)--(4.7).
- Record that the clean two-step row is precisely `H_sus`, with localized
  boundary `+1/2`; the early spaced-hook row has boundary `-1/6`; the late
  consecutive-hook row has zero scalar boundary.
- Keep sigma pairing of the decorated `-1/6,+1/2,+2/3` charges and the
  localized computation of hook-destroying middle/endpoint contacts open.
