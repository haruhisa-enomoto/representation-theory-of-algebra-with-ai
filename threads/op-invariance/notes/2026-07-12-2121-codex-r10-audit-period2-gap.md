Date: 2026-07-12 21:21 JST
Agent: codex
Type: correction

# Independent R10 audit: the tube exclusion passes, but the cyclic hook law still has one period-two gate

## Scope and verdict

Per the ultra-OP mandate, I started from
`2026-07-12-2050-codex-paused-corank4-handoff.md` and treated
`2026-07-13-0030-claude-R10-complete-proof.md` only as a candidate.

The candidate **R10 tube-exclusion statement is correct**.  I independently
reprove it below, including the old depth-two case, every early tube death,
and the full tube at the injective end.  Thus the first objection in
`2026-07-12-2032-codex-corank4-settlement-audit.md` is repaired.

However, the candidate's §4 does **not** repair the period-two clause of
Lemma X'.  The constrained checker had silently filtered those patterns.
After restricting R9 to the actually proved period-at-least-three statement,
24 violations survive, all relabellings of one pattern.  Consequently
Theorem H and the universal cyclic hook law remain open at one exact
AR-realizability gate.

## 1. Independent proof of R10

Let `A_0=P` be projective noninjective and put
`A_k=tau^{-k}P`, `0<=k<=m`, where `A_m` is the first injective; assume
`m>=2`.  Suppose `A_1->A_0` is an arrow.  Mesh rotation forces

```text
A_{k+1}->A_k,             A_k->A_{k+2}
```

whenever the terms exist.  Suppose an extra middle

```text
x->A_2,   x notin {A_0,A_3},   x nonprojective,
tau x notin {A_0,A_1,A_2,x}
```

exists (omit `A_3` when `m=2`).  Write `x_j=tau^j x`,
`a_k=ell(A_k)`, and `xi_j=ell(x_j)`.  Mesh rotation gives

```text
A_1->x, x_1->A_1, A_0->x_1,
```

and, when `x_1` is nonprojective, also `x_2->A_0`.  Downward it gives

```text
A_2->x_{-1}->A_3->x_{-2}->A_4->... .                 (T)
```

All summands added below are distinct: a collision
`x_{-j}=A_j` or `A_{j+3}` translates back to `x=A_0` or `A_3`; and
`x_2=A_1` would force `x_1=A_2`, contrary to the external-tau hypothesis.
Multiplicities or additional middle summands only strengthen the inequalities.

Use composition length.  At a nonprojective `z`,

```text
ell(z)+ell(tau z) >= sum_{y in N^-(z)} ell(y),
```

while an indecomposable projective/injective has the strict wall bounds

```text
ell(Q) >= 1+sum_{y in N^-(Q)}ell(y),
ell(J) >= 1+sum_{y in N^+(J)}ell(y).                  (W)
```

These are equalities with all multiplicities included; only displayed
summands are retained below.

### Case A: `x_1` is projective

The projective defect at `x_1`, the mesh at `A_1`, and the projective
defect at `A_0` give

```text
xi_1 >= 1+a_0,
a_1+a_0 >= a_2+xi_1,
a_0 >= 1+a_1.
```

Hence `a_1>=1+a_2`, while the defect at `A_0` is the other base
`a_0>=1+a_1`.  Inductively, the mesh at `A_{k+1}` with displayed
predecessors `A_{k-1},A_{k+2}` shows

```text
a_{k-1}>=1+a_k  ==>  a_{k+1}>=1+a_{k+2}.
```

The two bases propagate the two parities.  Thus `a_{m-1}>=1+a_m`, whereas injective codefect at `A_m` along
`A_m->A_{m-1}` gives `a_m>=1+a_{m-1}`, a contradiction.

### Case B: `x_1` is nonprojective

The mesh at `x_1`, the defect at `A_0`, and the meshes at `A_1,A_2` give

```text
xi_1+xi_2 >= a_0,
a_0 >= 1+a_1+xi_2,                    so xi_1>=1+a_1;
a_1+a_0 >= a_2+xi_1,                  so a_0>=1+a_2;
a_2+a_1 >= a_0+xi_0+[a_3],            so a_1>=1+xi_0+[a_3].   (B)
```

Here `[a_3]` is present exactly when `m>=3`.  The last two lines seed the
by-two induction

```text
a_k>=1+a_{k+2},             0<=k<=m-2.                 (C)
```

Indeed the mesh at `A_{k+1}` contains `A_{k-1},A_{k+2}`, and (C) at
`k-1` immediately gives it at `k`.

Let `j>=0` be the first index for which `x_{-j}` is injective, if this
happens before the `A`-orbit ends.

- If `j=0`, codefect at `x` gives `xi_0>=1+a_2`.  For `m=2`, combine this
  with (B) and codefect `a_2>=1+a_1`.  For `m>=3`, (B) gives
  `a_1>=2+a_2+a_3`, contradicting the mesh at `A_3`, whose displayed
  predecessor is `A_1` (and also `A_4` when present).
- If `0<j<=m-3`, codefect at `x_{-j}` gives
  `xi_{-j}>=1+a_{j+2}`.  The mesh at `A_{j+2}` then gives
  `a_{j+1}>=1+a_j+a_{j+3}`.  Since the tube stops there, the next mesh at
  `A_{j+3}` gives `a_{j+2}>=1+a_j`, contradicting (C).
- If `j=m-2` (the endpoint case; for `m=2` this also falls under the first
  bullet), codefect gives `xi_{2-m}>=1+a_m`; the mesh at `A_m` and
  (C) give `a_{m-1}>=2+a_m`, contrary to codefect at `A_m`.
- Finally suppose `x_{2-m}` is not injective.  Rotate the last tube arrow
  to obtain `A_m->x_{1-m}`.  Codefect at `A_m` and the mesh at
  `x_{1-m}` give

  ```text
  a_m>=1+a_{m-1}+xi_{1-m},
  xi_{1-m}+xi_{2-m}>=a_m,
  ```

  so `xi_{2-m}>=1+a_{m-1}`.  The mesh at `A_m`, together with
  `a_{m-2}>=1+a_m`, now reads
  `a_m+a_{m-1}>=a_{m-2}+xi_{2-m}>=a_m+a_{m-1}+2`, impossible.

These alternatives exhaust the tube.  Hence the extra middle cannot exist,
which proves R10.  The depth-two configuration previously called feasible
omitted precisely the injective codefect and terminal tube mesh used in the
first/final bullets.

## 2. Two checker corrections

The permanent checker
`experiments/op-invariance/cyclic_hook_law_constrained_check.py` needed two
scope repairs.

1. Its R10 predicate treated `t[x]` undefined as "external tau", but this
also includes a projective `x`; R10 assumes `x` nonprojective.  I added
`x notin Pi`.  With the old R9 filter this still leaves zero hook-law
violations, so the over-filter did not hide a separate R10 counterpattern.
2. More seriously, R9 filtered every projective-fed orbit partner, including
the case `tau v'=v` of period two.  The proof of Lemma X' in
`2026-07-12-2155-claude-lemma-xprime-and-tube-analysis.md` works only for
period at least three.  The candidate 0030 note merely observes that an
**external** next tau-value cannot close a period-two orbit; it does not
address patterns where both members are internal.  I therefore changed R9
to retain the case `t(t(v))=v`.

The corrected command

```text
bash tools/uv-run python experiments/op-invariance/cyclic_hook_law_constrained_check.py
```

returns

```text
constrained rooted cyclic patterns checked: 5068;
non-terminating excluded (R8): 48; violations: 24
violation isomorphism classes: 1
non-(B) multi-hook patterns: 0
```

Paired record:
`data/op-invariance/cyclic_hook_r2_obstruction_v1.json` and
`results/op-invariance/cyclic_hook_r2_obstruction_v1.md`.

## 3. The one surviving abstract pattern

In intrinsic labels all 24 patterns are relabellings of

```text
tau u=u,       tau v=w,       tau w=v,
u<->v,         u<->w,         v->P->w,       P projective.       (R2)
```

It satisfies the internal mesh restrictions, tau-injectivity, CBHR's
no-transitive-triangle condition, Lemmas D/X, no `tau z->z`, R8 termination,
and R10 (vacuously: no displayed vertex translates to `P`).  It is rooted
from `P`.  The ladder of `v` is

```text
v, u, (v+w-w)=v, (u-u)=0,
```

so `v` is dead.  There is no marked hook: the candidate hook
`w->u->v`, `tau v=w`, fails because `N^-(u) cap D={v,w}`.  Thus (R2) is a
genuine counterpattern to the claimed constrained proof, though not yet a
certified AR quiver of an algebra.

## 4. What scalar length defects do exclude

Suppose (R2) occurs in an actual finite AR quiver.  If `P` is noninjective,
write `P_k=tau^{-k}P`, `0<=k<=m`, with `P_m` first injective.  Mesh rotation
forces

```text
v->P_k->w       for k even,
w->P_k->v       for k odd.                              (A)
```

Put `U=ell(u)`, `V=ell(v)`, `W=ell(w)`, `p_k=ell(P_k)`, and let `E,O` be
the sums of the even/odd `p_k`.  The meshes at `w,v,u` imply

```text
V+W>=U+E,       V+W>=U+O,       2U>=V+W,
```

so `E,O<=U`.  Also `p_0>=1+V`.  If `m>=2` is even, codefect at `P_m`
gives `p_m>=1+W`; both terms lie in `E`, immediately contradicting
`E<=V+W-U`.  If `m>=3` is odd, `p_m>=1+V`, while `E>=p_0` forces
`W>=U+1`.  For each odd `k`, the mesh at `P_k` contains `w`, so
`p_{k-1}+p_k>=W`.  There are at least two disjoint such pairs, whence
`E+O>=2W>2U`, again impossible.

If `P` is projective-injective, its projective defect along `v->P` and
injective codefect along `P->w` give
`ell(P)>=1+max(V,W)`.  The mesh at `w` then forces
`min(V,W)>=U+1`, contrary to `2U>=V+W` from the mesh at `u`.

Therefore every scalar-length case is excluded except exactly

```text
P strictly projective, I=tau^{-1}P strictly injective,                (D1)
v->P->w->I->v,
```

with the fixed/period-two core `u<->v,u<->w`.  The displayed scalar
inequalities at depth one are feasible (for example
`U,V,W,p_0,p_1=(3,2,4,3,3)`), so the R10-style length argument stops here.

This is also where the available periodic-component literature stops.
Todorov, *Almost split sequences for TrD-periodic modules*, proves that the
diagram built from periodic middle summands is Dynkin in finite type
(`references/derived/text/todorov-almost-split-sequences-trd-periodic.txt`,
lines 940--950).  In (D1) the displayed periodic part is an `A_3` subtree,
with center `u` and leaves `v,w` (external periodic middle summands may
enlarge it to another Dynkin tree), so the theorem does not exclude it.  HPR propagates periodicity
but not equality of minimal periods, as already audited in
`2026-07-12-1956-codex-hpr-periodic-component-audit.md`.

The exact missing input is therefore a genuine full-AR realization theorem
excluding the depth-one alternating bridge (D1), or a morphism-level
argument using more than scalar mesh lengths.  Pattern filters, HPR
periodicity, and the currently cited configuration lemma do not supply it.

## 5. Status consequence

- R10 itself may be used as `proved/agent`, independently reproved here.
- Lemma X' remains proved only for partner period at least three.
- Theorem H / cyclic hook law is **open** at the single unlabelled
  period-two pattern (R2), sharpened in AR scope to the depth-one bridge
  (D1).
- The corank-four theorem remains open independently at the packet
  self/fold table and Lemma X''' gates in the Codex 20:50 handoff.

## Proposed ledger changes

Do not promote Theorem H or corank four.  If the owner records scoped
progress, add R10 as `proved/agent` with this independent proof, restrict
Lemma X' to period at least three, and record (R2)/(D1) as the exact live
cyclic-hook obstruction with the paired checker artifacts above.
