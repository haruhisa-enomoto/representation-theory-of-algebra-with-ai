Date: 2026-07-14T18:35:57+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: affine maximal strands; endpoint reduced-basis transgression; global claimant ownership

# The clean affine depth-two residual closes on its actual cap facet

## 1. Outcome

The clean depth-two endpoint `[APQUY]` is not an unavoidable local
absolute occurrence.  It is the endpoint obtained when the returned square
is sent to the **contact facet**

```text
D_2={A,P,Q,U,Y}.
```

The same two maximal strands select a different actual adjacent facet when
one follows the marked returned cap and its sigma successor:

```text
F_2={A,P,Q,U,T},       T=tau(Q),       P=tau(T) projective.       (1.1)
```

On `F_2`, the returned four-cell square maps directly to

```text
PQ, APQ, PQU, APQU,                                      (1.2)
```

with weights

```text
-1/6, +1/2, +1/2, 0.                                    (1.3)
```

The zero top `BUZQ` maps to the honest maximal zero top `APQU`; no repair
edge and no `APQUY` endpoint occurs.  Every target arrow, nonarrow, cap,
translate, Hasse cover, coefficient, and `S/L` transition is accounted for
below.

There is one scope distinction.  The full face has

```text
kappa_5(F_2)=1,
```

whereas the transported affine cap square has augmentation `5/6`.  The
remaining `+1/6` face sector is, modulo an explicit actual-Hasse boundary,
the separate support-labelled seat `[AU;F_2]/6`.  It is not part of the
transported square and cannot be spent a second time.  Thus this note
closes the exceptional **absolute affine subcurrent** at fully marked
cap-strand level; it does not solve unlabelled claimant allocation or the
global support sum.

## 2. Complete clean depth-two contact

Retain the clean hypotheses of the earlier maximal-strand theorem: all
roles below are distinct, `Q,T` are nonprojective, `P` is the first
projective on the forward tau strand, and there is no extra contact, fold,
collision, or W2 replication.  The two maximal strands are

```text
delta_0=Z->X,   delta_1=U->Z,   delta_2=X->U,
delta_3=Y->X,   delta_4=U->Y,   delta_5=Q->U,
delta_6=Y->Q,   delta_7=T->Y,   delta_8=Q->T,
delta_9=P->Q,   delta_10=T->P,                              (2.1)

gamma_0=B->X,  gamma_1=U->B,
gamma_2=A->U,  gamma_3=Y->A.                               (2.2)
```

They reflect by

```text
overline(delta_i) -> delta_(10-i),
overline(gamma_i) -> gamma_(3-i).                          (2.3)
```

The complete six-role target contact is

```text
W_2={A,P,Q,U,Y,T},                                        (2.4)

A -> U,
P -> Q,
Q -> U,T,
U -> Y,
Y -> A,Q,
T -> P,Y,                                                 (2.5)

tau(U)=Y,   tau(Y)=Q,   tau(Q)=T,   tau(T)=P,
projectives={A,P}.                                        (2.6)
```

Equation (2.5) is the complete induced adjacency list.  Thus every loop
and every ordered pair not displayed in (2.5) is a nonarrow.  In
particular

```text
A -/-> Q,P,T,Y,       P -/-> A,U,Y,T,
Q -/-> A,P,Y,         U -/-> A,P,Q,T,
Y -/-> P,U,T,         T -/-> A,Q,U                      (2.7)
```

inside `W_2`; the omitted reverse pairs are absent as well.  Completeness
also follows mesh by mesh:

```text
pred(U)={A,Q}  <->  arrows from tau(U)=Y to {A,Q},
pred(Y)={U,T}  <->  arrows from tau(Y)=Q to {U,T},
pred(Q)={P,Y}  <->  arrows from tau(Q)=T to {P,Y},
pred(T)={Q}    <->  arrow from tau(T)=P to Q.             (2.8)
```

Hence no unlisted arrow is being suppressed merely to obtain the family
below.

## 3. Exhaustion of all adjacent five-faces

Applying the positive-part factor ladder to every facet of `W_2` gives the
following complete table.  Semicolons separate ranks.

| omitted role | complete good family | `kappa_5` |
|---|---|---:|
| `A` | `empty; P; PQ; PQU` | `1/6` |
| `P` | `empty; A; AU; AUY; AQUY; AQUYT` | `5/3` |
| `Q` | `empty; A,P; AP,AU; APU,AUY; APUY` | `5/6` |
| `U` | `empty; A,P; AP,PQ; APQ` | `1/6` |
| `Y` | `empty; A,P; AP,AU,PQ; APQ,APU,PQU; APQU` | `1` |
| `T` | `empty; A,P; AP,AU,PQ; APQ,APU,AUY,PQU; APQU,APUY,AQUY; APQUY` | `19/6` |

Only the last two facets contain the four-role ridge

```text
C={A,P,Q,U}                                             (3.1)
```

required by the reflected returned square.  Thus there are exactly two
local candidates:

```text
D_2=W_2-T={A,P,Q,U,Y}       (contact facet),
F_2=W_2-Y={A,P,Q,U,T}       (cap facet).               (3.2)
```

The scalar-looking facet `W_2-Q` also has value `5/6`, but it omits the
actual arrows `P->Q` and `Q->U` and cannot contain (1.2).  It is therefore
not a claimant for this square.  The other three facets omit one of the
four forced roles in (3.1).  This rules out every adjacent face except
the two in (3.2), without choosing by scalar value.

## 4. The cap facet and its factor-ladder proof

The complete induced data on `F_2` are

```text
A->U,   P->Q,   Q->U,   Q->T,   T->P,
tau(Q)=T,   tau(T)=P,   tau(U)=Y outside,
projectives={A,P}.                                     (4.1)
```

The family in the `Y`-omitted row of Section 3 has a direct proof.

- No good set contains `T`.  If `Q` is absent, the first factor layer of
  `T` is zero.  If `P,Q,T` are present, its ladder begins

  ```text
  T, Q, (P-tau(T))_+=(P-P)_+=0.                        (4.2)
  ```

- A set containing `Q` is rooted exactly when it contains `P`, through
  `P->Q`.
- A set containing `U` is rooted exactly when it contains `A` or `Q`,
  through `A,Q->U` and then, if necessary, `P->Q`.

These three statements give precisely

```text
empty;
A,P;
AP,AU,PQ;
APQ,APU,PQU;
APQU.                                                  (4.3)
```

The full availability and weight table is

| base | available roles | weight |
|---|---|---:|
| `empty` | `A,P` | `0` |
| `A` | `P,U` | `-1/6` |
| `P` | `A,Q` | `-1/6` |
| `AP` | `Q,U` | `-1/6` |
| `AU` | `P` | `+1/6` |
| `PQ` | `A,U` | `-1/6` |
| `APQ` | `U` | `+1/2` |
| `APU` | `Q` | `+1/2` |
| `PQU` | `A` | `+1/2` |
| `APQU` | none | `0` |

Thus

```text
Omega_(F_2)=
 -1/6[A]-1/6[P]-1/6[AP]+1/6[AU]
 -1/6[PQ]+1/2[APQ]+1/2[APU]+1/2[PQU],

kappa_5(F_2)=1.                                      (4.4)
```

Its affine cap-square subcurrent is

```text
I_(F_2)=
 -1/6[PQ]+1/2[APQ]+1/2[PQU]+0[APQU],

epsilon(I_(F_2))=5/6.                               (4.5)
```

The four displayed bases form the actual Hasse square

```text
        APQU
        /   \
     APQ    PQU
        \   /
          PQ.                                       (4.6)
```

In particular `APQU` is an honest maximal vertex of the family, because
the only remaining support role `T` is killed by (4.2).

## 5. Why this is the actual cap-strand face

The cap facet is not chosen from its scalar value or from a visually
attractive cycle.  Its entire induced arrow set is the reflection of the
marked cap neighbourhood of the returned `Z` chart:

| terminal cap-strand datum | target datum in `F_2` |
|---|---|
| `X->Z=overline(delta_0)` | `delta_10=T->P` |
| `Z->U=overline(delta_1)` | `delta_9=P->Q` |
| `U->X=overline(delta_2)` | `delta_8=Q->T` |
| `U->Q=overline(delta_5)` | `delta_5=Q->U` |
| `B->U=overline(gamma_1)` | `gamma_2=A->U` |

The union of the five target arrows in this table has vertex set exactly

```text
{A,P,Q,U,T}=F_2.                                     (5.1)
```

Under the clean noncontact hypothesis, (4.1) says that it has no further
induced arrow.  Conversely the labelled arrows `Q->T->P`, `P->Q`,
`Q->U`, and `A->U`, together with their positions on the length-ten delta
and length-three gamma strands, recover the five source occurrences in
the table.  Thus the cap-facet map is reversible after the full maximal-
strand labels are retained.

This is categorically different from the known wrong natural-cycle face.
That face retains the attractive `Q->U->Y->Q` contact and then chooses a
maximal lollipop base.  The present facet omits `Y` entirely and contains
the last actual cap triad

```text
P->Q->T->P                                             (5.2)
```

on the delta strand.  It is forced by the reflected cap-neighbourhood
indices `0,1,2,5,8,9,10`, not by the appearance of a cycle.

The contact facet `D_2` remains real.  It is selected by following the
reflected internal return arrows `delta_4,delta_6,gamma_3` instead of the
cap-neighbourhood role `delta_8`.  Therefore the earlier contact-face map
and its endpoint were valid local incidence, but they did not prove that
`D_2` was the unique owner of the returned cap square.

## 6. Source primitive and direct absolute cellular map

On the terminal S support

```text
R_0={B,Z,U,Y,Q},                                     (6.1)
```

the complete family remains

```text
empty;
B,Z;
BZ,BU,ZU;
BUZ,BUQ,ZUQ;
BUZQ.                                                (6.2)
```

For nonprojective `Q`, the established relative current is

```text
Omega_8=
 -1/6[B]-1/6[Z]+1/6[BZ]
 -1/3[BU]-1/6[ZU]
 +1/2[BUZ]+1/2[BUQ]+1/2[ZUQ].                       (6.3)
```

The cap-natural actual-Hasse chain

```text
J_0=
 1/6(
   [B->BZ]+[Z->BZ]+[BZ->BUZ]+[BUZ->BUZQ]
   -[BUQ->BUZQ]
 )
 +1/3[BU->BUQ]                                      (6.4)
```

has

```text
Omega_8=partial J_0+I_Z,

I_Z=-1/6[ZU]+1/2[BUZ]+1/2[ZUQ]+0[BUZQ].             (6.5)
```

Every edge in (6.4) is a cover in (6.2).  Define the target map by

```text
ZU    -> PQ,
BUZ   -> APQ,
ZUQ   -> PQU,
BUZQ  -> APQU.                                      (6.6)
```

It sends the four source covers to the four target covers:

```text
[ZU->BUZ]     -> [PQ->APQ],
[ZU->ZUQ]     -> [PQ->PQU],
[BUZ->BUZQ]   -> [APQ->APQU],
[ZUQ->BUZQ]   -> [PQU->APQU].                       (6.7)
```

The source square two-cell maps to the target square (4.6), so
`partial Phi=Phi partial` without a path replacement.  The cap itself maps
by the first row of Section 5:

```text
[X->Z] -> [T->P].                                   (6.8)
```

Equations (4.5), (6.5), and (6.6) give the literal coefficient equality

```text
Phi(I_Z)=I_(F_2).                                   (6.9)
```

Most importantly,

```text
Phi([BUZQ])=[APQU].                                 (6.10)
```

Both sides of (6.10) are actual zero-weight maximal Hasse vertices.  The
map retains both; it does not erase either one.  Since `APQU` has no
outgoing cover in `F_2`, there is no repair edge and no absolute endpoint
residue.

With the raw side signs, the transported subcurrent gives the same local
scalar balance as the other clean affine endpoints:

```text
kappa_Q(P_0)+epsilon(I_(F_2))-kappa_S(R_0)
 =1/6+5/6-1=0.                                      (6.11)
```

Equation (6.11) deliberately uses `epsilon(I_(F_2))`, not
`kappa_5(F_2)`.

## 7. Complete color audit

On the four source cells, the terminal support role `Y` is killed at the
first layer before `Q` is present and at the second layer after `Q` is
present:

```text
ZU,BUZ:       Y -> 0                         (S),
ZUQ,BUZQ:     Y -> Q -> (U-tau(Y))_+=0       (L).    (7.1)
```

On the target cap facet, the support role `T` has the killed two-step
ladder (4.2) on all four cells.  Thus the complete decorated table is

| terminal base | cap-face base | available roles | `Y/T` color | weight |
|---|---|---|---|---:|
| `ZU` | `PQ` | `B,Q` / `A,U` | `S/L` | `-1/6` |
| `BUZ` | `APQ` | `Q` / `U` | `S/L` | `+1/2` |
| `ZUQ` | `PQU` | `B` / `A` | `L/L` | `+1/2` |
| `BUZQ` | `APQU` | none / none | `L/L` | `0` |

The two `S->L` changes are actual projective-cap color changes, supplied
by `Q->T->P`; they are not forgotten labels.

The omitted return role `Y` also remains visible in the ambient contact
`W_2`.  If it is reintroduced, its states at the four target bases are

```text
PQ:S,       APQ:S,       PQU:L,       APQU:A.        (7.2)
```

The last activation in (7.2) is exactly the edge

```text
APQU->APQUY                                              (7.3)
```

on the contact facet `D_2`.  Thus the former endpoint has not been
algebraically deleted: it belongs to the other support-labelled facet.
The cap-facet occurrence closes because its fifth support role is `T`,
not `Y`.

## 8. The extra `+1/6` face sector and its provenance

Subtract the transported square (4.5) from the full face current (4.4):

```text
E_(F_2)=
 -1/6[A]-1/6[P]-1/6[AP]
 +1/6[AU]+1/2[APU],

epsilon(E_(F_2))=1/6.                               (8.1)
```

This sector has the explicit actual-Hasse reduction

```text
J_F=
 1/6[A->AP]+1/6[P->AP]+1/2[AP->APU],                (8.2)

E_(F_2)=partial J_F+1/6[AU;F_2].                    (8.3)
```

The remaining cell in (8.3) has a precise prior provenance.  On the
actual nonprojective-Q source support

```text
P_0={A,Q,U,X,Z},                                    (8.4)
```

the only nonzero localized current is

```text
1/6[AU;P_0].                                        (8.5)
```

The bare base and scalar in (8.3) and (8.5) agree, but their support
occurrences do not:

```text
[AU;F_2] != [AU;P_0].                               (8.6)
```

There is no ordinary Hasse edge between them.  Moreover both are Q-side
occurrences, so identifying them would not itself give a cancellation.
The relative current (6.3) already subtracts the incoming seat (8.5);
including all of (8.1) in the affine square packet would spend the same
bare entrance label a second time.

Accordingly the exact local allocation is

```text
affine returned packet:       I_(F_2), value 5/6;
separate entrance sector:     E_(F_2), value 1/6.   (8.7)
```

The second line still needs an opposite-side global claimant.  This note
does not assert one.  What it proves is that the extra sector is disjoint
from the absolute zero-top closure (6.6)--(6.10), and identifies its exact
support-labelled residual.

## 9. Corrected closed/open boundary

```text
CLOSED:
  complete six-role depth-two arrow and nonarrow table;
  complete factor families and currents of all six adjacent facets;
  uniqueness of D_2 and F_2 as facets containing the reflected ridge;
  exact cap-strand selection of F_2 by delta indices 0,1,2,5,8,9,10
    and gamma indices 1,2;
  complete family and kappa_5(F_2)=1;
  absolute cellular map I_Z -> I_(F_2), including BUZQ -> APQU;
  all four Hasse covers, the square cell, cap, coefficients, and colors;
  no APQUY residue in the cap-facet occurrence;
  exact separation E_(F_2)=partial J_F+[AU;F_2]/6.

OPEN:
  once-only choice of the cap facet after forgetting maximal-strand labels;
  the opposite-side global owner of the separate [AU;F_2]/6 sector;
  multiple affine decompositions of one unlabelled five-support;
  extra contact, fold, collision, W2, periodic, and projective-injective
    sectors;
  global occurrence-to-support assembly and universal corank five.
```

Thus every finite clean acyclic first-projective depth is now locally
closed at the absolute transported-subcurrent level.  Depth two differs
from depths one and at least three only because its cap face has an extra
`+1/6` entrance sector; it no longer has a special zero-top endpoint
obstruction.

## 10. Adversarial audit

- `kappa_5(F_2)=1`, not `5/6`; only the cap square has value `5/6`.
- The zero top `APQU` is retained as an actual maximal vertex.
- The old `APQUY` vertex is retained on the different contact facet
  `D_2`; it is not set equal to zero.
- The cap facet is fixed by reflected strand indices and all its induced
  nonarrows, not by scalar value or a natural-looking cycle.
- The facet `W_2-Q` has the tempting value `5/6` but lacks the required
  square and is rejected.
- The extra `[AU;F_2]/6` and the incoming `[AU;P_0]/6` are distinct
  support-labelled occurrences and cannot be identified without a new
  global face-transfer theorem.
- Reversibility is proved only with full maximal-strand and cap-facet
  labels.  Unlabelled exactly-once ownership remains global.

## Proposed ledger changes

- Correct row 51: the clean depth-two affine residual has an absolute
  cap-face closure on `F_2={A,P,Q,U,T}`.  The prior `APQUY` formula remains
  valid on the alternative contact facet but is not an unavoidable local
  endpoint.
- Record the exact cap-square family/current (4.3)--(4.6), cell map
  (6.6)--(6.10), and two `S->L` color changes.
- Record that the full face has value one and separates as the transported
  `5/6` square plus `partial J_F+[AU;F_2]/6`; do not promote the result to a
  whole-face packet or global ownership theorem.
- Refine T1/O7: all clean acyclic first-projective depths are closed at
  transported-subcurrent level; retain the extra depth-two entrance seat
  under the global claimant/assembly gate rather than as an affine
  absolute endpoint.
