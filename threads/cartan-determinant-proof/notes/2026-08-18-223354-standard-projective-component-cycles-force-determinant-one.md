# Standard projective-component cycles force determinant one

Date: 2026-08-18T22:33:54+09:00

Agent: codex

## Status

The theorem below is proved/agent from three proved inputs: the standard
mesh-corner grading of Claim 52, the convex-corner argument of the earlier
form of Claim 53, and Minamoto--Yamaura's proved/literature criterion for
finite global dimension of a trivial extension. The field is algebraically
closed so that ordinary full mesh categories are available. The same proof
works for standard modulated mesh components over another field.

## Statement

Let `A` be a finite-dimensional algebra of finite global dimension over an
algebraically closed field. Let `Sigma_P(A)` be the directed graph whose
vertices are the Auslander--Reiten components containing indecomposable
projectives and whose arrows record nonzero Hom spaces between projectives
in distinct components. Assume:

1. every projective-containing component is standard in the full
   mesh-category sense; and
2. every strongly connected component of `Sigma_P(A)` is either one vertex
   or a chordless directed cycle.

Then

```text
det C(A)=1.                                             (1)
```

The acyclic theorem formerly recorded as Claim 53 is the special case in
which every strongly connected component is a singleton.

## Reduction to strongly connected blocks

Topologically order the strongly connected components of `Sigma_P(A)`.
Grouping primitive idempotents accordingly makes `A` and `C(A)` block
triangular. For a strongly connected block `S`, let

```text
A_S=e_S A e_S.
```

The corresponding ordinary-quiver vertex set is convex. Indeed, a quiver
path which left `S` and returned would give a directed cycle in the
condensation graph of `Sigma_P(A)`. Hence the Green--Marcos convex
homological-epimorphism theorem used in the earlier Claim 53 gives

```text
gldim A_S<infinity.                                    (2)
```

It remains to prove `det C(A_S)=1` for each block.

## A chordless component cycle is a square-zero extension

Suppose that `S` is a directed cycle of distinct standard AR components

```text
C_0 -> C_1 -> ... -> C_(m-1) -> C_0.                  (3)
```

Let `e_i` sum the primitive idempotents whose projectives lie in `C_i`, and
put

```text
R=product_i e_i A_S e_i,
X=direct_sum_(i!=j) e_i A_S e_j.                       (4)
```

Every morphism between distinct AR components belongs to
`rad^infinity(mod A)`. Since this is a two-sided ideal, a product of two
cross-component morphisms which returns to its starting component lies in
`rad^infinity` between objects of that component. Standardness makes this
space zero.

If a product of two cross-component morphisms instead ends in a third
component and is nonzero, it creates a shortcut arrow in `Sigma_P(A)`. Along
the chordless cycle (3), that shortcut together with the remaining part of
the cycle gives a shorter directed cycle, a contradiction. There are no
other composable cross blocks. Therefore

```text
X^2=0,                  A_S=R semidirect_product X.     (5)
```

Thus `A_S` is the square-zero trivial extension of its product of diagonal
mesh corners.

## Derived tensor nilpotence

Minamoto--Yamaura prove the exact criterion: for a trivial extension
`T=R semidirect_product X`,

```text
gldim T<infinity
iff
gldim R<infinity and X^(tensor_R^L a)=0 for some a>0.  (6)
```

See Hiroyuki Minamoto and Kota Yamaura, *Homological dimension formulas for
trivial extension algebras*, arXiv:1710.01469v1, Corollary 4.15 at source
lines 2604--2636. In fact their proof gives vanishing for every
`a>gldim T` in the forward direction.

Apply (6) to (2) and (5). Each diagonal corner

```text
B_i=e_i A_S e_i
```

has finite global dimension. Since `C_i` is a standard AR component, `B_i`
inherits the positive mesh-path grading of Claim 52, and Wilson--Saorin gives

```text
det C(B_i)=1.                                           (7)
```

Let `D=diag(C(B_i))` and let `Y` be the off-diagonal part of `C(A_S)`.
The matrix

```text
T_0=D^(-1)Y                                             (8)
```

is the map on projective-coordinate `K_0(R)` induced by
`X tensor_R^L -`. Derived tensor nilpotence in (6) gives `T_0^a=0`.
Therefore

```text
C(A_S)=D(I+T_0),
det C(A_S)=product_i det C(B_i)=1.                     (9)
```

For a singleton strongly connected block, the same conclusion follows
directly from convexity, standardness, and the mesh grading. Multiplying the
diagonal determinants of the block-triangular `C(A)` proves (1).

## Exact remaining graph obstruction

Under full standardness, neither one-way interaction nor a simple directed
cycle among projective AR components can support a Cartan counterexample. A
remaining strongly connected component must be more complicated than a
cycle. Equivalently, after suppressing parallel arrows, it has a vertex with
at least two incoming or at least two outgoing component edges, or has an
additional chord. Such branching prevents the full off-diagonal component
space from being a square-zero ideal: two-step cross-component products may
land along an already existing shortcut, so Minamoto--Yamaura's trivial-
extension criterion no longer applies directly.

The exact next target is therefore a filtered or iterated-extension analogue
of (6) for a branching component graph, not a theorem excluding cycles in
general.

## Canonical implications

- Claim 53 now includes both acyclic projective-component graphs and graphs
  whose strongly connected blocks are chordless directed cycles.
- Any algebraically closed-field counterexample with all projective
  components standard must have a branching strongly connected block in its
  projective-component Hom graph.
- The remaining obstruction is a non-square-zero cross-component extension;
  simple cyclic interaction is derived nilpotent at finite global dimension.
