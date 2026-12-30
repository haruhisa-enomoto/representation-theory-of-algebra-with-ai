Date: 2026-07-17T19:55:02+09:00
Agent: codex
Type: synthesis
Strand: representation-directed OP proof simplification
Campaign: complete proof-simplification campaign
Related strands: Hom-matrix closure, AR orbit words, Coxeter cancellation

# Final audit of the simplified representation-directed OP proof

## Verdict

The simplified proof is **valid in its exact stated scope**:

> If `A` is a basic finite-dimensional representation-directed algebra over
> an algebraically closed field, then
>
> ```text
> R_Q(A;q)=R_S(A;q)=sum_(u<=w_A) q^(N-ell(u)),
> ```
>
> where `N=|ind A|`, `w_A` is represented by a reduced word obtained from the
> Auslander--Reiten quiver, and `<=` is Bruhat order.

The result remains `proved/agent`, independently reproved.  It is not an
owner-checked proof and it does not settle OP for arbitrary
representation-finite algebras.

The campaign found a genuine simplification, not just new notation:

1. the closure converse no longer uses Zwara's degeneration theorem or orbit
   dimensions;
2. the three former matrix-sign packages are replaced by one
   complementary-basis theorem;
3. the general row automaton is replaced by one first-cancellation identity;
4. the auxiliary coefficientwise mesh grading is omitted from the proof of
   the rank-polynomial theorem.

No credible further shortening survived the audit.  The remaining difficult
steps are the factor-category strictness argument and the missing-neighbor
check at first Coxeter cancellation.  Suppressing either one would hide a
real implication rather than simplify it.

## 1. Final dependency chain

Let

```text
H_(X,Y)=dim_k Hom_A(X,Y),       K=H^(-1).
```

For a kept set `E subset ind A`, put `D=(ind A)-E` and form the matrix `M_D`
by using the identity column at positions in `E` and the corresponding
column of `K` at positions in `D`.

The final proof has three links.

```text
actual quotient closure
        iff M_D^(-1) is entrywise nonnegative
        iff D is the greedy-left reduced support of the element it spells
        iff D represents one element u in the Bruhat interval [e,w_A].
```

For `A^op`, the Hom matrix is transposed and the AR word is reversed.
Greedy-left in the reversed word is greedy-right in the original word.  Each
Bruhat element therefore gives one quotient-closed complement and one
submodule-closed complement, both of size `N-ell(u)`.

The representation-theoretic and Coxeter-theoretic interfaces are separated
as follows.

- **Closure lemma.** `E` is quotient-closed if and only if
  `M_D^(-1)>=0`.
- **Greedy complementary-basis theorem.** For the full AR orbit word,
  `M_D^(-1)>=0` if and only if `D` is its greedy-left reduced support.
- **Bruhat conclusion.** The reduced supports in the full reduced word are
  exactly the elements below `w_A`, and passage to `A^op` exchanges left and
  right greediness.

## 2. Audit of the closure lemma

The new proof in
`2026-07-17-193457-ar-mesh-two-sided-hom-rigidity-removes-zwara.md` was
checked line by line independently.

### 2.1 AR symmetry and two-sided Hom rigidity

For a nonprojective indecomposable `X`, its almost-split sequence gives

```text
K e_X=e_X-[theta X]+e_(tau X).
```

Applying `Hom(Z,-)` and `Hom(-,Z)` to the same almost-split sequence gives
the stronger orientation check

```text
K e_X=K^T e_(tau X).                                   (2.1)
```

If `Y` is indecomposable, `T` has no `Y` summand, and

```text
[X,T]<=[X,Y] for every indecomposable X,
[P,T]= [P,Y] for every indecomposable projective P,
```

put `v=e_Y-[T]` and `d=Hv`.  The projective coordinates of `d` vanish, so
(2.1) gives

```text
v=Kd=K^T sum_(X nonprojective) d_X e_(tau X).
```

Thus `H^T v>=0`; incoming Hom dominance becomes outgoing Hom dominance.
For any indecomposable summand `Z` of `T`, both `Hom(Z,Y)` and `Hom(Y,Z)`
are nonzero.  Since `Z` and `Y` are distinct, this is a forbidden directed
cycle.  This proves the required rigidity without degeneration theory.

The audit checked decomposable `T`, repeated summands, `T=0`, disconnected
algebras, and the right-module transpose convention.  No case is missing.

### 2.2 Direct sums and the full trace

For `Y`, the full trace

```text
t_E(Y)=sum_(X in E, f:X->Y) im f
```

is the image of a map from a finite direct sum of objects of `E`.  If `E` is
quotient-closed, the trace is in `add E`.  This gives the nonnegative upper
block of `M_D^(-1)`, and the factor Hom spaces give the nonnegative Schur
block.  The proof therefore tests quotients of arbitrary finite direct sums,
not merely quotients of one indecomposable at a time.

Conversely, block nonnegativity constructs a formal trace object `T_Y` in
`add E`.  If a Schur column missed every surviving original projective, the
two-sided Hom-rigidity lemma would identify `T_Y` with the outside
indecomposable `Y`, a contradiction.  Hence the row

```text
y=(indicator of surviving old projectives)^T S
```

is strictly positive.

### 2.3 Factor category and actual closure

Iyama's factor theorem makes `(mod A)/[add E]` a finite `tau`-category.  Its
mesh is the principal mesh on `D`, except for the stated possible
zero-middle correction.  The identity `yK_DD=alpha_D^T` excludes that
correction: a surviving translation with zero middle would give
`y_X+y_(tau X)=0`.

The factor category is Hom-finite and, with an additive generator, is
equivalent to `pr Gamma` for a finite-dimensional algebra `Gamma`.  Also
`End_bar(X)=k`: a nonzero scalar identity cannot factor through `add E`
unless `X` is a summand of `add E`.  The positive right additive function
`y` therefore satisfies the exact hypotheses of Iyama's strictness theorem.
Strictness gives

```text
H_bar K_DD=I,        H_bar=S.
```

Finally,

```text
Hom_bar(A,Y) ~= Y/t_E(Y).
```

Its positive dimension says that no outside indecomposable is generated by
`add E`.  Hence no quotient of any finite direct sum from `E` has an outside
summand, which is actual quotient closure.  Duality gives
`U_(A^op)=V^T` and `S_(A^op)=S^T`, so the submodule statement has the correct
transpose.

This audit found no mathematical correction.  The four clarifications in the
preceding paragraphs are included explicitly in the final self-contained
proof.

## 3. Audit of the AR-word and interval-mesh part

The compressed proof in
`2026-07-17-193850-greedy-complementary-basis-proof-compression.md` was split
between two independent audits.

### 3.1 Intrinsic ladders

The translation-quiver argument uses only actual AR data.  Every `tau`-orbit
is path-totally ordered.  Translation propagates an arrow between two orbits
into one alternating ladder.  A loop, a second parallel ladder, or a second
antiparallel ladder produces a directed cycle.  ASS Proposition IV.4.9 rules
out literal multiple arrows in the representation-finite algebraically
closed scope.  Therefore the orbit graph is simple and every adjacent
two-letter projection alternates except at its two ends.

The audit specifically rechecked the antiparallel case filed in
`2026-07-17-170853-opposite-orbit-ladders-exclusion-correction.md`.  No global
embedding in a repetition quiver is used.

### 3.2 Split runs and separated edges

Intersecting a selected support `D` with each old `tau`-orbit and splitting
at omitted vertices gives maximal selected runs.  The split word is
interval-alternating and its local mesh is exactly `K_DD`.

If the old-label subword is reduced, first connect every split run over
adjacent old labels.  The map from run generators to old generators is a
Coxeter homomorphism and length cannot increase, so the complete-blow-up run
word is reduced.  Each added edge not represented by an actual ladder joins
two separated run intervals.  Deleting such an edge preserves reducedness:
write the word as `uv`, with all occurrences of one endpoint in `u` and of
the other in `v`; `v` is a factor of a reduced expression and is reduced,
and the root calculation across the cut stays positive.  This supplies the
implicit sentence missing from the first compressed draft.

### 3.3 Interval-word inverse positivity

For an interval-alternating word `Q`, the inversion roots satisfy the exact
mesh telescope.  Root height is a positive right additive function when `Q`
is reduced.  The standard unvalued mesh category is finite and acyclic,
hence Hom-finite; its additive hull is `pr End(T)^op`.  Iyama's theorem thus
applies and gives `K_Q^(-1)>=0`.

Conversely, at the first nonreduced position, pairing the new inverse column
with the positive height defect of the preceding reduced prefix forces a
negative entry in a first-occurrence row.  Adding later positions to an
upper-unitriangular matrix preserves this leading inverse block.  Hence

```text
Q reduced iff K_Q^(-1)>=0.                              (3.1)
```

For the full AR word, `K^(-1)=H>=0`, so the full word is reduced.  If an old
support `D` is reduced, the split-run construction and (3.1) give
`K_DD^(-1)>=0`.

No coefficientwise auxiliary grading is used here.  It remains a stronger
result in claim 122 but is not needed for graded OP; the variable `q` in OP
records the size of the kept subcategory, not a mesh-path degree.

## 4. Audit of complementary-basis transport

For

```text
psi_a(x)=(M_D^(-1))_(a,x),
```

the column equation gives the exact local recurrence

```text
psi_a(x)=delta_(a,x)                                      if x notin D,
psi_a(x)=delta_(a,x)+sum_middle psi_a(r)-psi_a(p(x))      if x in D.
```

The difficult step compares this pruned recurrence with the honest Coxeter
root walk.  At an unselected occurrence the pruned walk erases a coordinate;
at a selected occurrence with a missing neighboring orbit it omits that
neighbor.  The product-difference identity gives, at output `x`,

```text
psi_a(x)=honest_a(x)
 -sum_(unselected e<x)c_e psi_e(x)
 -sum_(missing-neighbor p<x)d_p psi_p(x)
 -d_x.                                                   (4.1)
```

The final `-d_x` is mandatory and incorporates
`2026-07-17-171410-event-expansion-output-index-correction.md`.

At a first Coxeter cancellation, the honest root immediately before `x` is
the simple root labelled by `x`.  A missing neighboring orbit lies wholly on
one side of the current mesh window.  If it has not begun, its coordinate is
zero; if it has ended, its coordinate is frozen, and a nonzero frozen
coordinate would prevent the terminal root from being simple.  Therefore
every `d_p` through the output, including `d_x`, is zero.  Before cancellation
all erased nonzero coordinates are positive, so (4.1) becomes

```text
psi_a(x)=-1-sum_e c_e psi_e(x),       c_e>0.             (4.2)
```

Strong Exchange now proves both directions:

- a nonreduced selected support has an internal selected start whose suffix
  first cancels, and (4.2) forces a negative entry;
- a reduced but nongreedy support has an unused canceling start, and (4.2)
  again forces a negative entry;
- for a greedy-left support, every unused start followed by the selected
  suffix is reduced, so interval-word positivity supplies every remaining
  row of `M_D^(-1)`.

Thus

```text
M_D^(-1)>=0
  iff D is the greedy-left reduced support of the element it spells. (4.3)
```

The signs, block inversion, output index, internal/noninternal cancellation
cases, and opposite-algebra reversal were all independently rechecked.  No
gap was found.

## 5. Adversarial-checklist discharge

1. **Direct sums:** the full trace is used; inward `A3` detects the failure of
   the indecomposable-only shortcut.
2. **Handedness and grading:** rows of `H` are Hom sources, `A^op` transposes
   `H`, and a support of size `ell(u)` has kept complement of size
   `N-ell(u)`.
3. **No equivalent gap:** matrix positivity is proved equivalent to actual
   closure, and complementary-basis positivity is proved equivalent to a
   unique greedy support.
4. **Literal scope:** every theorem statement retains basic,
   finite-dimensional, representation-directed, algebraically closed scope.
   Computations are labelled as checks only.
5. **Actual AR realizability:** the word and mesh come from the actual AR
   quiver.  Algebraic closedness gives division rings `k`; ASS removes
   multiple arrows; projective boundary columns are retained.
6. **Controls:** `A2`, inward `A3`, the old-label folding word, and the exact
   nonhereditary `D5` model were checked.  The previous complete audit covers
   the hereditary `D4`, lollipop, crossing, and double-fork interfaces.
7. **Composition and termination:** no unproved local rewriting system is
   used.  First bad positions exist in a finite word, and Strong Exchange
   supplies the needed cancellation.
8. **Chain-level claims:** no Euler-characteristic surrogate is used.
   Strict mesh sequences supply the actual Hom exactness where required.
9. **Canonicity:** each Bruhat element has unique leftmost and rightmost
   supports.  Changing the AR linear extension swaps commuting adjacent
   generators and transports the same module supports.
10. **Closure notions:** ambient quotient closure, factor-category Hom, and
    strict factor meshes are kept distinct until the trace-recovery step.
11. **Empirical scope:** the `D5` and word enumerations are regressions, not
    universal evidence.
12. **Records:** final evidence uses filenames and stable claim IDs.
13. **Boundaries:** the proof uses the full projective-radical columns; it does
    not replace a marked principal restriction by an unmarked smaller AR
    quiver.
14. **No Gale shortcut:** no unreconciled sign reorientation or matroid
    duality is used.

## 6. Simplification saturation

The following alternatives were tested far enough to decide whether they
shorten the proof.

- **Degeneration/Hom order:** replaced successfully by the AR identity
  `K e_X=K^T e_(tau X)` and two-sided Hom rigidity.
- **Rejective determinant and ambient coverage:** unnecessary; Hom-compatible
  unitriangularity gives every principal determinant, and the factor
  strictness argument gives closure.
- **Run splitting alone:** false as a replacement for old-label cancellation.
  In the `A3` word `(1,2,3,1,2,1)`, positions `{1,6}` give two split labels
  and `K_DD=I`, although the old word is `s_1s_1`; a negative off-diagonal
  complementary-basis entry is still required.
- **Fixed root configurations or positive distinguished subexpressions:**
  they choose greedy supports but lose occurrence-level coordinates and the
  birth/death of neighboring orbit edges.
- **Direct pivot induction:** each new column is a difference of nonnegative
  columns; without strictness or cancellation transport it has no sign.
- **Bounded braid or slide sorting:** already refuted by the unbounded exchange
  examples in claim 120.
- **Global repetition-quiver embedding:** not implied by the local translation
  axioms and unnecessary after the intrinsic ladder theorem.
- **Removing Iyama strictness:** the available direct path/Green expansions
  reconstruct a longer version of the same exactness argument.  The checked
  theorem is the shorter honest input.
- **Known direct literature theorem:** an arXiv and local-source check found
  Oppermann--Reiten--Thomas only in the hereditary path-algebra scope
  (`kQ` for acyclic `Q`; source lines 245--282).  No exact theorem subsuming
  the representation-directed result was found.  This is a targeted negative
  search, not a claim of exhaustive bibliographic nonexistence.

The shortest checkable endpoint is therefore two named lemmas plus Bruhat:
the closure/complementary-basis lemma and the greedy complementary-basis
theorem.  Combining them into a cosmetic mega-lemma would shorten the table
of contents but not the proof.

## 7. Exact checks and literature inputs

The deterministic nonhereditary `D5` script was rerun:

```text
SUBCAT_RESEARCH_ROOT=<local-path> \
  uv run python \
  experiments/op-invariance/representation_directed_d5_bruhat_control.py
```

Its committed JSON and Markdown outputs were unchanged.  It again verifies
492 compatible AR readings and 840 closed sets on each side.  Exact subset
enumeration for the words `(1,2,1)`, `(1,2,3,1,2,1)`, and `(0,1,0,2,0)`
gave respectively `6`, `24`, and `18` nonnegative complementary bases, exactly
the greedy-left supports.  These checks certify conventions only.

The final proof retains these literature inputs.

- ASS, *Elements of the Representation Theory of Associative Algebras I*,
  Proposition IV.4.9: no multiple AR arrows for a representation-finite
  algebra (`assem-simson-skowronski-elements-I.txt`, lines 10204--10229).
- Iyama, *tau-Categories I*, mesh categories of `tau`-species are
  `tau`-categories (`iyama-tau-categories-i.txt`, lines 302--315).
- Iyama, *tau-Categories II*, additive factors and the restricted-mesh rule
  (`iyama-tau-categories-II.txt`, lines 395--436).
- Iyama, `TAU4new.tex`: a finite `pr Gamma` `tau`-category with a positive
  right additive function is strict (lines 403--405, 454--467, 555--557).
- Bjorner--Brenti, *Combinatorics of Coxeter Groups*: the root/length
  criterion, Strong Exchange/Deletion, and the Bruhat Subword Property
  (`bjorner-brenti-combinatorics-coxeter-groups.txt`, lines 1208--1256,
  2006--2010, and 5473--5485).

Zwara's theorem remains a checked historical alternative but is no longer a
dependency of the proof.

## Proposed ledger changes

- Add the two-sided Hom-rigidity lemma as durable claim 125 at
  `proved/agent` status.
- Rewrite claim 93's proof description to use claim 125 and Iyama factor
  strictness; remove Zwara as a load-bearing status component while retaining
  it as historical alternative evidence.
- Present claim 123 canonically as the greedy complementary-basis theorem and
  retain the former killed-Green notes as detailed proof lineage.
- Add the final self-contained proof and owner-facing report to claim 124
  without changing its `proved/agent` status or scope.
- Close the simplification campaign, remove its active state, and retain the
  universal OP question as open.
