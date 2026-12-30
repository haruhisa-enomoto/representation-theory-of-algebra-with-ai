Date: 2026-07-14T12:19:51+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: factor-tau ladder death geometry
Related strands: occurrence-current conservation; lifted exceptional packets

# Synchronization of the single-hook table with the double-middle and lifted-T audits

## 1. Purpose

The finite middle/endpoint table in
`2026-07-14-121304-codex-corrected-single-hook-residual-table.md` was written
concurrently with
`2026-07-14-121221-codex-double-middle-contact-core-and-lifted-t-boundary.md`.
The latter gives two strict refinements which should be read into the table.
They do not change the four middle residuals or the three endpoint words, but
they close two allegedly raw lifted-`T` faces and sharpen the open
double-middle row.

No nonsectional-bypass exclusion is used below.

## 2. Sharpened double-middle row

In the notation of the 12:13 table, suppose

```text
R=b+z.
```

Then `y=tau u` is external: an internal value would cancel one residual
summand, duplicate `tau b=a`, violate the no-arrow `tau w->w` rule, or be a
fixed boundary.  Every displayed ladder vertex is nonprojective, so `a` is
the unique projective vertex of the rooted support.  The mesh at `b` gives

```text
N_D^+(a)=N_D^-(b)={u}.
```

Consequently a rooted path from `a` to `z` has to enter `z` from `u` or
`b`.  The latter is impossible: `b->z->x` would have the chord `b->x`,
which is already one of the two residual feeders.  Hence

```text
N_D^-(z)={u}.
```

This directly removes the formal `q=b` branch considered in Section 4.4
of the 12:13 note; the recurrence (4.9) is unnecessary and should not be
used as the load-bearing exclusion.  Termination now gives exactly

```text
tau x=u,       tau z=x,
b,u,x,b+z,u,0.                                      (2.1)
```

The induced core is unique except for the possible return `b->a`.  The
other formally available return `z->a` is impossible by the projective
defect equation.  More importantly, ambient composition-length additivity
gives the exact outside-boundary budget

```text
ell(x)=e_u+e_b+e'_x+e_z,                             (2.2)
```

where the four terms are the free outside predecessor lengths at
`u,b,x,z` (at `x`, omitting the forced predecessor `tau u`).  Since
`ell(x)>0`, at least one outside mesh occurrence is compulsory.  Thus the
double-middle packet cannot be an isolated five-vertex occurrence
component, even though actual-algebra realizability of its two `b->a`
variants remains open.

The same core has exactly three rooted killed four-faces, obtained by
omitting `x`, `b`, and `z`.  Their unique face hooks are respectively

```text
(a,u,b),       (u,z,x),       (u,b,x),               (2.3)
```

and all three inherited face coefficients are positive.  These are face
hooks, not hooks of the full five-set.  The full set is hookless with one
positive `H_0` unit, so an occurrence compactification must supply total
edge/corner coefficient `-2` between the raw `+3` face incidence and that
unit.  Equation (2.2) identifies the nonempty boundary on which the Q/S
pairing must act; it does not yet prove the pairing.

## 3. Exact lifted-T contact table

Write the four-support `T` packet as

```text
P->u->b->P,       b->x->u,
tau b=P,          tau u=b,
N^-(b)={u},       N^-(u)={P,x},       N^-(x)={b}.
```

Let `s` be the fifth vertex.  In the strict sector, at most one of
`s->b,s->u,s->x` can occur, by the three transitive triangles around the
displayed 3-cycle.  The exact alternatives are:

1. With no contact, both `T` death words persist.
2. If `s->b`, meshing forces `P->s`.  Unless `s=tau x`, the two copies of
   `P` in the next layer leave an uncancelled projective and repair the
   ladders.  At the labelled translate marker `s=tau x`, the word
   `x,b,u,x,0` persists.
3. If `s->u`, meshing forces `b->s` and strictness gives
   `N_D^-(s)={b}`.  Projective `s` is a wall repair.  For nonprojective
   `s`, termination forces `tau s=u`, exposing the replacement hook
   `(u,b,s)`.
4. If `s->x`, projective `s` is a wall repair; otherwise this is precisely
   the already open one-residual `R=z` interlocked corridor.

Therefore the two contacts into the old `T` cycle are not unspecified raw
cube/tangency faces.  Section 6 and the last paragraph of Section 8 of the
12:13 note are superseded accordingly.  The only remaining lifted-`T`
issues are the explicit translate-marker allocation and the existing
one-residual corridor; there is no additional arbitrary `T` tail and no
primitive `T_sus`.

## 4. Endpoint table re-audit

The three strict endpoint rows of the 12:13 note survive this
synchronization.  Here is a compact exhaustion check.  With projective
root `p`, strictness gives

```text
theta u=a,       theta x=a,
theta a=p        or        p+b,
L_0=b, L_1=u+x, L_2=a.
```

Every internal member of `{tau u,tau x}` lies in `N_D^-(a)`, and
injectivity makes the two translates distinct.  To cancel the projective
at `L_3`, exactly one arm must translate to `p`.  If `theta a=p`, the other
translate is external and the ladder ends, exposing one replacement hook.
If `theta a=p+b`, either the other translate is `b`, giving the hookless
co-diamond and immediate death, or it is external, giving `L_3=b`.

In the last case

```text
L_4=(u+x-tau a)_+.
```

The only strict internal choices for `tau a` are `u` and `x`; they give
the one-arm words

```text
b,u+x,a,b,d,0,       {tau a,d}={u,x}.                (4.1)
```

An external `tau a` repeats the ordered states `u+x,a,b`, contrary to
termination.  Hence there is no omitted strict predecessor/translate
alternative.  Actual realizability and signed pairing of the co-diamond
and one-arm rows remain open.

## 5. Corrected frontier after synchronization

The strict decorated single-hook classification is finite.  Its unresolved
nonfixed boundaries are now:

```text
the double-middle outside-arm Q/S allocation and actual realizability;
the one-residual interlocked corridor;
the endpoint co-diamond and one-arm return;
the lifted-T translate-marker allocation.
```

The fixed-`F` transition-complex gap and global occurrence-to-five-set
assembly remain separate.  In particular, the fixed-`F` signed-zero law
withdrawn in
`2026-07-14-121218-codex-fixed-f-cubical-realization-gap.md` is not used.

## Proposed ledger changes

- Read the strict single-hook table together with this synchronization:
  strengthen the double-middle row by (2.1)--(2.3), and remove the formal
  `q=b` branch from its strict core.
- Replace the two allegedly raw lifted-`T` contacts by the exact four-row
  table in Section 3; retain only its translate marker and the already
  known one-residual corridor as open boundaries.
- Keep all three endpoint rows, including the one-arm word (4.1), open at
  `proved/agent` classification status but without an actual realization
  claim.
- Do not promote an `H_0` exhaustion, fixed-`F` signed-zero law, or universal
  corank-five result.
