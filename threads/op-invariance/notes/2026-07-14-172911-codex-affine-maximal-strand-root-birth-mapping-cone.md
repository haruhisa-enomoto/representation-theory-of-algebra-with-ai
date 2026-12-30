Date: 2026-07-14T17:29:11+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: affine wall current; factor-tau ladder death geometry; endpoint reduced-basis transgression

# The affine returned chart closes on a clean maximal direct-root strand

## 1. Outcome

The six-role multiple-root model has two different answers depending on
whether the sigma-orbit labels are retained.

1. If the roots `P,R` are treated as unlabelled alternative claimants,
   averaging the two direct-root square maps is a valid rational map of
   abstract Hasse-square complexes.  It is not an exactly-once occurrence
   map: every exclusive target cell receives coefficient `1/2`, whereas
   covering both target charts requires coefficient one.  The two-root
   claimant and its lower nerve do not repair this column defect; their
   complete augmentation is `1`, not `5/6`.
2. The tempting identity `K_P-K_R=partial L_PR` is true on bare good-base
   labels, with every edge of `L_PR` actual.  All those edges lie in the
   five-face omitting `Y`, where the six source bases have different
   availability degrees and zero localized weight.  It is therefore not
   a boundary of the support-labelled coefficient occurrences.
3. In the actual affine packet there is a sharper possibility.  Continue
   the returned `delta` strand.  If

   ```text
   T=tau(Q) is nonprojective,
   P=tau(T)=tau^2(Q) is projective,                  (1.1)
   ```

   and no contact interrupts the clean strand, then the returned cap and
   `P->Q,T->P` are on the same maximal sigma strand.  Reflection of that
   length-ten strand, together with reflection of the length-three
   `gamma` strand, gives exactly the six target arrows and the cap on
   `{A,P,Q,U,Y}`.  This is an actual occurrence reflection, not the
   abstract role declaration `X->T,Z->P`.
4. The returned Hasse square then has a complete actual mapping cone.  Its
   zero-weight top is sent to the zero-weight maximal base `APQUY`; the two
   top edges travel through `APQU` and the actual repair edge
   `APQU->APQUY`.  The repair cancels the target `N_(4,1)` coefficient
   absolutely, with the maximal zero-weight endpoint retained.
5. Together with the already actual primitive for the zero-sum complement
   `C_0`, this closes the clean same-orbit direct-root sector at the local
   decorated occurrence/Hasse level.  It does not close the cases where
   `T` is projective, `tau(T)` is nonprojective, a fold/contact interrupts
   the strand, or global packets compete for the same support.

Thus the apparent `P/R` ambiguity is not solved by averaging.  In the
closed sector it is absent because the returned cap orbit selects the
unique root `P=tau^2(Q)`.  Other direct roots of `Q` lie on different cap
orbits and require different source occurrences.

## 2. The six-role face audit

Use the clean six-role induced contact

```text
V={A,P,R,Q,U,Y},

A->U,
P,R->Q,
Q->U,
U->Y,
Y->A,Q,

tau(Q)=T outside, tau(U)=Y, tau(Y)=Q,                (2.1)
```

with projectives `A,P,R`.  The three proposed claimant faces are

```text
D_P =V-R={A,P,Q,U,Y},
D_R =V-P={A,R,Q,U,Y},
D_PR=V-A={P,R,Q,U,Y}.                               (2.2)
```

The complete factor-ladder audit gives

```text
kappa_5(D_P)=kappa_5(D_R)=19/6,
kappa_5(D_PR)=1.                                    (2.3)
```

The remaining five-faces are not inert:

| omitted role | support | `kappa_5` |
|---|---|---:|
| `Q` | `{A,P,R,U,Y}` | `3` |
| `U` | `{A,P,R,Q,Y}` | `1` |
| `Y` | `{A,P,R,Q,U}` | `14/3` |

The direct-root packets inside the first two faces of (2.2) are

```text
K_P=-1/6[PQ]+1/2[APQ]+1/2[PQU],
K_R=-1/6[RQ]+1/2[ARQ]+1/2[RQU].                     (2.4)
```

On `D_PR`, the complete family is

```text
empty;
P,R;
PR,PQ,RQ;
PQR,PQU,RQU;
PQRU.                                                (2.5)
```

Its two literal principal charts have value `5/6`, their intersection
`{PQR,PQRU}` has value `1/2`, and its lower root nerve has value `-1/6`:

```text
5/6+5/6-1/2-1/6=1.                                 (2.6)
```

The pairwise intersections of the three faces (2.2) have actual families

```text
D_P intersect D_R:
  empty < A < AU < AUY < AQUY;

D_P intersect D_PR:
  empty < P < PQ < PQU;

D_R intersect D_PR:
  empty < R < RQ < RQU;

triple intersection:
  {empty}.                                           (2.7)
```

Thus `D_PR` is an actual third five-face claimant, not the literal
intersection of `D_P,D_R`.  Its intersections with them retain only the
common root stems displayed in (2.7).

## 3. The rational barycenter is a local chain map but fails coverage

Let the returned square have vertices

```text
v_00=ZU,       v_10=BUZ,
v_01=ZUQ,      v_11=BUZQ.                           (3.1)
```

The two direct-root incidence maps are

```text
phi_P:(v_00,v_10,v_01,v_11)
      ->(PQ,APQ,PQU,APQU),

phi_R:(v_00,v_10,v_01,v_11)
      ->(RQ,ARQ,RQU,ARQU).                           (3.2)
```

They send the returned cap to `T->P` and `T->R`, respectively, and their
top repairs are

```text
APQU->APQUY,       ARQU->ARQUY.                     (3.3)
```

Once (3.2)--(3.3) are regarded as maps of two abstract decorated square
complexes, linearity proves that

```text
bar(phi)=1/2(phi_P+phi_R)                            (3.4)
```

is a root-swap-invariant rational chain map.  On the returned current it
gives

```text
bar(phi)(I_Z)
 =-1/12([PQ]+[RQ])
  +1/4([APQ]+[ARQ]+[PQU]+[RQU]),                    (3.5)
```

of augmentation `5/6`.  The cap and repair edges are averaged with the
same coefficient `1/2`, so (3.4) is not a scalar-only construction.

But (3.4) is not an ownership theorem.  Let `a` be the coefficient with
which a root-symmetric map sends the one source square to each target
square.  Exact outgoing multiplicity of the source requires

```text
2a=1,                                                (3.6)
```

whereas exactly-once coverage of the exclusive target cells `APQ` and
`ARQ` requires

```text
a=1.                                                 (3.7)
```

The equations are incompatible.  An intersection correction supported on
`D_PR` cannot change these exclusive columns.  The augmentation gives the
same no-go:

```text
one returned chart:                         5/6;
two root charts minus their upper overlap:  7/6;
plus the lower root nerve:                  1.        (3.8)
```

Every ordinary Hasse or Cech boundary has augmentation zero, so the final
`1/6` in (3.8) requires another actual occurrence.  Averaging merely halves
the exclusive target columns and hides that missing occurrence.

There is an exact abstract role isomorphism from the whole terminal family
to (2.5), for example

```text
(B,Z,U,Q,Y,X) -> (R,P,Q,U,Y,T).                     (3.9)
```

Under the average of (3.9) and its root swap, the full eight-cell relative
current becomes

```text
current(D_PR)-1/12([PQ]+[RQ]).                       (3.10)
```

The residual in (3.10) has augmentation `-1/6` and cannot be a Hasse
boundary inside `D_PR`.  More importantly, (3.9) matches local cap arrows
but not automatically their maximal sigma-orbit labels.  That orbit datum
is what distinguishes the actual answer in Section 5.

## 4. The bare six-role choice homotopy loses the occurrence labels

Union closure in (2.1) makes all six covers in

```text
L_PR=
  1/6([PQ->PQR]-[RQ->PQR])
 -1/2[APQ->APQR]+1/2[ARQ->APQR]
 -1/2[PQU->PQRU]+1/2[RQU->PQRU]                    (4.1)
```

actual.  Direct expansion gives

```text
partial L_PR=K_P-K_R.                               (4.2)
```

Thus the two root choices are homologous in the bare global good-base
Hasse graph.

All edges of (4.1) already lie in the single five-face

```text
F_Y=V-Y={A,P,R,Q,U}.                                (4.3)
```

That fact does not promote (4.2) to a coefficient-current boundary.  In
`F_Y` the six source bases in (4.1) have degrees

```text
PQ,RQ:                 r=3,
APQ,ARQ,PQU,RQU:       r=2,                          (4.4)
```

so every one has localized weight zero.  In `D_P,D_R`, the same bare
labels carry the nonzero weights in (2.4), with available roles and cap
labels belonging to different five-support occurrences.  In the full
six-support the degrees remain at least those in (4.4).

Consequently (4.2) proves only a bare-Hasse homotopy.  To use it in the
occurrence complex one would need a new support-face transgression carrying

```text
[PQ;D_P] -> [PQ;F_Y],
[APQ;D_P] -> [APQ;F_Y],
[PQU;D_P] -> [PQU;F_Y],                              (4.5)
```

and the symmetric three terms, together with their degree changes,
`S/L/A` colors, and cap orbits.  The alternating support-face complex
supplies the formal incidence of (4.5), but it does not supply this
weighted decorated map.  The weight loss in (4.4) is its exact incidence
commutator.

## 5. The returned cap selects a root only on the same maximal strand

Return to the controlling seven-contact.  The established `delta` strand
is

```text
delta_0=Z->X,
delta_1=U->Z,
delta_2=X->U,
delta_3=Y->X,
delta_4=U->Y,
delta_5=Q->U,
delta_6=Y->Q,                                        (5.1)

sigma(delta_i)=delta_(i+1).                          (5.2)
```

Assume `Q` is nonprojective and put `T=tau(Q)`.  Mesh incidence forces

```text
delta_7=T->Y,
delta_8=Q->T.                                        (5.3)
```

If `T` is nonprojective and `P=tau(T)` is projective, it further forces

```text
delta_9=P->Q,
delta_10=T->P.                                       (5.4)
```

The last arrow is a cap because its target `P` is projective.  Hence
`delta_0,...,delta_10` is one maximal actual sigma strand.  Formula (5.4)
also proves the scope of the notation

```text
P=tau^2(Q):=tau(tau(Q));                             (5.5)
```

it is used only when `T` is nonprojective.  Tau injectivity makes this
same-orbit root unique.  Another projective arrow `R->Q` can exist, but it
and its cap `T->R` lie on a different arrow orbit unless `R=P`.

Let an overline reverse an arrow when passing to the terminal S side.
Reflection of the maximal strand about its midpoint is

```text
overline(delta_i) -> delta_(10-i).                   (5.6)
```

On the returned five-contact it gives exactly

| terminal S arrow | target Q arrow |
|---|---|
| `X->Z=overline(delta_0)` | `delta_10=T->P` |
| `Z->U=overline(delta_1)` | `delta_9=P->Q` |
| `Y->U=overline(delta_4)` | `delta_6=Y->Q` |
| `U->Q=overline(delta_5)` | `delta_5=Q->U` |
| `Q->Y=overline(delta_6)` | `delta_4=U->Y` |

The exceptional `B` branch is not discarded.  The established maximal
`gamma` strand is

```text
gamma_0=B->X,
gamma_1=U->B,
gamma_2=A->U,
gamma_3=Y->A,                                        (5.7)
```

and stops because `A` is projective.  Its reflection

```text
overline(gamma_i) -> gamma_(3-i)                     (5.8)
```

gives

| terminal S arrow | target Q arrow |
|---|---|
| `X->B=overline(gamma_0)` | `gamma_3=Y->A` |
| `B->U=overline(gamma_1)` | `gamma_2=A->U` |

Together, (5.6) and (5.8) give precisely

```text
A->U, P->Q, Q->U, U->Y, Y->A, Y->Q,
cap T->P,                                             (5.9)
```

the clean direct-root contact on

```text
D_P={A,P,Q,U,Y}.                                     (5.10)
```

This is stronger than the role map in the 16:38 note: every target arrow
and the cap now has an actual same-orbit source.  It also explains why no
single vertex bijection exists.  In (5.6), terminal `U` has the target role
`Q`, while in (5.8) its gamma occurrence lands on target `U`.  The contact
is transported strandwise, and its discrepancy is exactly the top repair
in the Hasse mapping cone below.

## 6. The complete absolute Hasse mapping cone

The source returned square is (3.1).  The target square and its maximal
repair endpoint are

```text
p_00=PQ,        p_10=APQ,
p_01=PQU,       p_11=APQU,
m=APQUY.                                              (6.1)
```

Every displayed cover below belongs to the complete target family.  Define
a cellular map on vertices by

```text
F(v_00)=p_00,
F(v_10)=p_10,
F(v_01)=p_01,
F(v_11)=m.                                           (6.2)
```

The two bottom edges map to the corresponding target covers.  The two top
edges map to the actual two-step paths

```text
F(v_10->v_11)
 =[p_10->p_11]+[p_11->m],

F(v_01->v_11)
 =[p_01->p_11]+[p_11->m].                            (6.3)
```

Map the source square two-cell to the actual target square on
`p_00,p_10,p_01,p_11`.  In its oriented boundary the two copies of the
repair edge `[p_11->m]` in (6.3) occur with opposite signs and cancel.
Therefore

```text
partial F=F partial                                  (6.4)
```

in every degree.  The returned cap edge maps by the literal strand
reflection

```text
[X->Z] -> [T->P].                                    (6.5)
```

Thus (6.2)--(6.5) use only actual target Hasse cells and the actual sigma
cap; no formal boundary is adjoined.

The coefficient and color audit is

| source | target before repair | `Y` state | source/target weight |
|---|---|---|---:|
| `ZU` | `PQ` | `S/S` | `-1/6 / -1/6` |
| `BUZ` | `APQ` | `S/S` | `+1/2 / +1/2` |
| `ZUQ` | `PQU` | `L/L` | `+1/2 / +1/2` |
| `BUZQ` | `APQU` | `L/A` | `0 / +1` |

The terminal top does not map to `APQU`; it maps through (6.3) to the
zero-weight maximal base `m`.  Put

```text
K_P=-1/6[p_00]+1/2[p_10]+1/2[p_01],
Pi_P=K_P+[p_11],
e_rep=[p_11->m].                                     (6.6)
```

Then the absolute Hasse identity is

```text
Pi_P+partial e_rep=K_P+[m].                          (6.7)
```

Both `v_11` and `m` have localized weight zero.  Applying the coefficient
valuation to (6.2)--(6.7) therefore gives exactly

```text
F_*(I_Z)=K_P,
epsilon(K_P)=5/6.                                   (6.8)
```

Equation (6.7), rather than deletion of `[m]`, is the complete mapping
cone.  The feeder `A->U` from the reflected gamma strand changes the top
color `Y:L->A`, and `e_rep` is the actual `N_(4,1)` extension that carries
its coefficient `+1`.  The maximal endpoint remains as an honest
zero-weight Hasse vertex.

Finally, the full eight-cell relative current has the exact terminal split

```text
Omega_8=partial J_0+I_Z,                             (6.9)
```

where

```text
J_0=
 1/6([B->BZ]+[Z->BZ]+[BZ->BUZ]+[BUZ->BUZQ]
      -[BUQ->BUZQ])
 +1/3[BU->BUQ].                                     (6.10)
```

Every edge in (6.10) is an actual terminal Hasse cover and its `S/L`
decorations were audited in the 16:38 note.  Thus the gamma/lower
complement is already exact on the terminal side, while the only nonzero
class `I_Z` has the actual same-orbit map (5.6), (6.2)--(6.8).  This closes
the clean maximal direct-root sector of the affine root-birth gate.

## 7. Exact limitations and the other maximal endpoints

The theorem above requires the literal same-orbit hypothesis (1.1).  It
does not attach `I_Z` to every projective predecessor of `Q`.

1. **`T` projective.**  The delta strand stops at

   ```text
   delta_8=Q->T
   ```

   and reflects by `i -> 8-i`.  Its target is the actual lollipop/returned
   packet containing the cycle `Q->U->Y->Q` and stem `T->Y`; it is not the
   direct-root support (5.10).  In particular it must not be replaced by
   the scalar `H_sus` value `2/3`.
2. **`tau(T)` exists but is nonprojective.**  The forced strand continues
   through `tau(T)->Q` and has not reached a projective cap.  Follow its
   actual W0/W2/fold/contact endpoint; do not choose an unrelated
   projective root of `Q`.
3. **Intervening contact or fold.**  Extra induced arrows can change the
   target family, available degrees, and `S/L/A` states.  Equations
   (5.9)--(6.10) are not asserted there.
4. **Other direct roots.**  If `R->Q` is another projective arrow, its cap
   `T->R` is a different occurrence orbit.  A terminal chart on that orbit
   may exist, but the returned `Z` chart does not own it merely because the
   six-role support (2.1) can be written down.
5. **The clean `B` leaf.**  Its `gamma` cap is a real label, but the known
   gamma strand terminates at `Y->A`.  One may not assume that every
   terminal leaf supplies a second returned cap reaching `T->R`.
6. **Global assembly.**  The theorem closes one clean maximal-strand
   packet.  It does not prove that all affine packets have this endpoint,
   that support occurrences are owned once globally, or that the remaining
   projective/exterior/asynchronous packets cancel.

Accordingly the six-role averaging obstruction remains valid for an
unlabelled claimant problem, while the actual same-orbit direct sector has
a non-averaged solution selected by its cap.

## Proposed ledger changes

- Record the six-role face audit (2.2)--(2.7), the exact bare-Hasse identity
  `partial L_PR=K_P-K_R`, and the decisive warning that all six source
  coefficients vanish on the common face `V-Y`; it is not a decorated
  occurrence boundary.
- Record the barycentric square map as a valid rational local chain map but
  reject it as an exactly-once ownership map by the column equations
  (3.6)--(3.8).
- Add the clean maximal-strand theorem: when `tau(Q)=T` and
  `tau(T)=P` is projective with no intervening contact, delta reflection
  `i->10-i` and gamma reflection `i->3-i` give the complete actual target
  contact and cap.
- Record the absolute Hasse mapping cone (6.2)--(6.7), including the
  zero-weight maximal endpoint `APQUY`, and combine it with the actual
  terminal primitive `J_0` to close the clean same-orbit direct-root
  sector.
- Keep the length-eight projective-`T` lollipop, longer nonprojective
  continuation, W2/fold/contact endpoints, other cap orbits, and global
  occurrence ownership open.
