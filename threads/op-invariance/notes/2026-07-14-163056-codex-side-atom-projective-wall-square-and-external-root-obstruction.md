Date: 2026-07-14T16:30:56+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry

# The side atom closes on a matched projective wall, leaving an external-root wall atom

## 1. Outcome

The fifth-wave side atom has an actual weighted partner in the strict
matched-root wall row.  It is not another side atom and it is not supplied
by the lower two-root nerve.  It is the actual projective-wall base

```text
Z={q,a} in N_(2,2),       weight -1/6.                 (1.1)
```

At the wall, the four actual bases

```text
q, Pq, qa, Pqa                                             (1.2)
```

form a Boolean Hasse square.  Off the wall, when `q` is nonprojective and
`tau(a)=P`, only `Pq` remains among (1.2).  The complete relative curvature
of this actual square is

```text
q:       0,
qa:     -1/6,
Pq:     -1/3       (N_(2,1) -> N_(2,2)),
Pqa:    +1/2       (born N_(3,1)),
total:   0.                                               (1.3)
```

Thus, with all labels retained,

```text
Xi_wall + Omega_side
 =-1/6[qa]-1/3[Pq]+1/2[Pqa]=0.                          (1.4)
```

The opposite root `R` is load-bearing: it is the persistent available
spectator which makes both `qa` and the wall copy of `Pq` degree two and
makes `Pqa` degree one.  The colors are exactly the fifth-wave colors

```text
a:L->A,       d:S->L,       R:A->A.                    (1.5)
```

This gives a genuine relative two-chain completion of the reduced-basis
transgression from
`2026-07-14-160904-codex-endpoint-reduced-basis-cech-transgression.md`
whenever the sigma/reversal orbit reaches the matched projective wall
without another contact.

There is also a sharp limitation.  If `tau(a)` is an exterior third root,
the nonwall row is `111`; the edge `Pq->Pqa` already exists on both sides,
so `Omega_side` is absent and (1.1) remains by itself.  The three-root
choice triangle only rephrases this residue.  Its lower nerve and common
upper intersection are constant, and the two one-sided activations have
the same sign under root swap.  The surviving cell is

```text
Xi_ext(J,a)=-1/6[qa; J],       tau(a) notin J.          (1.6)
```

It is an actual hereditary-`D4` row and is not primitive `H_sus`.  Hence
the local side atom is closed on matched walls, but a general sigma proof
still needs to pair the exterior-translate wall atoms and to handle rail
endpoints which do not reach the strict wall in phase.

## 2. The strict matched-root wall family

Use the role set

```text
S={P,R,q,a,d},       P,R->q->a->d,
tau(a)=P,            tau(d)=q.                         (2.1)
```

Assume the displayed arrows are induced, there are no additional contacts
entering `q,a,d`, and no good base contains `d`.  Compare the following two
factor restrictions, identified by a decorated role map.

```text
wall W:
  P,R,q are projective;

nonwall N_P:
  P,R are the only projectives and q is nonprojective. (2.2)
```

The translate/root label `tau(a)=P` is the matched-rail condition.  Returns
into a projective may be retained as inert decorations; returns entering
`q,a,d` are outside the present statement.

The strict factor-ladder test gives the complete wall family

```text
G_W={empty,
     P,R,q,
     PR,Pq,Rq,qa,
     PRq,Pqa,Rqa,
     PRqa}.                                            (2.3)
```

Indeed, at the wall the ladder from `a` in `qa` reaches the projective `q`
at its first layer.  The relation `tau(a)=P` therefore does not kill
`Pqa`: the ladder has already hit `q`.  The endpoint `d` remains absent
because its first two layers are `d,a,0`, using `tau(d)=q`.

Off the wall, `q` and `qa` are unrooted.  The base `Pqa` is rooted, but its
ladder is

```text
a,q,0
```

because the unique internal predecessor `P` of `q` is canceled by
`tau(a)=P`.  The opposite root repairs the union: in `PRqa` the next layer
is `R`.  Hence

```text
G_(N_P)={empty,
         P,R,PR,
         Pq,Rq,PRq,
         Rqa,PRqa}.                                    (2.4)
```

This is the actual one-sided row `011`; exchanging `P,R` gives `101`.
The family calculation uses the projective hit in the factor ladder, not
rootedness alone.

## 3. Exact weighted square attachment

Inside (2.3), the interval on the coordinates `P,a` over the projective
base `q` is the actual square

```text
            Pqa
           /   \
         Pq     qa
           \   /
             q.                                      (3.1)
```

The opposite root `R` is available at all four relevant positions, and
`d` is the hook endpoint.  The nonzero localized weights in the two
families are compared in the following table; an absent base has weight
zero.

| square cell | wall weight | nonwall weight | wall minus nonwall |
|---|---:|---:|---:|
| `q` | `0` (three available extensions) | absent | `0` |
| `qa` | `-1/6` (`P,R` available) | absent | `-1/6` |
| `Pq` | `-1/6` (`R,a` available) | `+1/6` (`R` available) | `-1/3` |
| `Pqa` | `+1/2` (`R` available) | absent | `+1/2` |

This proves (1.3)--(1.4).  At the nonwall source `Pq`, the hook
`(P,q,a)` makes `a` an `L` spectator and `d` is still `S`.  At the wall,
the actual edge

```text
Pq -> Pqa
```

has the transitions

```text
a:L->A,       d:S->L,       R:A->A.                   (3.2)
```

The other vertical edge `q->qa` has the same `d:S->L` transition, while
`P,R` are the two available root coordinates at `qa`.  Thus the square
retains the root, opposite-root, endpoint, and color decorations; (1.4) is
not a scalar coincidence.

With the usual cubical orientation, (3.1) is an actual two-chain with

```text
partial(square)
 =[Pq->Pqa]-[q->qa]+[q->Pq]-[qa->Pqa].                (3.3)
```

The contact commutator of the reduced-basis transgression is the first
edge of (3.3), with its base-degree change.  Applying the localized
curvature/corner valuation to the complete relative attachment gives
exactly (1.4).  This is stronger than freely adjoining a formal face, but
it is still wall-local: a global sigma chain map needs the decorated role
map carrying (3.1) to the contact boundary.

The opposite-root square above `B=Pq` gives the same audit from the other
side.  Before contact the actual principal interval is the chain

```text
Pq -> PRq -> PRqa;
```

after contact it is completed by `Pqa` to a square.  Its relative ordinary
Euler characteristic is

```text
+1 vertex -2 edges +1 square=0,                       (3.4)
```

but its curvature change is `Omega_side=+1/6`.  Thus the Boolean square by
itself does not cancel the weighted atom; the projective-wall cell `qa` in
(3.1) is essential.

## 4. Exact hereditary-D4 certificate

Use the embedded `D4_star` mesh in
`data/op-invariance/ladder_law_full_verification_v1.json`.  On the Q side
take

```text
(P,R,q,a,d)=(1,2,0,9,8).                              (4.1)
```

Here `0,1,2` are projective, `tau_Q(9)=1`, and `tau_Q(8)=0`.  The induced
family is exactly (2.3):

```text
empty;
P,R,q;
PR,Pq,Rq,qa;
PRq,Pqa,Rqa;
PRqa.                                                 (4.2)
```

On the S side take

```text
(P,R,q,a,d)=(5,6,8,9,0).                              (4.3)
```

Now `5,6` are projective, `8` is nonprojective,
`tau_S(9)=5`, and `tau_S(0)=8`.  Its family is exactly (2.4):

```text
empty; P,R; PR; Pq,Rq; PRq; Rqa; PRqa.                (4.4)
```

The two sigma rails are visible in the original Q mesh as

```text
1->0->9->8->5,
2->0->10->8->6,                                      (4.5)
```

with the second rail providing the opposite-root extension.  Reversal
gives (4.3).  Comparing (4.2) and (4.4) rolewise, every nonzero weight
agrees except

```text
qa:   -1/6,
Pq:   -1/3 relative change,
Pqa:  +1/2,
```

which is (1.4).  The existing exact command

```text
uv run python experiments/op-invariance/ladder_deletability_law.py D4_star
```

rechecks all factor-ladder verdicts.

This also corrects a tempting but false reading of the control.  On the Q
side, replacing `a=9` by `a=11` does **not** produce another `+1/6` side
atom.  The role family (4.2) is unchanged and has curvature `5/6` in both
cases because `q=0` is projective.  The Q contribution is the wall square,
not a reflected copy of `Omega_side`.

## 5. Exterior translate and the root-choice audit

Now retain the two nonwall roots `P,R`, but assume

```text
tau(a)=T,       T notin {P,R}.                        (5.1)
```

In the strict simple-predecessor sector both singleton activation edges
are good.  The nonwall family is

```text
G_(N_full)={empty,
            P,R,PR,
            Pq,Rq,PRq,
            Pqa,Rqa,PRqa}.                            (5.2)
```

The wall family remains (2.3).  All weighted cells in (2.3) and (5.2)
agree except

```text
q:   weight 0,
qa:  weight -1/6.                                    (5.3)
```

Therefore

```text
kappa(G_W)-kappa(G_(N_full))=-1/6[qa].                (5.4)
```

There is no side atom: `Pq->Pqa` exists on both sides and `Pq` has degree
two on both sides.

This is already actual in hereditary `D4`.  Fix

```text
q=8, d=0, a=11,       tau_S(a)=7,
roots={5,6,7}.                                         (5.5)
```

The root pair `{5,6}` gives (5.2) and curvature `1`.  The pairs `{5,7}`
and `{6,7}` contain the translate root and give the two one-sided families
of curvature `5/6`.  Thus the three root-choice faces have values

```text
1, 5/6, 5/6.                                         (5.6)
```

The augmented lower-root current is `-1/6` on every face, and the common
upper intersection `PRq->PRqa` has weight `1/2` on every face.  Neither
changes across the root swap.  Moreover the two one-sided-to-full
attachments are both `+Omega_side`; root transposition exchanges them with
the same sign.  A formally oriented root triangle can of course write
`+1/6-1/6+0=0`, but that sign is not the augmentation of the three distinct
five-support occurrences and is not furnished by the literal-chart Cech
theorem.  The latter resolves duplicate charts of one actual cell; it does
not identify different root-choice supports.

More generally, suppose `m` direct projective roots feed `q` and the
outgoing arm `a_t` has translate root `t`.  Among the two-root choices
`J`, the matched wall law (1.4) closes exactly the `m-1` choices containing
`t`.  The choices avoiding `t` leave

```text
binom(m-1,2)
```

copies of (1.6).  This multiplicity is an exact root-choice count, not a
claim that every such abstract star is an actual AR realization.

## 6. Sigma scope and the new exact obstruction

The strict matched law applies to a paired sigma/reversal strip only while
all of the following remain true:

```text
- the two root rails and the hook rail arrive at the wall in phase;
- the wall marker changes q from nonprojective to projective;
- tau(a) is the selected root P;
- R remains a distinct available opposite root;
- d stays out of every good base;
- no fold, collision, or non-inert return changes the four square bases;
- the role map preserves the colors in (3.2).           (6.1)
```

Under (6.1), the actual square (3.1) is the sigma/root-status partner of
the reduced-basis side commutator.  If a rail ends asynchronously, the
existing endpoint routing may enter a root swap, lollipop, lifted fixed
packet, primitive suspended packet, or affine wall, but none of those
routes is forced merely by the square.

The exterior-translate support (5.2) has an inherited shifted hook face,
and the surviving cell (1.6) is a good two-base at a projective wall.
It is therefore not a primitive `H_sus` birth.  The actual `D4` instance
shows that a clean exterior row can occur without entering `H_sus` at that
contact.  The next local occurrence problem is consequently the sigma
orbit of

```text
Xi_ext(J,a)=-1/6[qa; J, tau(a) notin J],              (6.2)
```

together with genuinely asynchronous endpoints.  Treating a root-choice
triangle as a Cech simplex would hide rather than solve this obstruction.

## 7. Strength and adversarial audit

- Every generator in (1.2) and (3.1) is an actual good base and actual
  Hasse edge.  No formal wall generator is adjoined.
- The proof uses the factor-ladder projective hit.  The wall family cannot
  be inferred merely by declaring every rooted subset good.
- The `-1/3` change at `Pq` is retained; matching only appearing bases would
  miss it and give the wrong current.
- The square's ordinary Euler attachment has value zero, but its localized
  curvature is not Euler.  Equation (1.4) uses the actual `qa` weight and
  does not claim that an unweighted cubical boundary proves OP.
- The D4 Q role has projective `q=0`; it is a wall partner, not a second
  nonprojective two-root atom.
- Root-choice faces are distinct five-support occurrences.  The literal
  chart-Cech theorem does not give them alternating support signs.
- The matched-wall theorem is conditional on the strict role map (6.1).
  It does not close exterior roots, asynchronous rails, the global
  occurrence-to-support assembly, or universal corank five.

## Proposed ledger changes

- Record the strict matched-root wall identity
  `-1/6[qa]+Omega_side=0`, realized by the actual Boolean square
  `q-Pq-Pqa-qa-q` with the opposite root and both endpoint colors retained.
- Refine the side-atom gate: matched projective walls are closed, while an
  exterior translate leaves the actual wall atom
  `-1/6[qa; tau(a) notin J]` and asynchronous sigma endpoints remain open.
- Record the hereditary-D4 root-choice certificate `1,5/6,5/6` and the
  warning that its formal triangle orientation is not a support-Cech
  differential.
- Do not route the exterior-root atom automatically to primitive `H_sus`;
  the D4 row is inherited and supplies a clean counterexample to that
  local routing claim.
