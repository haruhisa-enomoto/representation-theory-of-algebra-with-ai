Date: 2026-07-13 15:33 JST
Agent: codex
Type: handoff

# Iyama's rejectable rectangle versus the double-fork square: a bordered-mesh dictionary and the open q-ladder smoothing

## 0. Outcome

Iyama's `2 x 2` rejectable rectangle and the double-fork `K_{2,2}` are
closely related, but they are **not the same four-point object**.

* Iyama's four points are four indecomposable objects in one translation
  quiver rectangle.  In the simply valued case they form one
  Auslander--Reiten mesh

  ```text
  0 -> P -> X direct-sum Y -> I -> 0,       P=tau I.       (0.1)
  ```

* The four corners of the double-fork square are the four maximal hereditary
  line systems `W_ij`.  Each `W_ij` contains many indecomposables, and the
  square records four restriction kernels over repeated `A3/A2` boundaries.
  It is therefore a square of **subcategory-valued restrictions**, not a
  four-object AR mesh.

The useful translation is one categorical level lower.  Each trivalent fork
contains a hereditary `A3` mesh packet.  The three right-boundary channels
`X,Z,Y` are the three possible prefix states on one arm of this bordered
packet.  Iyama's source-map, ladder, and rejection calculus explains why a
two-resolution difference is the natural target.  It does not supply the
q-enumerator identity.

For the serially extended double fork, the exact square null relation gives

```text
q R_r(q) = [4]!_q Y_r(q) - [3]!_q X_r(q).                 (0.2)
```

The proposed positive and deletion smoothings are two-walk caps `T_4,T_3`.
Their already known two-walk profiles are

```text
T_4(r)=[6]_q[r+6]!_q,          T_3(r)=[5]_q[r+5]!_q.      (0.3)
```

Thus the desired formula is the skein-looking identity

```text
q R_r(q)=T_4(r)-T_3(r).                                   (0.4)
```

The deletion side is the literal `X` smoothing.  The load-bearing open cap
identity is

```text
[4]!_q Y_r = T_4(r).                                      (CAP4)
```

It holds for every exposed row in the exact `18`, `72`, and `360` row tables
(`r=0,1,2`).  It is false before the hidden row extensions are summed: in the
minimal case all `96` compatible pairs of full row states fail the putative
pointwise equality.  Consequently `(CAP4)` must be proved as a ladder/cap
transfer, not as a relabeling of individual line states or indecomposables.

This note records the exact Iyama dictionary, a proof of the smoothed cap's
terminal-fiber formula, and the precise remaining bridge.  It does **not**
claim that Iyama proves `(CAP4)`.

## 1. The two different rectangles

Consider the serial double fork

```text
2 -> v -> w -> 5,
     |    ^
     v    |
     3 -> ...       4 -> w,

(2->v->3)=0,        (4->w->5)=0,                            (1.1)
```

where the `3` arm is extended by `r` further direct arrows.  Its four maximal
strings are obtained by independently choosing the `2/3` arm at `v` and the
`5/4` arm at `w`.  Write them `W_ij`.  The valued intersection nerve is a
`K_{2,2}`: row intersections retain one `A_i`, column intersections retain
one `B_j`, and diagonal intersections retain only the central arrow `e`.

This is the square treated by the exact joint tensor in
`2026-07-13-1420-codex-adjacent-crossing-joint-square-tensor.md` and by the
minimal counterexample in
`2026-07-13-1450-codex-uncrossed-double-fork-counterexample.md`.

Iyama's rejection paper instead displays a translation-quiver rectangle.  In
the OCR text the small cases are introduced at

```text
references/derived/text/iyama-generalization-rejection-lemma.ocr.txt
lines 73--122,
```

and the general `n x m` rectangle is stated at lines `123--143`.  Reading the
`2 x 2` diagram with the stated translation convention gives `(0.1)`.  The
paper says that the small list “should” give the possibilities and postpones
their occurrence; the general rectangular family is then asserted for the
order setting.  This is not a classification theorem for quotient-closed
subcategories of a finite-dimensional algebra.

There is nevertheless a literal local mesh inside `(1.1)`.  At the right
fork `v->w<-4`, the four hereditary `A3` objects are

```text
S_w,       M_e,       M_f,       M_(e f^{-1}),              (1.2)
```

and the sink mesh contains the quotient rule

```text
{M_e,M_f}  ->  M_(e f^{-1}).                               (1.3)
```

This is the direct-sum Horn rule that a scalar single-module quotient model
would miss.  The double-fork square glues two such **bordered** packets along
the central arrow and then sums their external shells.

On the `f` boundary the three surviving column types are exactly

```text
X: S_4 absent,
Z: S_4 present and M_f absent,
Y: M_f present (hence the full prefix {S_4,M_f}).           (1.4)
```

The `g`-boundary state is washed out.  The complete square calculation gives
the rowwise relation

```text
q^2 Z + [2] X - [3] Y = 0.                                 (1.5)
```

Thus Iyama's four-point mesh is the local source of the binary Horn rule,
whereas `(1.5)` is its new q-weighted **bordered** shadow after the two shells
have been contracted.

## 2. Rejective trace and cancellation: what transfers and what does not

The TeX source of Iyama's higher Auslander paper is

```text
references/items/arxiv/math-0311281v1/source/CHAIN.tex.
```

The relevant exact statements are:

* lines `519--525`: right rejective means a monic right approximation, or a
  right adjoint whose counit is monic;
* lines `534--538`: for an Artin module category, right rejective is exactly
  factor-module closed, and the right approximation is the trace
  `X^- = sum im(Y->X)`;
* lines `590--615`: being both left and right rejective is much stronger and
  corresponds to a factor algebra;
* lines `704--744`: rejective chains compose and refine;
* lines `771--788`: the radical-image functor `F_C` controls a right
  cancellation; and
* lines `799--818`: a finite factor-closed subcategory admits successive
  right cancellations and a complete total right rejective chain.

These facts justify using trace shells and successive cancellation on an
actual quotient-closed category.  They do not make the four `W_ij` into four
rejectable indecomposables, and they do not imply that restriction fibers
have a common q-polynomial.  In particular, the full-row failure preceding
`(CAP4)` shows that no objectwise cancellation order can prove the desired
identity without a later ladder summation.

The order rejection paper supplies the corresponding AR-complex mechanism.
Its mesh operators

```text
phi^- = 1-theta^-+tau^-                                    (2.1)
```

are defined in
`references/derived/text/iyama-generalization-rejection-lemma.ocr.txt`,
lines `205--220`.  The Main Lemma at lines `438--572` rejects a summand from a
complex by a source map and changes its Euler vector by the corresponding
mesh term.  Successive rejection is developed at lines `590--718`, and the
terminal rejected object is proved independent of the legal rejection order
at lines `1063--1110`.

This is strong evidence for a two-resolution calculation.  It is still an
object/complex identity in a Grothendieck group.  The statistic
`C |-> q^{|C|}` on quotient-closed subcategories is nonlinear and is not an
additive character on Iyama's complexes.

## 3. The exact q-difference forced by the three channels

The right cap has aggregate column weights

```text
wt(X)=[3]!,              wt(Y)=q^2[3]!,
wt(Z)=q[3]!.                                                (3.1)
```

Let `X_r,Y_r,Z_r` denote the corresponding row contractions.  Multiply the
total contraction by `q` and use `(1.5)`:

```text
q R_r/[3]!
 =qX_r+q^3Y_r+q^2Z_r
 =qX_r+q^3Y_r+[3]Y_r-[2]X_r
 =-X_r+[4]Y_r.                                             (3.2)
```

This proves `(0.2)` at the square-transfer level.  It is already a genuine
rank-two cancellation: all three positive boundary sectors reduce to the
difference of two adjacent cap heights.

For the minimal exposed boundary, the five row types `R0,...,R4` of the
joint-square note give

```text
Y=(1, [4], (1+q^2)[5], [4]^2, [4](1+q^2)[5]).             (3.3)
```

The positive `A4`-overlap cap has the exact table

```text
T_4=[4]! (1, [4], (1+q^2)[5], [4]^2,
                 [4](1+q^2)[5]).                           (3.4)
```

Thus `(CAP4)` is a finite `5 x 1` boundary identity in the minimal packet.
The same equality holds after one and two serial row extensions.  It does
not hold conditioned on the full hidden row states, so `(3.4)` cannot simply
be inserted before the `w`-ladder is contracted.

## 4. What the positive smoothing really is

Replace the right dead fork by a two-step common tail.  The two maximal lines
are

```text
2 -> v -> w -> 5 -> u,
3-arm <- v -> w -> 5 -> u,                                 (4.1)
```

and they share the four-vertex overlap

```text
H=(v,w,5,u).
```

Call this two-walk algebra `B_r`, and let

```text
J=(w,5,u) subset H.                                        (4.2)
```

The arbitrary two-walk theorem gives

```text
R_Q(B_r;q)=[6]![r+6]!/[5]!=[6][r+6]!.                     (4.3)
```

There is a useful relative strengthening in this exact configuration.

> **Terminal `A3` fiber lemma.**  For every `E in L_Q(kJ)`, the normalized
> restriction fiber
>
> ```text
> G_r(E;q)=sum_(C in L_Q(B_r), C intersect ind J=E)
>              q^(|C|-|E|)
> ```
>
> is independent of `E` and equals
>
> ```text
> G_r(E;q)=[6][r+6]!/[4]!.                                (4.4)
> ```

### Proof

Use the repaired parabolic-gate proof of the two-walk theorem with entering
line `2-v-w-5-u`, overlap `H`, and the other line in `(4.1)` as the leaving
line.  The overlap word is `RRR`, so source deletion has no mutable outgoing
cut.  The entering-line Weyl label splits into its `S_5` overlap component
and a minimal `S_6/S_5` representative.  The latter contributes the common
complement-length factor `[6]`, independently of the leaving category and of
its restriction to `J`.

It remains to count quotient-closed categories on the leaving hereditary
line, conditioned on `J`.  Here `J` is a terminal direct subpath and its
boundary arrow is `v->w`.  The ordinary ORT left-parabolic decomposition
splits a Weyl label into its `S_4` terminal component and a minimal
`S_(r+6)/S_4` representative.  If the terminal component labels `E`, then

```text
|C|-|E|=Delta-ell(x),
```

so the normalized fiber is independent of `E` and has polynomial
`[r+6]!/[4]!`.  Multiplying by the entering factor `[6]` proves `(4.4)`.
The internal senses of the exterior `3` arm do not matter by the terminal
full-fiber wash, since `J` and the boundary arrow `v->w` remain fixed.

Finally `sum_E q^{|E|}=[4]!`; hence `(4.4)` recovers `(4.3)`.  In the base
case the common fiber coefficients are

```text
(1,3,6,10,15,20,23,24,23,20,15,10,6,3,1),                (4.5)
```

which are exactly the normalized `Y`-channel coefficients.

The missing step in `(CAP4)` is therefore extremely precise:

```text
original bordered-fork Y fiber
       -- q-preserving ladder transfer -->
empty (equivalently any) terminal-A3 fiber of B_r.          (4.6)
```

A naive support relabeling—send the `4` branch to the extra `u` ladder
layer—does not preserve the closed-set family, even though it preserves the
free module count.  The transfer in `(4.6)` must include the conditional
mesh/0-Hecke carrier move across the hidden `w` extension.

## 5. Tau ladders: an exact analogy, not a proof by citation

The local text for *Tau-categories I* is

```text
references/derived/text/iyama-tau-categories-i.txt.
```

The Radical Layers Theorem at lines `783--863` makes a right ladder compute
successive radical layers.  Invertible ladders and their trace reversal are
given at lines `1107--1150`; in particular line `1148` gives the reversal
`Tr(J^iL)=J^(n-i)M` for an invertible pair.  The recursion theorem at lines
`1365--1398` states

```text
Y_1=(theta^+Y_0-X_0)_+,
Y_n=(theta^+Y_(n-1)-tau^+Y_(n-2))_+,                       (5.1)
```

and removes the positive truncation exactly for an essential ladder.

Equation `(0.4)` should be read as a q-enumerative analogue of the essential
part of `(5.1)`:

```text
next/positive smoothing T_4
 minus translated/back smoothing T_3.                      (5.2)
```

The exceptional `Z` sector is the bordered correction eliminated by the
mesh relation `(1.5)`, much as the nonessential summand `U_n=X_n-Z_n`
measures the failure of the untruncated ladder recursion in Iyama's formula.
This is a mechanism-level dictionary only.  No functor from Iyama's ladder
complexes to quotient-closed-set enumerators has been constructed, and
Iyama's papers contain neither `(1.5)` nor `(CAP4)`.

There is also a hard obstruction to interpreting `(5.2)` as an invertible
Nakayama-pair symmetry on closure states.  After an asymmetric arm extension
the direct and opposite square tensors have ranks `2` and `3`.  Hence no
invertible state-space gauge or pointwise transpose can implement the
duality.  What can survive is only the aggregate two-resolution Euler
difference after the cap is attached.

## 6. Next exact tasks

1. Prove `(4.6)` by a finite conditional braid/mesh identity and show that it
   propagates along the serial arm.  The equality must be formulated after
   summing the hidden `w` extension, since full-row conditioning is false.
2. Construct the reflected cap identity.  On the opposite side the short
   fork produces five row classes rather than the three `X,Z,Y` column
   classes, so transposing `(3.3)` is not enough.
3. Only after both cap transfers are proved may `(0.4)` be used as an
   all-`r` proof of OP for the serial double-fork family.

## Proposed ledger changes

None without owner instruction.  The Iyama comparison and the terminal
`A3` fiber lemma are proved here.  Keep `(CAP4)`, its reflected analogue, and
the resulting all-arm double-fork OP statement open; record only the exact
bounded row-table checks if this note is later consolidated.
