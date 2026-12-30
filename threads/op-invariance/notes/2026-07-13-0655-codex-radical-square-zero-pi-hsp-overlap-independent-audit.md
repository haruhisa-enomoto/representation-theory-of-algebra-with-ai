Date: 2026-07-13 06:55 JST
Agent: codex
Type: correction

# Independent audit of the radical-square-zero PI/HSP overlap

## Verdict

I independently reconstructed the argument in
`2026-07-13-0641-codex-radical-square-zero-pi-hybrid-overlap.md`, with
`2026-07-13-0647-codex-radical-square-zero-hsp-scope-correction.md` treated
as a mandatory correction.  In the stated scope

```text
k algebraically closed,  A=kQ/J^2 basic and representation-finite,
```

the corrected conclusion passes:

```text
PI-AR overlap = HSP-AR overlap
              = radical-square-zero Nakayama algebras
              = products of isolated-vertex, directed-path, and
                directed-cycle components.
```

Loops are directed cycles of length one and are included.  The finalized
HSP theorem has no acyclicity hypothesis, so directed cyclic components are
included on both the PI and HSP sides.

The 06:41 note is not safe to cite alone: its Section 4 conclusion that
HSP-AR selects only acyclic/path components is false, and its
"multiplicity-free" wording is not the finalized HSP hypothesis.  When it
is cited jointly with the 06:47 correction, no mathematical defect remains.

## 1. Exact source check for the simple-wall almost-split sequences

Use right modules.  For an arrow `a:i->j`,

```text
rad P_i = direct_sum_(a:i->j) S_j,
```

so the first term of the minimal projective presentation of a
nonprojective `S_i` is

```text
P_1 = direct_sum_(a:i->j) P_j.
```

Auslander--Reiten--Smaloe, *Representation Theory of Artin Algebras*,
Chapter V, Proposition 2.5 and its proof construct the almost-split sequence
ending at a simple from this presentation and explicitly identify

```text
0 -> DTr S_i -> nu(P_1) -> nu(P_i)
```

as the minimal injective copresentation.  Chapter V, Proposition 3.5 says
that when `J^2=0` the middle term of the almost-split sequence ending at a
nonprojective simple is injective and its left map is an injective envelope.
The first map in the displayed minimal injective copresentation is also an
injective envelope, so uniqueness of injective envelopes identifies the
middle with

```text
nu(P_1) = direct_sum_(a:i->j) I_j.
```

Dualizing gives the starting-simple formula.  Thus the exact sequences are

```text
0 -> tau S_i -> direct_sum_(a:i->j) I_j -> S_i -> 0,
0 -> S_j -> direct_sum_(a:i->j) P_i -> tau^(-1) S_j -> 0.
```

The checkable local source is
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`:
lines 7620--7654 for Propositions 2.5--2.6 and the minimal
projective/injective construction, and lines 7900--7920 for Proposition
3.5 and the injective-envelope/projective-cover assertion.  This verifies
actual direct-sum middles with multiplicity; it is stronger than merely
reading the unvalued AR arrows.

## 2. Finite type and parallel arrows

ARS Chapter X, Theorem 2.6 states that a radical-square-zero algebra is
representation-finite exactly when its separated quiver is a finite
disjoint union of Dynkin diagrams; see the same OCR file, lines
17329--17343.  In the present algebraically closed, unvalued scope, two
parallel arrows give a Kronecker double edge in the separated quiver and
are therefore impossible.  Equivalently, killing all other vertices and
arrows gives a representation-infinite Kronecker quotient (and two loops
give the analogous local square-zero quotient).  A single loop is harmless:
it becomes one `A_2` edge between the two separated copies of its vertex.

## 3. Branching forces failure of both local hypotheses

Suppose `i` has at least two outgoing arrows.  The first sequence above has
a decomposable middle.  For every arrow `i->j`, the injective `I_j` is
nonsimple and its top contains `S_i`.  If `I_j` were projective, its simple
top would force `I_j` to be `P_i`.  But `P_i` has composition length at
least three because `rad P_i` contains at least two arrow simples, whereas
`I_j` would have simple top and simple socle and hence length two.  This is
impossible.  Therefore the decomposable middle has no
projective-injective summand.  It violates PI-AR and also the finalized HSP
alternative "indecomposable, or all indecomposable summands
projective-injective."

The dual starting-simple sequence gives the same conclusion when a vertex
has at least two incoming arrows.  This argument includes a loop together
with an entrance or exit: the loop counts once in the relevant degree and
the same length contradiction applies.  Hence either local hypothesis
forces

```text
indeg(i) <= 1 and outdeg(i) <= 1 for every vertex i.
```

## 4. Degree at most one gives exactly the PI class

Conversely assume the displayed degree condition.  The separated graph is
a matching.  Equivalently, one may split any module vertexwise as

```text
M_i = im(f_previous) direct_sum H_i direct_sum C_i,
```

where `ker(f_next)=im(f_previous) direct_sum H_i` and `f_next` restricts to
an isomorphism from `C_i` onto its image.  This decomposes every module into
simple blocks and length-two arrow blocks.  The same argument for a loop is
the usual decomposition of a square-zero operator into Jordan blocks of
sizes one and two.  Thus the only nonsimple indecomposables are the arrow
modules `E_a`.

For `a:i->j`, uniqueness of the exit from `i` and entrance into `j` gives

```text
E_a=P_i=I_j.
```

Every nonsimple indecomposable is therefore projective-injective.  It cannot
be the end term of an almost-split sequence, so the simple-wall formulas
exhaust all almost-split sequences and reduce to

```text
0 -> S_j -> E_a -> S_i -> 0.
```

Every middle is one projective-injective.  Hence PI-AR holds, and so does
the local HSP hypothesis.  This proves both converses without using the
global HSP-to-PI collapse from the translation-quiver theorem.

Finally, a finite connected quiver with incoming and outgoing degrees at
most one is an isolated vertex, a consistently oriented path, or a
consistently oriented cycle.  This is exactly the radical-square-zero
Nakayama condition: all indecomposable projectives and injectives are
uniserial.

## 5. Cycles and the mandatory scope correction

For a directed cycle with arrows `i->i+1`, the almost-split sequences are

```text
0 -> S_(i+1) -> E_i -> S_i -> 0.
```

Their irreducible maps concatenate to an oriented AR cycle of twice the
length; for a loop this is `S_i -> E_i -> S_i`.  Thus the AR-cycle
calculation in Section 4 of the 06:41 note is correct.  What is false there
is using that calculation to remove cycles from HSP-AR.  The finalized
HSP-TQ/HSP-AR theorem in
`2026-07-13-0634-codex-hybrid-singleton-pi-branching-tq-op.md`, independently
audited in `2026-07-13-0648-codex-hybrid-singleton-pi-independent-audit.md`,
does not assume acyclicity.  The 06:47 correction therefore restores the
exact conclusion: paths and cycles alike lie in both overlaps.

This is only an overlap classification.  It does not replace the stronger
already-audited OP theorem for every representation-finite
radical-square-zero algebra.

## Proposed ledger changes

None without owner instruction.  If the overlap is later recorded, cite the
06:41 proof, the mandatory 06:47 correction, and this independent audit
together; never retain the superseded acyclic/path-only HSP sentence.
