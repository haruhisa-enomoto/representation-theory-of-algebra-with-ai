Date: 2026-07-14T11:51:17+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry; fixed-bounce current

# CBHR correction: nonsectional bypasses remain live in cyclic AR components

## 1. Exact correction

Several corank-five arguments reversed the direction of the CBHR bypass
theorem.  For a representation-finite algebra, Proposition 2 and its
application in Crawley--Boevey--Happel--Ringel exclude an arrow with a
**sectional** bypass.  They do not exclude a bypass which is explicitly
nonsectional.  The stronger conclusion that every bypass is sectional needs
the no-cyclic-path hypothesis of Proposition 1; it is available for
representation-directed components, not for a general representation-finite
AR component with oriented cycles.

The exact checked source is

```text
references/derived/text/
  crawleyboevey-happel-ringel-bypass-of-an-arrow-is-sectional.txt
```

at extracted pages 1--3: Proposition 1 assumes `(NC)`, while Proposition 2
excludes sectional bypasses under the bounded subadditive length function.
The existing source audit
`2026-07-12-1608-claude-cbhr-triangle-vanishing-simplification.md`
states this distinction correctly.

The no-transitive-triangle consequence remains valid.  A length-two bypass
of an arrow is automatically sectional in an AR quiver: if its first vertex
were the translate of its last vertex, mesh incidence would produce a loop.
Thus every use of a literal transitive triangle remains available.  What is
withdrawn below is precisely the use of a longer path whose failure of
sectionality was itself displayed.

## 2. An internal campaign control already detects the error

The genuine long lollipop has

```text
a->u->b->a,
b->x->u,
u->z->x,

tau u=b.
```

The direct arrow `b->x` has the alternate path

```text
b->a->u->z->x,
```

which is nonsectional at `b->a->u` because `tau u=b`.  This is an actual AR
mesh in the established lollipop control.  It is therefore a concrete
warning inside the campaign that a nonsectional bypass cannot be discarded
by CBHR.

## 3. Retraction of the fixed-token disjointness

For a fixed-bounce core

```text
C={P,a,c,v},
P->a, a<->c<->v, tau v=a, tau c=c,
```

a safe nonprojective fifth vertex can in principle carry both root arrows

```text
P->z,       v->z.                                      (3.1)
```

The attempted exclusion used the alternate path

```text
P->a->c->v->z,
```

and explicitly observed that it is nonsectional at `a->c->v`.  This is not
a CBHR contradiction.  Consequently the sets called `E_Q(C)` and `V_Q(C)`
in
`2026-07-14-111217-codex-fixed-f-token-partition-and-crossrail-residue.md`
are not proved disjoint.  The exact surviving statement is only the union

```text
A_Q(C)=M_Q(C) disjoint-union
       ((E_Q(C) union V_Q(C))-M_Q(C)),                 (3.2)
```

with marker priority.  On the nonmarker part the count is

```text
|E_Q|+|V_Q|-|E_Q cap V_Q|,                            (3.3)
```

and the intersection is a new two-arrow root-provenance state.  The dual
statement has the same correction.

The mutually exclusive repair contacts `z->c` and `z->v` remain proved:
their coexistence gives the literal transitive triangle
`a->c->z` with chord `a->z`.

## 4. Consequences for the second-wave notes

The following portions remain valid.

- Mesh rotation forces the interlocked two-arrow strips in
  `2026-07-14-112908-codex-fixed-f-interlocked-strip-interior-bijection.md`
  and
  `2026-07-14-114619-codex-one-hook-two-arrow-residual-reduction.md`.
  They are partial bijections on decorated arrow occurrences whenever all
  required translates exist.
- In the fixed old-partner packet, `z->c` is excluded by a transitive
  triangle and a reverse edge `z->v` forces the fixed boundary.  Only the
  asserted automatic exclusion of the simultaneous wall exit `P->z` is
  withdrawn.
- The local double-fixed diagram, its factor-ladder goodness calculation,
  and its cyclic rise/fall balance in
  `2026-07-14-113333-codex-double-fixed-f-repair-and-lollipop-collision.md`
  do not use a long nonsectional-bypass exclusion and remain valid.
- Center repairs `c<->z` have the periodic fixed-neighbor transport stated
  in `2026-07-14-114640-codex-fixed-f-repair-transport.md`.  The old-partner
  repair mesh identities also remain valid, but their identification with a
  *unique* persistent old-partner provenance is conditional on the missing
  wall-exit bit.
- The strict endpoint-branch calculations using transitive triangles and
  the fixed-member lemma in the one-hook note remain candidate local
  reductions; they do not remove the live middle residual below.

The following conclusions are withdrawn.

1. The automatic-safety and unique-provenance clause of the fixed
   interlocked-strip theorem.  The interlocked bijection is valid only after
   retaining the simultaneous wall-exit bit (3.1); that bit is an interior
   two-arrow coordinate, not an excluded boundary.
2. The unweighted `F_sus` rise/fall characterization in
   `2026-07-14-114244-codex-fsus-cyclic-rise-fall-interior-balance.md`.
   The claim that `P->v` is impossible used a nonsectional bypass.  The
   primitive predecessor condition requires `P-/->v` as an explicit wall
   bit, so the cyclic rise/fall word is weighted and equality has not been
   proved.
3. Section 4.1 and the ensuing exhaustion in
   `2026-07-14-114619-codex-one-hook-two-arrow-residual-reduction.md`.
   If `y=tau u`, the arrow `y->x` and path
   `y->a->u->b->x` form a **nonsectional** bypass.  Hence neither the
   residual `b` nor the double residual `b+z` is excluded.  In particular
   the candidate word

   ```text
   b,u,x,b+z,u,0
   ```

   remains a live actual-AR realizability and current gate.
4. The claim in the fixed-repair note that every strict old-partner repair
   maps to an automatically pure old-partner persistence token.  It may map
   to the coexistence state (3.1), which must be transported with both arrow
   labels.

## 5. Corrected campaign gate

The valid second-wave gain is structural but smaller than first reported:
the contact arrows form exact interlocked occurrence strips, the double-F
fixed fold is locally closed, and center repairs are periodic.  The first
unresolved nonfixed ladder is again

```text
L_3 subset {b,z},
```

with the `b` and `b+z` rows live.  The first unresolved fixed state is the
simultaneous wall/old-partner provenance `P->z` and `v->z`; the weighted
`F_sus` boundary is coupled to the same state.  These are two views of a
genuine degree-two arrow current and must be proved by transporting both
bits or refuted by an actual-algebra realization.  No scalar or one-arrow
shortcut is currently justified.

Universal corank five remains open.

## Proposed ledger changes

- Correct row 50: withdraw the disjoint three-token fixed partition and the
  resulting isolated span-three residual.  Retain the exact repair
  partition, tau-corner exchange, and raw interlocked mesh identities.
- Record the live overlap term `E cap V`, equivalently simultaneous
  `P->z,v->z`, and the live one-hook residuals `b,b+z` as the current
  degree-two gate.
- Mark the unweighted strict `F_sus` rise/fall claim and the CBHR exclusion
  of `b+z` as retracted, not as proved campaign progress.
