# Two cubic variables and one square-zero variable

Date: 2027-01-01T05:27:23+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Over any field, put Tₐ=k[x]/xᵃ. Then

    c.gldim (T₃⊗T₃⊗T₂) = gen.dim (T₃⊗T₃⊗T₂)
                         = rep.dim (T₃⊗T₃⊗T₂) = 4.

In fact we prove a criterion for passing from a two-variable
generator to a larger one that includes all its first syzygies.

## Two functors on the two-variable algebra

First work with D=Tₘ⊗Tₙ, m,n≥2. Use U for the rectangle
generator, E=End_D(U), B=Bₘ⊗Bₙ for the tensor product of
the stable Auslander algebras as in
[the transpose reduction](2027-01-01-050256-removing-the-highest-projective-dimension-using-the-transpose.md).
Write HX=Hom_D(U,X), H′X=Hom_D(X,U). Use

    QX = Ext_E¹(H′X,E),        FX = Q(Ω_D X).

We work with right B-modules for the values of these functors.
Since Q kills add U it factors through the stable category, so
F is well-defined up to natural isomorphism. Write [U] for
maps factoring through add U.

We collect the properties needed here. Recall from the
[two-factor transpose calculation](2027-01-01-045437-resolving-by-transposes-over-stable-auslander-algebras.md#transpose-on-the-first-step)
and its dual that QX is supported on B for every X. Each finite
right B-module L has a lift Y(L), well-defined up to add U,
with

    pd_E H′Y(L) ≤ 1,         QY(L)=L.

For every X the natural maps give

    Hom_D(Y(L),X)/[U]  ≅  Hom_B(L,QX)  ≅  Ext_E²(L,HX).             (1)

These are the identifications (6) of the transpose reduction,
valid for every L here since all B-modules have grade at least
four over E. Moreover on the class with pd_E H′X≤1 the first
identification gives an equivalence modulo add U with mod B.
In particular X is in add(U⊕Y(V)) as soon as pd_E H′X≤1 and
QX∈add V.

Two further facts are important.

* Ω_D⁻¹ U is a lift of an additive generator of the projectives
  of B, up to add U. Indeed by duality each of its summands has
  H′ of projective dimension at most one. By the
  [ideal calculation](2027-01-01-045437-resolving-by-transposes-over-stable-auslander-algebras.md#the-first-syzygies-of-u)
  the corresponding relative Ext modules are precisely the
  products of the individual stable projectives, hence include
  every indecomposable projective.
* FX=0 if and only if pd_E H′X≤1. To see this let Xᵛ be the
  vector-space dual with the commutative action. First QX=0
  is equivalent to pd_E HX≤1 by (4) of the transpose reduction
  at g=4: the representing object is a lift of a projective
  generator of B. The latter assertion follows also from the
  description of Ext²(Iᵢ,Eₘ) there, since varying i runs through
  all the stable projectives in each coordinate.

Here are the details relating the two vanishings in the last
item. By (1) and the first item, QX=0 if and only if all the
spaces

    ker_X(xᵃyᵇ) / (ker_X xᵃ + ker_X yᵇ)                             (2)

vanish for 1≤a<m, 1≤b<n. Indeed the corresponding cosyzygies
of the rectangles are D/(xᵃyᵇ). Maps from this cyclic quotient
through a rectangle have their generating vector in the sum
of the two indicated kernels, by the monomial bases, and every
such vector is obtained through the two one-power quotients.
For a free epimorphism P→X with kernel K, (2) for K identifies
with

    (x^{m−a}X ∩ y^{n−b}X) / x^{m−a}y^{n−b}X.

In P the kernel of the product is the sum of the two images of
complementary powers. Sending a decomposition of an element of K
to the image in X of its first part gives the isomorphism, since
the intersection of those images in P is the image of the product
of complementary powers. By vector-space duality these quotients
vanish exactly when (2) vanishes for Xᵛ at all indices. Thus
FX=0 if and only if Q(Xᵛ)=0, which is equivalent to pd_E H′X≤1
using self-duality of U. In particular F kills U and every Y(L).

## The enlargement

Suppose B has a generator-cogenerator V with gl.dim End_B(V)≤3.
Set

    G = U ⊕ Y(V).

This is the generator in the transpose reduction and has
gl.dim End_D(G)≤3. Suppose moreover that a generator-cogenerator
V′ over B satisfies

    V ⊕ Q(Ω_D⁻¹ G) ∈ add V′,          gl.dim End_B(V′)≤4.

Then

    W = U ⊕ Y(V′) ⊕ Ω_D⁻¹ G

has gl.dim End_D(W)≤4 and contains G and its cosyzygies up to
additive closure.

Indeed for every X choose a right add W approximation W₀→X
with kernel K. Applying Q gives an exact sequence

    0 → QK → QW₀ → QX → 0,

proper for V′. For left exactness evaluate (1) with L=B and
use that applying H gives a short exact sequence and
Ext_E¹(B,HX)=0 by grade four and the second-syzygy property
of HX. Surjectivity for L=B and for L=V′ follows from (1)
and the approximation property. All QW₀ belong to add V′.

Applying F likewise gives a short exact sequence proper for V.
Here one first applies Ω_D to the short exact sequence, adding
projective summands in the middle if necessary, as in the
horseshoe construction. The resulting epimorphism is a right
add G approximation in the sense of lifting all maps from G:
in the stable category this holds since Ω_D⁻¹ G is in add W,
and projective errors always lift along an epimorphism. Thus
the preceding argument applies with V, and FW₀ belongs to add V
because F kills U⊕Y(V′) and F(Ω_D⁻¹ G)=QG.

When FX∈add V, we can choose W₀ so that FK=0. Indeed choose
L=FX and use a map Ω_D⁻¹Y(L)→X inducing an isomorphism on F.
Such a map exists by (1) applied to Ω_D X, followed by stable
shifting. Supplement it by a right add(U⊕Y(V′)) approximation,
which does not change F. This is already a right add W
approximation. For a map Ω_D⁻¹Y(V)→X, its induced map on F
lifts through the chosen isomorphism and the lift is realized
by a module map by (1) and shifting. The difference kills F,
so after applying Ω_D it factors through add U by (1). Before
applying Ω_D it therefore factors through add(Ω_D⁻¹ U⊕D),
which lies in add(U⊕Y(V′)).

After one proper step the F-value belongs to add V by the bound
three. At the second step use the choice just made. After two
steps F vanishes and Q belongs to add V′ by the bound four.
For these resolution dimensions use the second-syzygy argument
on the respective generator-cogenerators. The resulting D-module
belongs to add(U⊕Y(V′)) by the two-functor criterion. This
proves the bound on End_D(W).

Applying the [two-layer criterion](2027-01-01-032926-resolving-the-layers-simultaneously-and-a-tensor-product-bound.md#the-layer-criterion)
to D⊗T₂ now gives four: take the vector-space dual of G at the
top and that of W at the bottom, with proper resolution
dimensions one and two respectively. The latter contains
the former and its first syzygies as required.

## Enlarging finite lists over B₃⊗B₃

In this case any finite list of modules is contained in the
additive closure of some generator with endomorphism global
dimension at most three. This will give both V and V′.

First the analogous assertion holds for the Kronecker quiver
with two arrows from a source to a sink. We use Kronecker
normal form over k, with the conventions of
[the finite-list calculation](../../auslander-questions/notes/2026-11-26-031955-finiteness-for-radical-square-pencils-over-every-field.md#the-finite-list-of-kronecker-summands)
(proved/agent), using rational regular blocks over an arbitrary
field. More explicitly the inclusion blocks Pⱼ are pairs

    k[s,t]_{j−1} ⇉ k[s,t]ⱼ,

with arrows multiplication by s,t and zero source for j=0.
The projection blocks Iⱼ are the dual ones with the vertices
swapped. The regular blocks have arrows (1,T) for a primary
cyclic k[t]-module or (T,1) with T one nilpotent Jordan block.
The usual Hom vanishings between these classes hold over k
by the same matrix computations, or by extending scalars:
the primary regular blocks then split into regular Jordan blocks.

Take all projection blocks of indices at most some N covering
the given ones and including the simple at the source. Include
all regular blocks at the finitely many indicated points up to
the required exponents. Choose a nonzero homogeneous polynomial
f(s,t) annihilating all these regular blocks on evaluation at
their commuting pair of matrices, by homogenizing a common
annihilator and multiplying by a power of s for the infinite
point. Include every Pⱼ up to an index at least the degree
of f, at least one, and large enough to include the prescribed
inclusion blocks.

The chosen inclusion and regular blocks together are closed
under submodules of finite sums, up to additive closure. No
projection block maps nontrivially to them. For regular
submodules one uses the primary decompositions and the bounds
on exponents. Finally if j exceeds the inclusion cutoff,
Pⱼ has no maps to the chosen inclusion blocks, and every
map to a chosen regular block kills
f(s,t) k[s,t]_{j−deg f} in the sink. Indeed for (1,T) evaluation
on successive monomials is obtained by successive applications
of T, and the other chart interchanges s,t. Thus no such Pⱼ
embeds. For each indecomposable not chosen, the chosen projection
blocks have no maps to it, by the direction of the projection
block maps and the cutoff N. A right approximation by the
chosen list is therefore epic with kernel in the list. This
proves the assertion by the proper resolution criterion.

The same holds for the bipartitely oriented four-cycle with
two sources and two sinks. Color its arrows alternately in
two colors around the cycle. Direct sum on sources and sinks
with the two arrow colors gives pushdown to the Kronecker
quiver. Pullback repeats both spaces on their two lifts and
uses the specified map on each arrow of its color. These
exact functors are adjoint in both orders by the matrix
description, since each color is a matching. Pullback after
pushdown is the direct sum of the identity and the involution
interchanging both pairs of vertices. Pushdown after pullback
is two copies of the identity. Pull back a generator as above
containing the pushdowns of the prescribed modules. Its
additive closure contains the prescribed modules. Applying
pullback to proper resolutions of pushdowns gives proper
resolutions of the sums containing each target, by adjunction.
This suffices since proper resolution dimension with respect
to a generator passes to summands by applying Hom from that
generator. The generator property itself follows by applying
the displayed epimorphisms to projectives.

Now B₃ is the radical-square-zero cyclic Nakayama algebra with
two simples. Hence B=B₃⊗B₃ is self-injective with radical J
of cube zero, and J² is the socle of the regular module:
each indecomposable projective has a one-dimensional last
layer given by using both arrows. Any module without
projective summands is killed by J², since any map from an
indecomposable projective nonzero on its socle embeds it as a
summand. The separated quiver of B/J² has a source and a sink
copy of each vertex, and arrows from each source to the two
sinks reached by changing one coordinate. It is the disjoint
union of two of the indicated four-cycles.

For clarity, from a representation of this separated quiver
make a B/J²-module by summing the two spaces at each vertex
and using arrows only from sources to sinks. This exact
additive functor is dense, by splitting the radical from a
vector-space complement at each vertex. Include both kinds
of vertex simples in the finite list on the separated quiver,
together with lifts of the desired modules. The proper
resolutions of length one constructed there remain proper
after this functor. Indeed each module map is the sum of the
two diagonal maps defining a morphism of representations,
a map from the source spaces to the sink spaces at the same
vertices and a possible map from sink to source. The latter
has image in the common arrow kernel at the source and
vanishes on the incoming arrow images at the sink. The
source-to-sink component lifts by surjectivity at the sinks.
For the sink-to-source component, properness for each source
simple gives surjectivity on the common arrow kernels, so
this component lifts too. Finally include the B-projectives
in the generator. They cause no extra lifting requirement
and already resolve the omitted projective summands. This
proves the finite-list assertion.

Taking first V and then V′ in the enlargement above gives
the upper bound four. The complete-intersection
[lower bound](2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md)
for three variables is four, proving the stated equality.
