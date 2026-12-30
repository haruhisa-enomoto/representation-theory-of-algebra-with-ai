Date: 2026-07-17T10:37:54+09:00
Agent: codex
Type: synthesis
Strand: representation-directed zero-flux
Related strands: bounded-harmonic gates, weak OP, characteristic transport

# The canonical Shapley mesh current and its branching conservation target

## Outcome

There is a canonical, order-independent version of the product-replacement
current in claim 109 at `q=1`.  It is obtained by averaging over every order
of replacement, equivalently by the Shapley product formula.  This removes a
real ambiguity in the earlier characteristic currents: the resulting current
is rational, invariant under relabelling of the paired gates, and decomposes
the weak Q/S difference exactly.

The simplest hoped-for conclusions are false.  The current does not cancel
on each extended-translation characteristic: inward hereditary `A3`,
hereditary `D4`, and loop-two-exits give exact counterexamples.  Nor is the
hybrid Q/S interpolation generally constant or invariant under `t -> 1-t`.

The nonzero characteristic currents nevertheless have one precise common
form.  At the unique chiral branching characteristic they are

```text
(-r a, a, ..., a),
```

where `r` is the number of arms: `r=1` for inward `A3`, `r=3` for `D4`, and
`r=2` for loop-two-exits.  Thus the surviving weak-OP target is no longer an
order-dependent cross-characteristic transport.  It is the following
falsifiable conservation statement:

> **Branch-current target.**  The canonical Shapley current on the
> extended-translation characteristics is a sum of mesh-Laplacian branch
> boundaries.  Every such boundary has total coefficient zero, so this
> statement would imply weak OP.

This target is still weak-OP strength globally.  The gain is that its local
generators and its required conservation law are explicit and the three
nonzero controls support exactly the predicted generator, rather than merely
exhibiting unexplained aggregate cancellation.

## 1. The order-independent product identity

Let `A_i,B_i` be scalars indexed by a finite set `I`.  Put

```text
w_i(A,B)
 = integral_(0)^1 product_(j != i) ((1-t)B_j+tA_j) dt.
```

Differentiating the product along the straight-line interpolation gives

```text
product_i A_i-product_i B_i
 = sum_i (A_i-B_i) w_i(A,B).                         (1)
```

Equivalently, `w_i` is the average of the prefix/suffix coefficient over all
orders of replacing the `B` factors by the `A` factors.  Formula (1) is
therefore independent of an order and equivariant under every simultaneous
permutation of the paired factors.

For `A_i,B_i in {0,1}`, the coefficient is explicit.  If some
`j != i` has `(A_j,B_j)=(0,0)`, then `w_i=0`.  Otherwise, if among the other
indices there are `a` pairs `(1,0)` and `b` pairs `(0,1)`, then

```text
w_i = integral_0^1 t^a(1-t)^b dt = a! b!/(a+b+1)!.   (2)
```

This is the exact rational arithmetic used in the certificate.

## 2. Application to the bounded-harmonic gates

Let `K` be the AR mesh matrix, `h` the total-dimension ceiling, and pair the
Q gate at `y` with the S gate at `sigma(y)`, where `sigma(y)=tau y` for
nonprojective `y` and `sigma(p)=nu p` at the projective boundary.  At `q=1`
write

```text
A_y(delta)=1_(delta_y=h_y or (K^T delta)_y=0),
B_y(delta)=1_(delta_(sigma y)=h_(sigma y)
             or (K delta)_(sigma y)=0).
```

The bounded-harmonic theorem gives

```text
R_Q(A;1)-R_S(A;1)
 = sum_delta sum_y (A_y(delta)-B_y(delta)) w_y(delta). (3)
```

For a nonprojective `y`, put `x=tau y`,
`c_v=1_(delta_v=h_v)`, and
`R_y=1_((K^T delta)_y=0)=1_((K delta)_x=0)`.  Claim 109's local identity
specializes to

```text
A_y-B_y=(c_y-c_x)(1-R_y).                             (4)
```

Equations (2)--(4) define the canonical vertex current.  Summing it over a
cycle of `sigma` defines the canonical characteristic current.  Unlike the
earlier prefix/suffix telescope, neither definition depends on a chosen
ordering.

The projective terms use the same formula (3), with the projective Q gate
paired with the Nakayama injective S gate; there is no interior equality (4)
at that wall.  The branch-current target must therefore include the
projective/injective boundary terms, not only the nonprojective meshes.

## 3. Exact discriminator

The permanent certificate is

```text
experiments/op-invariance/shapley_mesh_current.py
data/op-invariance/shapley_mesh_current.json
results/op-invariance/shapley_mesh_current.md
```

with command

```text
bash tools/uv-run python experiments/op-invariance/shapley_mesh_current.py
```

It performs full exact bounded-box enumeration on all thirteen algebraic
controls with retained heights, from 72 through 829,440 box states.  It
reconstructs `K`, the Hom matrix, `nu`, and `sigma`; checks the endpoint weak
totals; verifies (1) pointwise; and records every rational vertex and cycle
current.

The three nonzero rows are

```text
inward A3:
  (-39/10, 39/10),

D4:
  (-902879/9240,
    902879/27720, 902879/27720, 902879/27720),

loop-two-exits:
  (-48133/1155, 48133/2310, 48133/2310).
```

These are exactly `(-r a,a,...,a)` for `r=1,3,2`.  Every characteristic
current is zero on linear `A3`, radical-square-zero `A3`, crossing,
`k[x]/x^4`, `k[x]/x^5`, the recorded cyclic Nakayama control, commutative
square, and both `A4` orientations; the one characteristic of the lollipop
also has zero total, although its interior and boundary parts are separately
nonzero.

The interpolation

```text
Z(t)=sum_delta product_y ((1-t)B_y(delta)+tA_y(delta))
```

is not constant on eleven of the thirteen controls.  It is not invariant
under `t -> 1-t` on inward `A3`, `D4`, lollipop, and loop-two-exits.  Hence
weak OP cannot be obtained by claiming homotopy invariance or reflection
symmetry of this straight-line hybrid partition function.  Only the endpoint
integral in (1), together with a genuine branch-conservation theorem, remains.

## 4. Status and next lemma

This note does not prove weak OP.  Formula (1) alone is an exact
re-expression of the target.  Its admissible new content is the canonical
order-free current and the certified mechanism discrimination:

- per-characteristic cancellation is refuted;
- constant or reflection-symmetric interpolation is refuted;
- the first three nonzero algebraic controls all lie on the same explicit
  mesh-Laplacian branch ray.

The next mathematical lemma must construct the branch-boundary decomposition
from the AR mesh equations and the Shapley interaction coefficients, including
the Nakayama boundary.  Introducing another current without such a local
decomposition would repeat the reformulation cycle.

## Proposed ledger changes

- Record the canonical Shapley product current and its exact formula as a
  proved order-independent refinement of claim 109 at `q=1`.
- Record independent characteristic cancellation and constant/reflection-
  symmetric hybrid interpolation as refuted on the exact stated controls.
- Add the mesh-Laplacian branch-current decomposition as the sole surviving
  weak-OP target of this zero-flux route; keep weak OP and graded OP open.
