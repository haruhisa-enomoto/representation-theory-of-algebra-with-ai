# Enomoto for all radical-square-zero algebras

Date: 2026-08-11T12:14:35+09:00

Agent: codex

Status: proved/agent

## Statement

Let `k` be algebraically closed and let `A` be a finite-dimensional basic
`k`-algebra with `(rad A)^2=0`. If `A` is brick-infinite, then `mod A`
contains an infinite semibrick.

Thus Enomoto's infinite-semibrick conjecture holds for every
radical-square-zero algebra, with no restriction on the number of simple
modules or the representation type.

## The separated-quiver reduction

Let `Q^s` be the separated quiver: it has vertices `i^+,i^-` for every
vertex `i` of the Gabriel quiver of `A`, and an arrow `i^+->j^-` for every
arrow `i->j` of `A`. A single subquiver chooses one of `i^+,i^-` for each
`i`.

Adachi's radical-square-zero criterion, in the form proved by Aoki, says
that `A` is tau-tilting finite if and only if every single subquiver of
`Q^s` is a disjoint union of Dynkin diagrams. See Aoki,
arXiv:1803.03795v2, Corollary `tau-tilt-finite`, source lines 2089--2148.

Suppose `A` is brick-infinite. By the brick-finite/tau-tilting-finite
equivalence, it is tau-tilting infinite. The criterion therefore gives a
single subquiver `R` of `Q^s` which is not Dynkin. Its path algebra `H=kR`
is representation-infinite hereditary (and itself has radical square zero,
because `R` is bipartite with all arrows from plus to minus vertices).
By claim 6, `mod H` has an infinite semibrick.

## Full embedding of the selected sign pattern

There is an exact fully faithful functor

```text
Phi_R : mod H -> mod A.
```

For a representation `X` of `R`, define the vector space of `Phi_R(X)` at
the original vertex `i` to be `X(i^+)` if `i^+` was selected and `X(i^-)`
if `i^-` was selected. For an arrow `alpha:i->j` of `A`, use the arrow map
of `X` when `i^+->j^-` belongs to `R`, and use zero otherwise. Every product
of two radical arrows acts by zero, so the defining relations of `A` are
satisfied.

Because the sign pattern chooses at most one copy of each original vertex,
a morphism between two lifted representations is exactly a morphism of
`R`-representations: there are no additional top-to-radical blocks at one
vertex. Thus

```text
Hom_A(Phi_R X,Phi_R Y) = Hom_H(X,Y).
```

The infinite semibrick of `H` consequently lifts to an infinite semibrick
of `A`.

## Module-theoretic interpretation

For a nonsimple module over a radical-square-zero algebra, choose a vector
space splitting into top and radical. Its arrow data is a representation of
the separated quiver. A brick cannot have both a nonzero top and a nonzero
radical component at the same original vertex: any linear map from that top
component to that radical component is a nonzero square-zero endomorphism.
Thus the single-subquiver/sign patterns are exactly the natural support
patterns on which bricks can live. The proof above selects a
representation-infinite one and imports its hereditary semibrick.

## Canonical implications

- No radical-square-zero algebra can be a counterexample to Enomoto's
  conjecture.
- A surviving minimal counterexample has Loewy length at least three.
- The result complements claim 15, which proves Asai's bicompact-torsion
  conjecture for the same class by sign decomposition.

## References

- T. Aoki, *Classifying torsion classes for algebras with radical square zero
  via sign decomposition*, arXiv:1803.03795v2. The separated quiver and
  single subquivers are defined at source lines 2089--2115; Corollary
  `tau-tilt-finite` is at lines 2117--2148.
