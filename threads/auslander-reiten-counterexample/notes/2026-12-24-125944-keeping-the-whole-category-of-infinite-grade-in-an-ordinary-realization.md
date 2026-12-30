# Keeping the whole category of complexes of infinite grade in an ordinary realization

Date: 2026-12-24T12:59:44+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

A useful feature of the triangular reduction for Gorenstein
symmetry is that, in a chosen orientation, it preserves the
cohomology of **every** complex of infinite grade and all maps
between them. This gives a shorter final step in the construction
of an ordinary injective simple. It also lets one input in
categories with Serre duality give both kinds of counterexamples.

## 1. Ordinary realization

For a proper connective dg algebra Q over a field k let 𝒪ₗ(Q)
be the full subcategory of proper left modules X with
RHom_Q(X,Q)=0. Here proper means finite total cohomology,
connective means no positive cohomology. Use 𝒪ᵣ for its
counterpart on the right. Use cochains, derived operations
and D for k-duality. The two categories will be called
categories of complexes of infinite grade.

**Theorem.** Suppose H*(Q)≠0 lies in [−d,0]. There is a
finite-dimensional ordinary algebra A over the same field
and a fully faithful enhanced exact functor

    i : D(Q) → D(A)                        on the left

with the following properties.

1. On underlying k-complexes i is naturally the identity up to
   isomorphism. For a surjection A→H⁰Q each Hʲ(iX) is the
   inflation of Hʲ(X) on this map. The number of simple labels
   increases by at most d.
2. It induces an equivalence 𝒪ₗ(Q)≃𝒪ₗ(A). In particular both
   occurrence of a simple and the minimum cohomological width
   agree. It preserves simplicity of objects in the heart
   and their entire graded Ext.
3. Both perfection conditions for DQ are preserved with the
   respective sides. Also 𝒪ᵣ(Q)≃𝒪ᵣ(A), with a change of
   cohomology described below.

The orientation can be reversed by passing to opposite algebras.
This is a refinement of the [amplitude reduction](../../gorenstein-symmetry-counterexample/notes/2026-12-04-233749-preserving-both-dual-perfection-tests-from-a-proper-connective-dg-algebra.md)
(gorenstein-symmetry-counterexample:186, proved/agent),
which uses Tang's triangular extension and proves the two
perfection assertions. We keep its notation and recall the
generator calculation needed here.

### A single step

If d=0 use the good truncation equivalence with H⁰Q. Otherwise
take −d the lowest nonzero degree and form

    T = ( Q    0 ),       u=eT,    v=fT,    w=v[d−1],
        ( DQ   k )

with e,f the corresponding idempotents. These are **right**
projectives before the shift. Put m=dim H^{−d}Q and take
a triangle

    w^m → W → u → w^m[1]

with the last map given by a basis of Hom(u,w[1]). The right
generator G=W⊕w gives Q'=RHom_T(G,G) with cohomology in
[1−d,0], by the amplitude calculation in the cited proof.
In particular Hom(W,w[1])=0. As G is a compact generator
the tensor equivalence on the left is G⊗_T−. For example its
inverse bimodule is RHom_T(G,T) using the right T-action,
by the evaluation and composition maps on the generators.

First inflate a left Q-module X to (X,0) over T. This is
fully faithful on derived categories by the adjunction for
the old restriction. Explicitly the inflation is the right
adjoint since eT=(Q,0), and restriction followed after
inflation is the identity. The new functor is

    X ↦ G ⊗_T (X,0).

Its w-coordinate is zero. The triangle gives the natural
identification of its W-coordinate with u⊗_T(X,0)=X.
The right extension of scalars T→Q takes w to zero and G
to Q. On degree-zero endomorphisms this gives a **surjection**

    H⁰Q' → H⁰Q.

Indeed Hom(W,W)→Hom(W,u) is onto by the vanishing of
Hom(W,w[1]), and Hom(u,u)→Hom(W,u) is an isomorphism since
RHom(w,u)=0. These are the stated identifications after
extension of scalars. Thus all cohomologies are inflated
along this surjection. There is a single new label at most.
For detail, the kernel is the ideal through w: in the W,W
block a map going to zero factors through w^m by the triangle,
and the other blocks already factor through w. The corner
at w is k, so only one simple can have nonzero w-coordinate.

### The left orthogonal

A left T-module has data (X,Y,a:DQ⊗_Q X→Y). Its triangle is

    Te⊗_Q X → (X,Y,a) → Tf⊗ₖ cone(a) → .

Maps to Tf are dual to cone(a). Thus on 𝒪ₗ(T) the first
arrow is an isomorphism. Maps from this first term into
Te give precisely RHom_Q(X,Q). Conversely if X∈𝒪ₗ(Q)
then DQ⊗_Q X=0, since its dual is RHom_Q(X,Q) by properness
of Q. Thus Te⊗_Q X≃(X,0), which is proper and in 𝒪ₗ(T).
This proves the equivalence. The generator change preserves
properness and the property of giving zero maps into every
perfect, since the two perfect generators are in each
other's thick closure. This proves assertions 1 and 2 by
iteration and the two dual perfection tests are exactly
the ones in the cited argument.

### The right orthogonal

Here are details even when the other side is nonempty.
For a proper right Q-module Y write jY=(Y,0) over T.
Projection of right modules onto the new coordinate gives
the triangle

    Y'⊗ₖ v → Z → jY → ,

where Y'=Zf and Y is the cone of Y'⊗ₖ DQ→Ze. Now
RHom_T(v,u)=0 and RHom_T(jY,u)=RHom_Q(Y,Q). Further,
RHom_T(jY,v)=RHom_Q(Y,DQ)=DY. Define

    L Y = fib( jY → Y ⊗ₖ v )

using the coevaluation for this last pairing. It is
orthogonal on the left of v. It is in 𝒪ᵣ(T) precisely for
Y∈𝒪ᵣ(Q). Conversely for Z giving zero maps to v the
rotated triangle identifies Y'[1] with Y by the same
pairing, so Z≃L Y. Maps from L Y to L Y₁ can be computed
with target jY₁ by orthogonality and then with source jY by
RHom_T(v,jY₁)=0. Thus this gives an equivalence on 𝒪ᵣ.

For a proper object put h_Y(t)=∑ dim HⁱY t^i. In one step
the new right object Y⁺=RHom_T(G,L Y) satisfies

    h_{Y⁺}=h_Y ( t^d + t (∑_{j=0}^{d−1} dim H^{−j}Q t^j − 1) ).         (1)

Indeed the w component is Y[−d]. Put B'=RHom_T(W,v).
The map RHom_T(u,v)=DQ→B' retains degrees 0 through d−1
and kills degree d by the basis in the triangle. Also
RHom_T(W,jY)=Y via u. Thus the W component of Y⁺ is the
fibre of Y→Y⊗ₖ B'. On cohomology this map is injective.
Before passing from DQ to B' it is induced by the right
action, and looking just at the degree-zero dual component
and evaluating on 1_Q gives back the original class. This
component is retained since d≥1. Taking the cokernel and
shifting by −1 gives the second term in (1). This proves
assertion 3.

## 2. A shorter ending for the two arms

In [§5 of the derived two-arm construction](2026-12-24-102903-a-derived-tensor-product-of-dimension-one-removes-all-self-extensions.md#5-the-ordinary-output)
one already has a proper connective algebra with a
one-dimensional heart object S of infinite grade and
RHom(S,S)=k. Use §1 in its right version. It gives an
ordinary algebra and a one-dimensional simple with both
properties unchanged. Add a last source with radical S
in its new projective, keeping the old projectives and
using scalar diagonal. The simple at the new source is
injective and one-dimensional. Mapping the triangle from
the old S into the new projective with this simple as
cone to each old projective gives zero. Mapping to the
new projective tests the isomorphism k→RHom(S,S), so
again gives zero. This proves infinite grade immediately.
In particular no further wedge or endomorphism algebra is
needed after the passage from the dg algebra. The source
is used because preserving a heart simple and its self-Ext
alone makes no assertion of injectivity among all modules.

This also proves that, as an input to [the transfer without
a tensor test](2026-12-24-112254-any-nonzero-complex-of-infinite-grade-gives-an-ordinary-injective-simple.md), a proper connective
dg algebra can be replaced at the start by an ordinary
algebra with exactly the same 𝒪 on the selected side.
