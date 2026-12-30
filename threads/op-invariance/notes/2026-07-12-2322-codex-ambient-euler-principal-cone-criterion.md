Date: 2026-07-12 23:22 JST
Agent: codex
Type: proof

# Ambient AR Euler principal cones: a fixed-matrix form of the ladder law, and the exact remaining matrix theorem

## 0. Outcome

Iyama's factor ladders can be eliminated from the *statement* of the
one-sided closure tests.  Let `A` be a basic representation-finite
finite-dimensional algebra over an algebraically closed field, let `E=ind A`,
and use right modules.  In the basis `E`, put

```text
Phi = I - Theta^+ + Tau^+,
alpha = 1_(projective vertices),
beta  = 1_(injective vertices).
```

For `D subset E`, write `Phi_D=Phi[D,D]`.  Then:

> **Ambient principal-cone criterion.**
>
> ```text
> E-D is quotient-closed
> iff Phi_D is nonsingular and alpha_D^T Phi_D^(-1)>0 entrywise;       (PC-Q)
>
> E-D is submodule-closed
> iff Phi_D is nonsingular and Phi_D^(-1) beta_D>0 entrywise.          (PC-S)
> ```

Thus OP is exactly the equality, by support size, of the left and right
positive principal cones of one fixed integral AR Euler matrix.  This is
strictly sharper than the deletion-dependent factor-ladder reformulation:
the factor translation and its zero-middle wall rule disappear from the
final predicate.

The proof below uses the factor theorem and Iyama's `right additive function
<=> strict tau-category` mechanism, rather than inferring the fixed formula
from the battery.  The remaining equinumeration of `(PC-Q)` and `(PC-S)` is
still target-strength.  I did not prove it.

The exact probe on 13 hostile meshes gives `37,664` subset-side comparisons,
zero fixed-principal misses, and zero Q/S profile misses.  Every accepted
principal block is unimodular.  Two certified abstract matrices show that
inverse positivity, positive/principally-unimodular minors, sparse balanced
walls, and even a permutation Coxeter matrix do **not** suffice without the
full AR mesh sign/translation structure.

## 1. Ambient wall vectors and the Coxeter identity

Let `h_X=length_A X`.  Exactness of the almost-split meshes and of the
projective radical/injective coradical boundary sequences gives

```text
Phi^T h = alpha,                    Phi h = beta.                     (1.1)
```

Over a non-split field the same statement has the positive simple-length and
division-ring weights on the two walls.  Positivity, rather than the literal
unit weights, is what the proof uses.

For every nonprojective `x`, the mesh equality says

```text
Phi e_x = Phi^T e_(tau x),
```

so the Coxeter matrix `C=Phi^(-T)Phi` satisfies

```text
C e_x=e_(tau x).                                                     (1.2)
```

Moreover `beta=Phi Phi^(-T) alpha=C^(-T)alpha`.  These identities expose the
extra AR structure missing from a generic inverse-positive matrix.

## 2. Proof of the ambient principal-cone criterion

Fix `D`, let `K=E-D`, and let

```text
Cbar_D=(mod A)/[add K]
```

be Iyama's factor `tau`-category.  Its plus Euler matrix is obtained by
restricting arrows to `D`, but a translation term `e_(tau x)` is retained only
when `tau x in D` and the restricted middle `Theta_D^+x` is nonzero.  The
ambient principal matrix `Phi_D` differs from this factor matrix only at an
internal **zero-middle pair**

```text
x,tau x in D,             Theta_D^+x=0.                              (2.1)
```

### `(PC-Q)` implies quotient closure

Assume `Phi_D` is nonsingular and put

```text
y=Phi_D^(-T) alpha_D >0.                                             (2.2)
```

If (2.1) occurred, the `x`-column of `Phi_D` would be
`e_x+e_(tau x)`.  Since `x` is not an original projective,
the `x`-coordinate of `Phi_D^T y=alpha_D` would read

```text
y_x+y_(tau x)=0,
```

contradicting `y>0`.  Hence no zero-middle correction occurs and

```text
Phi_D = Phi^+(Cbar_D).                                                (2.3)
```

Equation (2.2) now says exactly that `y` is a positive right additive
function on the finite factor `tau`-category: its mesh defect is zero away
from the factor projective wall, zero at newly created factor projectives,
and positive only at original projectives in `D`.

Iyama's realization theorem says that a `tau`-category with a positive right
additive function is strict.  In the TeX source this is Theorem XBA,
`references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 452--475,
with the proof `(4)=>(3)` at lines 555--563.  Since the factor is finite, it
is artinian.  The strict Green formula therefore gives

```text
G_D=Phi_D^(-1)=sum_(n>=0) Theta_(D,n)^+ >=0;                           (2.4)
```

compare the telescoping proof in the same TeX file, lines 882--896.
Combining (2.2) and (2.4),

```text
y_w=sum_(p in P intersect D) (G_D)_(p,w).                             (2.5)
```

Thus `y_w>0` for every `w in D` exactly when every factor ladder reaches an
original deleted projective.  The independently audited uniform ladder
deletability law (`2026-07-12-1718-codex-factor-hom-correction-and-ladder-law-audit.md`)
then says that `K` is quotient-closed.

### Quotient closure implies `(PC-Q)`

Conversely, quotient closure makes `K` right rejective.  The one-sided half
of Iyama's factor/rejectivity theorem makes `Cbar_D` right strict, and finite
artinian right strictness is strictness.  The exact source passages are
`references/derived/text/iyama-tau-categories-II.txt`, lines 1426--1510,
and `references/derived/text/iyama-tau-categories-i.txt`, lines 1454--1479;
the handedness and side-separation were independently checked in
`2026-07-12-2250-codex-iyama-tau-toppling-boundary-bridge.md`.

Alternatively, the same conclusion follows by applying Iyama's positive
right-additive-function argument to the direct-sum-safe factor Hom functor
`Cbar_D(A,-)`.

A zero-middle pair (2.1) is impossible: the ladder beginning at `x` would
have `Theta_0x=x` and `Theta_1x=0`, and `x` is not an old projective, so it
would not be covered.  Hence (2.3) holds.  Strictness gives (2.4), while the
ladder law gives an old-projective hit in every column.  Therefore

```text
alpha_D^T Phi_D^(-1)>0.
```

This proves `(PC-Q)`.  Applying the argument to the opposite factor category
gives `(PC-S)`, since its Euler matrix is `Phi_D^T` and its old wall vector is
`beta_D`.  QED.

### Unimodularity on accepted cells

On either accepted side, (2.4) is an integral inverse of the integral matrix
`Phi_D`.  Hence

```text
abs(det Phi_D)=1.                                                     (2.6)
```

The exact battery has sign `+1` on every accepted cell.  The absolute
unimodularity (2.6), not the sign assertion, is what follows immediately from
the Green formula.

## 3. The remaining AR principal-cone theorem

The full OP target is now the following fixed-matrix statement.

> **AR principal-cone theorem (open).**  For every finite split artinian
> strict translation quiver arising from a module category, with Euler matrix
> `Phi` and positive additive vector `h` as in (1.1),
>
> ```text
> sum_(D: alpha_D^T Phi_D^(-1)>0) q^|D|
> =
> sum_(D: Phi_D^(-1) beta_D>0) q^|D|,                                (3.1)
> ```
>
> where singular principal blocks contribute to neither side.

This is equivalent in strength to OP for the module-category scope, so it is
not a reduction that may be declared progress without an independent proof.
Its advantage is structural: all factor-dependent positive-part recursions
have been compressed into fixed principal pivots, and every contributing
cell is unimodular.

There are three plausible proof interfaces.

1. **Principal-pivot/topological degree.**  A contributing `D` is a positive
   principal equilibrium of `Phi_D`, and (2.6) supplies unit local degree.
   One needs an AR-mesh homotopy from the left wall to the right wall which
   preserves the support-size grading.
2. **Complementary-basis geometry.**  Extend `Phi_D` to the unimodular basis
   `[Phi[:,D] | I[:,E-D]]`.  A proof would identify the Q and S accepted
   bases as two shellings/dissections of one mesh/Lawrence-type object, with
   `|D|` as the activity statistic.
3. **Coxeter toppling.**  Use (1.2) to pivot rows through columns along
   `tau`-characteristics, with the old projective/injective defects as the
   two terminal walls.  This is the all-support analogue of the finite
   `sigma`-orbit wall slides in the corank proofs.

The ordinary linear-complementarity fan is **not** yet such a proof.  It also
requires the complementary residual to have one sign.  On the hereditary
`A3` fork, 11 of the 24 Q-accepted states have a mixed complementary residual,
and the same is true on S.  The remaining 13 states are exactly the familiar
bi-closed/Gaussian locus.  Thus the standard cone fan forgets the genuinely
one-sided states.

## 4. Exact computation and sharp scope barriers

Artifacts:

```text
experiments/op-invariance/ar_principal_cone_probe.py
data/op-invariance/ar_principal_cone_probe.json
results/op-invariance/ar_principal_cone_probe.md
```

Command:

```bash
bash tools/uv-run python experiments/op-invariance/ar_principal_cone_probe.py
```

The fixed run checks every subset on both sides of 13 committed meshes:

```text
A3 fork/line/rad2, D4 star, lollipop, crossing,
k[x]/x^4, k[x]/x^5, nak2c3, loop_two_exits,
comm_square, A4 line, A4 mixed.
```

Result:

```text
37,664 subset-side checks,
0 fixed-principal/laddder mismatches,
0 accepted nonunimodular blocks,
0 Q/S profile mismatches.
```

There are 5 singular principal blocks for `nak2c3` and 104 for
`loop_two_exits`; all are correctly rejected on both sides.  Thus
nonsingularity is load-bearing and cannot be silently inferred for arbitrary
deleted sets.

The same certificate preserves two minimal route counterexamples.

### 4.1 Inverse-positive, principally unimodular is insufficient

Let

```text
Phi = [[ 1, 0, 0, 0],
       [ 1, 1,-1,-1],
       [ 0, 0, 1, 0],
       [-1, 0, 0, 1]],              h=(1,1,1,1).
```

Then

```text
alpha=Phi^T h=(1,1,0,0),
beta =Phi h  =(1,0,1,0),
```

`det Phi=1`, `Phi^(-1)` is nonnegative integral, every principal minor is
one, and both walls have size two.  Nevertheless the principal-cone profiles
are

```text
Q=[1,2,2,2,1],              S=[1,2,3,1,1].                         (4.1)
```

So generic inverse positivity, a P-matrix hypothesis, principal
unimodularity, and sparse positive wall balance do not prove (3.1).

### 4.2 A permutation Coxeter matrix is still insufficient

Let

```text
Phi = [[ 1,-1, 1],
       [ 1, 1,-1],
       [-1, 1, 1]],                 h=(1,2,3).
```

Here `Phi^(-T)Phi` is the permutation matrix of a 3-cycle, while

```text
alpha=(0,4,2),          beta=(2,0,4),
Q=[1,2,2,1],            S=[1,2,1,1].                                (4.2)
```

This matrix violates the full `I-Theta+Tau` wall/sign compatibility.  Thus a
monomial Coxeter transformation by itself is not the missing theorem; the
mesh columns, boundary supports, and Coxeter action must be imposed together.

## 5. Correction to the synthetic artinian census label

The campaign scratch routine called `ladder_law` stopped a ladder as soon as
it reached an old wall.  It is a correct coverage oracle, but its repeated-
state return value is **not** a test that every factor ladder terminates.

The certificate contains the three-cycle witness with empty `tau`.  Every
vertex is then both an old projective and an old injective, so the early-wall
oracle accepts every subset immediately.  But `Theta_n e_0` runs periodically

```text
e_0, e_2, e_1, e_0, ...,
```

and the translation quiver is not artinian.  Consequently the earlier
`18,297` and random passing counts remain valid coverage-profile tests, but
must not be described as wholly “all-factor-terminating” without a separate
nilpotence check.

A corrected scratch check which continues every ladder to zero found no
profile failure in 6,008 genuinely all-factor-terminating random binary
translation quivers on at most nine vertices.  A conjugacy-reduced `n=5`
strict scan likewise found no failure in 1,030 strict/all-factor-artinian
cases.  These latter figures are diagnostics only; the fixed durable battery
above is the recorded computation.

## 6. Campaign verdict

The tau-category papers materially changed the attack: OP now has a fixed
principal-pivot formulation, not merely a deletion-dependent ladder oracle.
The remaining obstacle is also sharply isolated.  Transpose symmetry of the
Green core and generic matrix positivity are insufficient; the proof must use
the Coxeter mesh identity together with the AR sign/wall structure, probably
as a support-graded toppling or oriented-cell conservation law.

No OP theorem or counterexample is claimed.

## Proposed ledger changes

None without owner instruction.  If recorded, add the ambient principal-cone
criterion `(PC-Q)/(PC-S)` as `proved/agent`, cite the exact experiment for its
13-mesh audit and abstract route counterexamples, correct the synthetic
“all-factor-artinian” census label, and record (3.1) explicitly as
target-strength/open.
