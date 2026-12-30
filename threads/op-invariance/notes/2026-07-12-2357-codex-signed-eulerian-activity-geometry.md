Date: 2026-07-12 23:57 JST
Agent: codex
Type: proof

# Complementary LP duality and the signed-Eulerian mesh network: exact bridge and root-polytope barriers

## 0. Outcome

The ambient principal-cone criterion has two useful geometric packages.

1.  Its Q and S tests are respectively a dual and a primal one-sided sign
    test on the **same complementary linear-programming basis** of
    `[Phi|-I]`.  The Gale dual of this configuration is the transposed
    configuration, so the formal reversal symmetry is exact.
2.  After scaling by the positive module-length vector and adjoining one
    root, `Phi` becomes the grounded matrix of an **Eulerian signed
    Laplacian**.  Q and S are positivity of the reversed and forward signed
    harmonic measure of the root.

This is a genuine structural reformulation, but it does not prove OP.  Three
sharp barriers prevent a direct application of the ordinary
root-polytope/activity proof for Eulerian branching greedoids:

- the complementary configuration is already nonregular on hereditary D4
  and on the lollipop (explicit `U_(2,4)` minors below);
- the positive `tau` entries of `Phi` become genuinely negative edges, and
  an unbalanced signed triangle occurs already in hereditary A3;
- the accepted complementary cones do not have convex support already in
  A3, while even an unsigned Eulerian reachability enumerator is not the
  greedoid polynomial and need not be reversal invariant.

Thus the surviving geometric route is a **signed, relative activity theory
with packet cancellation**, not an ordinary regular-matroid root polytope.
Proving its required reversal identity is still OP-strength.

Throughout, `A` is basic representation-finite over an algebraically closed
field, modules are right modules, and

```text
Phi = I-Theta^+ + Tau^+,
Phi^T h=alpha=1_P,             Phi h=beta=1_I,              (0.1)
```

where `h_X=dim_k X`.  For `D subset ind A`, write `K=E-D` and
`Phi_D=Phi[D,D]`.  I use the principal-cone theorem from
`2026-07-12-2317-codex-principal-cone-green-wall-criterion.md` together
with its correction `2026-07-12-2321-codex-principal-cone-proof-correction.md`.

## 1. The complementary LP/Gale proposition

Put

```text
mathcal A_Phi = [ Phi | -I ].                                  (1.1)
```

Call the first column in pair `i` the `x_i` column and the second the `z_i`
column.  For `D subset E`, take the complementary basis

```text
B_D={x_i:i in D} union {z_i:i in K}.                            (1.2)
```

Order its columns by the vertex labels.

> **Proposition 1 (one LP, two half-feasibilities).**
>
> `B_D` is a basis exactly when `Phi_D` is nonsingular.  For the right-hand
> side `b=beta` and cost vector `c=(alpha,0)`:
>
> 1. the `x_D` coordinates of the primal basic solution are
>    `Phi_D^(-1) beta_D`; hence `D` is S-accepted exactly when all its
>    `x`-basic variables are positive;
> 2. the coordinates on `D` of the dual basic multiplier are
>    `Phi_D^(-T) alpha_D`; hence `D` is Q-accepted exactly when the reduced
>    costs of the nonbasic `z_D` variables are positive.
>
> Moreover a Gale dual of `mathcal A_Phi` is `[I|Phi^T]`; after swapping the
> two blocks and reorienting one block this is the same complementary
> construction for `Phi^T`.

Proof.  In the equations

```text
B_D (x_D,z_K)=beta,
```

the rows in `D` read `Phi_D x_D=beta_D`; this proves (1).  If `pi` is the
dual basic multiplier, the basic `z_K=-e_K` columns have zero cost, hence
`pi_K=0`.  The basic `x_D` equations are then

```text
Phi_D^T pi_D=alpha_D.
```

Thus `pi_D=Phi_D^(-T)alpha_D`.  For a nonbasic `z_i=-e_i`, the reduced cost
is `0-(-e_i)^T pi=pi_i`, proving (2).  Finally

```text
[Phi|-I] [ I ; Phi ] = 0,                                      (1.3)
```

which gives the asserted Gale dual.  ∎

This identifies precisely why ordinary LP/LCP duality was close but not
enough.  S imposes signs only on the `x_D` part of a primal basis; it does
not impose a sign on the basic `z_K` residual.  Q imposes signs only on one
color of reduced costs; it does not impose the other dual-feasibility
inequalities.  The full primal/dual feasible locus is the smaller LCP locus
which the principal-cone probe found to be only the bi-closed/Gaussian part
of A3.

## 2. The Eulerian signed-Laplacian proposition

Let `H=diag(h)` and define

```text
L=H Phi H,

              [ L              -H beta ]
Lhat =        [                         ].                       (2.1)
              [ -(H alpha)^T   h^T beta ]
```

The last index is a new root `r`.

> **Proposition 2 (signed Eulerian Dirichlet form).**
>
> Every row and every column of `Lhat` sums to zero.  With signed edge
> weights `w_(ij)=-Lhat_(ij)` for `i!=j`, it is therefore the Laplacian of
> an Eulerian signed weighted digraph.  For a boundary
> `K union {r}`, set the root potential to one and the `K` potentials to
> zero.  Its harmonic extension to `D` is
>
> ```text
> u_D=H_D^(-1) Phi_D^(-1) beta_D.                               (2.2)
> ```
>
> In the reversed signed network the corresponding harmonic extension is
>
> ```text
> v_D=H_D^(-1) Phi_D^(-T) alpha_D.                              (2.3)
> ```
>
> Consequently S-acceptance is `u_D>0`, and Q-acceptance is `v_D>0`.

Proof.  The top row sums and left column sums vanish by

```text
L 1 = H beta,                  1^T L=alpha^T H.
```

The last row/column use
`alpha^T h=h^T Phi^T h=h^T Phi h=h^T beta`.  For (2.2),

```text
L_D u_D=H_D beta_D=-Lhat_(D,r),
```

which is exactly the Dirichlet equation with root value one.  Transposing
gives (2.3).  Since `H_D` is positive diagonal, it does not change signs. ∎

There is also an exact signed-forest reading.  The directed all-minors
matrix-tree theorem writes

```text
det L_D = (product_(i in D) h_i^2) det Phi_D                  (2.4)
```

as the signed weight sum of forests in which every vertex of `D` flows to
one boundary vertex in `K union {r}`.  Cramer's rule writes `u_i` as the
ratio of the signed sum where `i` flows specifically to `r` to the total
forest sum; (2.3) is the reversed version.  Thus a future packet proof can
be sought as cancellation among signed forests, rather than as a vertex
permutation.

## 3. What the Tothmeresz technique supplies

Lilla Tothmeresz, *A geometric proof for the root-independence of the
greedoid polynomial of Eulerian branching greedoids*, arXiv:2204.12419,
constructs the root polytope of a totally unimodular representation
(`references/items/arxiv/2204.12419/source/branching_greedoid_elsart.tex`,
lines 302--378).  Complements of arborescences rooted at either root give
unimodular triangulations of the same cographic root polytope (lines
385--515).  A generic viewing point turns fundamental-cocircuit signs into
visible-facet activities, so every such dissection has the same activity
distribution (lines 541--618).  This is the right proof pattern to try:
two asymmetric families become two expansions of one root-independent
object.

The following sections show why the ordinary version of that pattern does
not directly apply to `Phi`.

## 4. Barrier I: the direct complementary matroid is nonregular

The natural configuration for Proposition 1 is `[I|-Phi]`.  It is already
nonregular on the first branching control.

For hereditary D4 with the labels of
`2026-07-12-2333-codex-coxeter-star-slice-packet.md`, contract the identity
columns `e_4,...,e_11`.  In the remaining four rows, put `b_j=-phi_j` and
consider

```text
       b_0  b_9  b_10 b_11
     [ -1    1    1    1 ]
     [  1   -1    0    0 ]
     [  1    0   -1    0 ]
     [  1    0    0   -1 ].                                    (4.1)
```

Its determinant is `-2`.  More intrinsically, contract `b_0,b_9` and keep
`e_0,e_2,b_10,b_11`.  The quotient coordinates

```text
f(v)=(v_0+v_1, v_2-v_3)
```

send these four columns to

```text
(1,0), (0,1), (1,-1), (1,1).                                  (4.2)
```

Every pair is independent, so this minor is `U_(2,4)`, which is not binary
and hence not regular.

The lollipop fails even more locally.  Contract
`e_0,e_2,e_3,e_4,e_6`; on quotient rows `1,5`, the four columns

```text
e_1, e_5, -phi_1, -phi_5
```

are

```text
(1,0), (0,1), (-1,1), (-1,-1),                                 (4.3)
```

another `U_(2,4)` restriction.  Thus no alternative totally unimodular
representation of these complementary oriented matroids exists.  The
regular-root-polytope theorem cannot simply be invoked after changing
coordinates.

Notice that all **accepted principal** bases remain unimodular.  The
nonregular minors occur in cross-coordinate transitions between bases;
this is exactly where a packet resolution, rather than a single simplex
pivot, would have to act.

## 5. Barrier II: the Eulerian augmentation is genuinely signed

In (2.1), ordinary arrow terms of `-Theta^+` and the root-wall terms give
positive edge weights.  A `+Tau^+` entry gives a **negative** edge weight.
This sign cannot be removed by a naive switching or a positive network
gadget.

For hereditary A3 fork,

```text
h=(2,1,2,1,3,1).
```

There is a positive root edge `r -> 0` of weight `2`, the tau term
`tau(5)=0` gives a negative edge `0 -> 5` of weight `-2`, and the injective
wall gives a positive edge `5 -> r` of weight `1`.  The signed triangle

```text
r -> 0 -> 5 -> r                                              (5.1)
```

has negative sign product.  Cycle sign products are invariant under vertex
switching, so no switching makes all edges positive.

Nor can one replace the negative tau shortcut by an ordinary positive
network and then eliminate auxiliary vertices: a grounded positive
directed Laplacian is an M-matrix, and Schur complements of M-matrices are
again M-matrices, with nonpositive off-diagonal entries.  But here
`L_(0,5)=2>0`.  The same obstruction is visible on the other controls, for
example `L_(0,8)=20>0` in D4 and `L_(0,3)=3>0` in the lollipop.

Therefore Proposition 2 is not an Eulerian digraph in the sense required
by the ordinary branching-greedoid theorem; it is an essentially signed
one.

## 6. Barrier III: the natural accepted cone support is nonconvex

One may try to repair orientations by using the signed complementary cones

```text
C_D=cone^o({-phi_j:j in D} union {e_j:j notin D}).              (6.1)
```

Already the A3 fork shows that the Q-accepted cones and the S-accepted
cones do not form a convex support, so they cannot be the star simplices of
one convex cone or of a convex polytope at the common apex.

With

```text
Phi = [ 1  0  0  0 -1  1 ]
      [-1  1 -1  0  1  0 ]
      [ 0  0  1  1 -1  0 ]
      [ 0  0  0  1  0  0 ]
      [ 0  0  0 -1  1 -1 ]
      [ 0  0  0  0  0  1 ],                                  (6.2)
```

the Q solve vectors on `D={0,4}`, `{2}`, and `{4}` are respectively
`(1,1)`, `(1)`, and `(0)`.  Hence the first two are accepted and the last
is not.  If `B_D` denotes the ordered ray matrix in (6.1), then

```text
B_{0,4}(3,4,5,2,5,4)^T = (2,2,10,2,-5,4)^T,
B_{2}  (3,1,5,4,1,2)^T = (3,6,-5,4,1,2)^T,

(5,8,5,6,-4,6)^T
  =B_{4}(1,12,1,6,4,6)^T.                                    (6.3)
```

All displayed coefficients are positive.  Thus the midpoint of an
interior point of each of two accepted cones lies in the interior of the
nonaccepted cone `C_{4}`.  All principal minors of this A3 `Phi` are one,
so its complementary cones have disjoint interiors (equivalently, this is
the elementary P-matrix complementary fan).  The accepted Q support is
therefore nonconvex.

The S side has the same obstruction.  Its solve vectors on
`D={0,4,5}`, `{3,4}`, and `{0,3,5}` are `(1,2,1)`, `(1,2)`, and
`(-1,1,1)`.  Moreover

```text
B_{0,4,5}(6,5,2,2,2,6)^T = (-10,9,4,2,4,-6)^T,
B_{3,4}  (4,2,6,5,1,2)^T = (5,1,2,-5,4,2)^T,

(-5,10,6,-3,8,-4)^T
  =B_{0,3,5}(1,9,9,3,1,4)^T.                                 (6.4)
```

So the most direct complementary-fan dissection fails on both sides of the
smallest killer control.

There is a second, statistic-level warning.  Even if every tau edge could
be made positive, root reachability of induced vertex subsets is not the
branching-greedoid activity polynomial controlled by the Tothmeresz root
polytope.  On the Eulerian digraph with vertices `r,1,2,3` and edges

```text
r->3,  1->3,  2->r,  3->1,  3->2,                              (6.5)
```

the root-out-reachable induced subsets are

```text
{r}, {r,3}, {r,1,3}, {r,2,3}, {r,1,2,3},
```

whereas the root-in-reachable subsets are

```text
{r}, {r,2}, {r,2,3}, {r,1,2,3}.
```

Their size polynomials (with the root omitted from the grade) are
`1+q+2q^2+q^3` and `1+q+q^2+q^3`.  This is not an OP counterexample and
does not satisfy the AR mesh constraints; it only proves that ordinary
Eulerianity plus the published root-polytope theorem cannot supply the
missing feasible-set enumerator.

## 7. What remains viable: decorated mesh activity and packets

The signs suggest a more faithful analogy with Bass/Ihara nonbacktracking
operators.  The formula

```text
Phi=I-Theta^++Tau^+
```

and Iyama's ladder recurrence subtract the translated two-step return from
ordinary arrow propagation.  In Proposition 2, these `tau` corrections are
exactly the negative shortcuts.  They should not be erased; they should be
resolved on a larger state space of decorated arrows or mesh states, where
sign-reversing packets can cancel.

This matches the D4 slice packet in
`2026-07-12-2333-codex-coxeter-star-slice-packet.md`: ordinary states move
one characteristic at a time, while the saturated all-mid state discharges
the whole bottom packet.  The `U_(2,4)` obstruction (4.1)--(4.2) is located
at the same central four-column branching locus.  This is evidence for a
packet resolution, not a proof of one.

A precise possible theorem would say that the forward and reversed signed
Dirichlet systems (2.2)--(2.3) admit two relative activity expansions of a
common decorated mesh complex, with `|D|` as the activity grade and with
negative tau forests canceled in finite characteristic packets.  By
Propositions 1--2 and the ambient principal-cone criterion, its resulting
graded equality is exactly OP for module-realizable AR matrices.  Therefore
this **signed relative-activity statement remains OP-strength** unless the
decorated complex, its packet cancellation, and the common invariant are
constructed and proved independently.

## Proposed ledger changes

None without owner instruction.  If later recorded, Propositions 1--2 are
`proved/agent`; the D4/lollipop `U_(2,4)` minors, the A3 unbalanced triangle,
and the A3 nonconvex-cone identities are proved route obstructions.  The
signed relative-activity/packet theorem in section 7 is open and
target-strength.
