Date: 2026-07-14T15:27:34+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry

# The affine return cap and the double-wall Cech current

## 1. Outcome

The single affine wall and the double affine wall have different exact
answers.

1. At an injective `B` leaf, the complete seven-vertex contact has a
   reversal anti-involution.  It intertwines `tau` with `tau^(-1)`, reverses
   `sigma`, and carries the full quotient seat and its `A/L/S` table to the
   clean terminal submodule seat.
2. At an injective `Z` leaf, there is no such seven-vertex anti-isomorphism.
   There is instead an exact two-strand sigma zipper on the six strict-core
   arrows.  The additional arrow `Z->X` is simultaneously the initial
   injective-wall cap of its sigma orbit and the inert terminal return.  If
   that actual cap is retained as a separate occurrence label, the zipper
   transports the full seat and color table.  Forgetting the cap loses one
   arrow and cannot be repaired by a vertex role map.
3. With both leaves injective, the common support `R0` has a canonical cover
   by the two principal seat charts.  Their complementary lower root nerve
   consists of the three actual cells based at `B`, `Z`, and `BZ`; its net
   curvature is `-1/6`.  This compound Cech current, not one selected
   `N_(1,2)` or `N_(2,2)` cell, gives the exact augmented endpoint identity

   ```text
   one Q seat = two terminal S seats + lower root Cech current.   (1.1)
   ```

4. Every weighted cell of `R0` has a unique owner: lower root nerve,
   clean-chart exclusive part, returned-chart exclusive part, or principal
   intersection.  The principal union has weight `7/6` and remains a real
   outgoing root-pair current.  Thus (1.1) closes the split entrance, but it
   does not close the whole affine contribution.
5. The W0-to-W2 substitution is literally `tau^(-2)` on the common support,
   hence `sigma^(-4)` on arrows.  It transports the complete chart cover,
   lower Cech current, principal intersection, and the exterior return
   label.  The return causes no additional W2 defect.

This is occurrence-labelled, not a scalar-seat matching.  It is therefore
compatible with the mandatory hereditary-D4 warning that local
`kappa_5(S)` value multisets need not pair under reversal even when their
totals agree.

## 2. The two exact sigma strands in the seven-vertex contact

Use the established contact

```text
E={A,U,B,X,Z,Y,Q},

A->U,
U->B,Z,Y,
B,Z->X,
X->U,
Y->A,X,Q,
Q->U,

tau(B)=A, tau(X)=U, tau(Z)=X, tau(U)=Y, tau(Y)=Q.      (2.1)
```

For an arrow `r->s`, put `sigma(r->s)=tau(s)->r`.  The two relevant
arrow-occurrence strands are

```text
gamma_0=B->X,
gamma_1=U->B,
gamma_2=A->U,
gamma_3=Y->A,

delta_0=Z->X,
delta_1=U->Z,
delta_2=X->U,
delta_3=Y->X,
delta_4=U->Y,
delta_5=Q->U,
delta_6=Y->Q.                                         (2.2)
```

Direct mesh incidence gives

```text
sigma(gamma_i)=gamma_(i+1),  0<=i<=2,
sigma(delta_i)=delta_(i+1),  0<=i<=5.                 (2.3)
```

The quotient strict core has the six arrows

```text
gamma_2,gamma_1,gamma_0,delta_1,delta_0,delta_2.       (2.4)
```

All assertions below are therefore statements about actual arrow
occurrences in (2.2), not about a synthetic translation quiver.

## 3. The clean `B` wall is a full reversal anti-involution

Assume `B` is injective.  Define

```text
phi_B=(A B)(X Y)(Z Q),       phi_B(U)=U.               (3.1)
```

For every arrow `r->s` in (2.1), the reversed arrow

```text
phi_B(s)->phi_B(r)                                     (3.2)
```

is again one of the eleven arrows in (2.1).  The complete pairs are

```text
A->U  <-> U->B,
B->X  <-> Y->A,
U->Z  <-> Q->U,
Z->X  <-> Y->Q,
X->U  <-> U->Y,
Y->X  <-> Y->X.                                       (3.3)
```

The translate table also gives, wherever defined,

```text
phi_B(tau v)=tau^(-1)(phi_B(v)).                       (3.4)
```

For example `tau(B)=A` becomes `tau^(-1)(A)=B`, and
`tau(U)=Y` becomes `tau^(-1)(U)=X`.  The injective wall at `B` corresponds
to the projective wall at `A`.

Let `T_B` act on arrow occurrences by (3.2).  Equations (2.3)--(3.4)
imply

```text
T_B sigma = sigma^(-1) T_B.                           (3.5)
```

On the strict core arrows this is the explicit reflection

```text
gamma_2 -> gamma_1,
gamma_1 -> gamma_2,
gamma_0 -> gamma_3,

delta_1 -> delta_5,
delta_0 -> delta_6,
delta_2 -> delta_4.                                   (3.6)
```

The vertex roles on the terminal support are

```text
(A_S,U_S,B_S,X_S,Z_S)=(B,U,A,Y,Q).                   (3.7)
```

Thus `phi_B` carries

```text
empty < A < AU < AUZ
    to
empty < B < BU < BUQ,                                 (3.8)
```

and carries the quotient seat `AU->AUZ` to the clean terminal seat
`BU->BUQ`.  It also carries the two spectator transitions

```text
B : L->L,       X : S->L
```

to

```text
A : L->L,       Y : S->L.                             (3.9)
```

Hence the clean single-wall transport is a genuine full-contact,
sigma-reversing transport of the actual `+1/6` seat.

## 4. The returned `Z` wall is an exact capped zipper

Assume `Z` is injective.  The strict role map is

```text
psi_Z(A,U,B,X,Z)=(Z,U,X,Y,Q).                         (4.1)
```

For a quotient-core arrow `r->s`, take the original-side arrow representing
the reversed terminal S arrow,

```text
T_Z(r->s)=psi_Z(s)->psi_Z(r).                         (4.2)
```

Using (2.2), the six arrows map exactly as

```text
gamma_2 -> delta_1,
gamma_1 -> delta_2,
gamma_0 -> delta_3,

delta_2 -> delta_4,
delta_1 -> delta_5,
delta_0 -> delta_6.                                   (4.3)
```

On each of the two source strands, (2.3) gives

```text
T_Z sigma = sigma^(-1) T_Z.                           (4.4)
```

The six images in (4.3) are the consecutive strict terminal window
`delta_1,...,delta_6`.  The full induced terminal support has one further
arrow,

```text
delta_0=Z->X.                                         (4.5)
```

This is not an unclassified chord.  Since `Z` is injective, `delta_0` is
the initial wall arrow of the same maximal sigma strand.  In the opposite
AR quiver it is the return `X->Z` into the S-projective root.  Therefore the
return-aware occurrence state is

```text
(six strict-role arrow labels in (4.3),
 injective-wall cap [delta_0,Z injective]).            (4.6)
```

The strict-role label on `delta_0` is sent to `delta_6`; its independent
wall-cap label is retained as the terminal return (4.5).  Both labels come
from the same actual arrow occurrence, but they record different incidence
roles.  No arrow or support cell is invented, and the return has zero
curvature weight.

This cap is necessary.  Indeed, (4.1) cannot extend to a bijection of all
seven vertices satisfying the analogue of (3.4).  Since `tau(U)=Y`, such
an extension would force

```text
psi_Z(Y)=tau^(-1)(psi_Z(U))=tau^(-1)(U)=X,
```

but (4.1) already has `psi_Z(B)=X`.  Thus a full seven-vertex
anti-isomorphism would identify `B` and `Y`.  Equivalently, its six-arrow
image misses exactly the return (4.5).  The capped zipper (4.3)--(4.6) is
the maximal literal transport; an undecorated role isomorphism is refuted.

On supports, (4.1) nevertheless gives the exact feasible/color map

```text
empty < A < AU < AUZ
    to
empty < Z < ZU < ZUQ,                                 (4.7)

B:L->L, X:S->L
    to
X:L->L, Y:S->L.                                       (4.8)
```

The cap enters the S-projective root only after the relevant factor ladder
has reached it, so it changes none of (4.7)--(4.8).  This proves the
return-aware single-wall transport of the actual `+1/6` seat, while also
recording why it is not a full-contact anti-involution.

## 5. Exact cell allocation on the double-wall overlap

Assume both `B,Z` are injective and use

```text
R0={B,Z,U,Y,Q}.                                       (5.1)
```

The established feasible family is

```text
empty;
B,Z;
BZ,BU,ZU;
BUZ,BUQ,ZUQ;
BUZQ.                                                 (5.2)
```

The following table lists every nonzero localized-curvature cell exactly
once.  The last column is an ownership partition, not an inclusion-
exclusion multiplicity.

| base | type | weight | unique owner |
|---|---|---:|---|
| `B` | `N_(1,2)` | `-1/6` | lower root nerve |
| `Z` | `N_(1,2)` | `-1/6` | lower root nerve |
| `BZ` | `N_(2,1)` | `+1/6` | lower root nerve |
| `BU` | `N_(2,2)` | `-1/6` | clean-chart exclusive |
| `ZU` | `N_(2,2)` | `-1/6` | returned-chart exclusive |
| `BUZ` | `N_(3,1)` | `+1/2` | principal intersection |
| `BUQ` | `N_(3,1)` | `+1/2` | clean-chart exclusive |
| `ZUQ` | `N_(3,1)` | `+1/2` | returned-chart exclusive |

The zero-weight top base `BUZQ` belongs to the principal intersection.
This table sums to `kappa_5(R0)=1` and contains no hidden translated Q
seat.

The two complete principal seat charts are

```text
I_B={BU,BUZ,BUQ,BUZQ},
I_Z={ZU,BUZ,ZUQ,BUZQ}.                                (5.3)
```

Their weights and intersection are

```text
kappa(I_B)=5/6,
kappa(I_Z)=5/6,
kappa(I_B cap I_Z)=kappa({BUZ,BUZQ})=1/2.             (5.4)
```

Thus the literal principal union has

```text
kappa(I_B union I_Z)=5/6+5/6-1/2=7/6.                (5.5)
```

The complementary nonzero cells form the lower root Cech current

```text
Lambda_BZ={B}+{Z}+{BZ}
```

with its intrinsic localized weights

```text
kappa(Lambda_BZ)=-1/6-1/6+1/6=-1/6.                 (5.6)
```

This is the reduced root nerve of the two actual injective roots: the two
singleton root charts meet in the double-root base `BZ`.  It is symmetric
as an un-oriented current; the clean/return cap labels orient its two wall
branches when it is inserted in the occurrence zipper.

Let `q_0` denote the initial quotient seat and `s_B,s_Z` the two terminal
submodule seats, each with its actual role and cap decoration.  Their
curvature augmentations are all `1/6`.  Hence

```text
kappa(q_0)
 =kappa(s_B)+kappa(s_Z)+kappa(Lambda_BZ).              (5.7)
```

Equivalently, the actual double-wall occurrence has the local augmented
Cech boundary

```text
partial W_BZ=s_B+s_Z-q_0+Lambda_BZ,
kappa(partial W_BZ)=0.                                (5.8)
```

Here `W_BZ` is the actual double-injective wall occurrence, not a freely
generated support cell.  Its two wall faces are (3.8) and (4.7), and its
lower Cech part is the three actual bases in (5.6).  Since all terms in
(5.8) are degree-zero decorated occurrence cells, this defines a local
two-term augmented complex with `partial^2=0`.  Formula (5.8) is stronger
than the false mnemonic “choose one negative split token”: neither of the
two negative singleton bases is privileged, and the positive intersection
base `BZ` is indispensable.

The ownership table also records exactly what (5.8) does not absorb.  The
five remaining weighted cells form the principal union of weight `7/6`:

```text
clean exclusive:    BU,BUQ          weight 1/3;
returned exclusive: ZU,ZUQ          weight 1/3;
shared upper cell:  BUZ              weight 1/2.       (5.9)
```

Thus every positive and negative cell in (5.2) is allocated exactly once,
but the principal `7/6` in (5.9) is a genuine outgoing root-pair current.
It cannot be set to zero or assigned twice to the two `5/6` charts.

## 6. The W0-to-W2 transport preserves the whole differential

In W2 the common support is

```text
R2={s_b,s_z,z,x,u}.                                   (6.1)
```

The role substitution already proved for its feasible family is

```text
(B,Z,U,Y,Q) -> (s_b,s_z,z,x,u).                       (6.2)
```

It is not merely a formal renaming.  On these vertices it is exactly

```text
rho=tau^(-2).                                         (6.3)
```

Indeed `tau(s_b)=t_b,tau(t_b)=B`, similarly for `s_z`, while
`tau(Z)=X,tau(X)=U`, `tau(X)=U,tau(U)=Y`, and
`tau(U)=Y,tau(Y)=Q`.  On arrow occurrences,

```text
sigma^2(r->s)=tau(r)->tau(s),
```

so (6.3) is `sigma^(-4)`.  It carries every base, Hasse availability, and
owner in Section 5 to its W2 counterpart.  In particular

```text
I_B -> I_(s_b),
I_Z -> I_(s_z),
I_B cap I_Z -> I_(s_b) cap I_(s_z),
Lambda_BZ -> Lambda_(s_b,s_z).                        (6.4)
```

The return audit is literal.  In W0 the returned cap is the arrow

```text
Z->X.
```

Its image under `tau^(-2)` is

```text
s_z->t_z,                                             (6.5)
```

which is the original-side W2 return (dually `t_z->s_z` into the
S-projective root).  The vertex `X`, respectively `t_z`, is absent from
`R0`, respectively `R2`.  Therefore the return is exterior to every base
in the overlap current and cannot change (5.2)--(5.6).  It remains attached
to the returned branch as an occurrence cap.  The clean wall cap
`B->X` similarly maps to `s_b->t_z`, which is exterior to the clean
terminal support.

Consequently the complete augmented differential (5.8), not just its
scalar `-1/6`, transports from W0 to W2 by a power of sigma.  The full
principal union (5.9) transports as well.  No translated occurrence core
`D1` or `D2` is used or promoted to a Q seat.

## 7. Exact closed and open boundary

The affine return-specific gate is now closed at the following scope.

```text
CLOSED:
  clean single-wall full anti-involution;
  returned single-wall capped sigma zipper;
  exact seat and A/L/S transport on both leaves;
  proof that a cap-free seven-vertex returned map cannot exist;
  double-wall lower root Cech differential of net -1/6;
  once-only ownership of all eight nonzero R0 cells;
  W0/W2 sigma^(-4) transport of charts, intersection, lower nerve,
  and clean/return caps.

OPEN:
  Q/S ownership and cancellation of the principal union of weight 7/6;
  attachment of that union to the global root-pair/lower-root current;
  compatibility with exterior hook-destroying, fixed, and reverse contacts;
  global occurrence-to-five-support assembly;
  universal corank five.
```

In particular, the role isomorphism `R0->R2` proves wall-distance
transport, not disappearance, of the principal `7/6`.  Scalar equality of
the three endpoint seats would be insufficient: the clean wall uses a full
anti-involution, the returned wall uses a capped zipper, and the lower
current retains both root labels.  This is exactly the extra occurrence
data demanded by the hereditary-D4 local-multiset countercontrol.

## Proposed ledger changes

- Strengthen the affine single-wall result by the clean anti-involution
  (3.1)--(3.9) and the returned capped zipper (4.3)--(4.8), including the
  no-go theorem for a cap-free seven-vertex map.
- Replace the open “one split cell” language by the exact lower root Cech
  current (5.6)--(5.8): it uses the two negative singleton bases and the
  positive double-root base, all exactly once.
- Record the complete principal chart decomposition
  `5/6+5/6-1/2=7/6` and the once-only ownership table.  Keep its global
  sigma ownership open rather than discarding it.
- Record that W0-to-W2 is the literal `tau^(-2)=sigma^(-4)` transport on
  the overlap and sends the return `Z->X` to `s_z->t_z`; translated
  `D1,D2` remain nonseats.
