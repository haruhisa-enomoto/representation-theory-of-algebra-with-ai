# Semifree cell flow and quadratic relation capacity

Date: 2026-07-24T10:01:50+09:00
Agent: codex; cell-flow proof attack supplied by internal agent
`last_cell_elimination`, independently audited by internal agent
`rank2_symmetric_serre`; quadratic-capacity proof and synthesis by lead
codex

Status: proved/agent; verified-computationally in the displayed finite
rank-two scopes; no proof of the Cartan determinant conjecture

## Outcome

Two independent necessary conditions sharpen the numerical boundary.

First, every evaluated component of a finite unshifted minimal semifree
resolution has a capacity-perfect matching compatible with the cell order
and with reachability through degree-one twisting corners.  This strictly
strengthens the last-cell top-support lemma and excludes the two formal
tables displayed in Claim 40.

Second, every split basic algebra satisfies the entrywise
quadratic-relation capacity inequality

```text
B_1^2-B_2 <= C-I-B_1.                                (1)
```

The right side is the matrix of dimensions of `J^2`.  Inequality (1)
excludes both Claim 40 tables even before common-differential
compatibility is considered.

A symmetric table was found which passes the complete controlled
τ-Hochschild intervals and the new cell-flow matching test:

```text
C=[[2,3],[3,4]],

B_0=I,
B_1=[[0,3],[3,0]],
B_2=[[3,2],[2,6]],
B_3=[[1,5],[5,9]],
B_4=[[2,9],[9,0]],
B_5=[[9,0],[0,0]].
```

It is only an independence witness for those two packages.  It violates
(1), since

```text
(B_1^2-B_2)_(1,1)=6 > 1=(C-I-B_1)_(1,1).
```

It also saturates both off-diagonal arrow capacities and hence violates
the already canonical rank-two Loewy frontier
`cartan-determinant-counterexample:14`: a determinant-negative
finite-global-dimension two-simple algebra must have `J^4!=0`, forcing
nonzero higher radical layers in both off-diagonal corners.

Thus no displayed formal table survives the combined canonical package.
No theorem excluding all possible tables, all ranks, or all global
dimensions was obtained.

## Evaluated cell complexes

Let `E` be the proper minimal positive Yoneda `A_infinity` algebra over
`S=k^n`, and let

```text
P_i=direct-sum_(p=1)^N x_p e_(j_p)E -> S_i
```

be a finite minimal unshifted right semifree resolution.  In a strict
semifree order,

```text
delta_(rp) in e_(j_r)E^1e_(j_p),       delta_(rp)!=0 => r<p.
```

For a terminal vertex `v`, evaluation at `e_v` is a direct summand of the
underlying cochain complex, with blocks

```text
dim x_p e_(j_p)E^q e_v=B_q(j_p,v).                  (2)
```

Its cohomology is `k` in degree zero when `v=i` and is zero otherwise.
The first cell has type `i`.  Its degree-zero coordinate is closed,
cannot be a boundary by positivity, and spans the unique cohomology class.
Quotienting that coordinate subcomplex leaves an exact based complex.

## Twisting reachability

A component of the twisted differential from cell `p` to cell `r` is a
sum of terms

```text
m_(ell+1)(
  delta_(r a_(ell-1)),...,
  delta_(a_1 p),z)
```

over descending chains

```text
p>a_1>...>a_(ell-1)>r.
```

If the component is nonzero, at least one such chain has every twisting
entry nonzero.  Consequently the actual differential support lies in the
transitive closure of the potential graph

```text
p -> r  only if  p>r and B_1(j_r,j_p)>0.             (3)
```

Cancellation can remove a potential component, but cannot create a
component outside (3).

## Filtered Hall theorem

Consider any finite exact based cochain complex

```text
V^q=direct-sum_p V_p^q
```

whose differential is supported on adjacent cohomological degrees and on
a fixed directed reachability relation between cell blocks.  Then the
bipartite graph of even and odd basis coordinates has a perfect matching
using only nonzero differential entries.

To prove this, let `J_0` be the degree-zero coordinate set after removal
of the distinguished cohomology coordinate.  Exactness makes `d^0`
injective on its span.  Choose coordinate rows `I_0` supporting a nonzero
maximal minor.  Their complement `J_1` is a coordinate complement to
`im d^0=ker d^1`, so `d^1` is injective on `span(J_1)`.  Continue
inductively, obtaining coordinate partitions

```text
basis(V^q)=I_(q-1) disjoint-union J_q
```

and nonzero square minors `d^q[I_q,J_q]`.  A nonzero permutation monomial
in each minor matches every coordinate in `J_q` to a distinct coordinate
in `I_q`.  The union is a perfect matching.  No basis change or
noncancellation assumption is used.

Aggregating coordinates in (2) gives nodes `(p,q;v)` of capacity
`B_q(j_p,v)`.  Integral max flow in the adjacent-degree graph restricted
by (3) is therefore a necessary condition.  The same proof for the
opposite algebra uses

```text
C^T,       B_q^T.
```

Passing the maximal-potential test constructs only an abstract split
vector-space complex.  It does not construct common higher products,
twisting entries, Maurer--Cartan solutions, or an algebra.

## Exact cell-flow boundary

The Claim 40 symmetric table has no zero top row, so it already fails the
last-cell condition.  The Claim 40 nonsymmetric table has a zero top row
but fails a Hall capacity inequality in the right `P_1` component and
also fails on the opposite side.

For the displayed cell-flow witness, the words

```text
P_1: 12122,
P_2: 2111222
```

pass on the right and opposite sides.  Their matching totals at terminal
vertices `1,2` are

```text
P_1: 44/44, 43/43,
P_2: 62/62, 60/60.
```

Exhaustive word enumeration gives one feasible word among the three
endpoint-admissible `P_1` words and five among the ten `P_2` words.  Exact
integer arithmetic also verifies every controlled one-sided and mixed
τ-Hochschild interval from Claim 40.

These statements deliberately have only rank/support scope.

## Quadratic relation capacity

Let `A=kQ/I` be a split basic bound-quiver algebra, let `R` be the arrow
ideal of `kQ`, and let `J=J(A)`.  With the campaign conventions,

```text
B_1(y,x)=dim e_y(J/J^2)e_x,
B_2(y,x)=dim e_y I/(RI+IR)e_x.
```

Multiplication induces a surjection

```text
(J/J^2) tensor_S (J/J^2) -> J^2/J^3.                (4)
```

Fix an endpoint corner.  If a quadratic path combination `q in R^2`
maps to zero in `J^2/J^3`, then

```text
q in I+R^3.
```

Choose `h in R^3` with `q-h in I`.  Since `RI+IR` lies in `R^3`, taking
the quadratic initial part gives a well-defined surjection from the
minimal relation space onto the kernel of (4).  Therefore

```text
dim ker(4) <= B_2
```

entrywise, and hence

```text
dim(J^2/J^3) >= B_1^2-B_2.                           (5)
```

On the other hand,

```text
dim J^2=C-I-B_1,                                     (6)
```

again corner by corner.  Combining (5) with
`dim(J^2/J^3)<=dim J^2` proves (1).  The argument includes filtered
relations with higher tails; it does not confuse them with literal
quadratic zero-relations.

For the Claim 40 tables, (1) fails respectively at

```text
symmetric:    5>1 in corner (1,1),
nonsymmetric: 14>6 in corner (2,2).
```

The cell-flow witness fails by `6>1` in corner `(1,1)`.

## Reproduction

Run:

```text
uv run python \
  experiments/cartan-determinant-proof/\
  verify-semifree-cell-flow-boundary.py

uv run ruff check \
  experiments/cartan-determinant-proof/\
  verify-semifree-cell-flow-boundary.py

uv run ruff format --check \
  experiments/cartan-determinant-proof/\
  verify-semifree-cell-flow-boundary.py
```

The exact checks passed under Python `3.12.11` and Ruff `0.15.22`.

## Canonical implications

- Every actual unshifted semifree resolution satisfies the maximal
  degree-one-reachability Hall condition on both module sides.
- Every actual split basic algebra satisfies the entrywise
  quadratic-relation capacity inequality (1).
- All formal determinant-negative tables displayed in Claims 12 and 40
  and in this note are excluded by at least one stronger canonical
  condition; they remain only scoped independence witnesses.
- Dimension-only compatibility of common coefficient complexes is not the
  next missing datum.  A future attack must use actual multiplication,
  common differential maps, or higher-product identities.

## Evidence

- Cell-flow proof attack and original exact verifier:
  `.research-scratch/cartan-determinant-proof/last-cell-elimination/`
- Independent cell-flow proof audit:
  `.research-scratch/cartan-determinant-proof/audit-cell-flow/REPORT.md`
- Common-differential scratch handoff:
  `.research-scratch/cartan-determinant-proof/tau-common-differential/`
- Quadratic-capacity audit scratch, interrupted at parking:
  `.research-scratch/cartan-determinant-proof/audit-quadratic-capacity/`
- Dependencies: Claims 39--41 and
  `cartan-determinant-counterexample:14`.
