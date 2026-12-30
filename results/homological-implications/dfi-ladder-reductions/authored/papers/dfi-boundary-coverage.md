# DFI boundary selections: notation and coverage interface

Assembled by `/root/paper_candidates`, 2026-09-27. This is a mechanical
assembly of the constructing authors' stated interfaces, not an independent
proof audit. A local transfer is distinguished from a transfer valid for both
endpoints together. The full DFI bound is not asserted here.

## Fixed arm convention

For a fork with adjacent terminal coordinates X,Y, label each tau-paired arm
(C_i,D_i) so that theta C_i=X and theta D_i=Y. Its selection type is:

| Type | C_i | D_i |
|---|---|---|
| B | selected | selected |
| C | selected | free |
| D | free | selected |
| N | free | free |

The letter B in this table denotes an arm type, whereas the physical left
vertex B below is one individual vertex. Swapping the two terminal rows
exchanges types C,D. Swapping the two arms merely reverses their ordered
pair. Physical plus/minus subscripts at the right fork are not identified
with tau-pair labels without the source's pairing convention.

## Eight augmented left-fork selections

Use the exact augmented formulas in [the left-boundary construction](../fresh/left-boundary.md):

    tau A=B, tau R=O;
    theta A=theta R=a_1, theta B=theta O=b_1;
    theta a_1=b_2+B+O, theta b_1=a_2+A+R.

Here O is the formal zero vertex, always selected, never an initial source,
and discarded for both positive and negative outputs. Fix local terminal
names X=a_1=Y_1 and Y=b_1=X_1. Then the two arm pairs are
(C_1,D_1)=(A,B) and (C_2,D_2)=(R,O). This convention matches the displayed
fork formulas; any spatial reflection must transport these names as well.

In the next table 1 means selected and 0 means free.

| A | B | R | Ordered arm types | Unordered case | Available interface |
|---:|---:|---:|---|---|---|
| 0 | 0 | 0 | N,D | DN | asymmetric, split by terminal masks below |
| 0 | 0 | 1 | N,B | BN | ordinary capped strip |
| 0 | 1 | 0 | D,D | DD | fixed-row reflection |
| 0 | 1 | 1 | D,B | BD | ordinary capped strip |
| 1 | 0 | 0 | C,D | CD | transparent empty ray |
| 1 | 0 | 1 | C,B | BC | ordinary capped strip |
| 1 | 1 | 0 | B,D | BD | ordinary capped strip |
| 1 | 1 | 1 | B,B | BB | ordinary capped strip |

Thus all three physical vertices A,B,R free is the only asymmetric left
selection. Neither NN nor CC occurs in this particular fixed convention.

## Sixteen even right-fork cases

The rows give arm1 and the columns arm2. This is the complete ordered table;
its ten unordered entries are BB,BC,BD,BN,CC,CD,CN,DD,DN,NN.

| arm1 / arm2 | B | C | D | N |
|---|---|---|---|---|
| B | wall | wall | wall | wall |
| C | wall | reflection | transparent | asymmetric |
| D | wall | transparent | reflection | asymmetric |
| N | wall | asymmetric | asymmetric | excluded under full-support finite-global-dimension hypotheses |

The authored interfaces behind these labels are:

- **Wall (one B arm):** [exact arm elimination](../root/even-fork-elimination.md).
  Remove the selected arm, retain the other as one ordinary column with its
  original selection, and cap outside by a selected column. Initial sources
  on any retained free arm remain present.
- **Reflection (CC or DD):** [simultaneous reflection cover](../root/reflective-strip-cover.md).
  The free fork pair is identified at the source-support level; it has no
  incoming proper kernels. This latest note handles two reflective ends,
  rather than requiring a selected opposite wall.
- **Transparent (CD or DC):** [empty-ray construction](dfi-cd-transparent-boundary.md).
  All original fork impulses are retained; added farther ray sources are
  no-incoming clones. Its composition with walls, reflections, another CD
  end, and odd folds is expressly supplied by the composition section of
  [the reflection-cover note](../root/reflective-strip-cover.md).
- **Asymmetric (CN,NC,DN,ND):** see the terminal-mask split below. These are
  not included in the reflection-cover theorem as stated.
- **NN:** the [generic-rank obstruction](../fresh/even-fork-rank-patterns.md)
  together with the root's full-support reduction excludes it under the
  target's finite-global-dimension hypotheses. This is not a blanket claim
  that all modules avoiding the right fork have infinite global dimension;
  proper-support modules are handled separately.

## Two odd right-terminal cases

| Single terminal T | Lift at the central ordinary column | Scope |
|---|---|---|
| selected | both central lifts selected | exact unfolding; selected central wall |
| free | both central lifts free | exact unfolding; central row-exchanging reflection |

The [odd-terminal construction](../fresh/odd-boundary.md) and
[global left-fork compatibility](../fresh/left-boundary.md) retain all real
initial sources and the formal-zero convention. The latter doubles the
whole graph and places a reflected copy of the physical left fork at the
other end. It proves exactness, not a height bound on the doubled forks.
The [reflection cover](../root/reflective-strip-cover.md) supplies the height
transfer only after the other endpoint has an established ordinary,
reflective, or transparent interface. In particular, a free odd T with
A,B,R all free produces two asymmetric ends after doubling; this does not
by itself remove the asymmetric composition dependency.

## Asymmetric terminal masks and the remaining composition boundary

Normalize CN as C_1 selected, D_1 free, and C_2,D_2 free. Write
p=I_Y=a_(L-1) and q=I_X=b_(L-1) for the two adjacent interior coordinates.
DN is its row-exchanged version.

| Local condition | Constructing-author statement | Opposite-end condition |
|---|---|---|
| at least one of X,Y selected | [masked CN/DN transfer](dfi-cn-masked-boundary.md): delete half-selected arm, retain N arm, cap by a selected column; removed free source is isolated or a no-incoming terminal-source clone | a compatible realization of the opposite boundary is still required |
| both X,Y selected | free N-arm pair gives a directed two-cycle | incompatible with global acyclicity |
| X,Y free and q selected | fresh author reports a local self-kernel of X | incompatible with global acyclicity; written note pending at assembly time |
| X,Y,q free and p selected | fresh author reports exact CN-to-CC proper-kernel graph transfer plus isolated C_2, including fork impulses | reported independent of the opposite endpoint; written note pending at assembly time |
| p,q,X,Y all free | remaining genuine asymmetric case | complete incoming-image and two-end transfer not yet supplied |

The fresh author's pending note is named `../fresh/cn-both-free.md`.
The final two reported local statements above are recorded from the author's
message, not upgraded here to a completed written proof. They must be linked
to that note once the author freezes it.

The following composition issues must remain explicit:

1. The masked note's local graph replacement is not, by its stated scope,
   a theorem that two arbitrary unresolved CN/DN boundaries have an ordinary
   realization. It gives a selected cap at the treated end; the remaining
   end still needs its own applicable interface.
2. In the genuine both-terminal-free case, the fresh author's outgoing
   D_2 ray formula currently assumes an ordinary selected absorber occurs
   before the opposite physical fork. If the ray reaches another CN/DN
   fork, that hypothesis has not been justified by the local formula.
3. Consequently the even configuration with physical left A=B=R free and
   a right CN/DN fork, and the free odd-terminal unfolding of the same left
   selection, are not declared covered. Selected interior walls or completed
   local conversions may resolve particular subcases, but the all-free
   transit case still requires the authors' joint reduction.
4. No combination of a one-end theorem requiring a selected opposite wall
   with another one-end theorem having the same requirement proves coverage
   of a pair of unresolved ends. The completed root reflection-cover theorem
   removes this issue for walls, CC/DD, CD and odd folds only.

The target homological deduction is separately recorded in
[the resolution interface](../homological/dfi-resolution-interface.md):
source height at most3 for the finite proper-kernel graph gives global
dimension at most5 after the initial almost-split step. This table neither
rechecks that deduction nor declares its last boundary hypothesis complete.

## Subsequent author-supplied updates

This section supersedes the earlier statements that the both-free note had
not been written. It records supplied scope only; no independent proof
review has been performed.

- Fresh froze [CN both-free local reductions](../fresh/cn-both-free.md)
  with q-selected self-cycle exclusion, p-selected conversion to CC
  independent of the other endpoint, and the no-incoming coordinate list.
  The all-four-free case was not closed by that note alone.
- The new [left overring reduction](dfi-left-overring-reduction.md) removes
  the physical-left all-free-two-columns case by n-to-n-2 induction:
  absence of R,B,X_1,Y_1,N_1 realizes the identical endomorphism ring over
  D_(n-2). This does not require an opposite-end ordinary absorber.
- The original CD author supplied the explicit
  [full-selected-wall interface](dfi-cd-wall-interface.md): all tail and
  free-fork sources have zero unselected kernel, selected kernel supported
  only on C_1,D_2, and middle supported on the wall and C_1,D_2.
- Fresh reports its incoming-image branch completed in
  [cn-incoming-tail.md](../fresh/cn-incoming-tail.md), SHA256
  `e188f8871267ba7be8a1997ff221cb03ea78812e143d6cf6e61d3c73881d6b38`,
  using that supplied CD interface.
- Fresh also reports the all-source even W-only additive-enlargement branch
  in [cn-even-w-additive-enlargement.md](../fresh/cn-even-w-additive-enlargement.md),
  SHA256 `e9c4605741fa347cedfd5a572f4a301c93dee556e6d42b5ab17d3aee2adfdbb3`.

At this assembly checkpoint the root's latest bounded instruction still
identifies the no-incoming odd and other even extra-tail bounds as work
under construction. Those branches are not declared covered here without
their constructing authors' final interfaces. This table is therefore a
coverage handoff, not a claim that every remaining case has closed.
