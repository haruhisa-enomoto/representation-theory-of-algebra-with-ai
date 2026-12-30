Date: 2026-07-12 22:50 JST
Agent: codex
Type: proof

# Iyama's ladder/toppling machinery isolates OP as a relative boundary-defect balance

## 0. Outcome

I read the proofs, rather than only checking whether the papers state OP.  The
useful output is a sharper factor-`tau` formulation of the one-sided closure
conditions, a principal-compression formula for the trace functors, and an
exact account of what the 1998 rejection/toppling induction does and does not
transport to OP.

Fix a basic representation-finite algebra `A` over an algebraically closed
field, use right modules, and put

```text
C = mod-A,       K = add(ind A minus D),       Cbar_D = C/[K].
```

Write `P_A,I_A` for the original projective/injective vertices.  The factor
category `Cbar_D` is again a `tau`-category, with its mesh obtained by deleting
the vertices of `K`.  For a strict `tau`-category `E`, put

```text
S+(E) = {factor-tau-projective X : mu_X^+ is not epic},
S-(E) = {factor-tau-injective  X : mu_X^- is not monic}.
```

Here `mu_X^+ : theta^+ X -> X` and `mu_X^- : X -> theta^- X` are the two
boundary maps.  The main bridge is the following.

> **Relative boundary-defect criterion (one-sided extraction).**
>
> ```text
> K is quotient-closed
> iff Cbar_D is strict and S+(Cbar_D) is contained in P_A intersect D;     (Q)
>
> K is submodule-closed
> iff Cbar_D is strict and S-(Cbar_D) is contained in I_A intersect D.     (S)
> ```

Equivalently, `(Q)` says that `mu_X^+` is epic in `Cbar_D` for every
`X in D minus P_A`; `(S)` says that `mu_X^-` is monic for every
`X in D minus I_A`.

This must **not** be called “one-sided strictness.”  In a finite
`tau`-category ordinary right strictness already implies strictness.  The
common strict factor locus is much larger.  The extra OP datum is epic/monic
coverage at the newly created factor walls, measured relative to the
**original** projective/injective walls.

The criterion converts OP into a concrete aggregate statement:

```text
among strict vertex-deleted factor tau-categories of each size,
the number with S+ supported on the old projective wall
equals the number with S- supported on the old injective wall.             (0.1)
```

This is still target-strength; (0.1) is not claimed solved.  But it isolates
the only chiral part after the plus/minus Green operators have already become
transposes.

## 1. Sources read from TeX, and source availability

The load-bearing TeX sources are:

1. O. Iyama, *The relationship between homological properties and
   representation theoretic realization of artin algebras*,
   `references/items/arxiv/math0307392v1/source/TAU4new.tex`.
   - `tau`-sequences and strictness: lines 388--400;
   - mesh operators, additive functions, and the ladder recursion:
     lines 403--419;
   - Nakayama-pair/`eta` dynamics: lines 421--445;
   - boundary-defect sets and their Nakayama interpretation:
     lines 641--675;
   - translation-quiver operators and realizability: lines 817--840 and
     898--960;
   - factor `tau`-categories and the two `eta` recurrences:
     lines 1296--1323.
2. O. Iyama, *Rejective subcategories of artin algebras and orders*,
   `references/items/arxiv/math-0311281v1/source/CHAIN.tex`.
   - right/left rejective definitions: lines 519--525;
   - quotient/factor-closed and submodule-closed dictionary, including the
     full trace from direct sums: lines 534--538;
   - cancellation functors and chains: lines 771--821.
3. O. Iyama, H. Nakaoka, Y. Palu, *Auslander--Reiten theory in
   extriangulated categories*, current arXiv source downloaded as
   `references/items/arxiv/1805.03776v3/source/arxiv-source.tex`.
   - `tau`-categories and strictness: lines 2367--2405;
   - ladders and their existence: lines 2421--2449;
   - the `theta_n` recursion: lines 2451--2477;
   - Radical Layers Theorem: lines 3680--3708;
   - AR combinatorics/Green-function formula and proof: lines 3715--3765;
   - reconstruction by the complete mesh category: lines 4038--4050.

I found no public TeX deposits for the journal papers *tau-Categories I--III*.
Their Benson copies were used only to check statements not reproduced in the
above TeX.  In particular, the side-separation below was checked in
`references/derived/text/iyama-tau-categories-II.txt`, lines 1218--1282
(the one-sided functor criterion), 1426--1510 (Theorem 6.1 and its proof),
and 2210--2253 (the two essential-ladder/`eta` tests).  The formulas themselves
are also restated in `TAU4new.tex`, lines 1296--1323.

The 1998 paper has no TeX source located.  I used the owner-provided full OCR:
O. Iyama, *A generalization of Rejection Lemma of Drozd--Kirichenko*,
`references/derived/text/iyama-generalization-rejection-lemma.ocr.txt`.

## 2. Proof of the relative boundary-defect criterion

Iyama's Proposition 1.5.2 gives

```text
K quotient-closed  iff K is right rejective,
K submodule-closed iff K is left rejective,
```

with the trace of the entire additive subcategory, so direct-sum quotients are
built in (`CHAIN.tex`, lines 519--538).

The proof of `tau`-Categories II, Theorem 6.1, is side-separable even though
the published theorem packages the two sides as “rejective.”  Section 5.2
first characterizes the monic right adjoint alone by projective dimension at
most one of the quotient representable functors.  In the proof of 6.1, the
`S+` clause and the dual half of the projective-resolution argument use only
this right-adjoint condition; the `S-` clause uses only its left-adjoint dual.
Thus, for strict ambient `C`,

```text
right rejective iff S+(Cbar_D) is contained in P_A intersect D,
left  rejective iff S-(Cbar_D) is contained in I_A intersect D.             (2.1)
```

Each condition forces the appropriate ordinary one-sided strictness of the
finite factor category away from its own wall.  Since `rad^infinity=0`, Iyama
I, 7.4 says one-sided strictness implies strictness
(`iyama-tau-categories-i.txt`, lines 1454--1479).  Conversely, on the strict
factor locus, only the newly created wall maps remain to be checked.  This
proves `(Q)` and `(S)`.

The handedness is important.  The explicit recurrence for `(Q)` is the
**minus/left-ladder** recurrence: for each `X in D minus P_A`, put

```text
Y_0 = theta_bar^+ X,
Y_1 = theta_bar^- theta_bar^+ X - X,
Y_i = theta_bar^- Y_(i-1) - tau_bar^- Y_(i-2)       (i >= 2).               (2.2)
```

Then `(Q)` is equivalent to every `Y_i` having nonnegative coefficients.  The
dual `(S)` recurrence, for `X in D minus I_A`, is

```text
Z_0 = theta_bar^- X,
Z_1 = theta_bar^+ theta_bar^- X - X,
Z_i = theta_bar^+ Z_(i-1) - tau_bar^+ Z_(i-2)       (i >= 2),               (2.3)
```

again with no negative coefficient.  These are the two halves of Iyama II,
8.2.2; compare `TAU4new.tex`, lines 1313--1323.  They are **untruncated
essential-ladder tests for boundary maps**, not the truncated `theta_n`
radical-layer recursion and not ordinary factor strictness.

### Nakayama-characteristic reading

Iyama identifies the positive boundary defect set of a strict artinian
`tau`-category by

```text
S+ = P_0 union {P in P minus P_0 : nak^+(P) is not injective},              (2.4)
```

where `P_0` is the zero-middle projective wall; see `TAU4new.tex`,
lines 662--675.  Thus `(Q)` says:

- a newly created projective wall may not have zero middle; and
- its `eta`-characteristic must complete at an injective factor wall.

The dual statement reads `(S)` from characteristics travelling in the other
direction.  This is the precise point where Nakayama pairs enter OP: they do
not give a vertex permutation, but they detect which newly exposed
characteristics leak through the wrong wall.

## 3. Ladder Green functions give one-sided principal compression

For any additive `K` (closed or not), let

```text
t_K(X) = sum of images of all maps K -> X,
H_K(X) = X/t_K(X).
```

Evaluation at `1` gives the direct-sum-safe identity

```text
H_K(X) isomorphic to Cbar_D(A,X).                                          (3.1)
```

Write `A = direct-sum_i P_i`.  Over an algebraically closed field, the
Radical Layers/AR Combinatorics theorem gives

```text
[H_K(X):S_i]
  = dim_k Cbar_D(P_i,X)
  = sum_(n>=0) mult_(P_i)(theta_bar_n^+ X),                                (3.2)
```

where

```text
theta_bar_0=1,
theta_bar_1=theta_bar^+,
theta_bar_n=(theta_bar^+ theta_bar_(n-1)-tau_bar^+ theta_bar_(n-2))_+.
```

If `P_i` lies in `K`, both sides of (3.2) are zero.  Formula (3.2) is the
full composition-vector version of the already-audited ladder deletability
law, not only its nonvanishing shadow.  It follows that

```text
[t_K(X)] = [X] - sum_i (sum_n mult_(P_i)(theta_bar_n^+ X))[S_i].           (3.3)
```

This is a useful one-sided analogue of Iyama's 1998 principal compression.
On the split Grothendieck group, let `T_K[X]=[t_K(X)]`.  Trace is additive on
direct sums and satisfies

```text
T_K^2=T_K,                    T_K T_L=T_K whenever K is contained in L.     (3.4)
```

Indeed, every map from `K` to `X` already lands in `t_L(X)`, and tracing `K`
inside that submodule recovers `t_K(X)`.  If `K` is quotient-closed, the image
of `T_K` is exactly the positive span of `K`, so `T_K` is a genuine principal
projection onto the right-rejective subcategory.  There is a dual reject
projection for submodule-closed categories.

Thus the ladder calculus supplies not just a closure oracle but a compatible
family of idempotent trace compressions.  This is the strongest clean
one-sided adaptation I found in the rejection papers.

## 4. What the 1998 phi-toppling proof contributes

Iyama's 1998 method deforms a complex by replacing a summand `T` with the
middle term of its source mesh.  On the Euler term this is exactly

```text
V  ->  V - phi^+ T,       phi^+ = 1-theta^+ + tau^+,                       (4.1)
```

with a universal/minimal property for the new complex.  See the OCR,
lines 438--572.  The numerical `S`-rejection sequence is deterministic:

```text
T_j = positive part of the S-coordinates of V_j,
V_(j+1)=V_j-phi^+T_j.                                                    (4.2)
```

This is lines 689--741.  The termination proof uses Harada--Sai plus
Maranda and cofaithfulness for lattice categories (lines 759--906).  For a
representation-finite artin algebra these order-specific parts disappear:
the radical is nilpotent and there are no rational-exactness or lattice
cofaithfulness issues.  The deformation/toppling argument itself survives;
Iyama explicitly says so at lines 163--168.

For a finite **two-sided rejectable** set, Theorem 5.4 proves that the
terminal toppling state is unique and is the minimum overorder-lattice
compression; its dual is the maximum sublattice compression (OCR lines
1063--1116).  In the artin analogue these are extension of scalars to a
factor algebra and its coreflection.  Along nested rejective chains the
compressions compose, exactly as in (3.4).

Theorem 5.3's burning criterion and its proof use both walls: projectives are
toppled through noninjectives and the terminal state is tested against
injectives, with the dual criterion also available (OCR lines 955--1067).
It follows that every minimal bounded nontrivial two-sided pattern has one
projective and one injective vertex.  This is excellent machinery for
compressing the bi-closed/factor-algebra strata before an OP comparison.

It does **not** by itself characterize a one-sided quotient-closed set.  The
surviving one-sided replacement is (3.1)--(3.4), while the missing aggregate
problem is precisely the relative boundary balance (0.1).  Thus the 1998
paper is neither irrelevant nor an OP proof in disguise: it gives the
toppling/compression engine and cleanly locates the extra one-sided datum.

## 5. Transpose-symmetric linear core and the nonlinear boundary

For an algebraically closed field, on every factor AR species we have

```text
Theta_bar^- = (Theta_bar^+)^T,
Tau_bar^-   = (Tau_bar^+)^T,
Phi_bar^-   = (Phi_bar^+)^T.                                               (5.1)
```

Over an arbitrary field the same statement is a weighted transpose using
the dimensions of the vertex division rings; this is exactly Iyama's
admissibility relation (`TAU4new.tex`, lines 817--828).

On the common strict factor locus, no truncation is needed and the ladder
telescoping argument gives

```text
G_bar^+ := sum_(n>=0) Theta_bar,n^+ = (Phi_bar^+)^(-1),
G_bar^- := sum_(n>=0) Theta_bar,n^- = (Phi_bar^-)^(-1)=(G_bar^+)^T.         (5.2)
```

Compare the proof in `TAU4new.tex`, lines 882--896, and the radical-layer
interpretation in the 2018 TeX, lines 3726--3765.  Thus all interior Hom/
hammock data are already transposes **pointwise in `D`**.  OP's residue is
not an interior Green-function identity; it is whether the boundary defects
of that common Green core are supported on the original `P`-wall or the
original `I`-wall.

Positive-part toppling and the original-wall exclusions do not commute with
matrix transposition.  Consequently (5.1) alone gives neither a pointwise
Q/S equivalence nor a bijection of closed sets.  The correct long-range
target is an aggregate conservation law for Nakayama-characteristic leaks.

## 6. Adversarial checks

I implemented the two untruncated `eta` tests in campaign scratch and compared
them with the canonical Horn closure systems.  The handedness above was exact
on every subset, both sides, for

```text
A3_fork, A3_line, A3_rad2, D4_star, lollipop_dual,
crossing, loop_two_exits, comm_square.
```

That is `33,344` subset-side comparisons and zero misses.  This includes the
hereditary A3 direct-sum trap, D4, a non-palindromic lollipop, the acyclic
crossing algebra, a loop example, and a non-string commutative-square
example.  The proof above does not depend on this computation; it was an
adversarial handedness check.

The checks also expose two necessary cautions.

1. Ordinary no-truncation/strictness is common to both sides and holds for
   many nonclosed subsets.  It is not the criterion (2.2)/(2.3).
2. Boundary coverage is not the set inclusion “new projectives are old
   projectives.”  On hereditary A3 there are bi-closed examples with a newly
   created factor-projective whose boundary map is nevertheless epic.  The
   map/`eta` condition is essential.

Finally, the factor-mesh transpose is deliberately only aggregate guidance.
The existing no-pointwise-refinement results remain in force; this note does
not revive an elementwise, flag, or per-factor bijection.

## 7. Concrete attack suggested by the toolbox

For each deleted set `D`:

1. discard the nonstrict factor locus, which contributes to neither side;
2. compress every completed two-sided rejectable block using the deterministic
   1998 `phi`-toppling/principal projection;
3. in the residual strict factor quiver, decompose `S+` and `S-` by the
   Nakayama characteristics in (2.4);
4. prove cancellation of the characteristic leaks only after summing over
   all `D` of a fixed size.

This is materially different from the failed corank-four packet formulas:
the packet datum is the full `eta` characteristic plus its endpoint defect,
not a parity or one-event scalar.  It is also compatible with the campaign's
standing prohibition on pointwise refinements.

## Proposed ledger changes

None without owner instruction.  If the owner records this route, add the
relative boundary-defect criterion and the trace principal-compression
formula as `proved/agent`; record the remaining characteristic-leak balance
explicitly as target-strength/open, not as a reduction that solves OP.
