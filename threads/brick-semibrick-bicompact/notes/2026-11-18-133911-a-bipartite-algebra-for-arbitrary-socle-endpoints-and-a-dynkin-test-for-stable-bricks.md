# A bipartite algebra for arbitrary socle endpoints and a Dynkin test for stable bricks

Date: 2026-11-18T13:39:11+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let Γ be the basic algebra of a [socle quotient chamber](2026-11-18-124844-bricks-as-subobjects-after-a-two-sided-socle-cut.md)
over an algebraically closed field. In that chamber the coefficient
sequence is 0→J→E→D→0. A configuration is a Γ-submodule K⊆E⊗V.
Admissibility excludes both a nonzero v with J⊗v⊆K and a nonzero
scalar contraction carrying K into J. Maps act on V alone. The
results also apply within any interval L⊆J⊆T₀⊆E, after replacing
the sequence by J/L⊆T₀/L with quotient T₀/J and lifting subobjects
to their preimages in T₀⊗V. Both admissibility tests, all scalar
morphisms, and the ordinary submodule weight differences are
preserved by this operation.

**Theorem.** Every chamber, including arbitrary endpoint overlap, is
equivalent as a k-linear category to a full subcategory of modules
over the explicit bipartite algebra below. One distinguished
sub-bimodule of its forward maps must both generate the sink and
have zero joint kernel on the source. A positive weight w in the
heart transfers to weight w on source copies and −w on sink copies,
using the same value at both copies of each shared vertex. Every
stable module for these weights belongs to the indicated subcategory,
apart from one explicit object for each shared vertex.

Kill both diagonal radicals in the bipartite algebra. For each basis
element of the surviving distinguished space from x to y draw an
arrow x→y on the *original* heart vertex labels, identifying the two
copies of every shared vertex. For an actual socle chamber this
directed multigraph is acyclic. If its underlying multigraph is not
Dynkin, the original algebra has infinitely many bricks of one
ordinary dimension vector stable at one integral weight. If it is
Dynkin, there are only finitely many admissible bricks whose two
endpoint modules are annihilated by the diagonal radicals. In
particular this is an exact finite-versus-stable-family test on an
entire interval when J/L and T₀/J are semisimple. There is no bound
on their multiplicities or the scalar rank.

## The forward bimodule and the distinguished maps

Write B for the image of Γ acting on J, C for its image on D, and
b(a),c(a) for the two images of a∈Γ. Split E=J⊕D as a vector space
at each vertex. The upper-right block τ(a):D→J of the action satisfies

    τ(aa′)=b(a)τ(a′)+τ(a)c(a′),          τ(e_x)=0.

Write M₀=Homₖ(D,J), a B-C-bimodule by composition. Form

    H = (M₀ ⊕ (B⊗ₖC)) /
        ⟨ τ(a) + b(a)⊗1 − 1⊗c(a) : a∈Γ ⟩ as a B-C-bimodule,
    M = image(M₀→H),       σ = image(1⊗1),       Λ = C ⊕ H ⊕ B.       (1)

Here Λ has ordinary triangular multiplication, with H going from
C to B. The quotient H/M is B⊗_Γ C, hence the common quotient
Γ/(ann J+ann D) as a B-C-bimodule. The relations at the idempotents
force σ to preserve original vertex labels. If an endpoint is zero
there is no nonzero admissible configuration; suppose both are nonzero.

For a configuration take the projection P of K into D⊗V, let
S=K∩(J⊗V) and Q=(J⊗V)/S. Write α:P↪D⊗V and β:J⊗V↠Q. Modulo S the
submodule K is a graph with section coordinate l:P→Q relative to
the chosen splitting. Make (P,Q) a Λ-module by using

    m ↦ β(m⊗1)α   for m∈M₀,             σ ↦ l.

The first maps are balanced over the two diagonal algebras.
Γ-invariance of K is exactly l c(a)−b(a)l=β(τ(a)⊗1)α. This gives
all relations in (1). Admissibility says that the contractions of α(P)
span V and the maps v↦β(j⊗v) have zero joint kernel. Applying all
matrix units of M₀ now shows that MP=Q and that the joint kernel of
the M-action on P is zero.

Conversely take a Λ-module with these two properties. Factor the
following linear map through its image V. Its block from d*⊗p to
the component evaluated at j is the action of j⊗d*∈M₀ on p:

    D*⊗P → V ↪ J*⊗Q.

Adjunction gives α:P→D⊗V and β:J⊗V→Q. Zero joint kernel makes α
injective and MP=Q makes β surjective. The factorization imposes
the two scalar admissibility tests. Balancing over C makes α
C-linear, by testing the contractions after the injection from V.
Balancing over B makes β B-linear, by testing on the surjection
onto V. The relations in (1) now give the Γ-invariant preimage of
the graph of l=σ on P. A Λ-map induces a unique linear map of
the images V, compatible with both α and β. Commutation with σ
means exactly that this map preserves the submodule graphs. Conversely
any scalar map preserving the graphs induces both endpoint maps and
commutes with every generator. This proves the equivalence, extending
the [disjoint-support construction](2026-11-18-131413-local-endpoint-layers-and-disjoint-supports-after-a-socle-cut.md).
The ordinary class of a lifted object is [Q]−[P] in the heart basis.

## Stability when the two copies carry opposite weights

For w strictly positive on the simples of Γ set η(P,Q)=w(P)−w(Q).
For W⊆V put Q(W)=β(J⊗W) and

    P(W) = { p∈P : α(p)∈D⊗W and l(p)∈Q(W) }.

These give a Λ-subrepresentation: the relation for l and the
invariance of S show C-invariance of P(W); M₀ and σ take P(W) into
the B-submodule Q(W). The exact graph description gives

    w(K∩(E⊗W)) − dim(W) w(J) = w(P(W)) − w(Q(W)).                   (2)

For a subrepresentation (P′,Q′), let W be the span of contractions
of α(P′). Then Q(W)=MP′⊆Q′. The composite of l on P′ with passage
to Q′/Q(W) is Γ-linear: the discrepancy for each a∈Γ is
β(τ(a)⊗1)α(P′)⊆Q(W). Its kernel is P′∩P(W). Positivity gives

    w(P′)−w(Q′) ≤ w(P(W))−w(Q(W)).

At W=0 a nonzero subrepresentation has strictly negative weight.
At W=V a proper subrepresentation has Q′=Q and strictly smaller
source. For 0<W<V the pair in (2) is nonzero by the joint injection
on V and proper by the spanning contractions of α(P). Thus stability
and semistability for η are exactly the [ordinary chamber tests](2026-11-18-125442-stability-weights-after-a-two-sided-socle-cut.md)
at θ=−w in ordinary coordinates.

For any η-stable Λ-module put P₀={p:Mp=0} and Q₀=MP. On P₀ the map
l is Γ-linear and (P₀,lP₀) is a submodule of weight at least zero.
If P₀≠0 it must be the whole stable module, with l an isomorphism.
If Q/Q₀≠0, stability and the strictly negative sink weights first
give HP=Q: otherwise the generated proper submodule has positive
weight. Modulo Q₀, l is Γ-linear and surjective. The diagonal pair
(P/ker(l mod Q₀),Q/Q₀) is a nonzero quotient of weight zero, so again
it is the whole module. The resulting objects have M=0 and l a
Γ-isomorphism. Stability requires that the underlying Γ-module be
simple, since a proper submodule would give a weight-zero diagonal
pair. Conversely each common simple gives one such stable module.
This accounts for all exceptions.

## Passing to semisimple endpoint actions

Replace H by H′=H/((rad B)H+H(rad C)), take the semisimple diagonal
quotients and write M′ for the image of M. This triangular algebra
is a hereditary bipartite quiver algebra. For each original source
label x and sink label y it has h_yx=dim e_y M′ e_x distinguished
arrows. It has one further arrow from the source copy of x to the
sink copy of x at each shared label. Indeed H′/M′ is the semisimple
quotient of Γ/(ann J+ann D), with one copy of the common simple
at every shared vertex. One may take the corresponding component
of σ as that further arrow. Modules over this quotient inflate with
the same submodules and Hom. The distinguished arrows alone must
have injective joint columns and surjective joint rows.

Draw only the distinguished arrows on the identified labels to get
a multigraph G with its directions. For a nonzero arrow x→y, taking
source and sink dimensions one at those two copies and a nonzero
value on that arrow gives an admissible module of ordinary class
[S_y]−[S_x], where S_i are the heart simples. In an actual chamber
its ordinary length is positive. Ordinary length on the classes
[S_i] therefore increases strictly along every arrow, even after
passing to an interval. In particular G has no loops or directed cycles.

For an admissible module over this hereditary quotient write p_x,q_y
for its source and sink dimensions. The joint ranks imply

    p_x≤Σ_y h_yx q_y,        q_y≤Σ_x h_yx p_x.                        (3)

The bipartite Euler value at this vector is

    F(p,q)=Σ_x p_x²+Σ_y q_y²−Σ_yx h_yx p_x q_y−Σ_shared p_x q_x.

At brick vectors F≤1. At each shared vertex replace the smaller of
p_x,q_x by the larger. If p_x>q_x the change in F is
(p_x−q_x)(q_x−Σ_y h_xy p_y)≤0. When q_x>p_x it is
(q_x−p_x)(p_x−Σ_y h_yx q_y)≤0. There are no distinguished loops,
and previous increases of neighbors preserve the displayed bounds
for a coordinate that is still unchanged. After all replacements
the result is the ordinary Tits form of G on the nonnegative vector
w of maxima, using the sole available coordinate at one-sided labels.
If G is Dynkin this is positive definite. Thus only finitely many
possible brick vectors have F≤1. On each one F is positive and hence
equals one. The change-of-bases orbit of a brick then has full
dimension in the irreducible hereditary representation space, so at
most one such orbit exists. This proves finiteness in the Dynkin case.

## An affine subgraph supplies a family at a weight equal on the two copies

If G is not Dynkin, it contains an extended Dynkin subgraph, allowing
a double edge and deletion of extra edges. This is the elementary
Dynkin and extended Dynkin graph criterion. Call the chosen subgraph
D₀, retain the orientations of its edges, and let δ be its primitive
positive null root. Use the source copy at each vertex with an outgoing
edge of D₀ and the sink copy at each vertex with an incoming edge.
At interior vertices keep the extra arrow between the two copies.
Keep just the chosen distinguished arrows. This is a quotient quiver
Q₀ of the bipartite quiver, by killing unused vertices and arrows.

At a used source copy take δ_i copies of its projective for P⁺, and
at a used sink copy take δ_i copies of its projective for P⁻.
Differentials f:P⁻→P⁺ are given by matrices on the selected arrows,
from the sink multiplicity space to the source multiplicity space
in the opposite direction. Take the matrices on the extra arrows to
be identities. The other matrices now constitute a representation
of D₀ with its orientation reversed. A chain map between two such
differentials is exactly a map of the reversed-quiver representations:
endomorphisms of each of the projective terms are just independent
vertex matrices, and each identity identifies the two matrices at an
interior vertex. There are no homotopies, since Hom(P⁺,P⁻)=0.

A general reversed-quiver representation of δ is stable at weight
⟨δ,−⟩ for its hereditary Euler form. Indeed for 0<a<δ coordinatewise
(meaning 0≤a≤δ and excluding both endpoints), the affine Tits form
q(a) is strictly positive by primitivity of δ. If ⟨δ,a⟩≥0, then
⟨a,δ−a⟩=−⟨δ,a⟩−q(a)<0. The representation locus having a submodule
of vector a has codimension at least −⟨a,δ−a⟩: choose the subspaces
in the vertex Grassmannians and impose the linear arrow equations.
Avoid the finitely many such loci. This proves stability on a nonempty
open set, with pairwise zero Hom for distinct isomorphism classes.
There are infinitely many classes there because q(δ)=0 gives orbit
codimension one. Intersect with the open set where each differential
is injective. The only vertex tests for this are at sink copies.
An internal copy has its identity block. At a terminal vertex i of
D₀, the joint matrix into the adjacent source multiplicity spaces
can be injective since their dimensions sum to 2δ_i, by the null-root
equation. All these open tests therefore meet.

Let X run over the cokernels of these injective differentials in
rep Q₀. Their projective resolutions and the chain-map description
identify Hom with Hom between the reversed-quiver representations.
They are thus pairwise Hom-orthogonal bricks of one vector d.
Their projective class g has entries +δ_i at source copies and −δ_i
at sink copies, including both signs of the same δ_i at every shared
used vertex. For Q₀ the functional ⟨d,−⟩ equals g. Furthermore
g(d)=0: the Euler value of the resolution is the sum of squares of
all its multiplicities minus the sum of their products over arrows.
Each extra identity arrow cancels the additional square at that
vertex, leaving q_D₀(δ)=0.

For any member Y of this family take another member X. Hom(X,Y)=0
also gives Hom(X,N)=0 for every submodule N⊆Y. Heredity gives
g(N)=−dim Ext¹(X,N)≤0. Hence the g-semistable locus at d is a
nonempty open in the affine space rep(Q₀,d). Openness also follows
directly by excluding the closed submodule incidences of positive weight.

There are infinitely many g-stable isomorphism classes of bounded
vectors. Indeed every nonzero g-semistable module of vector d has
a g-stable quotient of weight zero and vector s≤d, by taking a
simple quotient in the finite-length semistable category. For any
*fixed* such quotient module Z, choose vertexwise surjections
k^{d_i}→Z_i. Over these choices the equations that an arrow matrix
on k^d induce the given arrow in Z are independent, one block of
d_i s_j equations per arrow i→j. The incidence therefore has
dimension dim rep(Q₀,d)+⟨d,s⟩=dim rep(Q₀,d). Its nonempty fibres
over representations have dimension at least one by rescaling the
surjection. Thus the locus admitting this fixed quotient has smaller
dimension than rep(Q₀,d). Finitely many fixed quotients cannot cover
the open semistable locus. Only finitely many quotient vectors s are
possible, so infinitely many stable modules have one such vector.

Inflate these modules, taking w_i=δ_i on D₀ and arbitrary positive
integer values at unused labels. The weight on Q₀ is precisely the
restriction of (w,−w). Remove the finitely many diagonal exceptions
described above. Every other member is admissible and (2) gives its
ordinary stability at the single integral weight θ=−w. Their classes
[Q]−[P] agree, and full faithfulness keeps them nonisomorphic. This
proves the stable assertion for arbitrary Γ, J and D when their
semisimple quotient graph is non-Dynkin.

## Consequence for unbounded ranks

In an algebra with no such stable family every semisimple endpoint
interval has a Dynkin graph and has finite brick type. Bounds on the
scalar ranks of its bricks can be taken uniformly over all intervals
in one fixed E. The number of vertices is bounded, so only finitely
many Dynkin graphs can occur. Their positive definite forms uniformly
bound the coordinates of w when q_G(w)≤1. For a configuration in
the interval, dim V is bounded by Σ_x dim D_x p_x, by the spanning
contractions of α. This also handles varying L,T₀. In a remaining
general chamber the hereditary graph after killing both diagonal
radicals must be Dynkin, and unbounded brick families must leave the
part on which both endpoint actions are semisimple.
