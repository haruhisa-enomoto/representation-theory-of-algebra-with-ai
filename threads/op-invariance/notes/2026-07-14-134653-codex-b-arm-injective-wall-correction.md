Date: 2026-07-14T13:46:53+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: factor-tau ladder death geometry; mechanism-guided realization/refutation

# Correction: the `b` arm may end at an injective carrier

## 1. Corrected claim

This note corrects one overclaim in
`2026-07-14-133545-codex-four-term-cut-and-forced-outside-zipper.md`.
The argument there does **not** prove that a carrier `c->b` is
noninjective.  Accordingly, the following assertions in that note are
withdrawn:

- the unqualified statements in Sections 1 and 4 that every remaining arm
  carrier is noninjective;
- the unconditional inverse translate `r_c=tau^(-1)c` and two-hook packet in
  the `b` row of Section 8; and
- the requirement in Section 9 that every outside predecessor at `b` is
  noninjective.

The correct status is

```text
u-arm carrier q:       noninjective, possibly projective;
z-arm carrier c_t:     neither projective nor injective;
b-arm carrier s:       injective status open, projective status open.
```

Thus a `b` arm has the exact first hook

```text
a->s->b,       tau(b)=a.
```

If `s` is noninjective, then `r_s=tau^(-1)s` exists and mesh rotation gives
the second hook

```text
a->s->b->r_s,       tau(r_s)=s.
```

If `s` is injective, the inverse translate does not exist and the arm stops
at that injective wall.  Projectivity of `s` by itself does not decide which
of these two cases occurs.

## 2. The precise failed inference

Suppose that an injective `c` feeds `b`.  The irreducible map `c->b` cannot
be a monomorphism, because a monomorphism **from** an injective module
splits.  Hence it is a proper epimorphism and

```text
C>B.
```

Mesh rotation across `tau(b)=a` also gives `a->c`.  The previous note then
asserted that this second irreducible map could not be an epimorphism onto
an injective module and therefore had to be a monomorphism.  That is the
wrong splitting direction: an epimorphism splits when its **target is
projective**, not merely when its target is injective.  The map `a->c` may
therefore be either a proper monomorphism or a proper epimorphism.  The
length contradiction written there does not follow.

This audit neither constructs an injective `b` carrier nor proves one
realizable.  It leaves that wall as an honest branch of the remaining
actual-AR problem.

## 3. Dependency audit

The following conclusions of the corrected note remain valid and their
proofs do not use the failed inference:

1. Bautista--Brenner Proposition 4 removes the free `x` arm:

   ```text
   E'_x=0,       N^-(x)={b,z,y}.
   ```

2. There is at most one `u`-arm occurrence, at most two `b`-arm
   occurrences, no `x`-arm occurrence, and at most two `z`-arm
   occurrences.  The `b` bound uses that `tau(b)=a` is projective, not the
   status of the middle summands.
3. R10 makes `y` nonprojective and forces the unique `u` arm

   ```text
   q=tau(y),       y->q->u->y.
   ```

   Its carrier `q` is noninjective.
4. The exact vector and length identities remain

   ```text
   [x]=[q]+[E_b]+[E_z],       X=Q+e_b+e_z.
   ```

5. The CBHR sectional-bypass exclusions `b not->a` and `b,z not->q`, and
   the clean displayed contact of `q`, are unchanged.
6. A `z` carrier is still neither projective nor injective, has translate
   label in `{b,z}`, and cannot share a `b` role.  The transitive-triangle
   arguments still prevent a carrier from sharing the `u` role.  Hence the
   partition of underlying carriers among the `u,b,z` roles remains valid.
7. The forced `u` and labelled `z` occurrence-current rows remain unchanged.

For a permanent realization search, replace the `b`-carrier status line in
Section 9 of the previous note by

```text
at most two outside predecessors at b;
their projective and injective statuses are free subject to the ordinary
AR wall and defect constraints;
if a b carrier s is noninjective, include its unique inverse translate r_s
with tau(r_s)=s and the rotated arrow b->r_s;
if s is injective, impose the corresponding inverse-tau wall instead.
```

All other search hypotheses listed there survive this correction.

## Proposed ledger changes

- Do not consolidate the claim that every `b`-arm carrier is noninjective,
  nor the unconditional two-hook `b` zipper from the corrected note.
- Retain the Four-Term cut, forced `q` arm, vector identity, arm occurrence
  bounds, bypass cleanup, carrier-role partition, and exact `z` labels.
- Add the injective/noninjective wall of each of the at-most-two `b` carriers
  to the remaining actual-AR realization gate.
