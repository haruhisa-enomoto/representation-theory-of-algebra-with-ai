# Lifting through the torsion radical and finiteness of the double centralizer

Date: 2026-12-15T23:35:18+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the minimum model B and its
[simple target](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
F at the strictly separated cut (t,f), over algebraically closed k.
Modules are on the left, D is k-duality, and h=f[1]*t. The word
label refers to a relative simple of (t,f). Take a finite stage
S⊆F. A positive or negative S-label is an S-module restricting to
a positive or negative label over B. We allow nonsimple S-modules.

## Results

1. For a sufficiently long negative S-label N and sufficiently
   long positive S-label P, either all B-maps N→P are S-linear or

       dim Hom_B(N,P)=1,                Hom_S(N,P)=0.

   In the second case the kernel or cokernel of a nonzero map
   is a nonzero B-brick. The length threshold is independent of S.
   It suffices that the nonzero kernels or cokernels being compared
   belong to K. In the cokernel case this follows from P∈t⊆K.

2. For the list of simples of one sufficiently late S, the matrix
   lifting test of the [earlier note](2026-12-15-214925-maps-between-signed-labels-and-between-simple-modules-of-a-stage.md#matrices-and-the-missing-edges)
   holds even with nonedges, provided the first matrix has no
   unused positive summand and the second no unused negative
   summand. In particular the functor to h from representations
   of the bipartite Hom quiver taking an arrow matrix to its cone
   is fully faithful on the full subcategory without simple direct
   summands.

3. Over ℂ, let X be the sum of the S-simples, Γ=End_B X and
   C=End_Γ X. Then the tilted algebra C of Claim 107 is
   representation-finite. Every indecomposable C-module is a
   brick even on restriction to B. The basic algebra in its
   Morita class has dimension at most n² for n the rank of B.
   Both the monic and epic classes of arrow matrices have finite
   indecomposable type.

The result about C does not say that Γ is Dynkin. A matrix
associated with an indecomposable representation can have both
nonzero kernel and nonzero cokernel.

## Lifting a morphism between cones

Let a:N→P and b:N'→P' be B-maps on negative and positive
S-labels or on sums of these. Use two conditions.

* For every S-quotient q of P, if qa is S-linear, then q=0.
* For every S-submodule inclusion i into N', if bi is S-linear,
  then i=0.

The first means that the deviations a(sx)−s a(x) generate P
over S. The second means that the elements x with b(sx)=s b(x)
for all s∈S form the zero submodule. These elements do form an
S-submodule by the multiplication law.

We claim that every morphism in h of the associated cones
K_a→K_b is induced by a unique commutative square from a to b.
There are short exact sequences in h

    0 → P → K_a → N[1] → 0,       0 → P' → K_b → N'[1] → 0.

For a morphism of the middle terms, its composite from P to N'[1]
is a class ξ∈Ext¹_B(P,N') satisfying a*ξ=0=b_*ξ, by the triangles.
By [Claim 97](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md)
we may represent ξ by an S-extension

    0 → N' → E → P → 0,             with projection π.

Indeed N' and D P embed on their respective sides into finite
powers of F by the one-sided tests. Take an ordinary B-lift N→E
of a and a B-map E→P' extending b. The torsion radical tE is an
S-submodule and fE=E/tE an S-quotient, by the stage tests.
The composite N→fE is S-linear because its target belongs to f.
So the projection of a into P/π(tE) is S-linear, forcing π(tE)=P.
Likewise the restriction to tE of the map E→P' is S-linear because
its source belongs to t. Thus the restriction of b to N'∩tE is
S-linear, forcing N'∩tE=0. This proves that π is split by tE.

It follows that ξ=0 and the morphism in h preserves the displayed
subobjects, giving a pair of maps P→P' and N→N'. The condition
for a morphism of extensions is equality of pushout and pullback
in Ext¹_h(N[1],P')=Hom_B(N,P'), exactly commutativity of the
square. Its lift is unique because Hom_h(N[1],P')=0. Conversely
a square gives such a lift.

For a single pair of S-labels, any B-map which is not S-linear
satisfies both conditions. Indeed the linear span of its deviations
is the image of a left B-linear map

    (S/B)⊗_B N → P.

It is in t by the stage property. The image is nonzero, hence P
by relative simplicity. The opposite proof applied to the dual
map gives the second condition. This also shows that for all
nonzero S-linear inclusions N₀→N of negative labels and projections
P→P₀ onto positive labels the induced map N₀→P₀ is not S-linear
when either operation is performed alone. We do not require this
for their composite.

Every nonzero B-map N→P is either monic or epic by the signs of
its image. It cannot be an isomorphism. Suppose now that one such
map fails S-linearity. Two linearly independent maps outside the
S-linear subspace would have the same orientation and the nonzero
kernels or cokernels would have equal composition vectors. Under
the stated K-test a nonzero B-map in one direction therefore
exists between them. In h these modules, with a shift for kernels,
are the cones. A nonzero square is impossible because the two
endomorphism rings are k. If the whole space had dimension at least
two we could take such an independent pair, adding a nonzero
S-map to the first map if necessary. This proves the dimension
assertion. For the same map twice the squares are just scalars,
so the kernel or cokernel is a brick.

For the uniform length assertion choose a fixed stage S₀ whose
simples belong to K, possible by escape of the stage simples in F.
All sufficiently long labels have S₀-actions with all B-maps
between them S₀-linear. Any kernel or cokernel in question belongs
to K by extension closure applied to restriction from S₀. This
argument has no dependence on S.

## The quiver on the simple list

Take now all negative simples N_i and all positive simples P_j
of S. The corresponding lists are B-semibricks by the stage
tests. Use a basis of each Hom_B(N_i,P_j) as arrows i→j of a
bipartite quiver Q, with the two vertex sets disjoint. Γ=kQ.
For a representation L with multiplicity spaces L_v and matrices
L_e write

    a_L: ⊕_i N_i⊗ₖL_i → ⊕_j P_j⊗ₖL_j,       a_L=Σ_e e⊗L_e.

The functor L↦K_{a_L} to h is exact. A short exact sequence of
representations gives a termwise exact sequence of complexes,
and every such complex belongs to h since its ordinary kernel
belongs to f and its cokernel to t. A commutative square is
exactly a representation map by the semibrick and basis properties.

For the first lifting condition, all S-quotients of the target are
sums of positive simples, so any S-map to them from the source is
zero. The condition therefore means that at each positive vertex
the incoming matrices span the multiplicity space. This is
equivalent to having no simple summand at a positive vertex.
The second condition is joint injectivity at each negative vertex
and excludes simple summands there. This proves the claimed
fullness, and it applies to all indecomposable nonsimples.

## Finiteness and scalar endomorphisms

Let k=ℂ. The class of L with a_L monic is the right Hom
perpendicular of a finite Q-module, and the epic class is a left
Hom perpendicular. Indeed the vector-space kernel is a left-exact
functor on Q-modules, and the cokernel is right-exact by the
termwise sequences. The finite-dimensional tensor and Hom
descriptions of such functors give the two tests, as for the
[mixed graphs of chambers](2026-12-07-050200-mixed-hom-graphs-in-two-term-hearts.md#finite-hereditary-torsion-pairs-at-all-chambers-uniformly-in-the-algebra).

Apply [Claim 82](2026-11-28-155405-brick-families-in-hereditary-hom-perpendiculars-and-relations-on-arms.md)
to each class. If the Tits form failed to be strictly positive on
its feasible cone we would have distinct Hom-orthogonal bricks
of the same dimension in that class. Both would be nonsimple.
Their cones are ordinary modules up to a common shift, have the
same nonzero B-vector and belong up to that shift to K once S is
sufficiently late. Indeed every matrix is S₀-linear for S₀ as
above, and the cones are nonzero by independence of the simple
classes. This contradicts fullness and the equal-class test.
Thus both classes have finite indecomposable type.

We include a detail on scalar endomorphisms that also applies to
the two hereditary classes in the mixed chamber argument cited
above. The extra input beyond uniqueness at a real root is
positivity on the vectors of the nilpotent layers. Suppose L
is indecomposable in one class, of dimension vector d, with
m=dim End_Q L>1. Its radical is the nilpotent locus in End_Q L
and has dimension m−1. Take the generic Jordan types at the
vertices in this radical and write d_r for their column vectors
at position r, dropping zero vectors. There are at least two.
For the monic class these vectors are feasible since they are the
vectors of ker z ∩ im z^{r−1} for a nilpotent z of those types,
subrepresentations of L. For the epic class take instead
L/(ker z^{r−1}+im z), quotients of L with the same vectors.

The variety of pairs of a representation of vector d and a
commuting nilpotent endomorphism of the specified types has
dimension

    dim G_d − Σ_r q(d_r),       G_d=∏ GL_{d_v},

with q the Tits form of Q. Indeed the vertex nilpotent orbits
cost the dimensions of their centralizers, the sums of the squares
of the columns. Each arrow contributes the sum of the products
of the corresponding column entries, by Hom between Jordan blocks.
The pairs over the orbit of L alone have dimension dim G_d−m+m−1.
This is impossible since every nonzero q(d_r) here is at least one.
Thus the endomorphism ring is k. The Euler identity also gives
rigidity over Q.

Finally use the [tilting equivalence of Claim 107](2026-12-13-051201-the-two-wall-lists-together-and-a-tilted-algebra-on-stage-simples.md#semibricks-on-each-side).
Each indecomposable C-module comes up to shift from a minimal
projective resolution over Γ on the right. The nonzero entries
of its differential are arrows, going from negative to positive
terms in the corresponding projective map. Apart from an isolated
vertex projective, tensoring with X gives a_L for some L. This L
is indecomposable since a decomposition gives a direct sum of
minimal complexes of projectives, each nonempty one nonzero
in the homotopy category. Exactly one cohomology survives over C.
Thus only the two classes just proved finite can occur. This
proves representation-finiteness. Every such module is a B-brick
by the scalar result and fullness, with isolated vertex terms
already bricks. Thus all the indecomposable C-projectives have
scalar endomorphisms. In a basic algebra for C, any two-vertex
corner is representation-finite by induction and restriction.
It has radical square zero by the scalar diagonal corners. Two
independent arrows in one direction would give a Kronecker
quotient. This proves the dimension bound n².

## Canonical implications

The lifting proof covers the nonedge issue of the earlier note
for matrices with the two specified conditions. Unused summands
can still contribute, in particular when comparing a vertex
simple to another representation. This strengthens Claim 107.
