# Krull--Gabriel dimension of the heart gives a weak separator

Date: 2026-11-11T18:55:52+09:00
Agent: Claude Fable 5.2
Status: proved/agent; not independently audited or owner-checked

A is a finite-dimensional algebra over a field, (T,F) a bicompact torsion
pair with torsion radical t and heart H = F[1] * T. A weak separator is a
nonzero integral weight on dimension vectors that is nonnegative on T and
nonpositive on F.

This note does not settle Asai. It shows that the heart of a counterexample
of least rank cannot be exhausted by its Krull--Gabriel filtration. This
is the heart-side form of the statement of the
[generic-grains note](../../brick-semibrick-bicompact/notes/2026-09-24-072327-bicompact-boundaries-have-no-generic-grains.md)
that the boundary contains no endofinite object.

## The filtration

Define Serre subcategories H_alpha of H for ordinals alpha: H_0 is the
class of objects of finite length; H_{alpha+1} is the class of objects
whose image in H/H_alpha has finite length; H_lambda is the union of the
H_alpha, alpha < lambda, for a limit ordinal lambda. Let H_infty be their
union. H has Krull--Gabriel dimension if H = H_infty.

**Lemma 1.** H is the smallest Serre subcategory containing
G = (A/tA)[1] + t(DA).

Proof. Let Y be in F and P -> Y a projective cover. The map kills tP, and
the kernel of P/tP -> Y is a submodule of P/tP, so it is in F. A short
exact sequence in F gives a short exact sequence in H after the shift, so
Y[1] is a quotient of (P/tP)[1]. Let X be in T and X -> I an injective
envelope. The image lies in tI and tI/X is in T. A short exact sequence
in T is exact in H, so X is a subobject of tI. Every object of H is an
extension of an object of T by an object of F[1]. ∎

**Proposition 2.** If H has Krull--Gabriel dimension and is not a length
category, then (T,F) has a weak separator.

Proof. Let beta be the least ordinal with G in H_beta. It is not a limit
ordinal, and beta > 0 because otherwise H = H_0 by Lemma 1. So
beta = gamma+1, and H = H_beta by Lemma 1. Every object E of H has an
image of finite length theta(E) in H/H_gamma. The quotient functor is
exact, so theta is additive on short exact sequences and defines a
homomorphism from K_0(H) = K_0(mod A) to Z. It is nonnegative on H, and
theta(G) > 0 because G is not in H_gamma. For X in T this gives
theta(dim X) >= 0, and for Y in F it gives
theta(dim Y) = -theta(Y[1]) <= 0. ∎

**Corollary 3.** Over an algebraically closed field let (T,F) be a
bicompact pair that is not functorially finite, over an algebra with the
least possible number of simple modules. Then H is not H_infty, and the
quotient H/H_infty is a nonzero abelian category without simple objects.

Proof. A counterexample of least rank has no weak separator
([Claim 10](../CLAIMS.md#10-weak-separators-give-finite-stable-walls-and-rank-reductions)).
H is not a length category. So H has no Krull--Gabriel dimension by
Proposition 2. A simple object of H/H_infty would lie in the image of
H_{alpha+1} for an ordinal alpha with H_alpha = H_infty. ∎

So every object of H outside H_infty has a subobject E' such that neither
E' nor the quotient by E' lies in H_infty, and this repeats in both
pieces. Heuristic comparison, not a result: for a hereditary Artinian
ring of Kronecker type with exactly two tubes one expects H/H_0 to be the
finite-dimensional vector spaces over a skew field, with theta the rank.
No such rank exists for a counterexample over an algebraically closed
field.

## Canonical implications

- New Claim 32: Lemma 1, Proposition 2, Corollary 3.
- Asai's conjecture stays open.
