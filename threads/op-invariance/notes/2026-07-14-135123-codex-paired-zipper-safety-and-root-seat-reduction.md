Date: 2026-07-14T13:51:23+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry; boundary-moment current

# Paired-zipper safety, the destroyed-face simplex, and the exact root-seat remainder

## 1. Outcome and scope

This note closes two parts of the paired-zipper safety-transition gate from
`2026-07-14-125015-codex-endpoint-three-face-rotation-and-paired-zipper.md`.

1. On a strict endpoint packet, every internal induced nonarrow is now
   forced.  Among the fourteen possible extra directed arrows, six are
   forbidden transitive chords, six leave the strict nonfixed sector through
   a reverse/fixed fold, and only the two returns to the projective root can
   remain.  Those two returns do not change the dying words or the killed-face
   multiplicity.
2. The three destroyed rooted faces form a labelled **activation simplex**.
   Its signed augmentation is

   ```text
   + three faces - three pair cells + one corner = 3-3+1=1.
   ```

   Thus the local passage from three destroyed-face occurrences to the one
   hookless killed-set unit is completely allocated.  This simplex is not a
   visible-hook `W_3` cube.
3. After collapsing this simplex to the free face, its sigma shift is the
   hook `(q,a,d)`, where `q=tau(d)`.  Projective `q` gives an involutive
   root swap exchanging the one-arm rows `R=z` and `R=b`.  Nonprojective `q`
   is governed exactly by the existing direct-root/two-step-stem formula;
   the only outputs are visible-hook/`H_sus`, an already classified contact,
   or projective repair.

What is **not** closed is the transport of the resulting single `+1` unit
through the root-seat/wall fibre.  In the `R=b+z` row that fibre is now the
forced clean outside arm and the defect-zero affine-D5 wall interface.  Its
weighted carrier identity, root access, repairs, and Q/S matching remain
open.  No signed-current cancellation or corank-five OP theorem is claimed.

## 2. Strict endpoint packet and the five dying rows

Use the normal form

```text
D={p,a,w,d,b},
p,b -> a -> w,d -> b,
tau(b)=a,       tau(w)=p,
q=tau(d),       t=tau(a).                            (2.1)
```

Here `p` is the unique projective vertex, `w` is the wall arm, and all four
other vertices are nonprojective.  The exact endpoint words are

```text
q=b:               b,w+d,a,0;
q outside, t=w:    b,w+d,a,b,d,0;
q outside, t=d:    b,w+d,a,b,w,0.                    (2.2)
```

If `q,t` are both outside, the ordered state repeats and termination fails.
Starting instead at the wall arm gives the five middle-face rows

| endpoint data | middle word | residual |
|---|---|---|
| `q=b`, `t` outside | `w,a,b,w+d,a,0` | `R=b+z` |
| `q=b`, `t=w` | `w,a,b,d,0` | `R=z`, lollipop |
| `q=b`, `t=d` | `w,a,b,w,0` | `R=b`, closed return |
| `q` outside, `t=w` | `w,a,b,d,0` | one-arm `R=z` |
| `q` outside, `t=d` | `w,a,b,w,0` | one-arm `R=b` |

These are the rows already derived in the endpoint note; they are repeated
to fix the labels used below.

## 3. Internal induced-completion theorem

There are twenty directed pairs on five distinct vertices.  Removing the
six arrows in (2.1) leaves fourteen candidates.  In the strict nonfixed
sector they have the following exhaustive disposition.

| candidate | reason |
|---|---|
| `p->w` | chord of `p->a->w` |
| `p->d` | chord of `p->a->d` |
| `b->p` | `b->p->a` bypasses `b->a` |
| `a->b` | `a->w->b` (also `a->d->b`) bypasses it |
| `w->d` | `w->d->b` bypasses `w->b` |
| `d->w` | `d->w->b` bypasses `d->b` |
| `a->p` | reverse of `p->a` |
| `w->a` | reverse of `a->w` |
| `d->a` | reverse of `a->d` |
| `b->w` | reverse of `w->b` |
| `b->d` | reverse of `d->b` |
| `p->b` | its mesh mate is `a->p`, reverse to `p->a` |
| `w->p` | allowed return to the projective root |
| `d->p` | allowed return to the projective root |

The first six are length-two transitive triangles, hence their bypasses are
sectional and CBHR excludes them in an actual finite-type AR quiver.  The
next five are literal reverse edges.  For the sixth fold candidate, mesh
rotation across `tau(b)=a` sends `p->b` to `a->p`, so it is the same reverse
boundary.  These six are retained as fixed/fold boundary labels, not erased
by a nonsectional-bypass argument.

Consequently every strict packet has

```text
N_D^-(a)={p,b},       N_D^-(w)={a},
N_D^-(d)={a},         N_D^-(b)={w,d},
N_D^+(p)={a}.                                         (3.1)
```

The two possible returns `w->p,d->p` only enter the projective vertex.  A
factor word stops when it reaches `p`, so neither return changes any word in
Section 2.  They also do not change a singleton predecessor set in (3.1),
do not root `D-a` or `D-p`, and do not create or delete any face in the next
section.  Branch mesh incidence may force one return: `p->a` rotates to
`t->p`, so `w->p` is forced when `t=w` and `d->p` when `t=d`.  The other
return is merely an inert contact bit.  This is the complete literal
internal-arrow audit; there is no unlisted nonsectional cross-arrow on these
five vertices.

## 4. Exactly three rooted killed faces

The rooted killed four-faces and their unique hooks are

| omitted vertex | hook | root path |
|---|---|---|
| `w` | `(a,d,b)` | `p->a->d->b` |
| `d` | `(a,w,b)` | `p->a->w->b` |
| `b` | `(p,a,w)` | starts at `p` |

The singleton conditions follow from (3.1).  Deleting `a` leaves the unique
projective `p` without an outgoing arrow, while deleting `p` leaves no
projective, so the other two faces are unrooted.  A possible return into `p`
does not change either conclusion.  In the `t=w,d` rows an apparent extra
window with middle `p` is not a hook: hook middles are nonprojective.

The full set is rooted and hookless.  The candidates ending at `b` fail
because both `w,d` precede `b`; the candidate ending at `w` fails because
both `p,b` precede `a`; and the remaining translate candidates either have
their source outside or the same nonsingleton predecessor.  The dying words
in Section 2 therefore give one full-set unit

```text
H_0(D)=1,       W_1(D)=C(D)=R(D)=W_3(D)=0.           (4.1)
```

## 5. The destroyed-face activation simplex

Label the three events by the omitted vertex:

```text
F_w=(a,d,b),       F_d=(a,w,b),       F_b=(p,a,w).
```

For a nonempty active-label set `A`, define its signed provenance chain

```text
J(A)=sum_(empty != I subset A) (-1)^(|I|+1) [I].     (5.1)
```

Here `[I]` records that all destroyed-face labels in `I` occur on the same
full support.  It is a provenance cell, not a claim that the hooks indexed
by `I` remain visible in the full set.  The augmentation which forgets `I`
and remembers only the full set satisfies

```text
epsilon J(A)=sum_(j=1)^|A| (-1)^(j+1) binom(|A|,j)=1. (5.2)
```

For the endpoint packet this is the literal full labelled simplex

```text
J = F_w+F_d+F_b-E_wd-E_wb-E_db+C_wdb
  = 3-3+1=1.                                         (5.3)
```

It has the explicit signed collapse

```text
J=F_w+(F_d-E_wd)+(F_b-E_wb)+(C_wdb-E_db) ~ F_w.      (5.4)
```

Thus the old raw `+3` versus full-set `+1` discrepancy is locally closed:
the three negative pair cells and the positive corner supply net `-2`.
This corrects the *local multiplicity* gap left in
`2026-07-14-121221-codex-double-middle-contact-core-and-lifted-t-boundary.md`.
It does not identify the Q and S transports of the cells.

More generally, losing or gaining some labels while at least one remains
does not change the augmented set weight: every nonempty induced simplex has
weight one.  Only loss of the last active face or birth of the first can
carry a scalar activation charge.  Which hook, `T/F` marker, or repair label
carries the surviving unit remains part of the wall transition.

## 6. Sigma zipper and its collision table

Put

```text
alpha_r=(r->b), r in {w,d},       rho=(b->a).
```

Mesh incidence gives

```text
sigma(alpha_r)=a->r,
sigma^2(alpha_r)=tau(r)->a,
sigma^3(alpha_r)=t->tau(r),
sigma(rho)=t->b.                                     (6.1)
```

If `q=b`, then `sigma^2(alpha_d)=rho`; if `t=w,d`, then
`sigma(rho)=alpha_t`.  On face hooks,

```text
(a,d,b) -> (q,a,d)                  free strand;
(a,w,b) -> (p,a,w)                  wall strand;
(p,a,w) -> (t,p,a)                  projective-middle wall exit. (6.2)
```

The five branch attachments are therefore exact:

| branch | zipper attachment |
|---|---|
| `q=b`, `t` outside | free strand meets `rho` and exits to `t`; this is `R=b+z` |
| `q=b`, `t=w` | free strand meets `rho` and then the wall strand; terminal `d` gives the lollipop |
| `q=b`, `t=d` | free strand is the closed three-cycle through `rho`; wall coupling remains |
| `q` outside, `t=w` | `rho` joins the wall strand; the free strand continues outside |
| `q` outside, `t=d` | `rho` joins the free strand; the wall strand exits |

This table transports every required arrow and, by Section 3, every internal
nonarrow.  It is still an occurrence skeleton: root seats and external
contacts are the next issue.

## 7. The one-arm root seat

Collapse (5.3) to the free face and shift it to

```text
h^+=(q,a,d),       q->a->d,       tau(d)=q.           (7.1)
```

### 7.1 Projective `q`: an exact root-swap involution

If `q` is projective, set

```text
D'=(D-{p}) union {q},
(p',a',w',d',b')=(q,a,d,w,b).                         (7.2)
```

The arrows in (2.1) become the same endpoint skeleton on `D'`, and Section
3 shows that its only possible extra internal arrows are returns to `q`.
Moreover

```text
q'=tau(d')=tau(w)=p outside D',       t'=tau(a)=t.
```

Hence old `t=w` becomes new `t'=d'` and exchanges one-arm `R=z` with
`R=b`; old `t=d` becomes new `t'=w'` and exchanges `R=b` with `R=z`.
Applying (7.2) again replaces `q` by `p` and returns every role.  This is an
exact support involution and preserves the full activation simplex with
weight `+1`.  It is not, by itself, a Q/S current bijection.

### 7.2 Nonprojective `q`: the exact extension formula

Let `H={q,a,d}` and use the nonwall-hook notation of
`2026-07-14-104651-codex-degree-two-occurrence-cube-and-fixed-strip-residue.md`:

```text
F_h=((N^-(a) union N^-(d))-H),
V_h=Gamma_0-(H union F_h),
R_h=V_h cap P cap N^-(q),
A_r=(V_h-{r}) cap (P union N^+(H union {r})).          (7.3)
```

The number of rooted five-extensions preserving this fixed hook is exactly

```text
Ext_2(h^+)
 = sum_(r in R_h)|A_r|-binom(|R_h|,2)
   + #{(r,s): r in (P cap V_h)-R_h,
               s in (V_h-P) cap N^-(q), r->s}.       (7.4)
```

Thus a root path is either a direct safe projective root `r->q` plus one
satellite, or the two-step stem `r->s->q`; there is no longer root path in a
five-set.  The second row is the visible-hook boundary, with primitive
subcase `H_sus`.  The subtraction in (7.4) is the exact negative pair cell
for two direct roots, so root multiplicity is retained rather than replaced
by a yes/no root flag.

The old satellites illustrate all contact types.

- Adding `w` leaves (7.1) visible.
- Adding `p` gives the projective contact `p->a` and is a wall repair.
- For a direct root `r->q` and satellite `b`, the hook (7.1) is destroyed by
  `b->a`.  If `r` does not point to `b`, the replacement hook `(a,d,b)`
  remains.  If `r->b`, every factor word reaches `r`: the words from `q,b`
  meet `r` in their first layers; the word from `a` meets it in
  `theta(q+b)`; and the word from `d` begins

  ```text
  d,a,b,(d+r-t)_+,...
  ```

  and meets `r`.  The support is therefore repaired.

An arbitrary other satellite either lies in `V_h` and preserves the visible
hook, or enters `a,d` and is one of the already classified middle/endpoint
contacts.  This proves that the one-arm root seat creates no new residual
morphology.  What remains is the signed distribution of the direct-root,
two-step-stem, and repair fibres in (7.4).

## 8. Terminal return and lifted boundary labels

The `R=z` collision with `q=b,t=w` is the known terminal lollipop when `d`
is injective.  There is a parallel conditional closure for `R=b`.  If
`q=b,t=d`, mesh rotation of `p->a` forces `d->p`.  If `w` is injective,
reversal has the standard-role map

```text
(p_S,a_S,w_S,d_S,b_S)=(w,a,p,b,d),                   (8.1)
```

with `tau_S=tau^(-1)`.  It preserves the optional `w->p` bit and permutes
all three face labels, their pair cells, and the corner.  Hence this terminal
`R=b` packet is reversal-self-dual.  If `w` is not injective, its
`tau^(-1)w` continuation is the exact remaining wall branch.

The lifted-marker audit attaches the collapsed `+1` as follows.

- For lifted `T`, no contact is persistence.  A middle contact `s->u` is a
  replacement hook or projective repair; an endpoint contact `s->b` repairs
  except for the translate marker `s=tau(x)`, where the `T` word persists;
  and `s->x` is the existing `R=z` corridor.  There is no primitive
  `T_sus`.
- A reverse edge exits the strict packet to a fixed/fold label.  The
  corrected periodic-feeder theorem in
  `2026-07-14-131539-codex-periodic-feeder-hypothesis-and-fsus-status-correction.md`
  makes the ordinary four-support fixed-`F` bounce empty in an actual AR
  quiver.  A projective `F_sus` subdivider is also impossible, while the
  strict primitive nonmarker `F_sus` rise/fall current is already balanced.
  Genuine projective-injective/collision/wall endpoints and the global
  assembly interface are not removed by that theorem.
- A visible hook or inherited `H_sus` transfer keeps one positive unit; a
  repair has zero killed-set weight.  A primitive `H_sus/F_sus` birth is a
  first-face `+1` boundary.  These signs locate the charge but do not equate
  its Q and S wall multiplicities.

## 9. The distinct `R=b+z` outside arm

For this row use new letters to avoid confusing its endpoint `q=b` with a
later translate:

```text
(A,U,B,X,Z,Y)=(p,a,w,b,d,t),       Y=tau(U),
q_0=tau(Y).                                             (9.1)
```

The three face events are

| omitted | hook | restored contact |
|---|---|---|
| `X` | `(A,U,B)` | `X->U` |
| `B` | `(U,Z,X)` | `B->X` |
| `Z` | `(U,B,X)` | `Z->X` |

They are the same activation simplex (5.3), now in double-middle roles.
In particular its local allocation is again `+3-3+1=+1`, although the full
core still has (4.1).  Collapse to the free face `(U,Z,X)`; sigma sends it
to `(X,U,Z)`.

I independently checked the algebraic cut and the R10/CBHR substitutions in
the corrected concurrent package

```text
2026-07-14-133545-codex-four-term-cut-and-forced-outside-zipper.md,
2026-07-14-134653-codex-b-arm-injective-wall-correction.md,
2026-07-14-134940-codex-injective-b-arm-epimorphism-addendum.md.
```

They give the exact ambient data

```text
E'_X=0,
Y nonprojective,
Y->q_0->U->Y,
N^-_display(q_0)={Y},       N^+_display(q_0)={U},
[X]=[q_0]+[E_B]+[E_Z].                              (9.2)
```

The last equality is in `K_0(mod A)` and retains all middle-term
multiplicities; it is not an unweighted carrier count.  The cycle in (9.2)
is the unique `U` arm.  Its middle-feeder residual for the shifted hook is

```text
(theta_display(q_0)-tau(U))_+=(Y-Y)_+=0.             (9.3)
```

Thus it is the already classified clean `R=0`/wall-contact row.  If `q_0`
is projective, the relevant factor layer meets the wall; this does not delete
the two labelled windows `(Y,q_0,U)` and `(q_0,U,Y)` from the occurrence
table.  If it is nonprojective, further outside predecessors of `q_0` are
the next explicit contact boundary.

The other carriers are finite but not scalar:

- there are at most two `B` carriers.  A noninjective carrier has its second
  rotated hook.  An injective carrier is necessarily nonprojective and is an
  immediate inverse-tau wall; both adjacent irreducible maps are proper
  epimorphisms.  Projectivity remains open only in the noninjective branch;
- there are at most two `Z` carriers.  Each is neither projective nor
  injective and has translate label in `{B,Z}`;
- there is no free `X` carrier, and carriers in the `U,B,Z` roles are
  disjoint.

The later concurrent affine-section proof
`2026-07-14-133850-codex-rbz-affine-d5-wall-continuation.md`, with the
collision correction
`2026-07-14-134229-codex-rbz-affine-d5-collision-and-n9-correction.md`,
further narrows this boundary to a defect-zero affine-D5 section.  Its wall
is either immediate (`B` or `Z` injective) or appears among the two new outer
leaves after the third replicate; the latter branch needs at least eleven
vertices.  This sharpening is not used to prove the simplex allocation.

Hence the `R=b+z` issue is no longer a missing local `-2`.  It is the
componentwise transport of the collapsed `+1` through the clean `q_0` row,
the weighted `E_B/E_Z` carriers, and this affine wall interface.

## 10. Exact closed/open boundary

The achieved statement is best summarized without conflating augmentation
with current transport.

```text
CLOSED:
  every internal induced arrow/nonarrow of the strict packet;
  exactly three rooted killed faces;
  destroyed-face multiplicity +3-3+1=+1;
  collapse to one free +1 face;
  projective-q root swap R=z <-> R=b;
  finite direct-root/two-step/contact exhaustion;
  the corrected finite carrier skeleton of R=b+z.

OPEN:
  Q/S transport of the collapsed +1 through (7.4);
  direct-root and two-step-stem wall multiplicities;
  last-face loss/first-face birth and repair matching;
  q_0 and E_B/E_Z weighted carrier transport;
  affine-D5 immediate/third-replicate wall compactification;
  occurrence-to-rooted-five-set assembly.
```

This is a strict reduction of the paired-zipper safety-transition lemma.  It
closes its internal safety and local signed multiplicity clauses, but leaves
the wall-fibre current clause as the smallest exact blocker.

## Proposed ledger changes

- Add at `proved/agent` the fourteen-arrow induced-completion theorem and
  the fact that the two surviving projective-root returns are inert for the
  strict dying words and face multiplicity.
- Replace the unresolved raw `+3` versus `H_0=+1` discrepancy by the labelled
  destroyed-face activation simplex `+3-3+1=+1`.  State explicitly that
  this closes local multiplicity only and that the simplex is not `W_3`.
- Add the projective-`q` root-swap involution exchanging one-arm `R=z,b`,
  and replace the nonprojective root-seat morphology gate by the exact
  extension formula (7.4) plus its repair contacts.
- Record the conditional terminal `R=b` reversal map (8.1).
- For `R=b+z`, combine the local simplex closure with the corrected forced
  `q_0`/carrier package and the concurrent affine-D5 wall dichotomy.  Keep
  the weighted wall transport and rooted set-level signed assembly open.
- Do not promote any part of this note to paired-zipper Q/S cancellation,
  universal corank-five OP, or full OP.
