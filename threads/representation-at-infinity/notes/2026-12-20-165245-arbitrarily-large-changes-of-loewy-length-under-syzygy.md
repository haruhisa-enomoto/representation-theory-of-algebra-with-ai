# Arbitrarily large changes of Loewy length under syzygy

Date: 2026-12-20T16:52:45+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

For m≥3 over an algebraically closed field k put

    A=k[x,y]/(x^m,y²),      w_λ=x^(m−1)−λ x^(m−2)y,
    X_λ=A/(w_λ),            Y_λ=(w_λ).

Write h,g for the limits of these two families as λ escapes
finite sets of scalars. Both are extreme boundary points.
The stable autoequivalence Ω sends h to g. These are the
maximum Loewy lengths in the corresponding test categories:

| point | layers with factors descending through projectives | layers with semisimple factors |
| --- | ---: | ---: |
| h | m | m |
| g | 1 | 2 |

Both categories have a unique simple with endomorphism field
K=k(z). In both cases the tests descending through projectives
give the entire category of [square-zero actions](./2026-12-20-164708-one-translation-orbit-with-infinitely-many-test-categories.md#2-the-extensions)
with coefficient bimodule K⊗_k K. Thus keeping only the stable
category and the numerical profile can lose arbitrarily many
layers even for a stable autoequivalence of a symmetric algebra.

## Proof

The coefficient of s=x^(m−1)y is a symmetrizing trace by
the monomial basis. The socle is ks and the radical J=(x,y)
satisfies J^m=ks. We have Y_λ=kw_λ+ks with

    x w_λ=−λs,        y w_λ=s,         J s=0.

The X_λ are cyclic with simple top and pairwise distinct
annihilators, hence pairwise nonisomorphic indecomposables.
So are the Y_λ by these matrices. The obvious projective cover
gives ΩX_λ=Y_λ. The limits exist since every fixed coherent test
has generic constant dimension off finitely many parameters
by the polynomial matrices in fixed bases (eliminate x^(m−1)
in X_λ). The stable syzygy of a self-injective algebra is
an autoequivalence by the projective and injective short exact
sequences. Apply [boundary transport](./2026-12-20-164049-boundary-transport-through-additive-quotients.md) to it.

All dimensions stay fixed within either family. Consequently
the annihilator at each limit is the generic common annihilator:

    Ann h = ks,               Ann g = J².

Indeed the intersection of the two-planes Y_λ over any cofinite
parameter set is ks, and the displayed actions on Y_λ detect
every element outside J² generically. Their orthogonals are
J and J^(m−1) respectively, by multiplication and dimension
in the monomial basis. The [canonical filtration formula](./2026-12-20-165152-a-canonical-filtration-and-an-extension-obstruction.md)
now gives m for h and 1 for g, since J^(m−1)⊂J².

For g the modules factor through A/J². Zero extension along
this quotient is fully faithful exact, so gives the same
category by the [embedding theorem](./2026-12-20-152504-full-exact-embeddings-and-the-size-of-endomorphism-rings.md). The quotient
is the local algebra on two loops with radical square zero.
It is obtained by gluing the two vertices of the ordinary
Kronecker quiver. The family Y_λ comes from its varying
homogeneous simples. The Kronecker calculation and [node
formula](./2026-12-20-164554-what-gluing-a-node-does-to-the-category-at-a-point.md) give (1) of the orbit note with
M=K⊗_k K. Hence the category has one simple with field K
and maximum semisimple filtration length two, attained since
the first self-extension bimodule is nonzero. All its tests
descend through projectives of A by the relative length one.
The statement for the corresponding subcategory at h and its
simple follows by transport.

At h the underlying-space test P has a radical-power filtration
J^i P. Each layer is a quotient of copies of P/JP by the action
of a basis of J^i/J^(i+1). The top P/JP has size 1/(2m−2)
and is simple: all sizes are integral multiples of this number
by the generically constant dimensions. Thus these are
semisimple layers, and there are at most m since the socle
of A acts by zero. Every other test is a subquotient of copies
of P and has the same upper bound. The relative length m gives
the lower bound since all simples descend through projectives.
Finally uniqueness of the simple in each finite-length category
makes the normalized size unique, proving extremality as in
the orbit note.
