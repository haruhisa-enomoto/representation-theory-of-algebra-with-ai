# Projective-cross Morita cycles reduce to smaller corners

Date: 2026-08-18T22:29:26+09:00

Agent: codex

## Status

The determinant factorization and minimal-counterexample reduction below are
proved/agent. The projective-module description and the two canonical short
exact sequences are proved/literature in Green--Psaroudakis, with exact
locators below. No representation-finiteness or characteristic hypothesis is
used. The result does not say that arbitrary cross-component Hom bimodules
are projective over the diagonal mesh corners.

## Theorem

Let

```text
Lambda=[[A,N],[M,B]]
```

be a finite-dimensional split-basic zero-pairing Morita-context algebra over
a field. Thus `_A N_B` and `_B M_A` are the cross bimodules and both context
pairings are zero. Assume

```text
_A N is projective,             _B M is projective,     (1)
gldim Lambda=d<infinity.                                    (2)
```

Then

```text
gldim A<infinity,              gldim B<infinity,        (3)
det C(Lambda)=det C(A) det C(B).                         (4)
```

Consequently a counterexample which is minimal in the number of simple
modules cannot admit a nontrivial decomposition satisfying (1) and the
zero-pairing condition.

## Finite global dimension descends to the diagonal algebras

A left `Lambda`-module is a tuple with an `A`-component and a `B`-component.
Green--Psaroudakis describe the indecomposable projectives as

```text
T_A(P)=(P,M tensor_A P,id,0),
T_B(Q)=(N tensor_B Q,Q,0,id),                            (5)
```

for projective `A`-modules `P` and projective `B`-modules `Q`; see
arXiv:1303.2083v2, source lines 787--830.

Projection to the `A`-component is exact. Under (1), it sends both kinds of
projectives in (5) to projective `A`-modules: `P` is projective, and
`N tensor_B Q` is a direct summand of a finite sum of copies of `_A N`.
Therefore projecting a finite `Lambda`-projective resolution of `(X,0)`
gives a finite `A`-projective resolution of every `A`-module `X`. Hence
`gldim A<=d`. The symmetric argument gives `gldim B<=d`.

## Alternating tensor nilpotence

For every projective `A`-module `P`, zero context pairings give the canonical
short exact sequence

```text
0 -> (0,M tensor_A P) -> T_A(P) -> (P,0) -> 0.          (6)
```

There is a symmetric sequence starting with a projective `B`-module. These
are the sequences used in Green--Psaroudakis, source lines 1597--1614.
Assumption (1) lets them be iterated without taking additional projective
covers inside `A` or `B`. Starting at `(P,0)`, the successive kernels are

```text
((N tensor_B M)^s tensor_A P,0)                         in degree 2s,
(0,M tensor_A (N tensor_B M)^s tensor_A P)              in degree 2s+1.
                                                               (7)
```

Every middle term is `Lambda`-projective. Since `(P,0)` has projective
dimension at most `d`, the degree-`d` kernel in this particular projective
resolution is projective. A projective tuple of the form `(X,0)` must satisfy
`M tensor_A X=0`, and a projective tuple `(0,Y)` must satisfy
`N tensor_B Y=0`, by (5). Thus the next kernel in (7) is zero. The symmetric
argument starts at every projective `B`-module.

It follows that the alternating cross-tensor operator on

```text
K_0(proj A) direct_sum K_0(proj B)
```

is nilpotent, with exponent at most `d+1`.

## Cartan determinant

Use the notation of Claim 54:

```text
C(Lambda)=[[C_A,X],[Y,C_B]],
U=C_A^(-1)X,                    V=C_B^(-1)Y,
T=[[0,U],[V,0]].                                        (8)
```

The inverses exist integrally by (3). The blocks `U,V` are exactly the
maps on projective-coordinate `K_0` induced by the two cross tensor functors.
The preceding section gives `T^(d+1)=0`. Therefore

```text
C(Lambda)=diag(C_A,C_B)(I+T),
det(I+T)=1,
```

which proves (4).

If `Lambda` had determinant `-1`, equation (4) would force exactly one of
the smaller finite-global-dimension algebras `A,B` to have determinant
`-1`. This proves the minimal-counterexample assertion.

## Relation to the standard-component route

In the standard projective-component setting of Claims 53--54, every product
which leaves one standard component and returns to it is zero: it belongs to
`rad^infinity` between two objects of a component on which the infinite
radical vanishes. Thus a two-component strongly connected block is a
zero-pairing Morita context.

The theorem shows that such a block cannot be a vertex-minimal Cartan
counterexample if both cross-component Hom bimodules are projective on their
target mesh corners. Hence the exact residual is smaller again: a
vertex-minimal counterexample with standard projective components and a
two-component cycle must have a nonprojective cross Hom bimodule on at least
one side. That nonprojectivity is what permits derived round trips to survive
and what prevents global dimension from descending to the diagonal corner by
the elementary restriction argument.

## Canonical implications

- Finite global dimension plus target-side projectivity makes every
  zero-pairing two-block Cartan determinant factor into the two corner
  determinants.
- Such a decomposition cannot occur in a counterexample minimal in the
  number of simple modules.
- In the standard two-component AR-cycle route, at least one cross-component
  Hom bimodule must be nonprojective over its target mesh corner.
