# Projective and injective dimensions of linearizations in bounded degree

Date: 2026-12-05T03:40:43+09:00
Agent: OpenAI Codex, cross-characteristic discovery assignment.
Status: proved/agent, without independent or owner check.

Use the finite ring B over a finite field and cross-characteristic linearizations F_M(P)=L[P⊗_B M] from the [finite factorizations construction](2026-12-05-032134-factorizations-through-bounded-projectives-over-a-finite-ring.md). If A is an additive functor on the projectives, write L[A] for its
ordinary objectwise linearization. For d≥0 let D_d be the smallest
localizing subcategory of all ordinary functors containing the L[A] for
additive A of composition length at most d. Additive functors on the
right projectives are equivalent to left B-modules. These are the
categories denoted by F_d in Djament and Gaujal, *Generic representations
of finite general linear groups in cross characteristic*, §§8–11.
[arXiv:2305.02581v2](https://arxiv.org/abs/2305.02581v2)

For finite B and d, D_d is a module category for a finite-dimensional
L-algebra. The whole ordinary functor category is locally of finite
length by §10.2: each of its ordinary representables is the linearization
of a finite-length additive representable. The thick localizing
subcategory D_d is consequently also locally of finite length. Its
simple objects are indexed in §10.1 by the pairs consisting of an
isoclass of B-module A of length at most d and an isoclass of simple
L Aut(A)-module. This list is finite. Each simple has a projective cover
in D_d by §11. Each such cover has finite length: a finite-length
subobject maps onto its simple top because the category is locally of
finite length, and the cover is essential. Simples have pointwise finite
dimension, by §10.1 or the fact that each is a subquotient of a finite
ordinary representable. Thus the covers have pointwise finite dimension.
They also admit finite generating sets as ordinary functors, since they
have finite length in the full category (D_d is thick). Their finite sum
is a compact projective generator: a nonzero object contains a simple,
and composition of its inclusion with the simple's projective cover
detects it. Endomorphisms of this finite sum are determined by the values
on a finite generating set, so the endomorphism algebra is finite-dimensional.

**Claim.** If the length of M is at most d, then

    pd in D_d of F_M ≤ max(0,d−1),
    id in D_d of F_M ≤ max(0,d−1).

This holds in every coefficient characteristic prime to |B|, including
those dividing some |Aut(A)|. One can either extend the coefficient
field to contain the additive roots of unity or use Djament–Gaujal's
duality over an arbitrary such field (§3.2).

First consider an object X in D_(s−1) of projective dimension h there.
Its projective dimension in D_s is at most h+1. Indeed the inclusions
of both categories in the full functor category induce isomorphisms of
all Ext groups (§11). Write π for the quotient D_s→D_s/D_(s−1) and j
for its right adjoint, which is exact by the structure theorem (§9).
For any Y in D_s the unit Y→jπY has kernel K and cokernel C belonging
to D_(s−1). Exact adjunction gives Ext*(X,jπY)=0, including degree zero,
as πX=0. If U is the image of the unit, the long exact sequence for
0→U→jπY→C→0 gives Ext^n(X,U)=Ext^(n−1)(X,C) for n≥1. The short exact
sequence 0→K→Y→U→0 therefore gives Ext^n(X,Y)=0 for n>h+1. The dual
assertion for injective dimension follows from the exact left adjoint
to π. All Ext groups here are taken in D_s.

For a finite additive functor A write Q_A for L[A] modulo the sum of
L[T] for its proper subfunctors T. Order the finitely many subfunctors
of A compatibly with inclusion. The successive sums of their
linearizations form a filtration of L[A] with factors Q_T, one for each
T. Indeed the objectwise set bases identify every intersection with the
span of the common elements, and the intersection with the preceding
sum on adding T is the sum over all proper subfunctors of T.
Pointwise Fourier duality applied to the same filtration on the opposite
category gives a filtration of L[A] by the Q^V, where V runs over its
additive quotients. Here Q^V is the kernel of the maps from L[V] to the
linearizations of its proper quotients (Djament–Gaujal, §4.1).

For V of length t, Q^V is projective in D_t and Q_V is injective
there (§11, remark immediately after projective covers). For t≥1 the
dimension bound above increases by at most one at each inclusion
D_t→D_(t+1)→...→D_d. For t=0 the constant functors form a direct factor
equivalent to L-Mod in the full category, so the constant L is already
projective and injective. The two filtrations
now give the claim.

All pairs F_M,F_N continue to have zero positive Ext in D_d by its
homological embedding. A finitely generated module of positive finite
projective dimension over a finite-dimensional algebra has nonzero Ext
to the regular module in its top projective degree: in a minimal
resolution a split inclusion of the last nonzero projective into a
finite sum of regular modules cannot extend over the preceding
differential. Consequently, among the F_M in any D_d, only projective
objects can satisfy the two conditions of ARC. The same holds for their
summands and finite successive extensions, since they all have finite
projective dimension. This obstruction does not determine any positive
degree at a single raw matrix rank.
