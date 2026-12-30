Date: 2026-07-14T15:50:29+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry; affine wall current

# Two-root contact rigidity and the smallest actual side-face commutator

## 1. Outcome

This note computes the contact boundary of the strict augmented root-Cech
packet more sharply than the abstract contact-defect formula alone.

1. In an actual two-direct-root five-support

   ```text
   S={P,R,q,a,d},       P,R->q->a->d,       tau(d)=q,
   ```

   the q-free good family is forced to be

   ```text
   empty,P,R,PR.
   ```

   Consequently the lower contact term of
   `2026-07-14-152050-codex-two-direct-root-augmented-cech-and-contact-defect.md`
   is identically zero.  The abstract `PRa` and `PRd` residues found in
   `2026-07-14-153930-codex-two-root-contact-antimatroid-spectrum.md`
   are not actual-AR rows in this core.
2. A root in `{P,R}` cannot destroy the shifted hook by an arrow to `a` or
   `d`.  Thus middle-feeder and endpoint-branch contacts are single-root/
   satellite boundaries, not missing lower faces of the two-root Cech
   packet.
3. The complete upper incidence commutator has two atoms.  Birth of the
   common activation edge has weight `+1/2`.  Birth of one singleton chart
   edge has the actual relative current

   ```text
   -1/3 [N_(2,1)->N_(2,2)] +1/2 [new N_(3,1)] = +1/6. (1.1)
   ```

   It carries the colors `a:L->A` and, along the born edge,
   `d:S->L`.  This is a relative two-cell, not a face of a product of
   actual Hasse edges.
4. The side atom (1.1) occurs in the genuine hereditary-`D4` AR control.
   Root transposition exchanges its two one-sided versions but does not
   pair either with the coavailable row.  Among the presently unpaired
   actual-AR weighted contact rows, this `+1/6` side atom is the smallest.
   Primitive `H_sus` has boundary `+1/2`, and the remaining affine
   nonprojective-root toggle has weight `+5/6`.

The named terminal transports close many adjacent rows, but not (1.1).
Universal corank five remains open.

## 2. Weight and chart conventions

For an actual good base `B` in a five-support, let `r(B)` be its number of
available one-point extensions.  The only nonzero localized weights are

| actual base type | weight |
|---|---:|
| `N_(1,2)` | `-1/6` |
| `N_(2,1)` | `+1/6` |
| `N_(2,2)` | `-1/6` |
| `N_(3,1)` | `+1/2` |
| `N_(4,1)` | `+1` |

In the two-root core put

```text
B_P=Pq,       B_R=Rq,       C=PRq,
A_P=Pqa,      A_R=Rqa,      T=PRqa,

alpha_P =[A_P good],
alpha_R =[A_R good],
alpha_PR=[T good].                                   (2.1)
```

Union closure leaves the five rows

```text
000,001,101,011,111.                                 (2.2)
```

The literal-chart Cech theorem and its incidence commutator are in
`2026-07-14-153130-codex-global-claimant-cech-current-and-contact-commutator.md`,
read through the affine scope correction at `15:33:17`.  The present note
computes its actual two-root lower term and the complete relative cells of
(2.2).

## 3. Actual-AR lower-root rigidity

Assume `P,R` are the only projectives in `S`, and all vertices are
distinct.  The following arrows are impossible.

### 3.1 No root can feed `a`

An arrow `P->a` or `R->a` would be the chord of the transitive triangle

```text
P or R -> q -> a.
```

Transitive triangles do not occur in a finite-type AR quiver.  This also
covers the nonsectional-looking specialization: if `tau(a)` equals the
root, the chord itself is the forbidden arrow `tau(a)->a`.

### 3.2 No root can feed `d`

Suppose, for example, `P->d`.  Since `tau(d)=q`, mesh incidence gives

```text
q->P.
```

Together with `P->q` this is a 2-cycle.  The fixed-member lemma forces one
member to be tau-fixed.  The projective `P` is not in the domain of tau, so
`q` would be fixed.  But then

```text
tau(d)=q=tau(q)
```

contradicts injectivity of tau on nonprojectives.  The argument for `R` is
identical.

### 3.3 The q-free family

Every nonempty good deleted set is internally rooted from one of its
projectives.  If a q-free rooted subset contained `a` or `d`, take a
shortest root path and look at its first nonprojective vertex.  The
predecessor is `P` or `R`, so the first step into the nonprojective part is
one of the four arrows excluded in Sections 3.1--3.2.  Therefore no q-free
good base contains `a` or `d`.

Conversely `P`, `R`, and `PR` are good because they consist entirely of
deleted projectives.  Hence the q-free family is exactly

```text
L={empty,P,R,PR}.                                    (3.1)
```

Its actual availability degrees are forced:

| base | available elements | weight |
|---|---|---:|
| `P` | `R,q` | `-1/6` |
| `R` | `P,q` | `-1/6` |
| `PR` | `q` | `+1/6` |

Thus `K_<q=-1/6`, and with the incoming endpoint augmentation `E=+1/6`,

```text
delta_contact=K_<q+E=0.                              (3.2)
```

This is an actual-AR strengthening of the abstract spectrum note.  It is
scoped to the displayed two-direct-root core; it does not exclude q-free
contact bases in a different single-root or wall support.

## 4. Complete alpha and color table

The q-free contribution in every row is the common `-1/6` from (3.1).
The complete table of upper actual bases is as follows.  A string such as
`LAA` records the color of `a` at `B_P,B_R,C`.

| alpha row | colors at `B_P,B_R,C` | nonzero upper weights | total `kappa_5(S)` |
|---|---|---|---:|
| `000` | `LLL` | `B_P:+1/6, B_R:+1/6` | `1/6` |
| `001` | `LLA` | `B_P:+1/6, B_R:+1/6, C:+1/2` | `2/3` |
| `101` | `ALA` | `B_P:-1/6, A_P:+1/2, B_R:+1/6, C:+1/2` | `5/6` |
| `011` | `LAA` | `B_P:+1/6, B_R:-1/6, A_R:+1/2, C:+1/2` | `5/6` |
| `111` | `AAA` | `B_P:-1/6, B_R:-1/6, A_P:+1/2, A_R:+1/2, C:+1/2` | `1` |

Whenever an `a` edge is actual, its endpoint `d` makes the transition

```text
d:S->L
```

because `q,a,d` is the shifted visible hook.  When an `a` edge is absent,
`a` is not inaccessible: `B_P+a`, `B_R+a`, and `C+a` are rooted.  Its color
is therefore `L`, so every alpha birth is `a:L->A`.

In the strict simple-predecessor sector the factor ladders sharpen (2.1)
to

```text
alpha_P =1-[tau(a)=P],
alpha_R =1-[tau(a)=R],
alpha_PR=1.                                          (4.1)
```

Only `101,011,111` occur there.  Extra arrows entering a projective root
are factor-ladder-inert.  The possible hook-preserving return `d->q` is
also weight-inert: no good base contains `d`, so that arrow is absent from
every actual good-base restriction.  A return or fold which changes the
predecessor singleton of `a` leaves (4.1) and must be assigned by the
actual alpha tests in (2.1), not by translate shorthand.

## 5. Exact relative commutator table

Orient the following rows in the direction in which an activation edge is
born; reversing the contact changes every sign.

| elementary row change | actual weight changes | net | colors |
|---|---|---:|---|
| `000 -> 001` | `C:(3,0)->N_(3,1), +1/2` | `+1/2` | `a:L->A`, `d:S->L` |
| `001 -> 101` | `B_P:N_(2,1)->N_(2,2), -1/3`; born `A_P:N_(3,1), +1/2` | `+1/6` | `a:L->A`, `d:S->L` |
| `001 -> 011` | the symmetric `R` row | `+1/6` | same |
| `101 -> 111` | the symmetric missing `R` side | `+1/6` | same |
| `011 -> 111` | the symmetric missing `P` side | `+1/6` | same |

All other comparable changes are sums of these atoms.  In particular,

```text
000->101 or 011: +2/3,
001->111:        +1/3,
000->111:        +5/6.                               (5.1)
```

The `-1/3` in a side row is load-bearing: the base does not disappear; its
weight changes from `+1/6` to `-1/6` because its available degree changes
from one to two.  The new three-base then contributes `+1/2`.

This table does not assert

```text
partial_root(e_PR)=e_R-e_P.
```

In `001` the common edge exists with both singleton edges absent, and in a
one-sided row only one singleton edge exists.  Section 5 is a relative
weighted-cell table on complete alpha rows, not a product differential on
the actual Hasse edges.

## 6. The smallest row is realized in the hereditary D4 control

The embedded exact AR mesh `D4_star` in
`data/op-invariance/ladder_law_full_verification_v1.json` supplies a genuine
actual-AR control.  Work on its S side, so S-projectives are the original
injectives.  Take

```text
(P,R,q,d)=(5,6,8,0).
```

For `a=9`, one has `tau_S(9)=5=P`; for `a=11`, one has
`tau_S(11)=7`, outside the support.  The two five-supports are

```text
S_9 ={0,5,6,8,9},       alpha=011,
S_11={0,5,6,8,11},      alpha=111.                   (6.1)
```

Their complete good families are, in role notation,

```text
G_011={empty,P,R,PR,Pq,Rq,PRq,Rqa,PRqa},
G_111=G_011 union {Pqa}.                              (6.2)
```

The rolewise relative current is concentrated at exactly two labels:

```text
Pq:  N_(2,1) -> N_(2,2),      -1/3,
Pqa: absent -> N_(3,1),        +1/2.
```

Thus

```text
kappa(S_11)-kappa(S_9)=1-5/6=1/6.                    (6.3)
```

The other arm `a=10`, with `tau_S(10)=6=R`, gives the symmetric `101`
row.  Root transposition exchanges `011` and `101` and preserves their
weight `5/6`; it does not pair either side atom with the `111` row.

This is an audited actual-control observation, not a universal D4
cancellation theorem.  The embedded mesh and all factor-ladder/Horn
verdicts can be regenerated by the existing command

```text
uv run python experiments/op-invariance/ladder_deletability_law.py D4_star
```

and (6.2) is a self-contained nine/ten-base certificate for the two
supports.

## 7. Named boundary packets and exact weights

The contact table should be read together with the following routing audit.

| boundary packet | exact actual-base current relevant here | established disposition |
|---|---|---|
| early spaced root seat | principal boundary `-1/6` | absorbed by the proved spaced-pair/tau-corner exchange in its strict scope |
| late consecutive seat | principal boundary `0` | no scalar commutator; occurrence label retained |
| strict endpoint | unique `N_(2,1)` seat `+1/6`, with companion colors `L->L` and `S->L` | starting cell for root/wall transport |
| projective endpoint root swap | `N_(2,1):+1/6 <-> N_(2,1):+1/6` | restricted good family and full eight-state color table paired; optional return bits remain decorations |
| terminal lollipop | the same strict endpoint chain and `+1/6` seat on both sides | reversal-self-dual for the proved terminal `R=z` row and the conditional terminal `R=b` row |
| primitive `H_sus` | strict principal current `N_(2,1)+N_(3,1)=1/6+1/2=2/3`; boundary from the endpoint seat is `+1/2` | actual primitive birth, still unpaired |
| primitive/fixed `F_sus` sector | use its actual fixed occurrence labels; no independent scalar root-chart identification is asserted here | complete cyclic rise/fall balance already proved, including the projective-injective base wall |
| clean/returned affine single wall | endpoint seat `+1/6 <-> +1/6`; returned cap has weight zero | clean anti-involution or returned capped zipper pairs it |
| affine double wall, projective `Q` | complete eight-cell family has `kappa=1` on each side | paired by the corrected endpoint anti-isomorphism |
| affine double wall, nonprojective `Q` | eight-cell relative current of total `5/6` | open root-birth commutator; exact cells are in `2026-07-14-154058-codex-affine-nonprojective-q-root-birth-relative-table.md` |

For the last row the relative weights are

```text
A:-1/6, Q:-1/6, AQ:+1/6, AU:-1/3, QU:-1/6,
AQU:+1/2, AUZ:+1/2, QUZ:+1/2.                        (7.1)
```

The `AU` jump in (7.1) is the same kind of availability-degree change as
the `-1/3` side term in (1.1).  The affine table is nevertheless a distinct
projective-status toggle and is counterfactual when `Q` is actually
nonprojective; it does not cancel the D4 side atom.

## 8. Reverse/fixed/fold and hook-destroying routing

### 8.1 Reverse and fixed contacts

A reverse edge exits the strict alpha table.  The fixed-member lemma sends
it to the lifted/fixed `F` sector.  At the established actual-AR scope:

```text
ordinary fixed-wall contact: absent by the periodic-feeder theorem;
fixed reverse fold:          balanced double-F repair;
genuine F_sus birth:         balanced cyclically.
```

Thus there is no remaining fixed-sector scalar row to add to Section 5.
This routing uses the established fixed-sector package; it does not claim
a new supportwise kappa bijection for every fixed decoration.

Returns into `P` or `R` are factor-ladder-inert.  The literal reverse
returns `q->P` and `q->R` are impossible: together with the direct root
arrow they make a projective 2-cycle, forcing `q` fixed and contradicting
`tau(d)=q` plus tau-injectivity.  A return entering `q,a,d` before a wall
must be tested by the actual alpha indicators; if it preserves the shifted
hook and the two direct roots, Section 3 still forces zero lower defect.

### 8.2 Hook destruction

Inside the two-root five-support the only possible destroying vertex is
`P` or `R`, so Sections 3.1--3.2 prove that neither

```text
c->a       nor       c->d
```

occurs.  Hook destruction therefore belongs to the one-root/satellite
table.  Its exact finite routing is:

| single-root contact row | route |
|---|---|
| middle feeder `c->a`, residual zero | clean tau-corner, or lifted `T` persistence/marker |
| middle feeder, residual `b` or `z` | replacement hook, lifted-`T` transfer, or the interlocked `R=z` corridor |
| middle feeder, residual `b+z` | strict endpoint seat followed by the affine wall; projective `Q` closes, nonprojective `Q` leaves (7.1) |
| endpoint branch `c->d`, killed | strict endpoint good chain with its unique `N_(2,1)` seat `+1/6` |
| endpoint branch, repaired | `L->A`; its weight is the actual principal row `0,+1/2`, or `+2/3`, not a morphology-only constant |

The lifted-`T` table closes ordinary persistence, hook transfer, and generic
repair, but its translate marker is retained and its feeder row is exactly
the existing `R=z` corridor.  The terminal part of that corridor is paired
by lollipop reversal or projective root swap; a nonprojective continuation
returns to the principal root-seat table.  No actual good-base weight is
assigned merely from the word `T` or `F`; the `N_(e,r)` tests remain
load-bearing.

## 9. Smallest genuinely unpaired actual row

After the routing above, the smallest nonzero weighted row not already
paired by tau-corner transport, fixed-sector rise/fall, projective root
swap, terminal lollipop reversal, or the projective affine cap is

```text
Omega_side=-1/3[Pq]+1/2[Pqa],
kappa(Omega_side)=+1/6,                              (9.1)
```

with `a:L->A` and `d:S->L`.  The hereditary-D4 supports (6.1) prove that
this is an actual-AR row, not merely one of the abstract antimatroids in
the spectrum note.

It is not `H_sus`: the one-sided support has an inherited killed hook face,
whereas `H_sus` is primitive and has boundary `+1/2`.  It is not lifted
`T/F`, a lollipop, or an affine cap, and root transposition carries it to
the symmetric atom with the same sign rather than canceling it.

The smallest next local lemma is therefore a sigma/root-status transport
for (9.1), retaining the external projective value of `tau(a)` and the
opposite-root extension.  Any proof must transport the weight jump at the
same actual base `Pq`; matching only appearing bases misses `-1/3`.

## 10. Scope and adversarial audit

- The actual two-root lower rigidity uses rootedness, the transitive-
  triangle theorem, mesh incidence, the fixed-member lemma, and
  tau-injectivity.  It is not inferred from the abstract antimatroid
  enumeration.
- The D4 calculation is a mandatory real-AR control observation with an
  explicit feasible-family certificate.  It is not a claim that all such
  atoms fail to cancel globally in D4; hereditary OP is already known.
- The actual Hasse activation edges are never treated as a product
  subcomplex.  The side row contains a base-weight change and a born base.
- Fixed and affine status statements are read through the later periodic-
  feeder and root-birth scope corrections.  In particular the
  nonprojective affine `G^+` family is counterfactual, not transported
  through a wall.
- The endpoint support-Cech incidence and the weighted claimant-Cech
  complex remain different complexes.  This note does not construct the
  global chain map between them.
- Cardinality five enters every numerical weight and the fact that the two
  roots exhaust the two vertices outside the shifted hook.  No all-corank
  mechanism or full-OP escalation is obtained.

## Proposed ledger changes

- Add the actual-AR two-root lower-rigidity theorem: the q-free family is
  forced to `empty,P,R,PR`, so `delta_contact=0`, and root-to-middle/
  endpoint hook-destroying contacts are impossible in that support.
- Add the complete alpha relative table, especially the side atom
  `-1/3+1/2=+1/6`, with its `L->A` and `S->L` colors and the warning that it
  is not an actual-Hasse product face.
- Record the hereditary-D4 `011,101,111` control as an actual realization
  of the side atom, while keeping it as control evidence rather than a
  universal cancellation claim.
- Replace the undifferentiated contact list by the routing table in
  Sections 7--8.  Name (9.1) as the smallest actual-AR unpaired weighted
  contact row, ahead of the primitive `H_sus` `+1/2` and affine
  nonprojective-root `+5/6` rows.
- Keep the sigma partner of (9.1), the endpoint-support-to-seat chain map,
  affine nonprojective-root toggle, global occurrence-to-support assembly,
  and universal corank five open.
