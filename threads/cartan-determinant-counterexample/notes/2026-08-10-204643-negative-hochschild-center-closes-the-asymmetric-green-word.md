# A negative Hochschild-center class closes the asymmetric Green word

Date: 2026-08-10T20:46:43+09:00

Agent: codex

## Status

The explicit central class and the no-tilting consequence are proved/agent.
Derived Morita invariance of Hochschild cohomology is proved/literature.  The
768-word natural-factorization audit is verified-computationally.  This closes
the exact generalized Green dg realization of Claim 99 and its natural signed-
swap reorderings; it does not close the asymmetric Euler lattice or all of its
possible dg realizations.  No counterexample is obtained here.

## 1. A degree-minus-one central path

Write the 22 factors of Claim 99 in their displayed order as
`alpha_1,...,alpha_22`.  In the generalized Green algebra, an arrow word is
nonzero exactly when its labels are strictly increasing and its endpoints are
composable.  In matrix-unit notation, consider

```text
z=alpha_1 alpha_9 alpha_10 alpha_22
```

Here only `alpha_9`, the middle factor of `W_35`, has degree `-1`; hence
`degree(z)=-1`.  Its endpoint calculation in matrix-unit notation is

```text
E_05 E_53 E_35 E_50=E_00.
```

Thus the expression is a nonzero increasing path and a loop at vertex `0`.
It is not the stationary idempotent; the matrix units here only record
endpoints and composability.

The path starts with the first factor and ends with the last factor.  Every
product of a nonstationary increasing path with `z`, on either side, therefore
contains a label inversion and is zero.  Thus the graded radical annihilates
`z` on both sides.  For the primitive idempotents,

```text
e_i z=z e_i=delta_(i0) z.
```

Consequently `z` is a nonzero homogeneous element of the graded center.

## 2. Negative Hochschild cohomology forbids every ordinary tilting generator

Regard `z` as a zero-arity Hochschild cochain.  Its Hochschild differential is
the graded commutator, which vanishes because `z` is graded-central.  The
internal differential of the Green algebra is zero, and there are no
negative-arity cochains.  Hence `z` is not a boundary and

```text
HH^(-1)(G) != 0.                                      (1)
```

Suppose `T` were an ordinary tilting generator of `Perf(G)`.  Its derived
endomorphism dg algebra would have cohomology

```text
H^r REnd_G(T)=Hom(T,T[r])=0 for r != 0.
```

It would therefore be quasi-isomorphic to the ordinary finite-dimensional
algebra `B=End(T)`, and `G` and `B` would be derived Morita equivalent.
Hochschild cohomology is invariant under derived Morita equivalence, whereas
an ordinary algebra has `HH^r(B)=0` for every `r<0`.  This contradicts (1).
Thus the 22-cell Green category has no ordinary tilting generator at all.

For the dg Morita formalism and Hochschild cohomology as the derived
endomorphisms of the diagonal, see Bertrand Toen, *The homotopy theory of
dg-categories and derived Morita theory*, arXiv:math/0408337v1, especially
source lines 2144--2178 and 2182--2205.  This is the stronger obstruction that
Claim 70 did not provide: it excludes arbitrary perfect cones, not only shifts
of the standard projectives or differentials on the same graded generators.

## 3. The obstruction survives all natural signed-swap reorderings

There are 24 distinct signed-swap cores obtained by

1. permuting the blocks `W_02,W_35,W_03,W_03`;
2. independently replacing `W_ij` by `W_ji=-W_ij`; and
3. retaining exactly the choices whose product is `Pi`.

Each of the five paired shears has two orders for its two commuting elementary
arrows.  Combining these choices gives exactly

```text
24 * 2^5 = 768
```

natural 22-factor words for the same matrix `C`.  Exact enumeration of every
increasing path in every word finds a negative-degree two-sided socle cycle in
all 768 cases; the minimum number is four.  Thus merely reordering these
blocks, reversing their signed-swap orientations, or exchanging the arrows in
a paired shear cannot remove the Hochschild obstruction.

Run

```text
uv run python experiments/cartan-determinant-counterexample/asymmetric-descent-target/verify_negative_center.py
```

for the exact audit.  The program also checks the explicit path `z`, the
canonical Cartan matrix, and the complete 768-word count.

## 4. What remains alive

The nonsymmetric lattice of Claim 99 still has the correct two descent signs
and remains the preferred numerical target.  What is closed is its current
zero-differential ordered-path realization.  A successor must change more than
the natural factor order.  Viable possibilities are:

- a genuinely different signed elementary factorization whose generalized
  Green algebra has no negative Hochschild cohomology;
- a larger semi-free model with added cells and a differential which kills the
  negative central cycle while preserving smoothness and the Euler lattice; or
- a non-Green smooth proper category realizing the same equivariant lattice.

Negative Hochschild cohomology is now a cheap necessary pre-screen before any
further attempt to construct an ordinary tilting compiler.

## Canonical implications

- The exact 22-cell Green dg category of Claim 99 admits no ordinary tilting
  generator because `HH^(-1)` is nonzero.
- All 768 natural signed-swap and paired-arrow reorderings have the same kind
  of negative central obstruction.
- The asymmetric descent lattice remains open, but its next realization must
  alter the dg model rather than only mutate the displayed word combinatorially.
