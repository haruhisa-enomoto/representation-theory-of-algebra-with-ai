# Paper gaps versus primary mathematical evidence

Date: 2026-08-02 13:03:13 JST
Agent: Codex
Type: focused proof and evidence audit

## Scope

This audit answers whether the mathematical objections found by the
independent referees of `paper/op_conjecture/` also invalidate the canonical
claims in `threads/op-invariance/CLAIMS.md` or their cited proof records.
It compares the current paper with the primary evidence for:

- the bottom- and top-degree equalities through four (`op-invariance:7`);
- the representation-directed theorem (`op-invariance:14`);
- the radical-square-zero theorem (`op-invariance:2`);
- the factor-ladder input used at top degree four;
- the cofinite-two boundary argument;
- the compact normal/conormal classification; and
- the convex-geometry and rejective-chain inputs.

This is not an owner check and does not upgrade any `proved/agent` claim.
No manuscript source is changed here.

## Verdict

The concrete gaps identified in the current paper do **not** produce a new
gap in the canonical mathematical claims.  In every case, the missing or
incorrect paper step has a fuller repair in an existing primary proof or
audit record.  Therefore no claim is downgraded to `unverified`, `disputed`,
or `open`.

The most important distinction is at top degree four.  The paper's hook
lemma is false as written, but the exact same omission had already been
identified and corrected in the primary thread.  Moreover the theorem has
two primary proof routes:

1. the older computer-assisted R1--R11 hook-exclusion package, with an exact
   finite certificate and an independent adversarial audit; and
2. the later computer-free proof, which avoids the strongest exclusions by
   retaining and balancing the two hookless `F` and `T` configurations.

The older audit proves the theorem through the first route; it should not be
described as an audit of every detail of the later `F/T` proof.  The later
proof nevertheless already contains the missing nonprojective-middle
condition and the signed formulas which were corrupted or compressed in the
paper.  Thus the theorem remains `proved/agent`; only the present paper proof
needs repair before it is self-contained.

## 1. Top degree four

### 1.1. The referee counterexample was already known in the primary thread

The paper defines a hook without requiring its middle vertex to be
nonprojective.  For `A=k(1→2→3)`, the triple

```text
S₃=P₃ → M₂₃=P₂ → S₂
```

satisfies the paper's displayed conditions, while the ladder reaches the
deleted projective `M₂₃` and therefore does not die prematurely.

This is exactly the defect recorded in
`2026-07-13-0350-codex-acyclic-hook-definition-scope-correction.md`:

```text
x→u→w,  τw=x,  N_D⁻(u)={x},  N_D⁻(w)={u},  u∉P.
```

That correction explains why the reverse implication fails when `u` is
projective and verifies that every hook produced by a genuinely dying ladder
has nonprojective middle.

The preferred later proof
`2026-07-13-2151-codex-simple-corank4-proof.md` incorporates this condition
twice:

- in its marked-hook definition in Section 2; and
- in its admissible-mesh-hook definition in Section 3.

Consequently the `A₃` example refutes the paper's Lemma A.2 as written, but
does not refute the primary hook lemma or `op-invariance:7`.

### 1.2. The signed count is present in the primary proof

The paper's unsigned displays and ambiguous short cases are not inherited
from the primary proof.  The latter explicitly defines

```text
E = −M₂−M₃+M₅+M₆
```

and writes the long and short boundary sums with their negative corner
terms.  It also separates:

```text
K₄ = W₄^{tot}−B₄+F₄+T₄.
```

Here hook incidences contribute `W₄^{tot}`, double hooks are corrected by
`B₄`, and the hookless deaths are the classified `F` and `T` sets.  The proof
identifies the unique data used to count them:

- an `F` set has its unique `τ`-fixed center, partner orbit, and wall chain;
- a `T` set has the exceptional foreign hook/satellite contact isolated in
  the return trichotomy; and
- mixed counting is excluded by the hookless classification before the
  incidence formula is applied.

The fixed-strip argument matches `F` by cyclic rises and falls.  The
decorated-Stokes argument restores the single deleted `M₅` contribution at a
`T` tangency and matches all other signed boundary terms.  These are genuine
proof steps in the primary note, not labels standing for an absent
calculation.  They remain technically difficult and should be expanded in a
paper appendix, but the referee's sign and uniqueness objections do not
identify a missing primary lemma.

### 1.3. Rooted balance and factor ladders have separate proofs

The rooted/corooted inclusion-exclusion is proved in the primary corank-four
note by source strongly connected components, the forced region
`W∪N⁻(W)`, and mesh rotation.  The longer independent corank-four audit
`2026-07-13-0415-codex-corank4-complete-assembly-independent-audit.md`
reconstructs this reduction explicitly, including the support-along-a-ladder
argument.

The factor-ladder dictionary is independently established in
`2026-07-12-1718-codex-factor-hom-correction-and-ladder-law-audit.md` and
`2026-07-12-1725-claude-ladder-reading-answers.md`.  Those notes separately
prove:

```text
M/t_K(M) ≅ ((mod A)/[add K])(A,M),
```

match Iyama's factor-category `τ`-structure and radical-layer recursion to
the exact source locations, prove termination, and deduce that the complement
is quotient-closed exactly when every deleted object's ladder reaches an
original deleted projective.  The paper's bundled Iyama citation is therefore
a paper-level citation compression, not an absent primary input.

### 1.4. Evidence chronology

The older corank-four route is the package culminating in
`2026-07-13-1947-codex-rank4-corank4-consolidated-proof.md`, with the exact
`6,837`-pattern certificate and the independent audit
`2026-07-13-0415-codex-corank4-complete-assembly-independent-audit.md`.
It uses stronger R1--R11 exclusions and obtains a hook-only count.

The later note `2026-07-13-2151-codex-simple-corank4-proof.md` is a different,
computer-free proof.  Rather than relying on the strongest exclusions, it
allows the `F/T` boundary configurations and proves that their contributions
balance.  Therefore:

- the older audit remains independent evidence for the *theorem*;
- it is not an independent line-by-line audit of the later `F/T` proof; and
- the later proof remains `proved/agent`, which is already the status recorded
  by claim 7.

For the arbitrary-field clause with all AR valuations `(1,1)`, the field-free
factor-ladder analysis in the 1718/1725 notes and the residue-division-ring
audit in `2026-07-13-0452-codex-valued-corank4-independent-adversarial-audit.md`
remain applicable.  The later `F/T` proof uses only coefficient-one mesh
multiplicities, arrow occurrences, `τ`-incidence, composition length, and the
Artin-algebra no-loop/no-sectional-cycle inputs.  It uses no scalar mesh
normalization or equality of residue division rings with the base field.
Thus the valuation-`(1,1)` scope in claim 7 remains supported.

### 1.5. Status

No mathematical downgrade of the top-four clause is justified by the
referee reports.  The paper's proof must be repaired, and the cleanest
computer-free presentation is not independently certified line by line, but
the canonical theorem remains `proved/agent` through the combined primary
package.

## 2. Bottom degree four

The two concrete mistakes in the paper and its latest short handoff are
already repaired in the source package.

1. In the loop-plus-two-cycle case,
   `2026-07-13-0455-codex-bottom-rank4-via-small-torsionless-core.md`
   obtains proper embeddings in both directions and uses the correct
   contradiction

   ```text
   ℓ(P₂)<ℓ(P₁)<ℓ(P₂).
   ```

   The independent audit
   `2026-07-13-0507-codex-bottom-rank4-independent-adversarial-audit.md`
   repeats this argument.
2. The same two notes give the exact Peirce/radical calculation.  They do not
   claim that all named products vanish merely “by endpoints”; instead they
   place the surviving `e₁J³e₁` part inside `xJ²+abJ`, use the unit `1−s`,
   and prove that `ab` survives in the six-dimensional
   representation-infinite factor.

The lollipop evidence is also fuller than the paper.  The 0507 audit lists all
indecomposables, gives explicit matrices for `L₁`, writes the Hom equations,
and recomputes the trace and joint-kernel closures.  The later
`2026-08-01-004106-faithful-core-bottom-coefficient-repair-independent-audit.md`
checks that these connected calculations do not depend on the refuted
three-set classification.  Finally,
`2026-08-01-224013-pointwise-faithful-proof-bottom-level-four.md` removes the
old disconnected induction entirely by proving faithful degree-four equality
factor by factor and summing over annihilators.

Thus bottom degree four has no newly identified primary gap.  The paper should
recover the exact older arguments and move the finite lollipop verification to
an appendix, as directed by the owner.

## 3. Representation-directed theorem

The circularity in the paper's Lemma 6.2 is absent from the current primary
proof `representation-directed-graded-op-categorical-proof.tex`.

Its lemma “Effective restricted lifting” assumes only

```text
μ_D(a,M)≥0  for every module M and every retained row a∉D.
```

After choosing `i∉D` and putting `D'=D∪{i}`, restriction and independence of
representable classes give

```text
μ_{D'}(a,M)=μ_D(a,M)  for a∉D'.
```

This is exactly the hypothesis needed to apply induction to `D'`.  The later
coefficient `v=μ_D(i,V)` is nonnegative because `i` is retained for `D`.
Full effectivity is used only later in the main equivalence, after the lifting
lemma has been proved.  Hence there is no appeal to quotient closure and no
circularity.

The same repair is audited in
`2026-07-20-132807-streamlined-claim124-proof-audit.md`, which reconstructs
the restricted-Yoneda induction, the AR-duality contradiction, row transport,
first cancellation, sorting, and the Bruhat assembly.  The older complete
audit `2026-07-17-185208-representation-directed-graded-op-complete-proof-audit.md`
provides a separate proof architecture.  Therefore claim 14 remains
`proved/agent; independently reproved by agent`.  The paper simply copied an
older, stronger hypothesis into the lemma.

## 4. Other mathematical referee concerns

### 4.1. Normal modules

The paper's one-line converse is compressed, but the primary argument is
complete.  In
`threads/op-conjecture-paper/notes/2026-07-30-214357-compact-pretorsion-normal-module-classification.md`,
a normal basic module is exactly an inclusion-minimal finite generating set
for its `Fac`-closure.  Finitary anti-exchange gives a unique minimal basis,
namely the extreme points.  Thus the summands of the normal generator are
exactly the relative split projectives.  The stronger intrinsic
normal/conormal statement also compiles in the formalization thread.  No
radical-lifting gap remains in the primary evidence.

### 4.2. Radical-square-zero reconstruction

`op-invariance:2` is supported by
`threads/result-audit/notes/2026-07-11-1354-q1-radical-square-zero-audit.md`.
That audit explicitly:

- identifies the square-zero kernel in the Hom comparison;
- proves preservation of indecomposability by idempotent lifting;
- separates the corrected top-coverage definition from its closure theorem;
- explains forced source simples and free sink simples;
- applies Dynkin classification componentwise, including isolated copies;
  and
- performs the ORT grading reversal.

The malformed definition and omitted fullness sentence in the current paper
are therefore paper-only regressions.

### 4.3. Cofinite two

The mixed projective/nonprojective case, no-loop input, decomposable-middle
convention, mesh rotation, and boundary count are proved in
`threads/result-audit/notes/2026-07-11-1403-q2-low-coefficient-audit.md`.
The formalization thread now compiles the finite-skeleton colevel-two theorem
and its mesh rotation.  The paper needs a local bridge, not a new theorem.

### 4.4. Convex geometry, trace, and rejective chains

The finite convex-geometry theorem and split-extreme interpretation are
`proved/owner-checked` in `qh-bridge:1`; the formal consequences including
one-point covers, grading, and extreme generation are also formalized.
The trace/right-rejective equivalence is `proved/owner-checked` in
`qh-bridge:2` and independently proved by the trace argument.

`threads/result-audit/notes/2026-07-11-1655-q12-qh-bridge-audit.md` checks
Tsukamoto's actual ambient-right-rejectivity definition and distinguishes a
general total chain from a maximal one-point chain.  The paper's scope and
terminology issues are therefore not gaps in the bridge theorem.

## 5. Formalization status is not claim status

The formalization ledger still lists the following endpoints as incomplete:

- AR mesh matching and bad-rooted balance through top degree four;
- the remaining concrete lollipop alignment/table endpoint;
- the separated-representation adapter for radical-square-zero algebras; and
- AR-word construction and directed sorting.

This means those theorems are not yet formally verified under the program's
strict no-axiom completion standard.  It does not by itself downgrade a
paper-and-note proof from `proved/agent`.  Conversely, partial Lean progress
must not be cited as though it had certified the still-missing endpoints.

## 6. Consequences for the paper

The next manuscript revision should synchronize from the primary sources:

- restore `u∉P` and the signed `F/T` count in Appendix A;
- use the retained-row version of the directed lifting lemma;
- restore the exact strict-length and Peirce arguments in bottom four;
- place the lollipop and Coxeter/AR-word verification in technical
  appendices;
- replace the quasi-hereditary theorem-sized digression by a short remark
  that quotient-closed subcategories are right rejective and hence the
  deletion results admit the corresponding Auslander-algebra
  quasi-hereditary interpretation; and
- leave the final choice of top-four presentation for later mathematical
  discussion, as directed by the owner.

## Canonical implications

- Claims `op-invariance:7` and `op-invariance:14` retain their current
  `proved/agent` statuses and exact scopes.
- Add this audit and the explicit 0350 hook correction to the evidence for
  claim 7.  Record that the older R1--R11 audit proves the theorem through a
  different route and is not a line-by-line audit of the later `F/T` proof.
- Add this audit to claim 14's evidence to record that the retained-row repair
  is already present in its primary proof.
- No canonical mathematical claim requires a `need repair`, `disputed`, or
  `unverified` downgrade as a result of the paper referee reports.
- The paper ledger should continue to mark the current manuscript proofs as
  needing synchronization; that is a writing-state statement, not a change
  to the primary mathematical evidence.
