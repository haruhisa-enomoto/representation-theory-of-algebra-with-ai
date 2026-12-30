Date: 2026-07-12 22:37 JST
Agent: codex
Type: correction

# The one-sided Green criterion, and why the old rejection burn is not it

This note records a proved/agent bridge from Iyama's rejection and
`tau`-category machinery to OP, and two exact `A_3` obstructions to an unsafe
use of the 1998 burn.  It is complementary to
`2026-07-12-2250-codex-iyama-tau-toppling-boundary-bridge.md` and incorporates
the convention corrections in
`2026-07-12-2258-codex-iyama-toppling-correction.md`.

The field is algebraically closed.  Modules are finite-dimensional **right**
`A`-modules.  Put

```text
C = mod-A,                 D subset ind A,
K = add(ind A minus D),    Cbar_D = C/[K].
```

Write `P_D` and `I_D` for the original `A`-projective and `A`-injective
vertices lying in `D`.  They must not be replaced by the generally larger new
projective/injective walls of `Cbar_D`.

## 1. Exact reconstruction of the 1998 rejection process

In the conventions of Iyama's later `tau`-category papers, a source sequence
has the form

```text
X -> theta^- X -> tau^- X,
```

and its mesh operator is

```text
phi^- = 1 - theta^- + tau^-.
```

Iyama's deformation of a complex replaces a summand by its source middle and
changes its Euler vector by `V -> V-phi^- T`; see
`references/derived/text/iyama-generalization-rejection-lemma.ocr.txt`, lines
438--572.  The numerical process in section 3.6 is **asynchronous**.  At a
state `V_j` one may choose any

```text
0 != T_j in N S,          0 <= T_j <= (V_j)_+ coordinatewise,
V_(j+1) = V_j - phi^- T_j.                                      (1.1)
```

The OCR lost the inequality signs, but the preceding multiplicity argument
uses `m >= t`, the reachable and maximal-terminal sets of section 3.6.3 allow
many choices, and the scan was checked directly in the correction note cited
above.  Thus the rule is not “topple the entire positive part.”

For the projective-start test in Theorem 5.3, one starts at the sum of the
deleted projectives and topples through `D minus I_D`.  The terminal sign at
`I_D` characterizes *triviality for the two-sided rejection problem*, not
one-sided quotient-closure; see OCR lines 1004--1062.  Theorem 5.4 proves a
genuine confluence statement for finite rejectable sets when one topples the
whole rejectable set; see lines 1063--1111.  Iyama explicitly states that the
method and proofs pass from orders to Artin algebras after replacing an
overorder by a quotient algebra (lines 166--170).  That replacement remains a
two-sided/factor-algebra situation.

## 2. The correct one-sided projective-start matrix criterion

Let

```text
Phi_D^+ = 1 - Theta_bar_D^+ + Tau_bar_D^+
```

be the mesh matrix of the factor `tau`-category `Cbar_D`, with columns indexed
by targets.  The factor-wall rule is essential: `tau_bar^+ X` survives only
when the translated vertex and a middle summand both survive.  Let `p_D` be
the row indicator of `P_D`, and `i_D` the column indicator of `I_D`.

> **One-sided Green criterion (proved/agent).**  For nonempty `D`,
>
> ```text
> K is quotient-closed
> iff Cbar_D is strict and every coordinate of
>         p_D (Phi_D^+)^(-1) is positive;                       (QG)
>
> K is submodule-closed
> iff Cbar_D is strict and every coordinate of
>         (Phi_D^+)^(-1) i_D is positive.                       (SG)
> ```
>
> For `D=empty`, both conditions hold vacuously.

Here “strict” is ordinary two-sided strictness of the finite factor
`tau`-category.  This is not a new notion of one-sided strictness: in a finite
`tau`-category, right strictness already implies strictness (Iyama,
`tau`-Categories I, 7.4; local extraction lines 1454--1479).  The chiral datum
in `(QG)/(SG)` is the support relative to the **old** walls.

### Proof

Evaluation at `1 in A` gives the direct-sum-safe hole identity

```text
w/t_K(w)  isomorphic to  Cbar_D(A,w)
          = direct-sum_(P in P_D) Cbar_D(P,w).                   (2.1)
```

Consequently `K` is quotient-closed iff the right side of (2.1) is nonzero
for every `w in D`.  This is Lemma H/Theorem L from
`2026-07-12-1718-codex-factor-hom-correction-and-ladder-law-audit.md` and
`2026-07-12-1725-claude-ladder-reading-answers.md`; its proof uses the full
trace of `add K`, so the hereditary `A_3` direct-sum trap is not present.
The dual joint-kernel identity says that `K` is submodule-closed iff
`Cbar_D(w,I_D)` is nonzero for every `w in D`.

If `Cbar_D` is strict, its simple-functor resolution is exact on the left.
Evaluating the mesh resolution at `x` gives

```text
dim Cbar_D(x,y)
 - sum_z [theta_bar^+ y:z] dim Cbar_D(x,z)
 + dim Cbar_D(x,tau_bar^+ y) = delta_(x,y).
```

Thus the Hom/Green matrix `G_D=(dim Cbar_D(x,y))_(x,y in D)` satisfies

```text
G_D Phi_D^+ = 1,       hence G_D=(Phi_D^+)^(-1).                 (2.2)
```

Equations (2.1)--(2.2) prove the support conditions.  Conversely, strictness
plus the displayed support condition makes every hole (respectively every
dual joint kernel) nonzero, hence gives the required one-sided closure.

It remains only to justify strictness in the forward direction.  Quotient-
closure is right rejectivity and submodule-closure is left rejectivity
(`references/items/arxiv/math-0311281v1/source/CHAIN.tex`, lines 519--538).
The proof of `tau`-Categories II, Theorem 6.1 separates by side: either
one-sided rejectivity forces the corresponding ordinary one-sided strictness
of the finite factor, while the remaining condition is exactly that its new
boundary defects be supported on the appropriate original wall.  Finite
one-sided strictness is strictness by the preceding Iyama-I theorem.  This is
the relative boundary-defect proof independently audited in
`2026-07-12-2250-codex-iyama-tau-toppling-boundary-bridge.md`, section 2.
Therefore `(QG)` and `(SG)` are proved.

The equivalent non-matrix version is Iyama's untruncated `eta` test: `(QG)`
is the minus/left-ladder nonnegativity test for `mu_bar_X^+` at every
`X in D minus P_D`, and `(SG)` is its plus/right-ladder dual at every
`X in D minus I_D`.  These are the two side-separated halves of
`tau`-Categories II, 8.2.2 (local extraction lines 2210--2253).  They are not
the truncated radical-layer recursion and not the old projective burn.

## 3. Transpose symmetry, and the exact remaining OP residue

Over the algebraically closed field,

```text
Phi_D^- = (Phi_D^+)^T,       G_D^- = G_D^T.                      (3.1)
```

Over a general Artin base this is the usual division-ring-weighted transpose.
Thus the interior Green operators are already transposes for every fixed
strict deleted pattern.  OP has become the aggregate equality, by `|D|`, of

```text
full row support from the old projective wall:  supp(p_D G_D)=D,
full column support to the old injective wall:  supp(G_D i_D)=D. (3.2)
```

This is a useful reduction of the data, but (3.2) is still target-strength.
Matrix transposition compares the factor for `A` with the reversed factor for
`A^op`; it does not equate the row and column conditions for the same `D`.

## 4. Smallest hostile control: the hereditary `A_3` fork

Use the zero-based mesh labels in
`data/op-invariance/ladder_law_full_verification_v1.json`.  For hereditary
`A_3`, `1 -> 2 <- 3`, the old projectives are `0,1,2`, the old injectives are
`3,4,5`, and the relevant mesh is

```text
2 -> 4 -> 3,             tau^+ 3 = 2.
```

Take `D={2,3,4}` in the basis order `(2,3,4)`.  The factor mesh and its Green
matrix are

```text
Phi_D^+ = [ 1  1 -1 ]       G_D = (Phi_D^+)^(-1) = [ 1 0 1 ]
            [ 0  1  0 ]                                  [ 0 1 0 ]
            [ 0 -1  1 ],                                 [ 0 1 1 ].
```

Indeed, the factor ladders are

```text
2;
3, 4, (2-tau 3)_+ = 0;
4, 2, 0.
```

Here `p_D=(1,0,0)` and `i_D=(0,1,1)^T`, so

```text
p_D G_D = (1,0,1),          G_D i_D = (1,1,2)^T.                (4.1)
```

The complement is submodule-closed but not quotient-closed.  This is already
a pointwise failure on the common strict factor locus: transpose symmetry of
the Green core does not interchange its two boundary-support tests.

Now run the **old** projective-start rejection burn.  In source conventions,

```text
phi^- 2 = 2 - 4 + 3.
```

Starting at the deleted projective `2` and toppling through
`D minus I_D={2}` gives the unique terminal vector

```text
2 - phi^-2 = 4 - 3.                                           (4.2)
```

It has a positive deleted-injective boundary coordinate at `4`, although the
deleted target `3` has zero projective Green coverage by (4.1).  The mesh
subtraction `2-tau 3` is precisely what the scalar terminal burn forgets.
Thus even a unique projective-start terminal state does not characterize
one-sided quotient-closure.  This supersedes any claim that the 1998 burning
criterion itself is a Q-oracle.

## 5. Asynchronous confluence also needs its hypothesis

There is a second elementary `A_3` warning.  For linearly oriented hereditary
`A_3`, use the same certificate's labels and take `S={2,5}` and
`V=2+5`.  The source meshes are

```text
phi^-2 = 2-1+5,          phi^-5 = 5-4+3.
```

Both vertices are legally toppleable at the initial state.  Two legal
asynchronous sequences end differently:

```text
topple 2:       2+5 -> 1;

topple 5,2:     2+5 -> 2+4-3 -> 1+4-3-5.
```

Both displayed endpoints are terminal on `S`.  Hence arbitrary rejection
systems are not confluent.  The deterministic “topple the full positive part”
rule merely chooses the second endpoint; it is not Iyama's process and has no
theorem making that choice canonical.  Iyama's actual confluence theorem is
for finite two-sided rejectable sets, exactly as stated in section 1.

Diagnostic implementations of the side-separated `eta` criterion were also
checked on every subset of the `A_3` fork/line/radical-square-zero controls,
hereditary `D_4`, and the nonpalindromic lollipop, together with crossing,
loop, and commutative-square controls: 33,344 subset-side comparisons and no
misses, as recorded in the 2250 boundary-bridge note.  The proof above is not
conditional on that computation.

## 6. Campaign consequence

The useful survivor of the rejection papers is therefore:

1. compress genuinely two-sided rejectable blocks using Iyama's asynchronous
   confluence/principal compression;
2. on the residual strict factor, use the exact row/column Green support or
   the equivalent full `eta` characteristic, not the old terminal sign;
3. seek an aggregate cancellation of old-wall characteristic leaks over all
   `D` of a fixed size.

Confluence alone cannot supply the rank-count equality: it identifies rewrite
paths for one fixed two-sided block, whereas OP must balance two different
boundary-support conditions across different deleted sets.  The `A_3` fork
calculation (4.1)--(4.2) is the smallest obstruction.

## Proposed ledger changes

None without owner instruction.  If recorded, add the one-sided Green
criterion `(QG)/(SG)` as `proved/agent`, explicitly retain the common
strict-factor hypothesis and the original-wall indicators, and record the two
`A_3` calculations as cautions against replacing it by the 1998 terminal burn
or by universal toppling confluence.
