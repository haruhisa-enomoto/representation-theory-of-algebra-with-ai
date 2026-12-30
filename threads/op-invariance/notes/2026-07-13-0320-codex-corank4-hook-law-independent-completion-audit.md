Date: 2026-07-13 03:20 JST
Agent: codex
Type: proof

# Independent completion audit of the corank-four marked-hook law

## Verdict

The corank-four marked-hook characterization is now independently certified
in the algebraically closed representation-finite scope.

Let `D` be a rooted deleted four-set.  A marked hook is

```text
x->u->w,             tau(w)=x,
N^-(u) cap D={x},     N^-(w) cap D={u},     u notin P.
```

Then

```text
D is killed  iff  D contains a marked hook;
the number m(D) of marked hooks is at most two;
m(D)=2 exactly for the rigid both-returns chain.
```

Consequently, on each side,

```text
K4 = W4tot-B4.                                             (H)
```

The acyclic part is the hand proof in
`2026-07-12-1817-codex-acyclic-marked-hook-reduction.md`.  For cyclic
four-sets, the permanent constrained exhaustion is a finite
computer-assisted proof once its AR filters R1--R11 are checked.  The old
R10 gap was independently repaired in
`2026-07-12-2121-codex-r10-audit-period2-gap.md`; the sole period-two
survivor was then excluded and independently rechecked in
`2026-07-12-2156-codex-period2-depthone-exclusion.md` and
`2026-07-12-2212-codex-period2-depthone-independent-audit.md`.

This audit verifies the remaining enumeration/exhaustiveness step.  It does
not use the untracked Claude `0030` note or the old corank-four assembly.
Identity (H) alone does not prove corank four; reversal balance of `W4tot`
and `B4` is separate.

## 1. Why a marked hook is exactly a dying ladder

For the factor category on `D`, the positive ladder from `w` starts

```text
Y_0=w,       Y_1=u,
Y_2=(theta_D(u)-tau_D(w))_+=(x-x)_+=0.
```

It dies before meeting an original projective in `D`, so every marked hook
kills.  Conversely, the acyclic four-vertex cone analysis in the cited
Codex note exhausts the strata with one or two deleted projectives and
produces a hook at the first cancellation.  The same analysis proves that
two hooks can occur only on

```text
P->u1->u2->u3,       tau(u2)=P,       tau(u3)=u1,
```

which is precisely the literal both-returns configuration.  This part is a
hand proof and does not depend on the cyclic checker.

The ladder used by the checker is the audited Iyama positive-part recursion.
Finite factor categories are artinian, so their radicals are nilpotent and
the ladders terminate.  Excluding a nonterminating abstract pattern is
therefore a necessary AR condition, not an extra conjectural filter.

## 2. Exhaustiveness of the cyclic pattern space

`experiments/op-invariance/cyclic_hook_law_constrained_check.py` enumerates
all loop-free directed graphs on four labelled vertices, every nonempty
projective marking, and every partial internal translation on the
nonprojective vertices.  The value `None` means that the ambient translate
lies outside `D`; it does not mean that the vertex is projective.  Hence an
induced four-vertex pattern from an actual AR quiver occurs in this search.

The filters are all necessary in the stated scope:

1. translation is injective on its internal values and its domain omits the
   marked projectives;
2. `N^-(w) cap D=N^+(tau w) cap D` whenever `tau w` lies in `D`;
3. no transitive triangle (CBHR), every 2-cycle has a `tau`-fixed member
   (Lemma D), and a wall 2-cycle has a projective-injective wall (Lemma X);
4. `tau(w)->w` is impossible, since translation incidence would create a
   loop;
5. factor ladders terminate by artinianness;
6. R9 is Lemma X' only for partner period at least three.  The apparent
   indexing overlap in its published short proof is harmless after cyclically
   indexing the projective-fed member as `x_1`; then `x_0,x_1,x_(r-1)` are
   distinct and the fixed-vertex mesh gives the stated contradiction;
7. R10 is the independently proved descent-tube exclusion.  Its code
   correctly requires the extra middle to be nonprojective and to have
   external translate relative to the four-set;
8. R11 is exactly the period-two alternating bridge excluded by the four
   adjacent almost-split sequences.  It does not assume an induced-subquiver
   condition: all extra middle summands are retained in the positive length
   budget of the proof.

The checker does not need to choose the injective marking for the Q-side
verdict.  It only uses the forced consequence that a projective on a
2-cycle must be injective; if such a vertex lies in the image of the
internal translation, the pattern is inconsistent.  Every actual induced
pattern therefore survives all filters until one of the proved
unrealizability conditions removes it.

For every surviving rooted cyclic pattern, the program runs the exact
positive-part ladder and compares `some ladder dies` with `some marked hook
exists`.  It separately enumerates all hooks and verifies that any multiple
hook pattern has exactly the chained both-returns shape.  Thus zero surviving
violations proves the cyclic clause rather than merely testing a selected
algebra corpus.

## 3. Re-verification and the sharp former obstruction

I reran

```bash
bash tools/uv-run python \
  experiments/op-invariance/cyclic_hook_law_constrained_check.py
```

and obtained

```text
constrained rooted cyclic patterns checked: 5044;
non-terminating excluded: 48;
hook-law violations: 0;
violation isomorphism classes: 0;
non-both-returns multiple-hook patterns: 0.
```

The adversarial command

```bash
bash tools/uv-run python \
  experiments/op-invariance/cyclic_hook_law_constrained_check.py --through-r10
```

retains the pre-R11 boundary and gives exactly 24 violations in one
isomorphism class.  Intrinsically it is

```text
tau u=u,       tau v=w,       tau w=v,
u<->v,         u<->w,         v->P->w,
P projective.
```

This is precisely the alternating bridge excluded by R11.  Thus R11 removes
the one independently predicted obstruction and no unrelated pattern.  The
paired R11 proof explicitly handles projective-injective, wall depth at
least two, and the depth-one case with all four extra middle terms; its
independent audit found no missing collision or multiplicity case.

## 4. Dependency status

Theorem H and identity (H) are `proved/agent` and independently checked.
The proof uses the factor-ladder theorem, CBHR, Lemmas D/X/X', the R10 tube
exclusion, and the R11 period-two exclusion, all within their stated
algebraically closed AR scope.  It does not prove any reversal identity by
itself.

Together with
`2026-07-13-0311-codex-b4-raw-wall-reassembly-and-balance.md` and its
independent audit, the overlap term `B4` is now balanced.  The remaining
corank-four enumeration gate is the full folded/foreign ordered `E1`, or
equivalently the corresponding `W4tot` balance, followed by a clean assembly
audit.

## Proposed ledger changes

None without owner instruction.  If recorded, mark the algebraically closed
corank-four marked-hook law and `K4=W4tot-B4` as `proved/agent;
independently verified: codex 2026-07-13`, cite the acyclic proof, the R10/R11
proofs and audits, the permanent checker, and this note.  Keep ordered E1,
corank four, and general OP open until their separate gates are closed.
