Date: 2026-07-14T16:38:07+09:00
Agent: codex
Type: theory
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: affine wall current; factor-tau ladder death geometry; endpoint reduced-basis transgression

# The affine returned chart has an actual direct-root lift, but branching is still cross-support

## 1. Outcome

Write the nonprojective-`Q` eight-cell relative current in the terminal
roles `B,Z,U,Q` from the controlling 15:55 audit.  It has a canonical
split relative to the returned cap `X->Z`:

```text
Omega_8=I_Z+C_0,

I_Z=-1/6[ZU]+1/2[BUZ]+1/2[ZUQ]+0[BUZQ],

C_0=-1/6[B]-1/6[Z]+1/6[BZ]-1/3[BU]+1/2[BUQ].       (1.1)
```

Two genuine incidence facts replace part of the previously free boundary.

1. `C_0` is the boundary of an explicit rational chain made only from
   actual Hasse edges of the terminal good family.  Its lower-root
   `-1/6` exactly balances the `+1/6` side atom, so there is no
   augmentation obstruction.
2. If `Q` has a clean direct projective predecessor `P->Q`, then `I_Z`
   has an actual decorated role lift to a principal square on
   `{A,P,Q,U,Y}`.  The returned cap `X->Z` maps to the genuine projective
   wall cap `tau(Q)->P`, and the only weight mismatch is repaired by the
   actual Hasse edge `APQU->APQUY`.

This is a local direct-root mapping-cone mechanism, not yet the requested
global sigma/contact differential.  The role lift identifies two actual
decorated charts but does not itself provide an occurrence edge between
their different supports.  Moreover, zero roots, several direct roots,
and a two-step root of `Q` require different support geometries.  The
multiple-root case exposes a precise cross-support claimant-Cech gap.

## 2. The zero-augmentation complement has an actual Hasse primitive

The complete terminal family on

```text
R0={B,Z,U,Y,Q}
```

is

```text
empty;
B,Z;
BZ,BU,ZU;
BUZ,BUQ,ZUQ;
BUZQ.                                                (2.1)
```

The current in terminal role labels is

```text
Omega_8=
 -1/6[B]-1/6[Z]+1/6[BZ]
 -1/3[BU]-1/6[ZU]
 +1/2[BUZ]+1/2[BUQ]+1/2[ZUQ].                       (2.2)
```

Thus (1.1) is an exact labeled equality, not merely an equality of
augmentations.  Orient every Hasse edge upward and put

```text
J_0=
 1/6(
      [B->BZ]+[Z->BZ]+[BZ->BUZ]+[BUZ->BUZQ]
      -[BUQ->BUZQ]
     )
 +1/3[BU->BUQ].                                     (2.3)
```

Every displayed edge is a cover in (2.1).  Direct expansion gives

```text
partial J_0
 =-1/6[B]-1/6[Z]+1/6[BZ]-1/3[BU]+1/2[BUQ]
 =C_0.                                               (2.4)
```

The cancellation at the two intermediate vertices is literal:

```text
BUZ:   +1/6-1/6=0,
BUZQ:  +1/6-1/6=0.                                  (2.5)
```

This does not contradict the Hasse augmentation no-go for the isolated
side atom

```text
-1/3[BU]+1/2[BUQ],
```

whose augmentation is `+1/6`.  In (2.4), it is paired with the actual
lower-root nerve of augmentation `-1/6`.

The primitive also respects the endpoint decorations.  In the S-side
orientation the exterior cap `X->Z` distinguishes the capped root `Z`
from the uncapped root `B`, hence selects the `Z`-principal chart in
(1.1).  Along the six edges of (2.3), the unavailable spectator `Y` has
the actual transitions

```text
B->BZ, Z->BZ, BZ->BUZ:     S->S,
BUZ->BUZQ, BU->BUQ:        S->L,
BUQ->BUZQ:                 L->L.                     (2.6)
```

Indeed `Y` has zero first ladder layer before `Q` is present, while after
`Q` is present its first layer is nonzero and the next layer is killed by
`tau(Y)=U`.  Therefore (2.3) is natural under every decorated endpoint
role bijection preserving the returned cap and the roles `B,Z,U,Q,Y`.
If the cap is forgotten and `B,Z` are interchanged, it is transported to
the symmetric decomposition rather than remaining a preferred branch.

Equation (2.4) is an ordinary Hasse boundary inside one terminal family.
It does not assert that `J_0` is a sigma wall occurrence or that its edges
connect the source and terminal supports.

## 3. A clean direct projective root and its complete factor family

Assume from now on that

```text
T=tau(Q) notin E,
P->Q,
P projective,                                       (3.1)
```

and that the induced five-contact

```text
D_P={A,P,Q,U,Y}                                     (3.2)
```

has exactly the arrows and internal translates

```text
A->U, P->Q, Q->U, U->Y, Y->A, Y->Q,
tau(Q)=T outside, tau(U)=Y, tau(Y)=Q,                (3.3)
```

with projectives exactly `A,P`.  The arrow `P->Q` has the actual sigma
mate

```text
sigma(P->Q)=T->P.                                   (3.4)
```

Because `P` is projective, (3.4) is a terminal projective-wall cap.

A direct factor-ladder check of all subsets of (3.2) gives the complete
good family

```text
empty;
A,P;
AP,AU,PQ;
APQ,APU,AUY,PQU;
APQU,APUY,AQUY;
APQUY.                                               (3.5)
```

The following table is also a checkable certificate of every available
degree and every nonzero local coefficient.

| base | available extensions | weight |
|---|---|---:|
| `empty` | `A,P` | `0` |
| `A` | `P,U` | `-1/6` |
| `P` | `A,Q` | `-1/6` |
| `AP` | `Q,U` | `-1/6` |
| `AU` | `P,Y` | `-1/6` |
| `PQ` | `A,U` | `-1/6` |
| `APQ` | `U` | `+1/2` |
| `APU` | `Q,Y` | `0` |
| `AUY` | `P,Q` | `0` |
| `PQU` | `A` | `+1/2` |
| `APQU` | `Y` | `+1` |
| `APUY` | `Q` | `+1` |
| `AQUY` | `P` | `+1` |
| `APQUY` | none | `0` |

Consequently

```text
kappa_5(D_P)=19/6.                                  (3.6)
```

The full value (3.6) is not the desired endpoint current.  The relevant
principal square is

```text
PQ -> APQ -> APQU,
 |              ^
 v              |
PQU ------------+
```

with coefficient current

```text
Pi_P=-1/6[PQ]+1/2[APQ]+1/2[PQU]+[APQU],
epsilon(Pi_P)=11/6.                                 (3.7)
```

Its top has the unique actual extension

```text
e_rep=[APQU->APQUY],
w_5(4,1)=+1.                                        (3.8)
```

Thus the principal current minus its actual repair seat is

```text
K_P=Pi_P-[APQU]
   =-1/6[PQ]+1/2[APQ]+1/2[PQU],
epsilon(K_P)=5/6.                                   (3.9)
```

At the ordinary Hasse-chain level,

```text
partial e_rep=[APQUY]-[APQU].                       (3.10)
```

Hence (3.9) is equivalently `Pi_P+partial e_rep` in the Hasse complex
relative to the maximal base `APQUY`.  Without passing to that relative
complex, the endpoint `[APQUY]` in (3.10) remains; its localized weight is
zero, but it is not the zero Hasse vertex.  This distinction prevents the
repair from being mistaken for a proved global occurrence differential.

## 4. The returned chart maps to the actual direct-root square

View (2.1) on the S side.  The relevant arrows, translates, and returned
cap are

```text
Z->U, U->Q, Q->Y, Y->U,
tau_S(Q)=Y, tau_S(Y)=U, tau_S(U)=X outside,
X->Z.                                                (4.1)
```

Define the decorated role map

```text
Z -> P,
U -> Q,
Q -> U,
Y -> Y,
B -> A,
X -> T.                                              (4.2)
```

It sends the four-cycle, translate string, and cap exactly as follows:

| terminal datum | direct-root datum |
|---|---|
| `Z->U` | `P->Q` |
| `U->Q` | `Q->U` |
| `Q->Y` | `U->Y` |
| `Y->U` | `Y->Q` |
| `tau_S(Q)=Y` | `tau(U)=Y` |
| `tau_S(Y)=U` | `tau(Y)=Q` |
| `tau_S(U)=X` | `tau(Q)=T` |
| returned cap `X->Z` | wall cap `T->P` |

It also maps the actual Hasse square

```text
ZU, BUZ, ZUQ, BUZQ
       |
       v
PQ, APQ, PQU, APQU.                                 (4.3)
```

More explicitly, the four covers add corresponding roles:

```text
ZU->BUZ       maps to PQ->APQ,
ZU->ZUQ       maps to PQ->PQU,
BUZ->BUZQ     maps to APQ->APQU,
ZUQ->BUZQ     maps to PQU->APQU.                     (4.4)
```

The full degree, color, and base-weight audit is

| terminal base | target base | available roles | `Y` color | terminal/target weight |
|---|---|---|---|---:|
| `ZU` | `PQ` | `B,Q` / `A,U` | `S/S` | `-1/6 / -1/6` |
| `BUZ` | `APQ` | `Q` / `U` | `S/S` | `+1/2 / +1/2` |
| `ZUQ` | `PQU` | `B` / `A` | `L/L` | `+1/2 / +1/2` |
| `BUZQ` | `APQU` | none / `Y` | `L/A` | `0 / +1` |

Thus the first three decorated cells agree exactly.  The unique failure
is the top transition `Y:L->A`, and it is realized by the actual repair
edge (3.8).  At the coefficient-current level, (4.2) therefore gives the
exact equality

```text
rho_P(I_Z)=K_P.                                      (4.5)
```

At the incidence level it gives a square together with the actual
mapping-cone edge `e_rep`.  No formal boundary generator has been added.

There is one deliberate arrow-level exception.  The terminal branch

```text
B->U
```

would map to the absent arrow `A->Q`.  In (3.3) it is replaced by the
actual feeder and return

```text
A->U, Y->A.                                          (4.6)
```

This replacement is precisely what changes the top color from `L` to
`A` and produces (3.8).  Therefore (4.2) is not an isomorphism of the
whole five-contact; it is an exact isomorphism of the displayed Hasse
square, four-cycle, translate string, and cap, with the controlled repair
(4.6).

Combining Sections 2 and 4 gives the strongest valid local statement:

```text
Omega_8=partial J_0+I_Z,
rho_P(I_Z)=Pi_P-[APQU],                              (4.7)
```

and `[APQU]` has the actual relative-Hasse repair (3.10).  Equation (4.7)
explains every one of the eight coefficients by actual terminal or
direct-root incidence.  It still does not construct an actual sigma edge
whose boundary is the cross-support difference between `I_Z` and `K_P`.

## 5. Several direct roots produce a genuine claimant-Cech obstruction

Suppose two projectives have clean direct arrows

```text
P->Q, R->Q.
```

Then sigma supplies the two actual caps

```text
T->P, T->R.                                          (5.1)
```

On the five-support

```text
D_PR={P,R,Q,U,Y}
```

with arrows

```text
P,R->Q, Q->U, U->Y, Y->Q                            (5.2)
```

the complete good family is

```text
empty;
P,R;
PR,PQ,RQ;
PQR,PQU,RQU;
PQRU.                                                (5.3)
```

Its nonzero weights are

```text
P,R:             -1/6,
PR:              +1/6,
PQ,RQ:           -1/6,
PQR,PQU,RQU:     +1/2,                              (5.4)
```

and `kappa_5(D_PR)=1`.  The two principal charts above `PQ` and `RQ`
each have total `5/6`, their literal intersection has total `1/2`, and
the lower root nerve `P,R,PR` has total `-1/6`.  Thus (5.3) is an actual
higher claimant candidate, not a free combinatorial model.

However, the single-root target supports are

```text
D_P={A,P,Q,U,Y},
D_R={A,R,Q,U,Y},
D_P intersect D_R={A,Q,U,Y}.                         (5.5)
```

The literal intersection in (5.5) contains neither root, whereas
`D_PR` contains both roots and omits `A`.  Hence (5.3) is not the literal
support intersection of the two single-root charts.  The existing
literal-chart Cech theorem cannot attach it.  A new cross-support
claimant-Cech map, naturally living over the six roles

```text
{A,P,R,Q,U,Y},                                      (5.6)
```

is required.  Assigning the terminal returned chart to one of `P,R`
would destroy symmetry; summing both would double count it.  This is a
precise branching obstruction, not merely a missing scalar identity.

## 6. The two-step hook face has the right scalar residue but wrong decoration

A direct root `P->Q` is also a two-step projective stem for the affine
hook source `U`.  Retaining that hook gives the actual five-support

```text
H_P={P,Q,U,Z,X},
P->Q->U->Z->X,
X->U,                                                (6.1)
```

with `P` projective and

```text
tau(Q)=T outside, tau(U)=Y outside,
tau(Z)=X, tau(X)=U.                                  (6.2)
```

Its complete family and current are

```text
empty < P < PQ < PQU < PQUZ,

H_P^(w)=+1/6[PQ]+1/2[PQU],
kappa_5(H_P)=2/3.                                   (6.3)
```

After formally matching the common labels `P,Q,U`, the scalar difference
from (3.9) is

```text
K_P-H_P^(w)=-1/3[PQ]+1/2[APQ],
epsilon(K_P-H_P^(w))=1/6.                           (6.4)
```

This is the numerical shape of the one-sided contact atom.  It is not a
decorated cancellation.  At `PQU`, the available continuation in (6.1)
is `Z` with hook endpoint `X`; in (3.2) the available continuation is
`A`, with the return endpoint `Y`.  No arrow-preserving role map fixing
`P,Q,U` can identify them: `U->Z` would have to map to the oppositely
oriented `A->U`.  Thus (6.4) cannot be used as a wall boundary.

If `Q` itself has no direct projective predecessor but only a two-step
root

```text
P->S->Q,
```

then preserving the affine hook requires the six roles

```text
{P,S,Q,U,Z,X}.                                      (6.5)
```

Every corank-five face drops either a stem role or a hook role/contact.
Such a root first appears on a changed face; it cannot supply the present
returned-chart map without another cross-face incidence theorem.

## 7. Exact closed/open boundary

```text
CLOSED:
  Omega_8 splits exactly as I_Z+C_0 in terminal role labels;
  C_0 has the cap-natural actual-Hasse primitive J_0;
  for a clean direct projective root P->Q, sigma gives the actual cap
    T->P and the returned Hasse square has the decorated role lift rho_P;
  the unique top mismatch is the actual repair edge APQU->APQUY;
  the complete direct-root, two-root, and hook-face families and weights;
  multiple roots force the six-role claimant geometry (5.6);
  the scalar side-atom comparison (6.4) is decoration-invalid.

OPEN:
  an actual global sigma/contact edge connecting I_Z to K_P;
  a proof that the local relative-Hasse mapping cone is the global
    occurrence differential rather than only its required local model;
  canonical assembly when Q has zero or several direct projective roots;
  the cross-support claimant-Cech map over (5.6);
  the six-role two-step-root/hook transition;
  the nonprojective-Q affine packet in full generality;
  universal corank five.
```

Thus the fifth-wave `5/6` current is no longer unexplained cellwise: its
zero-sum complement has a real Hasse filling, and its nonzero returned
chart has a real clean-direct-root target with the correct sigma cap,
colors, weights, and repair.  What remains is exactly the global
cross-support occurrence map and its branching law.

## Proposed ledger changes

- Record the exact split `Omega_8=I_Z+C_0` and the actual decorated Hasse
  primitive (2.3)--(2.6) for `C_0`; emphasize that it pairs the lower
  root nerve with the side atom and is not itself a sigma wall edge.
- Record the conditional clean-direct-root theorem (3.1)--(4.7), including
  the actual cap `tau(Q)->P`, the complete family, the returned-chart
  role map, all `S/L/A` states, and the actual top repair edge.
- Add the multiple-root support (5.2)--(5.4) as the natural higher
  claimant, together with the obstruction that it is not the literal
  intersection of the single-root supports.
- Record the strict hook-face value `2/3` and the decoration obstruction
  to using the numerical side-atom identity (6.4).
- Keep the global wall/root-birth differential open until a genuine
  cross-support sigma/contact map and its zero/multiple/two-step-root
  assembly are proved.
