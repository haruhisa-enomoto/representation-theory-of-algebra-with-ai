# Extension spaces of pencils of embeddings and finite brick families

Date: 2026-11-18T12:34:02+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional algebra over an algebraically closed field.
Let E,C be finite bricks, and let U⊆Hom(E,C) have dimension r≥2 and
contain a monomorphism. Write V=Ext¹(C,E). Consider the following two
linear spaces of operators with domain V, indexed by u in U:

    u* : V → Ext¹(E,E)       (pullback along u),
    u₊ : V → Ext¹(C,C)       (pushout along u).

If either operator space has full column noncommutative rank, A has
infinitely many pairwise Hom-orthogonal finite bricks of one dimension
vector. Here full column noncommutative rank means that for some q≥1
a sum of the basis operators tensored with q-by-q coefficient matrices
is injective. In particular Ext¹(C,E)=0 suffices. Below we give an
exact calculation of the Hom between the finite witnesses even when
both operator spaces fail this sufficient test.

## The cokernel family

Fix a basis u₀,…,uᵣ₋₁ of U with u₀ monic. For a tuple X=(X₀,…,Xᵣ₋₁)
of q-by-q matrices over k set

    σ_X = Σⱼ uⱼ ⊗ Xⱼ : Eᵠ → Cᵠ,         Q_X = coker σ_X .

Injectivity of σ_X is a nonempty open condition, since X₀=1 and
Xⱼ=0 for j>0 works. Its cokernels have common composition vector
q([C]−[E]), which is nonzero because a monomorphism of equal-length
bricks is an isomorphism and r≥2. These cokernels lie on one
irreducible component of the representation variety. Over the open
parameter space they form vector bundles at the vertices. The product
of their frame bundles is irreducible, being locally a product with
the connected base-change group. In these frames the A-action gives a
morphism to the representation variety. The closure of its image is
irreducible and lies in some irreducible component.

For a nonempty open set of pairs X,Y the only matrices M,S with
M Xⱼ=Yⱼ S for every j are M=S=0. Take X₀,Y₀ invertible and the
spectra of X₁X₀⁻¹ and Y₁Y₀⁻¹ disjoint. The first two equations then
force M=0 by the absence of intertwiners between the latter matrices,
and S=0 follows. These open conditions and monicity can be imposed
simultaneously by irreducibility.

## Exact Hom calculation

Use monic σ_X,σ_Y with this zero-intertwiner property and write
p_X:Cᵠ→Q_X, p_Y:Cᵠ→Q_Y. The connecting map for the Y sequence
gives a linear injection

    Hom(Q_X,Q_Y) → K,
    h ↦ δ_Y(h p_X),
    K = ker(σ_X*) ∩ ker(σ_Y₊) ⊆ Ext¹(Cᵠ,Eᵠ).

Pushout vanishing follows from the long exact sequence for Y. Pullback
vanishing follows by naturality from p_X σ_X=0. If the connecting
class is zero, h p_X lifts to an endomorphism M of Cᵠ. Its restriction
M σ_X factors as σ_Y S. The bricks E,C have scalar endomorphisms, so
M,S are ordinary matrices, and linear independence of the uⱼ gives
exactly the intertwiner equations above. Thus M=0 and h=0.

More precisely, the image equals the kernel of the following map:

    K → Hom(Eᵠ,Cᵠ) / (End(Cᵠ)σ_X + σ_Y End(Eᵠ)).

For η in K, choose b:Cᵠ→Q_Y with δ_Y(b)=η. Pullback vanishing
allows b σ_X to lift to a:Eᵠ→Cᵠ. Take the class of a in the displayed
quotient. Changing b adds p_Y M, and changing a for fixed b adds σ_Y S.
This proves well-definedness and linearity. The class of a is zero
exactly when b can be changed by p_Y M to vanish on σ_X. That is
exactly when b after this change factors through p_X, as claimed.

## Matrix substitutions and the finite conclusion

The pullback σ_X* is injective on Ext¹(Cᵠ,Eᵠ) precisely when
Σⱼ uⱼ*⊗Xⱼᵀ is injective on V⊗kᵠ. The other matrix index gives q
independent copies of that map. Similarly, pushout σ_Y₊ is q copies
of Σⱼ uⱼ₊⊗Yⱼ acting on V⊗kᵠ. If either operator space has an
injective substitution at size q, that rank condition holds on a
nonempty open set of tuples. Intersect with the open set of monic
pairs with zero intertwiners. At any pair in the intersection K=0
and hence Hom(Q_X,Q_Y)=0. The common-component theorem of
[Mousavand and Paquette, equivalences following Corollary D](https://arxiv.org/abs/2407.20877v2)
gives an infinite semibrick of a single dimension vector. The two
cokernels themselves need only be nonzero modules.

In particular, if A is brick-discrete then *each* of the two operator
spaces has a nonzero subspace Z⊆V for which the span of the images
of Z under its operators has dimension strictly less than dim Z.
The two subspaces may differ. This follows from the shrunk subspace
theorem and the matrix substitution characterization of noncommutative
rank, as in [Ivanyos, Qiao and Subrahmanyam, §1 and Theorem 1.5](https://arxiv.org/html/1512.03531).
For a rectangular space V→W with dim W<dim V, take Z=V. Otherwise
pad the space to square matrices by adding dim W−dim V unrestricted
columns. At each substitution size an injective original matrix can
be completed by the extra columns to an invertible one, and an
invertible completion restricts to an injection. A shrunk subspace of
the square space must lie in V: a vector with nonzero extra coordinate
has images spanning W. This proves the rectangular assertion, including
over fields of positive characteristic.

For example, over the two-arrow Kronecker quiver take E to be the
simple projective at the sink and C the projective at the source. The
two coordinate embeddings E→C are independent and Ext¹(C,E)=0. At
q=1 their cokernels are the usual (1,1)-modules parametrized by the
projective line.

There is also a finite obstruction already for the inward-oriented D₄
quiver. At its sink take E to be the ordinary simple. Let C have k at
each leaf and k² at the sink, with the three arrows spanning three
distinct lines. An endomorphism at the sink preserves all three lines
and is scalar; the leaf scalars are then determined. Thus C is a
brick and Hom(E,C)=k² gives two disjoint embeddings. Also Hom(C,E)=0
because the arrow images span the sink. The hereditary Euler form gives
dim Ext¹(C,E)=1 and Ext¹(C,C)=Ext¹(E,E)=0. For distinct scalar
pencil members the two embeddings span Hom(E,C). Hence the target of
the map out of K in the exact calculation is zero and
dim Hom(Q_X,Q_Y)=1. For a line avoiding all three arrow images the
quotient has three nonzero arrows between one-dimensional spaces.
All such quotients are isomorphic, explaining concretely how an entire
pencil can fail to produce the desired finite pair.

With four inward arrows the two rank tests can still fail while the
exact Hom calculation succeeds. Give C a one-dimensional space at
each leaf and k³ at the sink, and send the four leaf bases to
e₁,e₂,e₃,e₁+e₂+e₃. Again take the simple E at the sink. Preserving
the four lines forces scalars. The hereditary Euler form again gives
dim Ext¹(C,E)=1 and Ext¹(C,C)=Ext¹(E,E)=0. Fix b outside {0,1},
and quotient by the line through ae₁+be₂+e₃ for a outside {0,1,b}.
The first two arrow lines in the quotient are the coordinate axes.
The other two are spanned by (−a,−b) and (1−a,1−b). A map to the
quotient for a' is diagonal at the sink, and a nonzero such diagonal
can preserve the ordered arrow lines only if

    a(1−b)/(b(1−a)) = a'(1−b)/(b(1−a')).

This forces a=a'. A zero sink map forces all four leaf maps to vanish.
For a=a' the non-axis lines force the diagonal scalars to coincide.
Thus these quotients are an infinite semibrick of one dimension vector
in every characteristic. For distinct a,a' the map out of the
one-dimensional K is injective, despite both individual operators on
Ext being zero. This identifies the part of the test that matters even
for some hereditary examples.

## A fixed brick in the scalar cokernels

Suppose E,C are relative simples on the torsion-free side f of a finite
module torsion pair (t,f), and A is brick-discrete. There is a single
finite brick D that is both a quotient and a submodule of Q_u on a
dense open subset of monomorphisms u in U (here q=1). Indeed, the image
of an endomorphism of Q_u of smallest positive rank is a brick: a
nonzero noninvertible endomorphism of that image would give a smaller
nonzero endomorphism on composing with the quotient and inclusion.
There are only finitely many brick classes of the bounded dimensions
in question. For fixed D the existence of a monomorphism D→Q_u and an
epimorphism Q_u→D is constructible, by the linear Hom equations and
the maximal minors in local frames of the cokernel bundle. A finite
constructible cover of the irreducible parameter space has one member
containing a dense open subset.

In particular D is a proper quotient of C, so D belongs to t and
Hom(D,C)=0. On that dense open subset each of the following maps has
nonzero kernel:

    Hom(C,D) → Hom(E,D),              h ↦ hu,
    Ext¹(D,E) → Ext¹(D,C),            η ↦ u₊η.

The first kernel contains the composite of the two epimorphisms. For
the second use Hom(D,C)=0 and the connecting map on an embedding
D→Q_u. The entries of these two linear maps are linear in u. The
noninjectivity therefore holds on all of U. This condition uses one
and the same finite brick across the scalar parameter space. It gives
an additional way to test a proposed counterexample.

## A one-dimensional cross-extension space

Suppose dim V=1, dim U≥3, and A is brick-discrete. Each of the two
operator spaces above must vanish on V, since a single operator
nonzero on a one-dimensional domain is injective. Take a nonsplit
extension E→Z→C representing a generator η, and call its maps i and p.
Choose linear lifts a(u):E→Z with p a(u)=u, and b(v):Z→C with
b(v)i=v, for all u,v in U. The vanished pullbacks and pushouts give
these lifts. The secondary map above is represented, up to its
irrelevant sign, by b(v)a(u) modulo the span of u,v. Indeed b(v)
followed by C→Q_v descends along p to b':C→Q_v. Pulling back the
v-sequence along b' gives the extension Z, and b' u lifts to b(v)a(u).

Thus for a dense open set of independent monic pairs u,v the bilinear
map m(u,v)=b(v)a(u) takes values in the span of u,v. Otherwise those
cokernels would have zero Hom. The equation m(u,v)∧u∧v=0 extends
to all pairs, giving the span assertion at every independent pair.
For fixed nonzero u, evaluation at u and u+w gives m(u,u) in the span
of u,w for every w independent of u. Since dim U≥3, m(u,u) is a
multiple of u. In a basis eⱼ, the span assertion at eᵢ+eₗ,eⱼ and
at eᵢ,eⱼ+eₗ shows that off the diagonal the coefficient of eᵢ in
m(eᵢ,eⱼ) depends only on j, and that of eⱼ only on i. Subtract a
bilinear expression φ(v)u+ψ(u)v to remove those off-diagonal values.
The residual has m(eⱼ,eⱼ)=δⱼeⱼ. Evaluation on eᵢ+eⱼ,eⱼ+eₗ for
three distinct indices gives δⱼ=0. Adjusting b(v) by −φ(v)p and
a(u) by −ψ(u)i therefore gives simultaneous lifts with

    b(v)a(u)=0       for every u,v in U.

Failure of this simultaneous lifting condition for a one-dimensional
V and at least three independent embeddings already produces finite
cokernels with zero Hom.

## Canonical implications

The [relative-simple multiplicity theorem](2026-11-18-123323-large-semibricks-at-maximal-nonfinite-torsion-classes.md)
produces such E,C with arbitrarily many independent embeddings in
any all-wide counterexample. Every one of these pairs would have to
pass both shrunk subspace obstructions, and the displayed map out of
K would still have a nonzero kernel for every monic zero-intertwiner
pair. A proof that some pair violates one of these necessary
conditions would give a finite witness. Existence of such a pair is
unresolved.
