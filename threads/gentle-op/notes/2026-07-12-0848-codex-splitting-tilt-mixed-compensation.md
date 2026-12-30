Date: 2026-07-12 08:48 JST
Agent: codex
Type: proof

# Exact straight-path tilt compensation and the first attached-crossing obstruction

## Outcome

The Assem--Happel relation-removal step has an exact rank-generating
compensation theorem when the leaf-to-relation path is the whole bound
quiver.  For a path with `ell>=1` vertices beyond the selected zero relation,
the target has exactly `ell` mixed strings.  Deleting them creates the signed
defect

```text
beta_ell(q) = q^2 [ell]_q [ell+1]!_q,
```

entirely in the sector where the short interval on the upstream arrow of the
relation is selected.  Reinserting the mixed strings contributes

```text
mu_ell(q) = -q^2 [ell]_q [ell+1]!_q.
```

Thus `beta_ell+mu_ell=0` by an explicit interval calculation, not by invoking
derived equivalence.  For `ell=1` this is exactly the previously observed
radical-square-zero `A3` compensation
`q^2(1+q)-q^2(1+q)=0`.

The same one-bit sector does **not** survive an attached gentle subtree.  At
the first crossing adjacent to the selected relation there are two
rank-three residual quotient-closed states which

1. have the same restriction to the selected radical-square-zero `A3` path;
2. both omit the marked short interval `p`;
3. have the same old exceptional lift polynomial `1+t`;

but whose target mixed lift polynomials are respectively

```text
(1+t)^2,             t(1+t).
```

The difference is caused by a crossing string whose transported image maps
onto the mixed module.  Consequently the smallest exact local refinement
must at least distinguish the three statuses **forbidden / optional / forced**
of each mixed string (and the dual statuses on the Sub side).  This trit is
necessary; no claim is made that the collection of such trits is sufficient
under repeated crossings.

The arbitrary-context preservation theorem would imply OP for every gentle
tree by the Assem--Happel reduction to hereditary type `A`; it is therefore a
class-level target, not a completed reduction.

## 1. The precise Assem--Happel step

Assem--Happel choose a leaf, move to the nearest zero relation, use
reflections to orient the intervening path, and construct a tilting module
whose endomorphism algebra has exactly one fewer relation.  Their choice and
the four required properties are at

```text
references/derived/text/assem-happel-generalized-tilted-algebras-type-An.txt:953-1008,
```

and exact removal of one relation is checked at `:1215-1228`.  They work with
finite-dimensional right modules over an arbitrary field.  In the
relation-removing direction the displayed tilting module is separating; the
inverse tilting module is splitting.  This is the splitting-tilt series used
to build a gentle tree from a hereditary algebra.

The isolated local model is

```text
A_ell:
u -> v_0 -> v_1 -> ... -> v_ell,       (u v_0 v_1)=0,             (1.1)
```

where the parenthesized length-two path denotes the sole zero relation.  Put
`N=ell+2`.  The relation-removing target is the hereditary path

```text
B_ell:
u -> v_ell -> v_(ell-1) -> ... -> v_0.                             (1.2)
```

Write

```text
p       = M(u -> v_0)                         in A_ell,
p_bar   = M(u -> v_ell -> ... -> v_0)         in B_ell.            (1.3)
```

The tilting functor transports `p` to `p_bar`.  This is the sector variable
used below.  Notice that `p` is the full upstream projective only in the
isolated model; an attached permitted branch can continue beyond `v_0`, and
then this distinction becomes load-bearing.

## 2. Exact transported and mixed strings

Every indecomposable of `A_ell` is an interval in the order

```text
u,v_0,v_1,...,v_ell,
```

except an interval from `u` through some `v_j` with `j>=1`, since it would
contain the zero relation.  In the standard tilting torsion pair, the
torsion-free strings are precisely the intervals supported wholly on

```text
L={v_1,...,v_ell};                                                (2.1)
```

all other strings are in the transported torsion sector.  This is the
isolated instance of Assem--Happel's statement that their `F(T)` consists of
modules supported on the interior leaf segment.

Order the target vertices as

```text
w_0=u, w_1=v_ell, ..., w_ell=v_1, w_(ell+1)=v_0.
```

The target intervals split exactly into three kinds.

1. The `X`-sector consists of the intervals `[w_i,w_j]` with
   `1<=i<=j<=ell`.  These are the `ell(ell+1)/2` Ext-transports of the
   source intervals supported on `L`.
2. The `Y`-sector consists of `S_u`, the full interval `p_bar`, and the
   `ell+1` suffixes `[w_i,w_(ell+1)]`, `1<=i<=ell+1`.  These are the
   Hom-transports of all source strings outside (2.1).
3. There are exactly `ell` mixed strings

   ```text
   M_j=[w_0,w_j],                 1<=j<=ell.                       (2.2)
   ```

   Their canonical torsion sequences are

   ```text
   0 -> [w_1,w_j] -> M_j -> S_u -> 0.                             (2.3)
   ```

The count is therefore

```text
|X|=ell(ell+1)/2,       |M|=ell,       |Y|=ell+3.                 (2.4)
```

The mixed strings form the quotient chain

```text
p_bar -> M_ell -> M_(ell-1) -> ... -> M_1 -> S_u.                (2.5)
```

This proves the classification directly from intervals.  It also explains
why the target has `ell` more indecomposables than the source.

## 3. Marked profiles and exact compensation

Use `[r]=1+q+...+q^(r-1)` and `[r]!=product_(i=1)^r [i]`.  All modules in
this section are uniserial.  Hence quotient and submodule closure are unary
even though the campaign convention uses direct sums:

- if a direct sum maps onto a uniserial target, one component is nonzero on
  its one-dimensional top and is therefore surjective by Nakayama;
- if a uniserial source embeds in a direct sum, some component is nonzero on
  its simple socle, and its kernel must be zero because every nonzero
  submodule contains the socle.

Thus `L_Q` is a product of the quotient-prefix chains with fixed top, and
`L_S` is the product of the submodule-suffix chains with fixed socle.

For `A_ell`, the row lengths are

```text
2, N-1, N-2, ..., 1,
```

and the column lengths have the same multiset.  The module `p` is the top
element of a length-two chain on either side.  If superscripts `0,1` denote
absence/presence of `p`, then

```text
R_Q^0(A_ell)=R_S^0(A_ell)=[2][N]!,
R_Q^1(A_ell)=R_S^1(A_ell)=q^2[N]!.                               (3.1)
```

For `B_ell`, the row and column lengths are `N,N-1,...,1`, and `p_bar` is
the top element of a length-`N` chain on both sides.  Therefore

```text
R_Q^0(B_ell)=R_S^0(B_ell)=[N][N]!,
R_Q^1(B_ell)=R_S^1(B_ell)=q^N[N]!.                               (3.2)
```

Equations (3.1)--(3.2) already prove the marked OP identity separately in
both sectors.  They also show explicitly why the total quotient profile is
not preserved by the tilt:

```text
R_Q(A_ell)=[3][N]!,              R_Q(B_ell)=[N+1]!.               (3.3)
```

To see the visible/mixed compensation rather than only its sum, delete the
mixed coordinates (2.2) intrinsically from both target closure systems and
call the resulting system `partial B_ell`.  On the quotient side, deletion
contracts the long `u`-row to the two-element chain `S_u < p_bar`.  Hence

```text
R_(partial Q)^0=[2][N]!,         R_(partial Q)^1=q^2[N]!.          (3.4)
```

On the submodule side, deleting `M_j` removes the top element of the column
ending at `w_j`.  The product of all columns other than the `p_bar` column is

```text
G_ell=[2][ell+1]!.                                                   (3.5)
```

The `p_bar` column has length `N`, so

```text
R_(partial S)^0=G_ell[N]=[2][N]!,
R_(partial S)^1=q^N G_ell.                                      (3.6)
```

The visible signed defect relative to `A_ell` is consequently zero in the
`p`-absent sector, while in the selected sector it is

```text
beta_ell^1
 = q^2[N]! - q^N[2][ell+1]!
 = [ell+1]!(q^2[N]-q^N[2])
 = q^2[ell][ell+1]!.                                             (3.7)
```

The last equality is the elementary identity

```text
q^2[N]-q^N[2]=q^2[N-2]=q^2[ell].                                (3.8)
```

Reinserting the mixed chains changes (3.4)--(3.6) into (3.2).  Since the
full target defect vanishes in each marked sector, the mixed correction is

```text
mu_ell^0=0,             mu_ell^1=-q^2[ell][ell+1]!.               (3.9)
```

Equations (3.7)--(3.9) are the claimed rank-generating compensation.
Everything is an interval-chain calculation, valid over every field.

### The radical-square-zero `A3` instance

For `ell=1`, (3.1)--(3.2) read

```text
             p absent                    p present
A_1:         [2]^2[3]                     q^2[2][3]
B_1:         [2][3]^2                     q^3[2][3].              (3.10)
```

The visible and mixed defects are respectively

```text
beta_1=q^2[2],             mu_1=-q^2[2],                          (3.11)
```

which refines the unmarked calculation in
`threads/op-invariance/notes/2026-07-11-1907-apr-defect-boundary-mixed-compensation.md`:
all of its nonzero compensation lies in the `p`-selected sector.

## 4. What changes with attached gentle subtrees

The set-theoretic string classification still has a clean form in the full
Assem--Happel standard configuration.  The underlying graph is a tree, so a
target string which uses the new edge from the outside region at `u` into
the rotated leaf path has only two possibilities.

- If it traverses the entire rotated path to `v_0`, it is the Hom-transport
  of a source string using the old edge `u-v_0`.
- If it stops at an interior `v_j`, it is mixed.  It is obtained by
  concatenating a permitted transported boundary string ending at `u` with
  a nonempty initial segment of the rotated leaf path.  Its canonical
  torsion sequence cuts off that interior segment.

Thus attached subtrees replace the single family (2.2) by strings

```text
M(Y,j),
```

indexed by permitted transported boundary strings `Y` ending at `u` and by
the cutoff `j`.  The quotient closure of these strings depends on which
outside strings, or which collections of outside strings, cover their peaks.
This is precisely the information absent from the one-bit `p` sector.

Proving cancellation for every such boundary response would prove that the
Assem--Happel step preserves OP in arbitrary context.  Iterating their
relation-removal theorem would then prove OP for all gentle tree algebras.
Accordingly, the arbitrary-context statement is already a named-class
target; (3.7)--(3.9) solve its scalar straight-path specialization only.

## 5. The first attached crossing: two equal old states, unequal mixed lifts

Consider the gentle tree

```text
a:1->0,       b:2->0,       c:0->3,       d:0->4,
ad=0,         bc=0.                                             (5.1)
```

Apply the minimal (`ell=1`) relation-removal tilt at the leaf `3`, for the
relation `bc=0`.  Put

```text
p=M(b),                 X=M(a b^(-1)).                            (5.2)
```

The target presentation is

```text
2 --b'--> 3 --c'--> 0,       1 --a--> 0 --d--> 4,       ad=0.    (5.3)
```

Let

```text
E=S_3,
M=M(b'),
F(X)=the string on the path 1-0-3-2.                              (5.4)
```

The relevant quotient maps are

```text
F(X) ->> M ->> F(S_2)=S_2,                                      (5.5)
```

and `E` is independent in the quotient fibers considered below.  The mixed
torsion sequence is

```text
0 -> E -> M -> S_2 -> 0.                                        (5.6)
```

Now take the two source residual states

```text
C_0={S_1,S_2,S_4},
C_1={S_1,S_2,X}.                                                 (5.7)
```

Both are quotient closed: `X` has exactly the two simple-top quotients
`S_1,S_2`.  Both have rank three and omit `p`.  More strongly, on the full
subcategory of modules supported wholly on the selected path

```text
2 -> 0 -> 3,       bc=0,
```

both restrict to the same state `{S_2}`.  If `s=S_3` is the deleted source
simple and `t` records exceptional coordinates, then it is a free Boolean
coordinate in both traces:

```text
a_Q(C_0;t)=a_Q(C_1;t)=1+t.                                      (5.8)
```

In the target, use the exact common trace `F(C_i)` and allow subsets of
`{E,M}`.  For `C_0`, the mixed module is optional: its only displayed proper
quotient is `S_2`, already in the trace, and `E` is independently optional.
All four exceptional subsets occur.  For `C_1`, (5.5) forces `M`, while `E`
remains optional.  Hence

```text
b_Q(C_0;t)=(1+t)^2,
b_Q(C_1;t)=t+t^2=t(1+t).                                       (5.9)
```

This is the requested same-sector/different-mixed-lift witness.  It is a
hand calculation with thin string modules and includes quotient closure under
direct sums.  An independent exact `GF(2)` Horn audit is already contained in

```text
experiments/op-invariance/apr_reflection_obstruction_probe.py,
data/op-invariance/apr_reflection_obstruction_probe.json,
results/op-invariance/apr_reflection_obstruction_probe.md.
```

In the deterministic module order of that certificate, the source indices
are

```text
deleted s=3,       p=12,       C_0={4,6,7},       C_1={5,6,7},
```

and the target has `M=8`, `E=10`, with transports

```text
4->3,       5->5,       6->6,       7->7,       12->12.
```

The exact Horn closures give the exceptional masks

```text
C_0: empty,{E},{M},{E,M};          C_1:{M},{E,M},                 (5.10)
```

which is (5.9).

## 6. Minimal marked state and route verdict

For a common deletion trace `C` and a mixed string `M`, its quotient status
has three logically distinct values:

```text
forbidden: no full closed lift of C may contain M;
optional:  full closed lifts exist both with and without M;
forced:    every full closed lift contains M.                    (6.1)
```

The two traces (5.7) have the same rank, selected-path restriction, and `p`
bit, but their statuses are respectively optional and forced.  Thus (6.1),
or equivalent forbidden-cover/forced-boundary data, is a necessary marked
state.  The Sub side requires the dual trit.

This lower bound agrees with the repeated-boundary obstruction in
`2026-07-12-0840-codex-adjacent-crossing-repeated-boundary.md`: at two
successive crossings, direct-sum rules test conjunctions involving the exact
length-two boundary-string bits.  Trits for different mixed strings can also
interact, so the present note does **not** assert that independent trits form
a sufficient fixed state or prove tilt invariance in arbitrary context.

The positive result is the complete straight-path compensation
(3.7)--(3.9).  The negative result is exact: the Assem--Happel induction
cannot be upgraded to a gentle-tree OP proof using only the marked interval
`p`, the rank, or the restriction to the selected path.

## Proposed ledger changes

- Record the exact straight-path Assem--Happel compensation
  `beta_ell=q^2[ell][ell+1]!`, `mu_ell=-beta_ell`, including its
  `p`-sector refinement and field-independent interval proof.
- Record the attached-crossing witness (5.7)--(5.10): identical rank,
  selected-path state, and old exceptional lift, but different target mixed
  lift polynomials.
- Refine the splitting-tilt frontier to retain at least the quotient and
  submodule forbidden/optional/forced status of every mixed boundary string;
  do not claim this state is sufficient under repeated crossings.
