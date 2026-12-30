Date: 2026-07-14T17:55:16+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: affine wall current; factor-tau ladder death geometry; endpoint reduced-basis transgression

# A projective `T=tau(Q)` closes on the adjacent cap face, not on the tempting `Q`-cycle face

## 1. Outcome

Continue the nonprojective-`Q` affine packet along the established maximal
sigma strands and suppose

```text
T=tau(Q) is projective.                              (1.1)
```

The delta strand then stops at

```text
delta_7=T->Y,       delta_8=Q->T,                    (1.2)
```

while the gamma strand stops at

```text
gamma_2=A->U,       gamma_3=Y->A.                    (1.3)
```

The returned double-wall residual does not map to the five-face containing
the full `Q->U->Y->Q` cycle.  Its actual reflected five-support is the
adjacent cap face

```text
F_T={A,T,Q,Y,X},                                    (1.4)
```

with induced arrows, translates, and projectives

```text
T->Y,       Y->Q,       Q->T,
Y->X,       Y->A,

tau(Q)=T,       tau(Y)=Q,       tau(X)=U outside F_T,
projectives(F_T)={A,T}.                              (1.5)
```

Assume (1.5) is the complete induced contact on this face; extra contacts,
folds, and role collisions are excluded.  Then its complete good family is

```text
empty;
A,T;
AT,TY;
ATY,TYX;
ATYX.                                                (1.6)
```

Its complete localized current is

```text
Omega_T=
 -1/6[T]+1/6[AT]
 -1/6[TY]+1/2[ATY]+1/2[TYX],

kappa_5(F_T)=5/6.                                   (1.7)
```

This is exactly the nonprojective-`Q` eight-cell residual, modulo one
source-internal actual-Hasse boundary.  More precisely, in the terminal
support

```text
R0={B,Z,U,Y,Q}
```

write the established relative current as

```text
Omega_8=
 -1/6[B]-1/6[Z]+1/6[BZ]
 -1/3[BU]-1/6[ZU]
 +1/2[BUZ]+1/2[BUQ]+1/2[ZUQ].                       (1.8)
```

The actual terminal chain

```text
J_gamma=1/6[B->BU]+1/2[BU->BUQ]                     (1.9)
```

satisfies

```text
partial J_gamma=-1/6[B]-1/3[BU]+1/2[BUQ].           (1.10)
```

After removing (1.10), maximal gamma/delta reflection gives the literal
coefficient-preserving cell map

```text
Z       -> T,
BZ      -> AT,
ZU      -> TY,
BUZ     -> ATY,
ZUQ     -> TYX,
BUZQ    -> ATYX.                                    (1.11)
```

The last two entries complete an actual Boolean Hasse-square isomorphism,
and the zero-weight maximal vertex `BUZQ` maps to the zero-weight maximal
vertex `ATYX`.  Thus this clean projective-`T` sector has no unpaired
absolute endpoint.  Neither zero-weight vertex is erased.

The tempting late lollipop face

```text
L_T={A,T,Q,U,Y}                                     (1.12)
```

is real but is not the owner of (1.8): the terminal coordinate `Q` maps to
`X`, while the target `Q` in (1.4) is the predecessor in the cap `Q->T`.
Using the clean-looking square in (1.12) silently changes the occurrence
face.  Its maximal base `ATQUY` has no outgoing Hasse edge or next sigma
role and cannot be deleted merely because its localized weight is zero.

## 2. Independent factor-ladder audit of the cap face

The family (1.6) has a short direct proof.  In a nonempty good subset of
`F_T`, every member must be reached from one of the projective roots
`A,T`.

- The vertex `Q` is never allowed.  Without `Y` it is unrooted.  With `Y`,
  rootedness forces `T`, and its factor ladder begins

  ```text
  Q, Y, (T-tau(Q))_+=0.                              (2.1)
  ```

- The vertex `Y` requires `T`.  Once `T,Y` are present, `X` is good because
  `tau(X)=U` lies outside the face, so its ladder reaches `T` along
  `X,Y,T`.
- The root `A` is independent and may be adjoined to every good set.

Consequently the good subsets are exactly the rooted subsets of the chain

```text
T->Y->X
```

together with the independent projective root `A`, which is (1.6).  The
complete availability and weight table is

| base | available extensions | weight |
|---|---|---:|
| `empty` | `A,T` | `0` |
| `A` | `T` | `0` |
| `T` | `A,Y` | `-1/6` |
| `AT` | `Y` | `+1/6` |
| `TY` | `A,X` | `-1/6` |
| `ATY` | `X` | `+1/2` |
| `TYX` | `A` | `+1/2` |
| `ATYX` | none | `0` |

This proves (1.7) by the factor-tau criterion, not by interpolation from
the desired value.

For completeness, the terminal family used in (1.8) was independently
rechecked from the opposite induced arrows

```text
B,Z,Y->U,       U->Q,       Q->Y,
tau_op(Q)=Y,       tau_op(Y)=U,
projectives={B,Z}.                                  (2.2)
```

It is

```text
empty;
B,Z;
BZ,BU,ZU;
BUZ,BUQ,ZUQ;
BUZQ,                                                (2.3)
```

with total curvature one.  Subtracting the nonprojective source seat of
weight `1/6` at `BU` gives exactly (1.8).  Thus no prior scalar assertion is
being used conditionally here.

## 3. Exact current reduction

Subtract (1.10) from (1.8).  The surviving current is

```text
Omega_8-partial J_gamma=
 -1/6[Z]+1/6[BZ]
 -1/6[ZU]+1/2[BUZ]+1/2[ZUQ].                        (3.1)
```

The first two terms and the last three terms are respectively

```text
partial(1/6[Z->BZ]),

I_Z=-1/6[ZU]+1/2[BUZ]+1/2[ZUQ]+0[BUZQ].             (3.2)
```

On the target side, (1.7) decomposes as

```text
Omega_T=
 partial(1/6[T->AT])+I_T,

I_T=-1/6[TY]+1/2[ATY]+1/2[TYX]+0[ATYX].             (3.3)
```

Every edge and square in (3.2)--(3.3) is an actual Hasse cell of its one
fixed five-support.  The map (1.11) sends

```text
[Z->BZ] -> [T->AT]                                  (3.4)
```

and gives the cellular square isomorphism

```text
ZU       -> BUZ          ZU       -> ZUQ
|             |          |             |
v             v          v             v
TY       -> ATY          TY       -> TYX

BUZQ -> ATYX at the common top.                     (3.5)
```

Equivalently, with the ordinary square drawn in the usual form,

```text
       BUZQ                         ATYX
       /   \                        /   \
    BUZ    ZUQ       ->          ATY   TYX
       \   /                        \   /
         ZU                           TY.             (3.6)
```

All four vertex weights agree term by term.  No repair path, rational
averaging, or freely adjoined cross-support edge is needed.  The role map
is supplied by the actual maximal strands

```text
overline(gamma_i) -> gamma_(3-i),
overline(delta_i) -> delta_(8-i).                    (3.7)
```

In particular the two terminal caps map as

```text
X->B=overline(gamma_0) -> gamma_3=Y->A,
X->Z=overline(delta_0) -> delta_8=Q->T.              (3.8)
```

The internal reflected arrows giving the square coordinates include

```text
Z->U=overline(delta_1) -> delta_7=T->Y,
U->Q=overline(delta_5) -> delta_3=Y->X.              (3.9)
```

This is a strandwise occurrence map, not a vertex anti-isomorphism of the
whole ambient contact.

## 4. Color and root-status audit

The projective endpoint changes a spectator color even though it preserves
every localized coefficient in (1.11).  Let the omitted terminal `Y` role
correspond to the target cap role `Q`.  The complete table is

| terminal base | target base | terminal/target available roles | `Y/Q` color | coefficient |
|---|---|---|---|---:|
| `Z` | `T` | `B,U` / `A,Y` | `S/S` | `-1/6` |
| `BZ` | `AT` | `U` / `Y` | `S/S` | `+1/6` |
| `ZU` | `TY` | `B,Q` / `A,X` | `S/L` | `-1/6` |
| `BUZ` | `ATY` | `Q` / `X` | `S/L` | `+1/2` |
| `ZUQ` | `TYX` | `B` / `A` | `L/L` | `+1/2` |
| `BUZQ` | `ATYX` | none / none | `L/L` | `0` |

At `TY`, the target cap role `Q` has the killed ladder (2.1), explaining
the two `S->L` transitions.  Thus (1.11) is not an uncoloured scalar match:
it is the exact color-changing projective-endpoint packet.  Forgetting the
color transition would make it impossible to distinguish this face from
the different `Q`-cycle face (1.12).

## 5. Three-support coefficient closure and exact ownership scope

Let

```text
P0={A,Q,U,X,Z}
```

be the nonprojective-`Q` source support from the fifth-wave theorem.  The
independently checked values are

```text
kappa_Q(P0)=1/6,
kappa_S(R0)=1,
kappa_Q(F_T)=5/6.                                   (5.1)
```

Therefore the projective-`T` packet has the side-correct scalar identity

```text
kappa_Q(P0)+kappa_Q(F_T)-kappa_S(R0)=0.              (5.2)
```

Equations (1.9)--(3.9) refine (5.2): the terminal-minus-source residual is
the target current after one source-internal actual-Hasse boundary, with
every surviving cell, cap, square, color, and zero-weight top retained.

Ownership is exact at the fully labelled occurrence level.  A terminal
double-wall occurrence fixes its gamma and delta caps.  Since `T=tau(Q)`
is unique and the two maximal sigma strands are reversible, (3.7) produces
one target cap-face claim.  Conversely, the labelled arrows `Q->T` and
`Y->A`, together with their maximal-strand provenance, recover the initial
caps and the terminal occurrence.  There is no averaging over projective
roots and no half-column defect.

This does not yet prove once-only ownership after forgetting occurrence
labels.  An underlying five-support may in principle admit another affine
wall decomposition or cap provenance, and an extra induced contact can
change (1.6).  A global claimant/Cech allocation must still resolve such
copies.  The theorem closes the clean projective-`T` configuration sector,
not every unlabelled support containing the same five vertices.

## 6. Absolute endpoint audit and the wrong-face trap

There is no hidden deletion of a zero-weight vertex in the correct packet.

- The source square has the honest maximal vertex `BUZQ`.
- The target square has the honest maximal vertex `ATYX`.
- The cellular map sends the first directly to the second.
- Both are zero under the localized coefficient valuation, but both remain
  vertices of the absolute Hasse complexes.
- The source chain `J_gamma` has the literal boundary (1.10), so it leaves
  no endpoint residual.

Thus the correct cap-face packet is closed both at coefficient-current
level and as an absolute cellular square map.  No outgoing target Hasse
edge is required.

By contrast, the adjacent late lollipop face (1.12) has complete family

```text
empty;
A,T;
AT,AU,TY;
ATU,ATY,AUY;
ATUY,AQUY;
ATQUY.                                               (6.1)
```

Its square over `AT` has weights

```text
-1/6[AT]+1/2[ATU]+1/2[ATY]+1[ATUY],                 (6.2)
```

and `ATUY->ATQUY` is an actual repair edge.  However (6.2) is not the
reflection of `I_Z`: it replaces the target role `X` by `U` and changes the
five-support.  Moreover `ATQUY` is maximal, both sigma strands have stopped
at the projective caps `A,T`, and there is no next sigma role or outgoing
Hasse cap which cancels it.  The absolute identity would retain
`[ATQUY]`; calling its zero localized weight a chain cancellation would
repeat the maximal-endpoint error corrected at 17:32.

This explains why the projective-`T` endpoint looked like a lollipop
obstruction when only the late face was inspected.  The residual is owned
by the adjacent cap face (1.4), where its zero top is already the reflected
source zero top.

## 7. Exact closed/open boundary

```text
CLOSED:
  complete factor family and kappa=5/6 on the projective-T cap face F_T;
  the source-internal primitive J_gamma;
  coefficient-preserving map of the lower edge and Boolean square;
  both maximal zero-weight vertices retained and paired directly;
  both maximal cap labels and the two S->L transitions;
  Q(P0)+Q(F_T)-S(R0)=0 for one fully labelled clean occurrence;
  reversible, exactly-once ownership at full maximal-strand-label level;
  rejection of the adjacent Q-cycle face as the owner of this residual.

OPEN:
  extra-contact, fold, collision, and projective-injective degenerations;
  multiple unlabelled claims on one actual five-support;
  global claimant/Cech ownership and occurrence-to-support assembly;
  longer nonprojective-T, W2/contact endpoints, asynchronous packets;
  universal corank five.
```

## Proposed ledger changes

- Mark the clean `T=tau(Q)` projective maximal endpoint closed at the
  support-labelled coefficient and absolute cellular-square levels by
  (1.6)--(5.2).
- Record the exact cap-face current (1.7), source primitive (1.9), and
  cell map (1.11), including the two `S->L` color transitions.
- Record that the zero-weight maxima `BUZQ,ATYX` are retained and mapped
  directly; this sector has no absolute endpoint residual.
- Add the wrong-face warning: the attractive `AT` square on
  `{A,T,Q,U,Y}` is not the returned-current owner, and its maximal
  `[ATQUY]` has no outgoing cap or next sigma role.
- Keep unlabelled support ownership, extra contacts/folds, longer strands,
  and global assembly open.
