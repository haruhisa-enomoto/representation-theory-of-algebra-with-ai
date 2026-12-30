Date: 2026-07-14T12:42:49+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: fixed-bounce current; global occurrence-to-five-set assembly

# The fixed-F marker boundary changes the distinguished F wall

## 1. Outcome

The fixed-F transition-complex lemma requested in
`2026-07-14-121218-codex-fixed-f-cubical-realization-gap.md` cannot yet be
formulated on the proposed state alphabet

```text
M, E, V, R_c, R_v, F_sus, markers, equality folds.    (1.1)
```

There is one additional strict marker bit.  For an ordinary Q fixed-bounce
core with active partner `a`, it is

```text
U=[z->a].                                             (1.2)
```

This bit is not a safety blocker for the marked F face, so it is invisible
to `R_c,R_v`.  When `z` is a projective marker and `U=1`, however, deleting
the old projective root exposes a second ordinary F face rooted at `z`.
Thus the marker endpoint changes the distinguished wall chain rather than
remaining in a component with one fixed wall.

The complete strict projective-marker subsystem is a five-state automaton.
It shows exactly which rows are collapsed by (1.1), classifies the genuine
triple marker corner, and identifies the projective degeneration of
`F_sus`.  Consequently there are two mathematically honest ways forward:

1. prove that the two wall-switch rows are unrealizable in actual AR
   quivers; or
2. enlarge the transition complex to ordered pairs of F walls and glue the
   two ordered components along the wall-switch face, retaining the two-F
   occurrence multiplicity.

No currently proved AR constraint gives the first alternative.  The bounded
actual-AR controls described in Section 8 contain no wall-switch occurrence,
but that is diagnostic evidence only.  Fixed-F signed zero and universal
corank five remain open.

## 2. Ordinary F core and the missing contact word

Fix a Q-side ordinary fixed bounce

```text
C_i(P)={P,c,a,v},       a=x_i, v=x_(i-1),
P->a,                   P-/->v,
a<->c<->v,
tau c=c,                tau v=a,
N^-_C(v)={c},           N^-_C(c)={a,v},               (2.1)
```

where

```text
tau x_s=x_(s+1)
```

on the nonfixed periodic partner orbit.  Let `z` be a distinct projective,
noninjective fifth occurrence.  The projective-injective case is the
singleton marker corner treated below.  Assume first the strict center
filter

```text
z-/->c.                                               (2.2)
```

Since `c` is fixed, (2.2) is equivalent to `c-/->z`.  Define the projective
marker contact word

```text
q_s=[z->x_s].                                         (2.3)
```

Mesh incidence gives the exact reverse contacts

```text
[x_(s+1)->z]=q_s.                                     (2.4)
```

At the marked core (2.1), therefore,

```text
V_i  =[v->z] =q_(i-2),
R_i  =[z->v] =q_(i-1),
U_i  =[z->a] =q_i.                                   (2.5)
```

The familiar mesh equivalence `z->v iff a->z` is the middle identity in
(2.5) rotated once.  Formula (2.5) is the missing literal transition map:
`V`, the repair bit `R_v`, and the new forward bit `U` are three consecutive
positions of one contact word.

## 3. The word has isolated ones

One has

```text
q_s q_(s+1)=0                                         (3.1)
```

for every `s`.  Indeed, `z->x_s` meshes to `x_(s+1)->z`.  If also
`z->x_(s+1)`, then `z<->x_(s+1)` is a 2-cycle.  The fixed-member lemma would
make one member tau-fixed.  A projective has no tau and is not fixed, while
`x_(s+1)` is not fixed: otherwise injectivity of tau and
`tau x_s=x_(s+1)` would give `x_s=x_(s+1)`, contradicting the two distinct
partner positions in (2.1).  This proves (3.1).

This is an actual-AR argument using the fixed-member lemma; it does not use
an arrow-bypass theorem.

## 4. Literal finite marker table

On the strict center-safe, collision-free marker locus, the possible triples

```text
(q_(i-2),q_(i-1),q_i)
```

and their exact meanings are:

| state | `V_i` | `R_v` | marked P-face | second F face rooted at `z` | allowed `E=[P->z]` |
|---|---:|---:|---|---|---|
| `000` | 0 | 0 | persists by marker `M` | no | 0 or 1 |
| `001` | 0 | 0 | persists by marker `M` | yes | 0 only |
| `010` | 0 | 1 | repaired by `R_v` | no | 0 or 1 |
| `100` | 1 | 0 | persists on `M cap V` | no | 0 or 1 |
| `101` | 1 | 0 | persists on `M cap V` | yes | 0 only |

The absent triples contain adjacent ones and are excluded by (3.1).  In the
two wall-switch rows, `E=1` is impossible because

```text
P->z->a,       with chord P->a,                       (4.1)
```

would be a transitive triangle.  No longer bypass is used.

Shifting the marked partner window once sends a triple `abc` to `bcd`.
Together with (3.1), the complete transition graph is

```text
000 -> 000 or 001,
001 -> 010,
010 -> 100 or 101,
100 -> 000 or 001,
101 -> 010.                                           (4.2)
```

Thus the marker subsystem itself is finite.  But the alphabet (1.1)
identifies `000` with `001` when `E=0`, and identifies `100` with `101`
when `E=0`.  The identified states have different F-face multiplicity and
different outgoing transition type.  This is the precise non-Markov
obstruction.

The table also settles one corner which the withdrawn cubical argument left
formal.  A triple marker overlap `M cap E cap V` necessarily lies in state
`100`: `V=1` gives `q_(i-2)=1`, hence `q_(i-1)=0`, and `E=1` forces
`q_i=0` by (4.1).  Therefore the triple overlap has no simultaneous
wall-switch face.  In contrast, `M cap V` with `E=0` has both the `100` and
`101` rows and cannot be treated as one state.

## 5. The wall-switch row is exactly a second ordinary F face

Suppose `q_(i-1)=0,q_i=1`.  Delete `P` from the five-set.  On

```text
C_i(z)={z,c,a,v}                                      (5.1)
```

one has

```text
z->a,       z-/->v,
a<->c<->v,
tau c=c,    tau v=a.                                  (5.2)
```

The center filter gives no arrows between `z` and `c`.  Mesh incidence from
`z-/->v` gives `a-/->z`.  Hence the predecessor sets read by the fixed
bounce are literally

```text
N^-_(C_i(z))(v)={c},       N^-_(C_i(z))(c)={a,v}.     (5.3)
```

The optional arrow `v->z`, namely the `101` rather than `001` row, is the
allowed old-partner-to-wall chord and does not alter (5.3).  Since `z` is
projective, (5.1) is rooted and its factor word is

```text
v,c,v,0.                                              (5.4)
```

Thus it is exactly the four-support F packet with wall root `z`.  Conversely,
if deleting `P` exposes this F face, then (5.2) gives
`q_(i-1)=0,q_i=1`.  Therefore

```text
wall switch  <=>  a second ordinary F face rooted at z. (5.5)
```

This is an occurrence statement: the original P-rooted F face and the new
z-rooted F face are two distinct marked occurrences of the same five-set.
They must not be collapsed by Boolean root-provenance inclusion-exclusion.

## 6. A projective `F_sus` subdivider is not primitive

Consider the suspended display

```text
D={P,z,a,c,v},
P->z->a,       P-/->a,
a<->c<->v,
tau c=c,       tau v=a,
z-/->c,v.                                             (6.1)
```

If `z` is nonprojective and strict, this is the primitive `F_sus` boundary
handled by the corrected rise/fall theorem.  If `z` is projective, however,
deleting `P` again leaves the ordinary F face (5.1)--(5.4).  Hence

```text
M cap F_sus is a wall-switch/lifted-F face,
not a primitive F_sus birth.                          (6.2)
```

The optional `v->z` remains only the optional F chord.  This classifies the
marker endpoint deliberately excluded from the strict `F_sus` proof.
The dual statement says that an injective subdivider on the S side exposes
the corresponding ordinary S fixed-bounce face after deleting the old
injective wall.

## 7. Exact obstruction to a one-wall transition component

The proposed fixed-F component fixes

```text
(center c, partner orbit, distinguished wall P...I,
 satellite wall z=P_z...I_z).                         (7.1)
```

At a wall-switch row, the distinguished F wall becomes the satellite wall
`P_z...I_z`; the old wall `P...I` becomes the fifth-vertex wall.  Therefore
the transition leaves the ordered component (7.1) and enters the component
with the two wall labels transposed.

This proves the following precise closure statement.

> A transition complex confined to one distinguished F wall is closed at
> its projective/injective marker boundary only if the wall-switch rows
> `001,101` and their duals are proved absent.  Otherwise the smallest
> closed complex must be indexed by an ordered pair of wall chains and glue
> the two orderings along (5.5), with two-F occurrence multiplicity retained.

The condition is local and strictly weaker than corank five.  It is not an
equivalent-strength reformulation of OP.  It also occurs before equality
folds: throughout Sections 2--7 the five underlying vertices are distinct.
Thus adding the old equality table cannot repair it.

For completeness, the center-repair marker corner remains separate.  If a
projective `z` satisfies `z->c`, fixedness of `c` gives `c->z`.  The
fixed-neighbor wall lemma then makes `z` injective, so this is the
projective-injective singleton `M cap R_c` corner, not a row of the
nontrivial marker automaton.  A marker reverse edge `v<->z` would require
adjacent ones in (2.3) and is likewise absent; the nonmarker reverse edge is
the already balanced double-fixed repair.

## 8. Bounded actual-AR diagnostic

The obstruction theorem above is structural and does not use computation.
For orientation only, a bounded sequential search found no wall-switch row
in the following already-recorded controls and did not extend a closed OP
census for positive evidence:

```text
32 sides of the 16 stored ladder-law meshes;
152 small recorded string/opposite meshes;
242 selected finite binomial/opposite meshes (n<=20);
8 preprojective/Nakayama named sides.                  (8.1)
```

The first battery contained no safe projective fifth marker at all.  The
remaining scans found no projective marker with `q_(i-1)=0,q_i=1`.
The searches were mechanism-guided, sequential, and used at most 283 MB
resident memory.  Their scripts are scratch-only and are not proof
artifacts.  In particular, (8.1) does not justify deleting the wall-switch
rows from the universal table.

## 9. Correct next local gate

The fixed-F transition problem has now split into two sharply different
pieces.

1. On the nonmarker locus, the raw E/V rails, strict overlap reflection,
   repairs, double-fixed fold, and strict `F_sus` theorem remain as in the
   corrected checkpoint.
2. On the marker locus, use the five-state automaton (4.2).  Either prove
   the wall-switch states impossible by a new actual-AR theorem, or build
   the two-wall transposition complex dictated by (7.1).

One should not again call the marker blocker finite difference an E-face:
it is the transition `001 -> 010`, from a second F wall to an `R_v` repair,
followed by the V state in (4.2).  The direct wall-exit arrow `P->z` is the
independent bit `E` and is forced absent only on the two wall-switch rows.

Universal corank five remains open.

## Proposed ledger changes

- Add the projective-marker contact identities (2.5), isolated-word law
  (3.1), and the five-state table (4.2) as a proved local correction.
- Record the wall-switch theorem (5.5): a safe projective marker with
  `z->a` exposes a second ordinary F face rooted at `z`; a projective
  `F_sus` subdivider is therefore lifted F, not primitive `F_sus`.
- Do not assert a fixed-wall component law.  Replace its marker gate by the
  exact alternative: actual-AR exclusion of `001,101`, or a two-wall
  transposition complex retaining marked F-face multiplicity.
- Keep fixed-F signed zero and universal corank five open.
