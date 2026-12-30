Date: 2026-07-14T15:25:39+09:00
Agent: codex
Type: proof
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: boundary-moment current; factor-tau ladder death geometry

# Addendum: the strict root-pair Cech packet travels through the occurrence cube

## 1. Scope refinement

The augmented Cech theorem in
`2026-07-14-152050-codex-two-direct-root-augmented-cech-and-contact-defect.md`
resolves the two-root multiplicity at one support.  In its strict
simple-predecessor row, the existing degree-two occurrence cube proves more
than the limitation paragraph there records: the whole root-pair Cech packet
is transportable through the raw contact-free occurrence stream.

This does not close the contact boundary or global Q/S assembly.  It closes
the strict interior transport.

## 2. The alpha rows become shift-invariant occurrence labels

Keep the notation

```text
S={P,R,q,a,d},       P,R->q->a->d,       tau(d)=q.
```

Assume throughout the simultaneous mesh-shift segment that the induced
predecessor data remain strict and simple, so the actual factor ladders read

```text
theta_(Pqa)(q)=P,
theta_(Rqa)(q)=R,
theta_(PRqa)(q)=P+R.                                 (2.1)
```

Then the actual good-base indicators of the preceding note reduce to

```text
alpha_P =1-[tau(a)=P],
alpha_R =1-[tau(a)=R],
alpha_PR=1.                                           (2.2)
```

Thus only the rows

```text
011, 101, 111                                         (2.3)
```

occur in this strict sector.  Under simultaneous mesh rotation of all role
occurrences, each equality in (2.2) is preserved until a wall, fold,
collision, or predecessor-changing contact is reached.  Therefore the
indicator of each row in (2.3) is an allowed further occurrence predicate
in Section 3.1 of
`2026-07-14-104651-codex-degree-two-occurrence-cube-and-fixed-strip-residue.md`.

The same statement remains true in the presence of a return entering `P`
or `R`: such a return is inert for the factor words and can be carried as an
additional shift-invariant decoration.  A return entering `q,a,d` is not
covered by this sentence.

## 3. Commutation with the augmented Cech differential

The simultaneous shift carries the two labelled root charts, their literal
intersection, and the lower root simplex rolewise:

```text
I_P -> I'_P,       I_R -> I'_R,       I_PR -> I'_PR,
{P},{R},{P,R} -> {P'},{R'},{P',R'}.                  (3.1)
```

Because the shift preserves identical actual-base copies and the row label,
it commutes with both differentials

```text
C(I_PR) -> C(I_P)+C(I_R),
Q[{P,R}] -> Q[{P}]+Q[{R}] -> Q[E].                   (3.2)
```

Consequently the cube Stokes law may be applied separately to each strict
alpha row and then passed through the alternating Cech current

```text
(K_P-E)+(K_R-E)-(K_PR-E).                            (3.3)
```

This proves conservation of the fully labelled strict two-direct-root
packet through the raw cube interior.  No root is selected, and the common
three-base and lower root nerve are transported exactly once.

## 4. Why this does not erase the activation-face obstruction

There are two different complexes.

1. The **occurrence Cech complex** (3.2) resolves duplicate root charts.  It
   commutes with the simultaneous mesh shift in the strict sector, as just
   proved.
2. A proposed **root-by-Hasse-activation product complex** would use the
   actual edges `Jq->Jqa`.  In the strict one-sided rows `011,101`, the pair
   edge exists but one singleton face edge does not.  Hence these actual
   Hasse edges are still not face-closed and do not by themselves form a
   product differential.

The cube needs only the shift-invariant row predicate, so the second failure
does not obstruct strict occurrence transport.  It becomes load-bearing at
an activation/repair boundary, where a missing side edge is born or dies and
its colored relative cell must be allocated.

## 5. Exact remaining boundary

The strict proof stops precisely when one of the following happens.

```text
- an added predecessor such as a->q changes (2.1);
- a fixed/fold/collision changes a root chart;
- a non-inert return enters q,a,d before a projective hit;
- a middle-feeder c->a or endpoint branch c->d creates lower or
  d-containing good bases;
- a root/wall endpoint changes the direct-root chart interpretation.
```

At such a point the actual alpha indicators need not equal (2.2), and the
contact defect `delta_contact` from the preceding note can be nonzero.  The
ordinary fixed-bounce subcase has empty actual-AR support, but the other
listed boundaries remain.  Their colored relative cells, the corresponding
dual endpoint charts, and occurrence-to-set assembly are not supplied by
the raw cube law.

In particular the strict transport is an occurrence-labelled result, not a
scalar support-value pairing.  Collapsing the root/chart labels before
applying sigma would discard the very Cech data used in (3.2).

## Proposed ledger changes

- Strengthen the two-root Cech result by recording that in the strict
  simple-predecessor sector the alpha rows reduce to the shift-invariant
  labels (2.2), so the degree-two cube transports the full augmented Cech
  packet through the raw interior.
- Remove the strict contact-free root-pair stream from the open overlap
  gate.  Retain only predecessor-changing/wall/fold/non-inert-return and
  hook-destroying contact defects, colored activation boundary cells, dual
  endpoint identification, and global occurrence-to-set assembly.
- Keep the warning that the actual Hasse activation edges are not a product
  subcomplex in one-sided rows; this is compatible with, and distinct from,
  strict occurrence-cube transport.
