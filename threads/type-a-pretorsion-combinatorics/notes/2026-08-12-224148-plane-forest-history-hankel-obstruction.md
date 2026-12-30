# Plane-forest histories and the Hankel obstruction

Date: 2026-08-12T22:41:48+09:00
Agent: codex
Type: theorem with exact arithmetic corollary
Strand: TOP-MATCH

## Summary

Claim 70's prefix barriers have a classical intrinsic meaning.  If

```text
sigma=((epsilon_1,b_1),...,(epsilon_h,b_h))
```

is a reachable decorated opener state, then `b_j` is exactly the parent of
vertex `j` in a plane forest whose vertices are labeled in preorder; `b_j=0`
means that `j` is a root.  Thus the barrier vectors at height `h` lie in a
Catalan family of size

```text
C_h=1/(h+1) binom(2h,h),                           (1)
```

not in the ambient set of `h!` inversion sequences.

Under this identification, Claim 70 becomes a direct two-colored plane-
forest history.  At a cut of direction `delta`, one may:

1. append a new isolated root colored `delta`;
2. delete the last `delta`-colored vertex by a predecessor contraction; or
3. choose a root of the other color in the final monochromatic suffix and
   perform a suffix graft.

The histories of length `2r` which start and end at the empty forest are in
bijection with image-closed top-boundary rank-`r` families.  In the bipartite
case, the cut colors alternate.  Hence the hidden sequence in Claims 68--70
counts alternating two-colored plane-forest excursions.

This is the desired Catalan/bijective compression of the decorated state,
but it does not collapse to a positive Jacobi continued fraction.  With
`A_0=1` and `A_r` the bipartite matching sequence, the leading Hankel
determinants are

```text
1, 2, 13, 294, 21413, 2724441, 312858666,
-267748774128999.                                  (2)
```

Thus the first negative leading determinant occurs at size eight.  The
sequence is not a Hamburger moment sequence of a positive measure and admits
no positive Jacobi/height-local Motzkin moment model.  The forest theorem is
`proved/agent` and field-independent.  Equation (2) is
`verified-computationally` by exact integral determinants from Claim 70's
rank-fourteen certificate.

## 1. Preorder parent codes

Let `F` be an ordered forest of rooted plane trees with `h` vertices, labeled
`1,...,h` in preorder.  Its parent code is

```text
p_j=0                  if j is a root,
p_j=parent label of j  otherwise.                 (3)
```

Necessarily `0<=p_j<j`.  Conversely, such a sequence is a plane-forest
parent code exactly when it can be read by the usual preorder stack: at
vertex `j`, either `p_j=0` and a new root path is started, or `p_j` is on the
current root-to-previous-vertex path, that path is truncated after `p_j`, and
`j` is appended.  This gives a bijection between parent codes and plane
forests.

Let `mathcal F(z)` enumerate plane forests by vertices.  A plane tree is a
root followed by a plane forest of children, and a plane forest is a sequence
of plane trees.  Hence

```text
T=z mathcal F,       mathcal F=1/(1-T),
mathcal F=1+z mathcal F^2.                         (4)
```

Therefore `[z^h]mathcal F=C_h`, proving (1).

## 2. The barrier invariant

We prove by induction along Claim 70's transfer that

```text
b_j=p_j.                                           (5)
```

The empty state is the empty forest.  Opening a chord appends `(delta,0)`,
which appends an isolated root after the existing forest.

For a close at position `j`, first ignore the extra barrier update and apply
Claim 70's deletion rule: delete entry `j` and decrease every surviving
positive parent label at least `j` by one.  In parent-code language this is
the following *predecessor contraction* `D_j`.

- If `j=1`, delete the first root and promote its child trees to roots.
- If `j>1`, delete `j` and graft its ordered child forest at the preorder
  predecessor `j-1`; all other parent relations retain their order.

For example, if `j` is the first child of `j-1`, this simply promotes the
children of `j` to the parent `j-1`.  If `j` follows an earlier sibling
subtree, then `j-1` is the last leaf of that subtree and receives those
children.  In every case the resulting labels and parent code are precisely
the deletion rule above.  Thus `D_j` preserves plane forests.

When the close direction equals `epsilon_j`, Claim 70 performs exactly
`D_j`.  When the directions differ, Claim 70 requires `b_j=0`, so `j` is a
root.  Before deleting it, the rule

```text
p_k <- max(p_k,j-1),       k>j                     (6)
```

has the following forest interpretation.

- For `j=1`, (6) is empty and deletion promotes the first root's children.
- For `j>1`, the vertex `j-1` is the last leaf of the preceding tree.  Delete
  root `j`, and graft at that leaf, in order, both the child forest of `j`
  and every later tree of the original forest.

Call this the *suffix graft* `G_j`.  Roots in the affected suffix acquire
parent `j-1`; every nonroot relation inside a grafted tree is unchanged.
This is exactly (6) followed by the relabeling deletion.  Hence `G_j` also
preserves plane forests and proves the invariant (5).

The Catalan bound is sharp for the underlying uncolored barrier calculus.
Indeed, construct a plane tree recursively: append its root; append a
temporary root; recursively construct the forest of child trees after that
temporary root; then delete the temporary root by `G_j`, grafting the child
forest to the desired root.  Construct the trees of a forest consecutively.
Thus every plane forest parent code occurs once direction-eligibility tests
are suppressed.  Those tests select a colored subset of this Catalan state
space.

## 3. The colored forest moves

Retain the opening directions as vertex colors.  At a cut of direction
`delta`, Claim 70's binary suffix condition says

```text
epsilon_k != delta       for every k>j.            (7)
```

There are only two colors.

If `epsilon_j=delta`, equation (7) says that `j` is the last open vertex of
color `delta`.  There is at most one such close, and its forest move is
`D_j`.

If `epsilon_j!=delta`, equation (7) says that every vertex after `j` has
color `epsilon_j`; Claim 70's other condition `b_j=0` says that `j` is a
root.  Thus one may choose any root of the other color lying in the final
monochromatic suffix, and its forest move is `G_j`.

Together with opening a new isolated `delta`-root, these are precisely the
three moves stated in the summary.  Pair every opening step with the later
step at which its vertex is deleted.  This recovers a unique chord matching.
Conversely, scanning any Claim 69-avoiding matching gives exactly this
history.  Claim 70 proves that the two constructions are inverse.  Therefore

```text
A_r=# alternating two-colored plane-forest histories
    of length 2r from empty to empty.              (8)
```

Equation (8) is a direct combinatorial model independent of interval-module
notation.

## 4. Exact Hankel obstruction

Use Claim 70's exact values `A_0,...,A_14`, where

```text
A_0=1,
(A_1,...,A_14)=
 (1,3,12,56,289,1600,9330,56622,354698,2280100,
  14975779,100169523,680580345,4687449115).
```

Put

```text
Delta_m=det(A_(i+j))_(0<=i,j<m).                  (9)
```

Exact fraction-free elimination gives (2).  In particular,

```text
Delta_8=-267748774128999
       =-3^3*32191*308055707<0.                   (10)
```

If `(A_r)` were the moment sequence of a positive measure, every finite
Hankel matrix in (9) would be positive semidefinite, contrary to (10).
Likewise, a Jacobi continued fraction with nonnegative down-step parameters,
equivalently a height-local positive weighted Motzkin moment model, has
nonnegative leading Hankel determinants.  Thus that standard compression
route is exactly refuted; a future continued fraction would necessarily use
signed weights or additional catalytic state.

Exact artifacts:

- [`experiments/type-a-pretorsion-combinatorics/top_boundary_hankel_obstruction.py`](../../../experiments/type-a-pretorsion-combinatorics/top_boundary_hankel_obstruction.py)
- `data/type-a-pretorsion-combinatorics/top_boundary_hankel_obstruction_v1.json`
- [`results/type-a-pretorsion-combinatorics/top_boundary_hankel_obstruction_v1.md`](../../../results/type-a-pretorsion-combinatorics/top_boundary_hankel_obstruction_v1.md)

## Canonical implications

- Add the Catalan plane-forest parent-code compression and colored excursion
  bijection as Claim 71.
- Record the exact first negative Hankel determinant (10) as the obstruction
  to a positive Jacobi/orthogonal-polynomial route.
- Refocus O9 on a catalytic plane-forest grammar, signed fraction, or direct
  transformation of the colored forest histories rather than a positive
  scalar moment model.

