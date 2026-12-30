# The global correction system is a forest of fold blocks

Date: 2026-08-26T13:14:24+09:00
Agent: codex
Status: open; the submitted proof failed independent audit

## Audit correction

The argument below is preserved as a failed proof attempt.  It does not prove
a global fold-block decomposition by allowed gauge operations, control
same-layer cross-effects, or justify the use of the minimal-socle functional
in the general correction system.  It is not evidence for the stated result.
See [the independent whole-proof audit](2026-08-26-140613-independent-whole-proof-audit.md).

## Result

Let `A` be a basic finite-dimensional representation-finite algebra over an
algebraically closed field, and put `P=ray(A)`.  At every radical correction
order, the zero-preserving representative-correction system has, after
invertible row and column operations within that order, the form

```text
ordinary unit pivots  ⊕  critical square-fold blocks.             (1.1)
```

The ordinary free incidence graph obtained by deleting the fold self-blocks
is a forest.  The mesh quotient may kill or identify some of the free cycle
lines, but its cokernel has a basis represented by square folds.  Two
linearly independent chosen fold representatives cannot have the same base
object.  Effects between different orders are strictly upper triangular.

Consequently the filtered elimination theorem applies to the complete
representative system.  The algebra `A` has a normed multiplicative basis,
compatible with every radical power.  If `2≠0`, all fold residues clear and
the resulting basis identifies `A` with `kP`.  In characteristic two the
remaining residues may be transferred to pairwise base-distinct marked
seams.

This note proves existence of the normed basis and standardness away from
characteristic two.  It deliberately does not yet identify the intrinsic
independent site set `R(P)`: mesh consequences could a priori kill or identify
free fold-cycle lines.  It also does not construct every abstract marked
form, prove representation-finiteness of toggles, classify arbitrary
category isomorphisms, or perform Morita transport.

## 1. One correction layer

Choose the common zero-detecting lift of Claim 3.  Fix one radical order and
pass to the associated graded.  There are two sorts of rows:

- collision rows, comparing two products with the same nonzero ray output;
- zero rows, requiring a quotient-zero product to remain literally zero.

Claim 8 makes the unrestricted collision correction surjective, and Claim 7
puts the entire zero-preserving failure in one relative quotient.  Claim 14
allows us to work on primitive binary relations: changing a binary cut is a
bar boundary, while radical whiskers move strictly deeper.

Claim 15 presents the remaining associated-graded correction map by path
rotation.  Its free incidence components are paths and cycles.  Endpoint-port
transport from Claim 13 contracts every bitransit interval without changing
the cokernel.  Claim 18 then gives the complete list of support-minimal
surviving classes:

```text
distinct-port cycle  : impossible;
repeated-port cycle  : one square fold.                         (2.1)
```

It follows immediately that deleting the repeated-square self-blocks leaves
a forest.  Indeed, any cycle in what remains contains an inclusion-minimal
cycle; (2.1) would make it another fold self-block, contrary to its deletion.
Root propagation gives a unit pivot on every forest edge.  The only unpivoted
current-layer matrix is therefore the exact block of Claim 12,

```text
(b,z) ↦ (b+d−2c, z+εd).                                  (2.2)
```

Before mesh consequences are imposed, this argument does not require the
vertex supports of two folded diagrams to be disjoint.  It only uses the
incidence support seen by the correction map.  Equation (15.1) of Claim 15
then takes a quotient of the direct sum of free fold-cycle lines; it may kill
or identify lines, but creates no new carrier type.

## 2. There is at most one fold line at a base

The local corner at an object `x` has one first radical port `r`.  Suppose
that two distinct support-minimal square folds had base `x`.  Both repeated
sides are then `r²`.  Contract their common bitransit segments and stop at
the first divergence.  If no divergence occurs, the two paths differ only by
proper interlacement and define the same primitive relation class.

At a genuine first divergence choose one object `s` on the first branch and
one object `t` on the second.  Minimality and the port-contraction argument of
Claim 18 make the four branch segments relative arrows

```text
x→s,  s→x,  x→t,  t→x.                                  (3.1)
```

The port `r` is a relative loop at `x`: a factorization of `r` through either
branch would have corner valuation at least two, since the full return through
that branch is `r²`, whereas `r` has valuation one.  A factorization of one
branch through the other would contract the first divergence, again contrary
to minimality.

Thus the radical-square-zero quotient of the full corner on `{x,s,t}` has
relative quiver

```text
                 s
                 ⇅
             r ↻ x
                 ⇅
                 t.                                      (3.2)
```

Its separated graph is affine `D̃₅`; in the separated-vertex order used by
the exact check its positive null root is

```text
(2,1,1,2,1,1).                                           (3.3)
```

Hence the quotient is representation-infinite.  Full corners and quotients
of a representation-finite algebra are representation-finite, a
contradiction.  Therefore a base supports at most one fold relation class.

The finite arithmetic assertion in (3.3) was rerun by

```text
uv run python \
  experiments/normalization-form-theory/three_point_base_loop_shapes.py
```

The script uses exact integer Cartan matrices and rational LDL tests; no
floating-point or search heuristic is involved.  Only its displayed
common-base `D̃₅` calculation is used here.

## 3. Fold representatives span the cokernel

Let `Q` be the current-layer relative cokernel.  Its globally
support-minimal nonzero classes span `Q`.  To see this, let `W` be their span
and choose, if possible, a class outside `W` with a representative of least
support.  If a nonzero class has a representative with strictly smaller
support, that class belongs to `W` by minimality; subtracting a scalar multiple
which cancels one coordinate leaves a class outside `W` with smaller support.
If no such class exists, the chosen class is itself support-minimal and lies
in `W`.  Both alternatives are contradictions.

Choose a basis of `Q` from these support-minimal classes.  Claim 18 says that
every chosen basis vector is represented by a square fold.  Thus

```text
Q = ⨁_{j=1}^q k·q_j                                     (4.1)
```

whose `q_j` are fold representatives.  Section 2 implies that two independent
members of this chosen basis cannot use the same local fold line at one base.
The remaining rows and columns split into unit pivots by Gaussian
elimination.  This proves (1.1).

Claim 12 still makes criticality of each representative intrinsic: its zero
seam is critical exactly when the ray of `δrβ` is nonzero.  What has not yet
been proved is that all geometric critical sites survive independently in
`Q`; equation (15.1) of Claim 15 leaves precisely that isolation question.

## 4. Radical depth makes the blocks triangular

Order the correction layers by output radical depth.  A same-ray change of a
representative in depth `n` changes its current defect linearly.  Every term
which contains that correction together with another positive-radical factor,
or contains two corrections, lies in strictly larger radical depth.  Claim
14 gives the same statement on primitive relation rows: collision transport
is one-way and zero rows are absorbing.

Thus current-layer row and column operations may have arbitrary effects on
later layers but none on earlier layers.  Nilpotence of `rad A` makes the
order finite.  Combining (1.1) with (2.2) gives exactly the hypotheses of the
filtered elimination theorem, Claim 2.

## 5. The normed basis

Apply Claim 2 recursively, starting with the zero-detecting lift.

- Every ordinary collision and every noncritical fold clears in all
  characteristics.
- If `2≠0`, every critical fold clears as well.
- In characteristic two, a critical current-layer residue is either zero or,
  after the diagonal ray rescaling of Claim 12, one.  The `d`-move in (2.2)
  transfers a nonzero cubic return residue to the distinguished zero seam.

The scalar collision equations are cleared by the coefficient-independent
contour exactness of Claim 8; the fold scalar is normalized by the diagonal
rescaling already included in Claim 2.  Put scalar normalization before the
corresponding fold diagonal in the finite order, so the latter does not
reopen an earlier block.

At termination, the chosen lift of each nonzero ray is a basis element and
the product of two basis elements is either zero or one basis element.  At a
marked characteristic-two fold the only exceptional former zero product is
the seam product, which is the single inserted basis ray.  Hence the basis is
normed and multiplicative.

The nonidentity basis elements span the categorical radical.  Products of
`n` of them span `radⁿ A`, and multiplicativity makes every nonzero such
product a basis element.  Linear independence therefore shows that

```text
B ∩ radⁿ A(x,y)
```

is a basis of every radical layer.  If `2≠0`, no seam is marked, so the basis
multiplication is exactly the linearization of `P`; therefore `A≅kP`.

In characteristic two, the chosen cokernel coordinates are unchanged by any
zero-preserving current-layer gauge, because (2.2) has diagonal coefficient
`2=0`; later gauges cannot change an earlier layer.  They can therefore be
represented by a pairwise base-distinct collection of marked seams.  Turning
that collection into the intrinsic site set `R(P)`, independent of the chosen
cokernel basis, remains the next isolation task.

## Canonical implications

- The normed multiplicative-basis theorem is proved for basic connected
  representation-finite algebras, including characteristic two.
- Compatibility with every radical power is automatic from the normed table.
- Standardness `A≅k ray(A)` is proved when `2≠0`.
- The remaining form-theory tasks begin with proving that free critical fold
  lines survive independently, then arbitrary-subset construction,
  representation-finiteness under toggling, full isomorphism uniqueness and
  `Aut(P)` descent, followed by nonbasic/Morita transport.
