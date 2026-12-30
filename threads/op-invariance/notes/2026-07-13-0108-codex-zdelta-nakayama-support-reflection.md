Date: 2026-07-13 01:08 JST
Agent: codex
Type: counterexample

# What the ZDelta/configuration machinery actually covers, and the lollipop obstruction to Nakayama-support reflection

## 0. Outcome

I pursued the proposed global Iyama--Riedtmann mechanism rather than merely
checking whether a paper states OP.  There are three conclusions.

1. Riedtmann's `ZDelta` theorem does **not** place an arbitrary finite strict
   `tau`-category, or even the full AR quiver of an arbitrary
   representation-finite algebra, in a finite region of `ZDelta`.  It is a
   theorem about the **stable part**.  The hereditary A3 fork, hereditary D4
   star, and the lollipop control all have empty stable part: every partial
   `tau`-orbit meets a wall.  Thus this theorem forgets all vertices on all
   three mandatory controls.
2. Iyama's invertible ladders do give an exact, size-preserving reflection

   ```text
   s^-(A)  -->  s^+(B)
   ```

   for every Nakayama pair `(A,B)`.  On A3 this reflection is precisely the
   multi-pivot core of the isolated rank-three packet.  On D4 the three
   relevant ladder supports overlap, explaining why the terminal move must be
   a coupled cascade rather than three independent reflections.
3. The most natural global version of this mechanism is false on the
   lollipop.  For each of its two nontrivial Nakayama pairs, the deleted packet
   `s^-(A)` is both Q- and S-accepted, while its equal-cardinality reflected
   packet `s^+(B)` is accepted by neither side.  This is an exact principal-cone
   certificate, not a failure of a guessed vertex permutation.

The conceptual missing datum is now sharp: an invertible ladder is intrinsic
to the `tau`-category, whereas OP asks whether factor boundary defects land on
the **old ambient** projective/injective walls.  Ladder reversal preserves the
two rails and their multiplicities but does not preserve this relative wall
marking.  A viable successor would have to couple ladders and carry old-wall
harmonic/occurrence data; a bare `ZDelta` reflection or a full-support
Nakayama flip cannot prove OP.

This note also records a rigorous sufficient class: a wall-reversing
anti-symmetry of the AR Euler datum proves OP.  In the self-injective
Riedtmann language this applies to reflection-stable configurations.  The A3
fork already shows that fixed anti-symmetry is not the general mechanism.

## 1. What the sources really say about `ZDelta`

### 1.1 Iyama-admissible is much broader than Riedtmann-`ZDelta`

Iyama calls a valued translation quiver admissible when there is a positive
symmetrizer `c(X)` satisfying

```text
c(X)d(X,Y)=d'(X,Y)c(Y).
```

For a torsionfree class over an artin algebra this comes from the vertex
division rings.  This is `TAU4new.tex`, lines 817--828.  Finiteness plus the
ladder-nilpotence and no-truncation identities characterize artinian strict
quivers (`TAU4new.tex`, lines 830--840).  None of these assertions says that
the quiver is a Dynkin repetitive quiver or a region inside one.

The terminology “completion” in *tau-Categories I* is also not a vertex
completion.  It is the `J`-adic completion with the **same objects**,

```text
C-hat(X,Y)=inverse-limit J^(0,n)(X,Y),
```

and the associated completely graded category, at
`references/derived/text/iyama-tau-categories-i.txt`, lines 970--994.
The mesh-category structure theorem concerns completely graded categories
(same file, lines 1547--1600 and 1750--1755); it does not adjoin missing
`tau`-translates and does not identify the vertex set with a `ZDelta` region.

### 1.2 Riedtmann's theorem is a stable-component theorem

I downloaded and OCRed Christine Riedtmann,
*Algebren, Darstellungsköcher, Ueberlagerungen und zurück*, Comment. Math.
Helv. 55 (1980), 199--224.  The checkable local source is

```text
references/derived/text/
  riedtmann-algebren-darstellungskoecher-ueberlagerungen.ocr.txt
```

The paper constructs `ZB` for an oriented tree at lines 226--235.  It then
separates stable vertices from transjective vertices: injectives start, and
projectives end, partial translation orbits (lines 339--374).  Its structure
theorem says only that a connected **stable** translation quiver is `ZB/G`
(lines 384--397).  For a representation-finite algebra, each connected
component of the stable part has Dynkin tree class A/D/E (lines 550--579).

This scope is decisive.  In the committed control meshes:

```text
A3 fork:   3->2, 4->1, 5->0 under tau;
D4 star:   4->8->0, 5->9->1, 6->10->2, 7->11->3;
lollipop:  2->4->6->5->1 and 3->0.
```

Every orbit terminates at a projective wall, so the stable part is empty in
all three cases.  The Riedtmann stable cover therefore contains no information
at all about their OP states.  A new **transjective marked completion theorem**
would be required before `ZDelta` dynamics could even formulate the general
problem; it is not supplied by the cited structure theorem.

### 1.3 The self-injective configuration theorem is real but scoped

For self-injective algebras, projective and injective walls coincide and the
stable part does control the whole quiver after adding configuration vertices.
Riedtmann's *Representation-finite selfinjective algebras of class D_n*
describes the construction: add `c*` and arrows

```text
c -> c* -> tau^(-1)c
```

for every configuration vertex `c`; the quotients `(ZDelta)_W/Pi` give the
full AR quivers of connected representation-finite self-injective algebras.
See

```text
references/derived/text/
  riedtmann-representation-finite-selfinjective-dn.txt
```

lines 35--55.  The same source explicitly includes nonstandard algebras with
the same AR quiver (lines 70--80).  Thus a mesh/configuration proof, if found,
would automatically bypass standard-versus-nonstandard scalar relations in
the split scope of the ambient principal-cone criterion.  It would not cover
general non-self-injective algebras, and a chiral configuration need not be
fixed by a chosen reflection.

### 1.4 Factors are clipped restrictions, not fixed convex regions

Iyama proves that `C/[C']` is again a `tau`-category.  Its AR species is the
restriction to the surviving vertices; the old translate `tau X` survives
only if it survives **and** the restricted middle is nonzero.  Otherwise the
factor sequence becomes `0 -> 0 -> X`.  This is
`references/derived/text/iyama-tau-categories-II.txt`, lines 395--436, and is
restated in `TAU4new.tex`, lines 1296--1323.

Consequently the factor walls depend on the deleted state.  Even if the
ambient quiver has a repetitive cover, arbitrary OP states are clipped,
nonconvex vertex restrictions with newly exposed walls.  A reflection of the
ambient strip does not by itself exchange the two **relative** old-wall tests.

## 2. The exact positive contribution of Nakayama pairs

For a Nakayama pair `(A,B)` of distance `n`, Iyama's diagram has rails

```text
A=X_0, X_1, ..., X_n,
Y_0, Y_1, ..., Y_n=B.
```

The reversed ladder is again a ladder (*tau-Categories I*, lines 1107--1119),
and its radical layers are paired (lines 1134--1169).  More sharply,
*tau-Categories II* defines

```text
s^-(A)=support(sum_i X_i),
s^+(B)=support(sum_i Y_i)
```

and proves that `tau^-` bijects `s^-(A)-{A}` with `s^+(B)-{B}`
(`references/derived/text/iyama-tau-categories-II.txt`, lines 499--550).
Thus

```text
r_(A,B)(A)=B,
r_(A,B)(tau^+ Y)=Y
```

is a canonical cardinality-preserving rail reflection, with multiplicities
retained in the ladder objects.

The rails can be calculated purely from the mesh by

```text
Y_0=theta^- A,
Y_1=theta^+ theta^- A-A,
Y_i=theta^+Y_(i-1)-tau^+Y_(i-2).
```

Positivity until `Y_n=B`, followed by `Y_(n+1)=0`, is exactly Iyama's
numerical Nakayama-pair criterion (*tau-Categories II*, lines 2126--2161).
The underlying ladder recursion and the role of the positive part are proved
in *tau-Categories I*, lines 1365--1398.

This is the mathematically correct form of “Nakayama reflection.”  It is not a
vertexwise Nakayama permutation; it transports an entire radical-layer packet.

## 3. A3: the isolated packet is an entry move followed by one rail reflection

Use the committed A3-fork labels `0,...,5`, with projective wall
`{0,1,2}` and injective wall `{3,4,5}`.  The only nontrivial injective-start
pair is

```text
A=4:        3+5 -> 4 -> 0,          B=4,
s^-(4)={0,2,4},                      s^+(4)={3,4,5}.             (3.1)
```

Both sets have size three.  In the accepted-state notation of
`2026-07-13-0044-codex-complementary-basis-balls-and-packet-obstruction.md`,
the isolated path

```text
abc -> acy -> axy -> xyt
```

is, in numeric labels,

```text
{0,1,2} -> {0,2,4} -> {0,3,4} -> {3,4,5}.                      (3.2)
```

The first step enters the left rail packet `s^-(4)`.  The last two one-swaps
resolve the single simultaneous rail reflection

```text
{0,2,4} -> {3,4,5},
0=tau(5) -> 5,       2=tau(3) -> 3,       4 -> 4.               (3.3)
```

This explains, rather than merely reproduces, why the A3 surplus pair needs a
multi-pivot path and why a fixed vertex reflection fails.  The entry move is
state-dependent; once on the rail, Iyama supplies the reversible core.

The exact cone tests are

```text
s^-(4): Q=True,  S=True;
s^+(4): Q=False, S=True.
```

Thus the rail reflection has the right one-way effect on this control.

## 4. D4: three valid rail reflections overlap and force coupling

For the D4-star control the three nontrivial pairs are

```text
A=5: 4 -> 6+7 -> 8 ->  9 -> 0,
     s^-={0,5,8,10,11},       s^+={4,6,7,8,9};

A=6: 4 -> 5+7 -> 8 -> 10 -> 0,
     s^-={0,6,8,9,11},        s^+={4,5,7,8,10};

A=7: 4 -> 5+6 -> 8 -> 11 -> 0,
     s^-={0,7,8,9,10},        s^+={4,5,6,8,11}.                 (4.1)
```

For each row, the left rail is both Q- and S-accepted and the right rail is
S-accepted but not Q-accepted.  Hence every complete ladder separately has
the desired orientation.

But the three supports are neither disjoint nor laminar: all left rails share
`{0,8}` and all right rails share `{4,8}`, with further pairwise overlap.  The
terminal grade-four Q state from the alternating-star packet,

```text
{0,9,10,11},
```

is not any complete rail; it cuts three overlapping rails simultaneously.
Its S target `{4,5,6,7}` likewise does not arise from one support flip.  This
recovers the precise reason for the saturated D4 cascade in
`2026-07-12-2333-codex-coxeter-star-slice-packet.md`: complete ladders are
reversible, but OP states are transversals through several ladders.  A global
proof needs a coupled packet law controlling overlap multiplicity.

## 5. Lollipop: complete Nakayama-support reflection is false

The lollipop has two genuine pairs:

```text
A=2: 4 -> 5 -> 3 -> 0,                 B=3,
s^-={1,2,6},                            s^+={3,4,5};             (5.1)

A=3: 5 -> 6 -> 4 -> 2 -> 0,            B=2,
s^-={1,3,5,6},                          s^+={2,4,5,6}.           (5.2)
```

Iyama's theorem guarantees the equal cardinalities.  Nevertheless the exact
ambient principal-cone tests give

```text
                         Q accepted    S accepted
s^-(2)={1,2,6}              yes            yes
s^+(3)={3,4,5}              no             no

s^-(3)={1,3,5,6}            yes            yes
s^+(2)={2,4,5,6}            no             no.                  (5.3)
```

For the first pair the two principal blocks happen to be the same matrix,

```text
Phi_D = [ 1  0 -1 ]
        [ 0  1  0 ]
        [ 0 -1  1 ].                                           (5.4)
```

On the left rail both Q and S solve vectors are `(1,1,1)`.  On the right
rail the Q vector is zero and the S vector is `(1,0,0)`, so strict positivity
fails.

For the second right rail, ordered as `[2,4,5,6]`,

```text
Phi_D = [ 1 -1  0  0 ]
        [ 1  1  0 -1 ]
        [ 0 -1  1  1 ]
        [-1  1 -1  1 ],

Phi_D^(-1) beta_D = (2/3,-1/3,-2/3,1/3)^T.                     (5.5)
```

Thus the failure includes genuine negative harmonic mass, not only a
zero-boundary degeneracy.

This is the minimal obstruction to the canonical global rule

```text
Q packet s^-(A)  |-->  equal-size S packet s^+(nak^-(A)).       (NSR)
```

The ladder itself remains perfectly invertible.  What fails is that its right
rail need not be covered by the **old injective wall** after the packet is used
as a deleted state.  Nakayama pairs detect intrinsic source/sink defect
transport; OP uses relative ambient wall coverage.  No theorem in the ladder
papers identifies these two data.

Exact artifacts:

```text
experiments/op-invariance/nakayama_support_reflection_controls.py
data/op-invariance/nakayama_support_reflection_controls.json
results/op-invariance/nakayama_support_reflection_controls.md
```

Command:

```bash
bash tools/uv-run python experiments/op-invariance/nakayama_support_reflection_controls.py
```

The JSON records every eta ladder, principal block, determinant, and rational
Q/S solve vector.  The calculation uses the independently audited ambient
principal-cone criterion in its stated algebraically closed split scope; I
also rechecked the matrix handedness against the factor-species restriction
at *tau-Categories II*, lines 395--436.

## 6. A rigorous scoped theorem: reflection-stable AR configurations

The fixed-reflection case does work and is worth separating from the failed
state-dependent full-support rule.

> **Wall-reversing AR-symmetry corollary.**  Let `A` be basic,
> representation-finite over an algebraically closed field.  Let `Phi` be its
> split AR Euler matrix and `alpha,beta` the old projective/injective wall
> vectors.  Suppose a permutation matrix `U` satisfies
>
> ```text
> U Phi U^(-1)=Phi^T,                 U alpha=beta.              (6.1)
> ```
>
> Then `D |-> U(D)` is a grade-preserving bijection between Q-accepted and
> S-accepted deleted sets.  In particular OP holds for `A`.

Proof.  For `D'=U(D)`, restriction of (6.1) gives

```text
Phi_(D')=U_D Phi_D^T U_D^(-1),       beta_(D')=U_D alpha_D.
```

Hence

```text
Phi_(D')^(-1) beta_(D')
  = U_D Phi_D^(-T) alpha_D.                                  (6.2)
```

The right side is positive exactly when
`alpha_D^T Phi_D^(-1)` is positive.  Singularity and support size are also
preserved.  The ambient principal-cone criterion proves the claim.  QED.

For a self-injective Riedtmann configuration `(ZDelta)_W/Pi`, an
arrow-reversing symmetry of `ZDelta` which preserves `W` and normalizes `Pi`
extends over the configuration vertices and supplies (6.1).  Thus every such
reflection-stable configuration satisfies OP, standard or nonstandard.  This
is a genuine configuration-theoretic class theorem, but it is intentionally
scoped: arbitrary configurations can be chiral, and the hereditary A3 fork
has no elementwise Q-to-S permutation at all by the existing exhaustive
control.  The general proof therefore cannot be a fixed reflection.

## 7. What a viable repair must contain

The three controls impose a strict hierarchy on any successor construction.

1. **A3:** allow an entry move into a Nakayama rail and a multi-pivot rail
   reflection through common states.
2. **D4:** couple several overlapping ladders; reflecting complete supports
   independently is not defined on transversal states.
3. **Lollipop:** carry old-wall harmonic signs and decorated occurrences, and
   permit a cross-ladder switch before the intrinsic rail terminates.  A full
   invertible ladder can end at an OP-rejected packet.

Riedtmann's `ZDelta` cover can organize the occurrence lifts in self-injective
or genuinely stable sectors, but it cannot supply the missing relative
old-wall law for transjective factors.  Iyama's factor and ladder techniques
remain the right local language; the next global object would have to be a
**marked, coupled ladder packet complex**, not the union of unmarked Nakayama
supports.  Proving its reversal balance is still OP-strength and is not
claimed here.

## Proposed ledger changes

None without owner instruction.  If later recorded, add:

- the wall-reversing AR-symmetry corollary as `proved/agent` (a corollary of
  the audited principal-cone theorem);
- `(NSR)` as `refuted`, with the two lollipop certificates (5.1)--(5.5);
- the scope correction that Riedtmann's `ZDelta` theorem controls stable
  components, not general transjective module/factor AR quivers.

Keep the marked coupled-ladder complex as open; it is a proposed mechanism,
not an independent reduction of OP.
