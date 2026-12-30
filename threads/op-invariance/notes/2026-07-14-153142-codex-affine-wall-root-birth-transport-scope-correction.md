Date: 2026-07-14T15:31:42+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry

# Scope correction: affine arrow transport does not transport root birth

## 1. Correction to the W0/W2 statement

Section 6 of
`2026-07-14-152734-codex-affine-return-cap-and-double-wall-cech-current.md`
correctly identifies the role substitution

```text
(B,Z,U,Y,Q) -> (s_b,s_z,z,x,u)                       (1.1)
```

with two inverse translations on the W2 arrow template.  It overstates the
consequence by saying that this carries actual good bases and localized-
curvature cells from `R0` to `R2`.

The exact correction is:

```text
tau^(-2)=sigma^(-4) transports the induced arrow template and the
clean/return cap labels;

it does not transport the terminal feasible family or kappa current
through the injective wall.                            (1.2)
```

There are two complementary reasons.

1. In an actual W0 double wall, `B` and `Z` are injective.  Their inverse
   translates do not exist, so (1.1) is not an actual `tau^(-2)` map inside
   that packet.
2. In an actual W2 packet, the inverse translates do exist, but `B,Z` are
   noninjective.  The other three vertices `U,Y,Q` are also noninjective
   because they lie in the image of `tau`.  Therefore the earlier role set

   ```text
   {B,Z,U,Y,Q}                                        (1.3)
   ```

   contains no S-projective root.  Its induced S-good family contains only
   `empty`; it is not the W0 family

   ```text
   empty; B,Z; BZ,BU,ZU; BUZ,BUQ,ZUQ; BUZQ.           (1.4)
   ```

The family (1.4) is born only when the two inverse-tau strands hit the
injective leaves `s_b,s_z` in `R2`.  Root birth is precisely the datum which
an arrow-only sigma shift does not carry.

Consequently the assertions in the 15:27 note that the complete chart
cover, lower Cech differential, principal `7/6`, or every Hasse
availability is transported from W0 to W2 as an actual current are
withdrawn.  Read its Section 6 only as an exact transport of role-labelled
arrows and exterior cap bits, followed by an independently checked terminal
factor-ladder table.

## 2. What survives unchanged

The following results of the 15:27 note survive.

- The clean `B`-leaf arrow/contact map is the displayed anti-involution on
  all eleven induced arrows and the five displayed translate relations.
- The returned `Z`-leaf six-arrow map is a sigma-reversing capped zipper,
  and no cap-free seven-vertex role anti-isomorphism can extend it.
- At either actual terminal double wall, W0 or W2, the terminal overlap has
  the exact family (1.4) after the established role substitution.
- On that terminal family, the two principal charts have weights `5/6`,
  their intersection has weight `1/2`, and the complementary lower root
  Cech current `{B},{Z},{BZ}` (or its W2 substitution) has weight `-1/6`.
- The endpoint augmented identity

  ```text
  one Q seat = two terminal S seats + lower root Cech current
  ```

  is exact at each terminal pattern.  Every overlap cell still has the
  once-only owner listed in the 15:27 note.
- The exterior return arrow is carried on the W2 arrow template as
  `Z->X` to `s_z->t_z`.  It is absent from the overlap support at both
  ends and therefore does not change the terminal overlap table.

Thus the compound lower split gate is closed, and the returned cap has no
extra scalar defect.  What remains open is stronger than “transport the
principal `7/6`”: one must allocate the birth of the two S-projective roots
and attach the newly born principal charts to the global root-pair current.

## 3. Scope of the clean anti-involution

There is one parallel boundary-status qualification.  The permutation

```text
phi_B=(A B)(X Y)(Z Q), phi_B(U)=U
```

is an anti-involution of the complete induced arrow set (2.1) in the 15:27
note and of its displayed internal translate relations.  It also matches
the distinguished wall `B` injective with `A` projective and transports the
clean seat.

It does not, by itself, transport arbitrary exterior translates or a
simultaneous second wall label.  In particular, if `Z` is also injective,
one may not infer from `phi_B(Z)=Q` that `Q` is projective.  The second
injective label belongs to the double-wall Cech packet, not to the clean
single-wall anti-involution.  Therefore “full-contact” in the 15:27 note
means full induced arrows plus the displayed translate data and the
distinguished `B/A` wall, not the full ambient decorated AR neighborhood.

## 4. Exact remaining affine gate

After this correction the affine current boundary is

```text
CLOSED:
  clean induced-contact anti-involution at one distinguished wall;
  returned capped sigma zipper and its no-go theorem;
  exact terminal lower root Cech split current at W0 and W2;
  once-only terminal overlap cell allocation;
  arrow-template transport of the return cap.

OPEN:
  injective-root birth under sigma;
  ownership/cancellation of the newly born principal union 7/6;
  simultaneous-wall ambient decoration outside the induced contact;
  global occurrence-to-set assembly.
```

This is also why the hereditary-D4 failure of scalar local-weight pairing
remains controlling: terminal scalar arithmetic alone does not transport
the root labels which create the feasible family.

## Proposed ledger changes

- Consolidate the 15:27 affine result only through this correction.
- Record `tau^(-2)=sigma^(-4)` as arrow-template and return-cap transport,
  not as good-base or `kappa_5` transport across an injective wall.
- Keep the exact lower compound Cech split as closed at each terminal W0/W2
  pattern, while naming injective-root birth and the principal `7/6`
  ownership as the remaining affine current gate.
- Scope the clean anti-involution to induced arrows, displayed translates,
  and the distinguished wall; do not infer simultaneous-wall or exterior
  status transport.
