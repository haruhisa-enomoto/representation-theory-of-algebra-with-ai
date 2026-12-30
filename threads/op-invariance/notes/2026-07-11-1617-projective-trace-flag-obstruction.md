Date: 2026-07-11 16:17 JST
Agent: codex
Type: counterexample

# Projective trace ideals: rank equality does not lift to flags

## Outcome

The projective-coordinate-ideal reformulation does not admit a global
inclusion-preserving left/right duality, even for hereditary Dynkin algebras.
The obstruction is strictly stronger than the earlier Hom-dual trace rigidity:
it compares the entire posets of one-sided-projective coordinate ideals, not a
candidate pointwise module dual.

For the Auslander algebra of the hereditary `A3` fork, the right- and
left-projective coordinate-ideal posets have the same rank polynomial but
different numbers of cover edges from rank two:

```text
right-projective: 12,        left-projective: 13.
```

For hereditary `D4`, even the numbers of full coordinate-ideal flags differ:

```text
right-projective flags: 110,880,
left-projective flags:  103,464.
```

Thus dominant dimension at least two, global dimension at most two, grade-two
duality, and rejective-subcategory theory do not upgrade OP's rank equality to
an incidence or chain correspondence.  Any successful projective-ideal proof
must deliberately destroy flag data and produce a genuinely aggregate
cancellation across incomparable coordinate ideals.

## 1. The exact flag dictionary

Let `A` be representation-finite, let

\[
 G=\bigoplus_{X\in\operatorname{ind}A}X,
 \qquad \Gamma=\operatorname{End}_A(G)^{\mathrm{op}},
\]

and for `C subset ind A` put

\[
 e_C=\sum_{X\in C}e_X,qquad I_C=\Gamma e_C\Gamma.
\]

The rejective/trace-ideal criterion is

\[
\begin{aligned}
C\in\mathcal L_Q(A)&\Longleftrightarrow (I_C)_\Gamma
   \text{ is projective},\\
C\in\mathcal L_S(A)&\Longleftrightarrow {}_\Gamma(I_C)
   \text{ is projective}. \tag{1.1}
\end{aligned}
\]

The coordinate map `C -> I_C` also remembers inclusion exactly.  Certainly
`C subset D` implies `I_C subset I_D`.  Conversely, if `I_C subset I_D` and
`X in C`, then `e_X in I_D`; equivalently, the identity of `X` factors through
`add D`.  Hence `X` is a direct summand of an object of `add D`, so `X in D`.
Thus

\[
 C\subseteq D\quad\Longleftrightarrow\quad I_C\subseteq I_D. \tag{1.2}
\]

Put `n=|ind A|`.  Consequently a saturated chain

\[
 \varnothing=C_0\subset C_1\subset\cdots\subset C_n=\operatorname{ind}A,
 \qquad |C_r|=r,
\]

in `L_Q(A)` is exactly a full nested flag of right-projective coordinate
ideals.  The `L_S(A)` chains are exactly the left-projective flags.  This
dictionary uses no unproved OP statement.

Define three flag profiles:

```text
f_1^Q(r) = number of saturated edges C_0 < C_1 with |C_0|=r,
f_2^Q(r) = number of saturated paths C_0 < C_1 < C_2 with |C_0|=r,
b_Q      = number of full saturated flags,
```

and define `f_1^S,f_2^S,b_S` dually.  A rank-preserving poset isomorphism
between the right- and left-projective coordinate ideals would force equality
of all these quantities.  A correspondence between total rejective chains
would at least force `b_Q=b_S`.

## 2. Exact computation and recurrence

The paired certificate is

- `experiments/op-invariance/projective_trace_flag_obstruction.py`;
- `data/op-invariance/projective_trace_flag_obstruction.json`;
- `results/op-invariance/projective_trace_flag_obstruction.md`.

Exact command:

```text
bash tools/uv-run python experiments/op-invariance/projective_trace_flag_obstruction.py
```

QPA enumerates the indecomposables over `GF(2)`.  The shared exact Hom-image
oracle produces the multi-source Fac Horn system, and the independent
joint-kernel calculation produces the Sub Horn system.  Thus quotients and
submodules of finite direct sums, rather than single-object closure, are used.

The flag calculation is elementary once the Horn system is known.  If `F` is
its closed family, the number `w(C)` of saturated chains from the bottom to
`C` satisfies

\[
 w(\varnothing)=1,qquad
 w(C)=\sum_{x\in C,\ C-\{x\}\in F}w(C-\{x\}). \tag{2.1}
\]

Then `b=w(E)`.  Cover edges and two-step paths are counted directly.  The
dependency components give an independent factor check: if their sizes and
basic-word counts are `(n_i,b_i)`, then

\[
 b=\binom{n}{n_1,\ldots,n_t}\prod_i b_i. \tag{2.2}
\]

For the two larger nonhereditary rows, the Horn systems come from the existing
exact certificate
`data/op-invariance/chiral_mesh_refutation_probe.json`; every other row is a
fresh targeted QPA/Horn run.

## 3. Mandatory controls and hereditary obstruction

The complete summary is:

| algebra `A` | `n` | rank profiles | cover profiles | two-step profiles | `b_Q` | `b_S` |
|---|---:|---|---|---|---:|---:|
| hereditary `A2` | 3 | equal | equal | equal | 3 | 3 |
| hereditary `A3`, `1->2<-3` | 6 | equal | **different** | **different** | 60 | 60 |
| hereditary `D4`, center source | 12 | equal | **different** | **different** | 110,880 | 103,464 |
| bowtie | 11 | equal | equal | equal | 25,080 | 25,080 |
| crossing | 13 | equal | equal | equal | 3,912,480 | 3,912,480 |
| `Aus(k(1->2<-3))` | 18 | equal | **different** | **different** | 67,044,257,280 | 67,044,257,280 |
| `Aus(A4-left-cut)` | 23 | equal | equal | **different** | 19,591,337,641,075,200 | 19,739,756,865,628,800 |

The bowtie and crossing rows are controls only; their additional flag matches
are not promoted as a conjecture.

### 3.1 Hereditary A3 fork

Both rank profiles are the type-`A3` Poincare polynomial

\[
 [1,3,5,6,5,3,1].
\]

Nevertheless

\[
 f_1^Q(2)=12\ne13=f_1^S(2),qquad
 f_2^Q(2)=24\ne28=f_2^S(2). \tag{3.1}
\]

The full flag counts happen to agree.  The exact component signatures
`(number of vertices, number of closed sets, number of basic words)` explain
the coincidence:

```text
Q: (1,2,1), (5,12,10),
S: (1,2,1), (1,2,1), (4,6,2).
```

Equation (2.2) gives `6*10=60` and `30*2=60`, even though the cover geometry
already differs.  Thus equality of total chains alone would have missed the
first hereditary obstruction.

### 3.2 Hereditary D4

Here

\[
 f_1^Q(2)=36\ne33=f_1^S(2),qquad
 f_2^Q(2)=141\ne120=f_2^S(2). \tag{3.2}
\]

The component signatures are

```text
Q: (1,2,1)^3, (9,24,84),
S: (1,2,1),   (11,96,8622).
```

Thus the rank-polynomial identity factors in two genuinely different ways:

\[
 (1+q)^3[1,1,3,3,4,4,3,3,1,1]
 =(1+q)[1,3,6,10,13,15,15,13,10,6,3,1]. \tag{3.3}
\]

But the flag counts supplied by (2.2) are

\[
 b_Q=\frac{12!}{9!}\,84=110880,qquad
 b_S=12\cdot8622=103464. \tag{3.4}
\]

Let `Gamma_D4` be the Auslander algebra of this hereditary `D4` algebra.
It has the defining Auslander properties

\[
 \operatorname{domdim}\Gamma_{D4}\ge2,qquad
 \operatorname{gldim}\Gamma_{D4}\le2.
\]

Equations (3.2)--(3.4) therefore prove that those homological conditions do
not force a ranked incidence duality, or even equality of the numbers of full
right/left projective-coordinate flags.

## 4. Nonhereditary stress tests

For `A=Aus(k(1->2<-3))`, the first cover mismatch is

\[
 f_1^Q(2)=127\ne126=f_1^S(2), \tag{4.1}
\]

while the two full-flag counts both equal `67,044,257,280`.  This is a second
warning that a total-chain equality, even when true, is too coarse to encode a
coordinate-ideal duality.

The `Aus(A4-left-cut)` row gives the complementary sharp obstruction.  Its
rank profiles and its **entire cover-edge profiles** agree.  Composition of
two steps already fails:

\[
 f_2^Q(5)=36331\ne36332=f_2^S(5). \tag{4.2}
\]

The full flag counts then differ by

\[
19739756865628800-19591337641075200
 =148419224553600. \tag{4.3}
\]

Thus even a hypothetical one-step aggregate trace-ideal identity would not
compose.  A proof based on iterating local rejective deletions would need an
additional state; equality of ranks and of the first incidence tensor is not
enough.

## 5. Relation to the grade and Cartan routes

The mandatory hereditary `A2` check passes all flag equalities, but it does
not repair the grade route.  The exact states

```text
C={M_3},             C'={M_2,M_3}
```

from `2026-07-11-1533-grade-defect-a2-obstruction.md` still have the same
`Ext^2` defect and different weights `q,q^2`; retaining the lower grade gives
a non-coordinate derived-dual class.  The independent coordinate--Serre note
`2026-07-11-1515-coordinate-serre-obstruction.md` also rules out both fixed
Serre directions on this `A2` algebra.

The combined alternatives are now precise:

1. plain Hom duality keeps the same trace ideal and cannot mutate its
   coordinate (`2026-07-11-1518-faithful-duality-boundary-obstruction.md`);
2. grade-two or Cartan/Serre duality loses coordinate weight or leaves the
   coordinate locus already in `A2`;
3. moving to global rejective flags retains coordinates, but their ranked
   incidence data differ already in hereditary `A3` and `D4`;
4. even a first-edge aggregate which happens to match need not compose, by
   (4.2).

This does not refute the OP rank identity.  It isolates the minimal remaining
kind of mechanism: a signed or otherwise non-incidence-preserving global sum
which cancels across incomparable projective coordinate ideals.  Merely
asserting equality of that rank-only sum is OP itself; a useful continuation
would have to produce the cancellation from independent algebraic data.

## 6. Adversarial audit

1. **Direct sums:** the Fac rules are exact trace-image spanning rules and the
   Sub rules are exact joint-kernel rules; multi-source implications are
   retained.
2. **Side:** right modules throughout.  The left-projective ideal side is the
   native Sub computation, not a copied Fac family.
3. **Mandatory killers:** hereditary `A2`, hereditary `A3` fork, hereditary
   `D4`, bowtie, and crossing are all explicit rows.  The `A2` grade-defect
   states are discussed separately above.
4. **No stronger empirical claim:** only the displayed flag inequalities are
   asserted.  Matching bowtie/crossing flags do not define a proposed class.
5. **No circularity:** the flag dictionary (1.1)--(1.2) is established
   independently; OP is used only as the already-certified rank comparison in
   these examples.

## Proposed ledger changes

None without owner instruction.  If accepted as progress, record the exact
counterexample to projective-coordinate flag duality: for hereditary `D4`,
the Auslander algebra has `110,880` full right-projective coordinate flags and
`103,464` full left-projective coordinate flags, despite equal rank
polynomials.  Also record the smaller hereditary `A3` cover mismatch
`12 != 13` at lower rank two.  Mark inclusion-preserving/rejective-chain
projective-ideal duality as blocked, without downgrading the rank-only OP
conjecture.
