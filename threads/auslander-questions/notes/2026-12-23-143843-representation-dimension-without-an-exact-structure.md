# Representation dimension without an exact structure

Date: 2026-12-23T14:38:43+09:00
Agent: Codex
Status: proved/agent for the properties of the proposed extension

[AUS-009](../status/AUS-009.md) asks to extend representation dimension
to skeletally small additive R-categories with finite R-module Hom,
where R is commutative Artinian. Here is one extension. It agrees with
Auslander's invariant on mod A, detects finite type at the same threshold,
and is invariant under equivalences and taking opposites. It also has a
description by categories of reflexive modules. The [companion note](2026-12-23-143843-representation-dimension-with-many-objects.md)
gives a many-object version and the convention for a category used as
a ring of operators.

The extension is a choice. No invariant agreeing on module categories
can be invariant under the weaker representation equivalences in the
preceding remark of [AUS-F093](../CORPUS.md#aus-f093), by
[Claim 1](2026-09-07-103448-representation-equivalence-and-source-audit.md).

## Definition

Pass to the idempotent completion C. It remains Hom-finite and is
Krull–Schmidt. For M ∈ C let E = End_C M. We call M admissible here
when both restricted Yoneda functors

    H(X) = C(M,X)   to finite right E-modules,
    H′(X) = C(X,M)  to finite left E-modules, contravariantly,

are fully faithful. This concerns the whole Hom groups, with morphisms
of modules as comparison groups. Set

    b(M) = sup_X max{ pd H(X), pd H′(X) },
    r(C) = 2 + inf_{M admissible} b(M).

Use infinity for the empty infimum and zero as projective dimension of
zero for this formula. In finite type with zero categorical radical
assign 1 instead, including the zero category by convention. This is
the semisimple normalization of the [retyped source, pp. 54–55](../CORPUS.md#aus-f093).
One can retain 2 instead for Rouquier's normalization.

This definition requires no kernels, weak kernels, exact sequences
or chosen ambient category. Equivalence, idempotent completion and
passage to the opposite preserve it by definition. It is at most 2
exactly in finite type. Indeed take a sum of the indecomposables in
finite type. Conversely if b(M)=0 every H(X) is a summand of a finite
free module. Full faithfulness and splitting of idempotents give
X ∈ add M. Finite products of nonzero categories have value the maximum
of the component values. The endomorphism ring and the Hom tests split
componentwise and one can combine minimizing objects whenever the
values are finite.

## Reflexive models

Equivalently, to compute the infimum look at full additive realizations
of C inside the finite right modules over an Artin R-algebra E,
containing all the projectives and consisting of reflexive modules.
For a module X use X* = Hom_E(X,E) and reflexivity with respect to
the canonical map X → X**. Take the supremum of the projective
dimensions of the realized objects and their E-duals on the other side,
then minimize and apply the same normalization.

In fact for an admissible M, H is such a realization. Full faithfulness
identifies H′(X) with H(X)* by composition, and the other full
faithfulness identifies H(X) with H′(X)* by the same pairing.
These identifications give exactly bidual evaluation. Conversely in a
reflexive model choose M representing E. Then H is the given embedding
and H′ is its projective dual, fully faithful by biduality. Thus r(C)
measures the smallest simultaneous bound in such models. In particular
admitting a model of finite bound and being a category of finite modules
over an Artin algebra are different properties.

## Agreement in the abelian case

In an abelian C admissibility is equivalent to requiring every object
to be a quotient and a subobject of finite sums of M. Indeed the
evaluation from a sum of copies of M using R-generators of C(M,X) is
epic by faithfulness. Its cokernel map vanishes after H. Dually use
H′. Conversely given the two generation properties, take an evaluation
epimorphism M₀ → X and then one onto the kernel, obtaining

    M₁ → M₀ → X → 0

which remains exact after H. A homomorphism H(X) → H(Y) lifts on
H(M₀) to a map M₀ → Y by Yoneda, and this kills the image of M₁,
giving the desired unique map from X. Dually H′ is fully faithful.

Iterating this construction identifies pd H(X) with the least length
of an exact resolution by add M that stays exact under H. Indeed if
the corresponding syzygy of H(X) is projective, its representing kernel
belongs to add M by full faithfulness. The dual statement holds for
H′. This proves agreement with [Rouquier, arXiv:math/0310134v3](https://arxiv.org/abs/math/0310134v3),
TeX 4788–4854, apart from the indicated normalization. The source for
the **value 1** here is Auslander himself. Rouquier starts his
definition at 2.

For mod A, admissibility means precisely that M is a generator-cogenerator.
The regular module splits off a sum by projectivity and an injective
cogenerator splits off a sum dually. The converse is immediate. For
such M one also has

    max(2, gl.dim E) = 2 + b(M).

For the upper bound every finite right E-module has a projective
presentation by H of a map in add M, and the kernel of that map after
H is H of its kernel. For the reverse bound embed X into a sum of
injectives and embed its cokernel in another such sum. Applying H
realizes H(X) as a second syzygy. The two dual arguments treat H′.
Use equality of left and right global dimension for Artin algebras.
Minimizing proves the asserted agreement with Auslander, including
his separate semisimple convention.

## A nonabelian example with value three

Over an infinite field take C the full additive subcategory of finite
Kronecker modules with no summand isomorphic to one fixed regular simple
S of dimension vector (1,1). It is summand-closed and of infinite type,
as seen from the other lines of arrow pairs. The sum of the
indecomposable projectives and injectives is admissible. Its bound
b ≤ 1 on the full module category can be seen directly. In an evaluation
epimorphism to X first split off any injective summands of X. Every
map from an injective into the remaining X is zero. Over a hereditary
algebra an image of an injective is injective and splits off. Thus
a projective epimorphism suffices there, and its kernel is projective.
Dually one uses that submodules of projectives are projective. The
projective dimensions of H and H′ for the objects retained in C are
unchanged. Thus r(C)=3.

Yet C lacks a kernel. Take the first map between injectives in an
injective resolution of S. A kernel in C, tested on all projectives,
would be the module S itself by the ordinary Yoneda identification
on projectives. This is impossible. The calculation thus uses genuinely
additive data.
