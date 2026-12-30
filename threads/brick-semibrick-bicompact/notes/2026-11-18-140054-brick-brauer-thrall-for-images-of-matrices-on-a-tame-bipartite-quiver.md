# Brick Brauer–Thrall for images of matrices on a tame bipartite quiver

Date: 2026-11-18T14:00:54+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be any finite-dimensional algebra over an algebraically closed
field. Fix finite lists of ordinary modules G_s at source vertices and
H_t at sink vertices. Put G=⊕G_s, H=⊕H_t and I=Fac G∩Sub H. Draw
a bipartite quiver Q with dim Hom_A(G_s,H_t) arrows s→t and choose
a basis f_a for each of these spaces.

**Theorem.** If Q is Dynkin componentwise, I has finitely many bricks.
If every component is Dynkin or extended Dynkin, infinitely many bricks
in I imply infinitely many bricks of one ordinary dimension vector in I.
Their dimension can be taken at most the maximum, over extended Dynkin
components with primitive positive null root δ, of

    R_δ = min(Σ_s δ_s dim G_s, Σ_t δ_t dim H_t).

This applies in particular to images of matrices in a two-dimensional
space of maps between two fixed modules. More generally, restrict the
allowed entries at each pair of vertices to any prescribed subspace
of Hom_A(G_s,H_t), and draw arrows for its basis instead. Infinitely
many distinct brick images from this smaller space still imply the
same bound on an infinite fixed-vector family in the full I.

## Recovering module maps from the scalar matrices

A representation R of Q gives a single ordinary A-map

    F_R : ⊕_s G_s⊗R_s → ⊕_t H_t⊗R_t,
    (F_R)_{ts} = Σ_{a:s→t} f_a⊗R_a.

Write X_R=im F_R. A quiver map R→S gives a commuting square and
therefore an A-map X_R→X_S. The construction preserves sums.
With the full arrow spaces its images are exactly I: compose an
epimorphism from copies of G with a monomorphism into copies of H.

For any such presentation remove linear dependence among the component
maps G_s→X_R at each s, by changing the scalar basis and removing zero
columns. Dually remove dependence among X_R→H_t at each t by removing
zero rows. The image stays isomorphic, and all new entries still belong
to the allowed spaces. The same operations work with restricted entry
spaces. Call the resulting presentation reduced. For two reduced
presentations the map Hom_Q(R,S)→Hom_A(X_R,X_S) is injective.
Indeed, if the image map is zero, its square on the source gives zero
linear combinations of the independent G_s→X_S, one per column.
The sink square gives zero linear combinations of the independent
X_R→H_t, one per row. Both scalar maps vanish. In particular every
reduced presentation of an ordinary brick is a quiver brick, and
each scalar dimension is bounded by a constant times dim X_R.

There is a canonical fully faithful functor when all entries are
allowed. For X∈I use source spaces Hom_A(G_s,X) and sink spaces
Hom_A(X,H_t)*. The arrow matrices are the coefficients, in the
chosen f_a bases, of composition Hom_A(X,H_t)×Hom_A(G_s,X)→Hom_A(G_s,H_t).
Evaluation from the sources is onto and coevaluation into the sinks
is injective. Thus their composite has image X. An ordinary map
supplies a scalar quiver map by composition on the two Hom spaces,
and recovers itself on the image. The presentation is reduced, so
the preceding injection proves full faithfulness on morphisms.

## The generic representation on a multiple of the null root

For a quiver brick of vector d the hereditary Euler identity gives
q_Q(d)=1−dim Ext¹_Q(R,R)≤1. Its support is in a single connected
component. In a Dynkin component positive definiteness bounds d,
and q_Q(d)=1. Such a brick has open orbit in the irreducible affine
representation space by the orbit dimension formula, so there is at
most one per vector.

In an extended Dynkin component q is positive semidefinite with
kernel spanned by δ. For each m≥1, a dense open of the representations
of vector mδ consists of sums of m pairwise Hom-orthogonal bricks of
vector δ. To see this, the [null-root stability calculation](2026-11-18-133911-a-bipartite-algebra-for-arbitrary-socle-endpoints-and-a-dynkin-test-for-stable-bricks.md#an-affine-subgraph-supplies-a-family-at-a-weight-equal-on-the-two-copies)
applies to either orientation. For a proper nonzero vector e≤δ,
q(e)>0. If ⟨δ,e⟩≥0, then ⟨e,δ−e⟩=−⟨δ,e⟩−q(e)<0. The usual arrow
incidence over the vertex Grassmannians makes the locus of such
subrepresentations proper. Thus a general δ-representation is stable
at ⟨δ,−⟩, and there are infinitely many classes since q(δ)=0 gives
orbit codimension one. Pairwise zero Hom defines a nonempty open of
their m-fold product.

Take the direct-sum map from GL(mδ) times this open product to
rep(Q,mδ), acting by change of basis after summation. Its fibres
have dimension m dim GL(δ): the orthogonal summands are the images
of the primitive idempotents of k^m and hence unique up to permutation.
For each ordering the remaining choices are the bases of all summands.
Here GL(d) denotes the product of the vertex general linear groups.
Since dim rep(Q,δ)=dim GL(δ) and dim rep(Q,mδ)=dim GL(mδ), the
constructible image has full dimension and contains a dense open.
In particular a quiver brick of vector mδ has m=1, since the brick
locus is itself open.

## Removing a bounded number of scalar rows and columns

The remaining possible quiver bricks have q(d)=1, hence open orbit.
Put m=min_i floor(d_i/δ_i). The nonnegative residual vector
d−mδ is uniformly bounded over all such d. Indeed q controls the
Euclidean norm of the component orthogonal to δ, and the minimum-ratio
choice removes the remaining multiple of δ up to a bounded remainder.
Consequently along an unbounded sequence m tends to infinity.

In rep(Q,d) take the principal arrow blocks of size mδ_j by mδ_i.
Projection to rep(Q,mδ) is surjective and linear. The inverse image
of the direct-sum open from above intersects the open orbit of the
given quiver brick. Thus, after changing its vertex bases, deleting
the boundedly many extra scalar rows and columns gives a direct
sum of m representations of vector δ.

On ordinary images, first restrict F_R to the retained source
copies, and then project onto the retained sink copies. The first
step gives a submodule of X_R of codimension at most
Σ_s (d_s−mδ_s) dim G_s. The second gives a quotient with kernel
at most Σ_t (d_t−mδ_t) dim H_t. The sum of these two losses is
bounded independently of R. The resulting module is a direct sum
of m ordinary images, each of dimension at most R_δ.

Suppose there are only finitely many bricks of dimension at most R_δ
in I, say b classes. Each nonzero bounded summand W just obtained
has a minimum nonzero endomorphism image B that is a brick. It still
lies in I since it is a quotient of W∈Fac G and a submodule of
W∈Sub H. Two summands assigned the same B admit a nonzero map in
each direction through it. Counting the ordered matrix positions
gives an End lower bound of (dim Z)²/(b R_δ²) on their direct sum
Z. If b=0 every summand vanishes. In contrast, changing X_R to Z
along the two maps above changes endomorphism dimension by at most
O(dim X_R+1), by the [bounded-summand Hom estimate](2026-11-18-122159-bounded-summands-and-fixed-dimension-brick-families.md).
For an unbounded sequence of brick X_R this contradicts the
quadratic lower bound, since dim Z=dim X_R−O(1). The forced
infinitely many bounded bricks of I have one ordinary vector along
an infinite subset.

If infinitely many distinct brick images already occur with bounded
dimensions, their reduced quiver vectors are bounded. The q=1 cases
contribute finitely many isomorphism classes. The only other possibility
is d=δ on an extended Dynkin component, with image of dimension at
most R_δ. This handles the bounded case as well. The proof uses no
restriction on the characteristic.

## Application to the all-wide target

For any socle interval with unbounded bricks, the [two ordinary tests](2026-11-18-135402-extracting-unbounded-bricks-in-a-socle-coefficient-interval.md)
give generators P_v and cogenerators N_u on either side of each
finite torsion observation around the limiting cut. In fact
I∩v∩u^⊥=Fac P_v∩Sub N_u contains unbounded bricks for each member
of the nested observations: every finer observation produces a
brick excluding an arbitrarily long initial list, and its middle is
contained in the earlier one. All-wide approximation forbids an
infinite bounded-dimensional family. The theorem therefore forces a
wild connected component in the bipartite graph of ordinary Hom
spaces between summands of these finite generators and cogenerators,
for every such observation and for every choice of these generators.
In particular an image class between two individual modules with
at most two independent entry maps cannot support that counterexample.

A wild graph of entries can nevertheless occur between faithful
orthogonal-in-one-direction bricks even over a brick-finite algebra.
For an example take the E₆ tree oriented outwards from its trivalent
vertex, with arms of lengths 2,2,1. Let G be the central projective,
with a line at every vertex and identity arrows. Make H have central
space k³ with basis e₁,e₂,e₃, and at the three adjacent vertices
take the quotients by the lines ke₁,ke₂,ke₃. At the two tips of the
long arms take the further quotients by the planes spanned by
(e₁,e₂+e₃) and by (e₂,e₁+e₃), respectively, in the original
central space. All arrows are the indicated projections.

An endomorphism of H is determined at the center. Preserving the
three lines makes it diagonal, and preserving the two planes makes
its diagonal entries equal. Both G and H are faithful since every
directed path acts nontrivially and each pair of vertices has at
most one such path. Hom(G,H)=k³ by evaluation at the center. A map
H→G kills all three lines at the center, so vanishes there and at
every subsequent vertex. H is generated by G, and a central vector
outside the three lines and two planes gives a monomorphism G→H.
Thus both endpoints themselves belong to I. Their graph of entries
is the wild three-arrow Kronecker quiver, but the E₆ Euler form is
positive definite and hence bounds all ordinary brick vectors, with
one open orbit per such vector. This exhibits the information lost
by retaining only the dimensions of the entry spaces.
