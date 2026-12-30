Date: 2026-07-14T14:01:15+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry; boundary-moment current

# Correction: the destroyed-face simplex is not yet a coefficient-current allocation

## 1. Audit verdict

The induced-arrow theorem, the exact three-rooted-face count, and the
root-seat geometry in
`2026-07-14-135123-codex-paired-zipper-safety-and-root-seat-reduction.md`
survive.  Its Section 5 makes a substantive bookkeeping overclaim.

The symbols

```text
E_wd, E_wb, E_db, C_wdb
```

introduced there are cells of a newly defined free provenance simplex.  They
are not the pair and triple cells of the already established corank-five
hook current, and no map from them to the rational boundary-corner current
was constructed.  Consequently

```text
F_w+F_d+F_b-E_wd-E_wb-E_db+C_wdb = 3-3+1 = 1
```

is a valid augmented-simplex identity, but it does not prove that the actual
coefficient/current supplies the missing signed weight `-2`.  The claims that
the local signed multiplicity is closed and that the simplex can be collapsed
to a transported free `+1` current unit are withdrawn.

This correction does not undo the three actual killed faces or the full-set
unit.  It restores the exact distinction between them.

## 2. The established coefficient cells

For a rooted five-set `D`, let `m(D)` be the number of hooks visible in the
full induced support.  The proved coefficient identity in
`2026-07-14-104641-codex-five-hook-overlap-and-second-current-gate.md` is

```text
K_5 = W_1-W_2+W_3+H_0,
W_j = sum_D binom(m(D),j),
```

where `H_0` counts hookless killed rooted five-sets.  Thus the genuine
negative pair cells and positive triple cells are intersections of hooks
which remain visible in the same five-set.

For the strict endpoint packet in the audited note, and likewise for the
strict `R=b+z` core, one has

```text
m(D)=0,
W_1(D)=W_2(D)=W_3(D)=0,
H_0(D)=1.
```

The hooks `F_w,F_d,F_b` are instead hooks on three different four-faces
`D-w,D-d,D-b`; none is visible in `D`.  Their pairwise co-occurrence as
destroyed-face labels therefore does not contribute to `W_2(D)`, and their
triple co-occurrence does not contribute to `W_3(D)`.  This is exactly the
warning already recorded for the double-middle packet in
`2026-07-14-121221-codex-double-middle-contact-core-and-lifted-t-boundary.md`.

There is a second, independent inclusion-exclusion in the nonwall hook
extension formula: the term

```text
-binom(|R_h|,2)
```

removes double counting of a rooted support having two direct projective
roots.  It is not a hook-overlap edge and is not one of the destroyed-face
cells above.  Equal signs do not identify the three constructions.

## 3. What the formal simplex does and does not prove

Let `L={w,d,b}` and freely generate a group on nonempty subsets of `L`.
Then

```text
J(L)=sum_(empty != I subset L)(-1)^(|I|+1)[I]
```

has augmentation one.  This is ordinary inclusion-exclusion for the union
of three labels.  It remains true for any nonempty finite label set, without
using an AR mesh, a factor ladder, a rooted coefficient, or reversal.

Accordingly the construction is available as an auxiliary provenance
resolution.  To become an occurrence-current allocation it still needs a
chain map with all of the following properties:

1. each face generator maps to the actual inherited face-current term with
   its distinguished dying start, feeder, and removable-basis label;
2. each formal pair and corner maps to an already defined boundary or corner
   cell with the required coefficient; and
3. the map is compatible with sigma transport, root access, collisions,
   repairs, and loss or birth of the last killed face.

No such map appears in the audited note.  In particular, the rationally
weighted corner-to-occurrence allocation demanded in Section 5 of
`2026-07-14-105754-codex-spectator-subtracted-corner-curvature.md` is not
obtained merely by adjoining the nerve of the destroyed-face labels.

Thus `3-3+1=1` normalizes the three labels inside the new provenance group,
but does not close a ledger-level signed multiplicity.  The earlier raw
`+3` versus full-set `H_0=+1` current interface remains open.

## 4. Projective root swap: valid support geometry

The projective-`q` root swap in Section 7.1 of the audited note is valid at
the stated support level, independently of the invalid simplex promotion.

Start with

```text
D={p,a,w,d,b},
p,b->a->w,d->b,
tau(b)=a, tau(w)=p,
q=tau(d) outside D,
```

and assume `q` projective.  Mesh rotation of `a->d` gives `q->a`.  Hence

```text
D'=(D-{p}) union {q},
(p',a',w',d',b')=(q,a,d,w,b)
```

has the same endpoint skeleton, with

```text
tau(b')=a',       tau(w')=p',
q'=tau(d')=tau(w)=p outside D'.
```

If `t=tau(a)` is `w`, then it is the new `d'`; if it is `d`, then it is the
new `w'`.  Thus the two one-arm residual labels `R=z` and `R=b` are
exchanged.  Repeating the construction replaces `q` by `p` and recovers the
original support.

This proves an involution on the marked supports.  It also bijects their
three actual killed-face labels.  It does not identify any established
pair/corner current cell, and optional inert returns into `p` and into `q`
need not be the same arrow bit.  Consequently it remains a support-level
root swap, not a complete induced-contact or Q/S current bijection.  The
same correction applies to the terminal reversal statement: its role map
permutes the three faces, but the claimed transport of the newly invented
pair/corner cells has no coefficient-current content yet.

## 5. Nonprojective root seat: the extension formula survives with its exact scope

For the shifted hook

```text
h^+=(q,a,d),       q->a->d,       tau(d)=q,
```

the substitution made in Section 7.2 is exact.  If `q` is nonprojective,
the formula from
`2026-07-14-104651-codex-degree-two-occurrence-cube-and-fixed-strip-residue.md`
counts rooted five-sets in which this fixed hook remains visible:

```text
Ext_2(h^+)
 = sum_(r in R_h)|A_r|-binom(|R_h|,2)
   + #{(r,s): r in (P cap V_h)-R_h,
               s in (V_h-P) cap N^-(q), r->s}.
```

The two root-access alternatives are genuinely exhaustive: with only two
outside vertices, a root reaches the hook source either directly or through
one nonprojective intermediate.  The worked satellite `b` also has the
claimed disposition.  Without `r->b`, the replacement hook `(a,d,b)`
survives; with `r->b`, every nonprojective factor word reaches the projective
`r`, so that marked death repairs.

The formula does not count supports in which an outside contact destroys
`h^+`; those use the separately proved middle/endpoint contact table and,
when no rooted killed face survives, the primitive-birth table.  It also
does not assign Q/S signs to the direct-root, two-step, or repair fibres.
Most importantly, its binomial subtraction is rooting-witness
inclusion-exclusion, not the negative edge of the formal destroyed-face
simplex.  The root-seat formula therefore remains a correct finite
reduction, while the signed wall-fibre problem remains open exactly as
before.

## 6. Consequence for the strict `R=b+z` packet

The same correction applies verbatim to Section 9 of the audited note.  Its
three rooted killed faces and its full hookless `H_0` unit are genuine, but
their label nerve does not prove a local `-2` current contribution.  The
independent structural results survive:

```text
E'_X=0,
q_0=tau(Y) is the unique U-arm,
[X]=[q_0]+[E_B]+[E_Z],
```

together with the corrected carrier statuses and the affine-D5 wall
dichotomy.  What is not changed is the occurrence-to-rooted-set allocation
of those carriers.  In particular, the `R=b+z` issue still includes the
local face/current interface; it has not been reduced solely to transport
of one canonically collapsed `+1` unit.

## 7. Corrected closed/open boundary

The safe status of the audited note is

```text
CLOSED:
  strict internal induced-arrow/nonarrow table;
  exactly three rooted killed faces and one full H_0 unit;
  projective-q marked-support swap R=z <-> R=b;
  exact nonprojective visible-hook extension formula;
  finite direct-root/two-step/contact morphology;
  independent forced q_0/carrier/affine-D5 structure.

FORMAL ONLY:
  augmentation of the freely generated destroyed-face simplex.

OPEN:
  a chain map from destroyed-face provenance to the actual corner/current;
  the local signed -2 allocation and last-face/first-face transitions;
  Q/S wall-fibre transport and occurrence-to-rooted-five-set assembly.
```

## Proposed ledger changes

- Do not consolidate the destroyed-face simplex as a proved signed-current
  or coefficient allocation.  At most record its augmentation as a formal
  provenance identity.
- Retain the strict induced-completion theorem, exact three-face theorem,
  projective-`q` support involution, and nonprojective hook-extension formula
  with the scopes stated above.
- Keep the paired-zipper signed-multiplicity clause, the destroyed-face to
  `H_0` current interface, and the wall-fibre Q/S transport open.
- Apply the same correction to the `R=b+z` claim: its forced arm and
  affine-D5 reductions survive, but its local `-2` signed allocation does
  not follow from `3-3+1` alone.
