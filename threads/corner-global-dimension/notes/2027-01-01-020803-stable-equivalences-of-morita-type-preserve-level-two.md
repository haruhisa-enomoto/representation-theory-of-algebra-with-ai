# Stable equivalences of Morita type preserve level two and the minimum extra simple count

Date: 2027-01-01T02:08:03+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A and B be finite-dimensional algebras over any field with no
semisimple direct factors. Suppose they are stably equivalent of Morita
type. Then

    c.gldim A≤2    iff    c.gldim B≤2.

When these conditions hold, the minimum extra simple counts satisfy

    n₂(A)−n(A) = n₂(B)−n(B).

The method also preserves the global dimension of any host built from
a finite list of torsionless modules with specified duals, with no
dimension bound on that host. It gives stable equivalences of Morita
type of the two resulting hosts.

## Using embeddings to present the specified duals

Write Pair(A) for the category in the [specified-dual
criterion](2026-12-31-190321-corner-dimension-two-by-torsionless-modules-with-specified-duals.md).
An equivalent description uses as objects monomorphisms i:X→P into
finite projectives. For another such j:Y→Q, a morphism i→j is a map
u:X→Y for which ju extends to a map P→Q. The extension is not part
of the morphism.

Indeed i specifies the image of Hom(P,A) in Hom(X,A). Every separating
dual is obtained by using finitely many generators as coordinates of i.
Preservation of the dual is equivalent to extendibility, by embedding
Q as a summand of a finite free module and extending coordinatewise.
Write E_A(P) for the identity embedding of P. These objects form a full
copy of proj A, and any split embedding is isomorphic to the identity
on its domain. Pair(A) is Hom-finite and idempotent complete as in the
linked criterion.

## Transfer

Take the normalized exact tensor functors

    F:mod A → mod B,     G:mod B → mod A,

with both adjunctions and composite decompositions

    GF ≅ Id ⊕ U,         FG ≅ Id ⊕ V,

where U,V are given by projective bimodules and take values in
projective-injectives. Here and below we use right modules. These are
the same inputs as in the [stable equivalence and self-orthogonality
argument](../../self-orthogonal-pathologies/notes/2026-12-04-144842-stable-equivalences-and-self-orthogonal-summand-counts.md#stable-equivalences-of-morita-type).
One removes projective bimodule summands by Krull–Schmidt cancellation,
since a projective regular block bimodule would give a separable block.
For the adjunctions and the Nakayama-stability of the one-sided error
modules apply [Hu–Xi, arXiv:1412.7301v1](https://arxiv.org/abs/1412.7301v1),
arxiv-source.tex lines 658–713 and 726–750, to opposite algebras.
The error functors take projective values because their bimodules are
projective, and these values split off sums of the one-sided error
modules, hence are injective too.

Apply F and G to embeddings, using exactness and preservation of
projectives. Both adjunctions hold in the pair categories. For example,
a map FX→Y gives a morphism Fi→j exactly when its composite with j
extends to FP→Q. By adjunction this is equivalent to the composite of
the adjoint X→GY with Gj extending to P→GQ. The composite decompositions
also hold on pairs. In particular U sends i:X→P to a split embedding
because U(X) is injective, so its value is naturally isomorphic to
E_A(U(X)). The corresponding statement holds for V.

Let C be any finite-type full additive summand-closed subcategory of
Pair(A) containing E_A(proj A). Set D=add F(C) in Pair(B). Then D
contains E_B(proj B) by the decomposition of FG, and G(D)⊂C by that
of GF. These two assignments are inverse on the indicated subcategories,
since C=add G(D). In the quotients by the ideals of maps through the
respective full projective pairs, the functors induce inverse
equivalences. Krull–Schmidt therefore gives

    number of types in C − n(A) = number of types in D − n(B).

Indeed an indecomposable outside the indicated projective pairs retains
a nonzero local endomorphism ring in the quotient. Isomorphism there
lifts to isomorphism of such indecomposables, since an error factoring
through the discarded objects is a nonunit.

If C has kernels then D does. For f in D let k be a kernel of Gf in C.
The right adjunction for F makes Fk a kernel of FGf in D, by testing
maps from every object of D. Since FGf is naturally isomorphic to
f⊕Vf, the projection to the f component induces an idempotent on this
kernel. Its image represents the kernel of f. This proves the level-two
assertions, including the minimum formula, by the specified-dual
criterion and symmetry.

## The endomorphism algebras

Choose generators C₀ and D₀ of C and D containing E_A(A) and E_B(B) as
distinguished summands. Write H and L for their endomorphism algebras.
Thus H has corner A and L has corner B. The restricted pair functors
give biadjoint functors between proj H and proj L. Under the equivalences
with C and D they are given by tensoring with bimodules projective on
both sides. In detail the value on H is a finite projective right
L-module with left H-action. It represents the functor by tensoring,
first on finite free modules and then on summands. The left H-module
is projective since it identifies by the adjunction with Hom_H(P,H)
for P the image of L under the other functor. The same holds in the
opposite direction.

The error term on C is given by a projective H-bimodule. Indeed the
functor i:X→P ↦ E_A(U(X)) is a natural summand of a finite sum of

    i ↦ E_A(X ⊗ₖ A) ≅ Hom_C(E_A(A),i) ⊗ₖ E_A(A),

by the projective A-bimodule description of U. In proj H the latter
functor is tensoring with Hq⊗ₖ qH for the idempotent q of E_A(A).
Natural summands give bimodule summands by evaluation on H. The same
proof works on D. Thus the two tensor bimodules give a stable
equivalence of Morita type between H and L.

In particular gl.dim H=gl.dim L. The tensor functors on all finite
modules are exact and preserve projectives. Each module is a summand
of its image under the composite, so its projective dimension is both
at most and at least that of its image.

## Canonical implications

This proves the stable-Morita part of CGD-006 at the level-two threshold
with the additional minimum-size statement. The result at every level
for specified-dual hosts concerns that class of witnesses. No reduction
of arbitrary higher-dimensional hosts to that class is assumed.
