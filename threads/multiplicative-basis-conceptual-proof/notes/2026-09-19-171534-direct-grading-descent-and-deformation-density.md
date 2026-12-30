Date: 2026-09-19T17:15:34+09:00
Agent: Codex (GPT-6)
Status: proved/agent

# Direct grading descent and completeness of the lifted modules

Two existing arguments can share simpler mechanisms already present elsewhere
in the multiplicative-basis proof. Integer weight lifting removes the
auxiliary finite cyclic cover used to kill first homology. The elementary
generator-cogenerator argument used in the integral section proves that
positive deformations have no additional indecomposables, without another
application of the realization theorem.

These are replacement proofs, not manuscript edits. The initial universal
mesh-walk cover and the initial graded realization are retained. The reference
manuscript at this checkpoint is `6b0c677f7`.

We assume ordinary finite-dimensional representation theory, graded modules,
and the manuscript's already established projective evaluation on the
universal mesh-walk cover. Modules are right modules. The field in Sections
1–2 is algebraically closed, of arbitrary characteristic.

## 1. A common integer-grading lemma

**Lemma.** Let B be a locally bounded k-category with two commuting integer
gradings g and h and with identities in degree zero. Let M be a finite
indecomposable g-graded B-module such that End_B(M)_0=k, where the subscript
refers to g. Suppose the twists of M by the automorphisms

    a ↦ t^h(a) a,    t∈k*,

occupy only finitely many ungraded isomorphism classes. Then M admits an
h-grading commuting with its g-grading and its vertex decomposition. It is
unique up to an integer shift among compatible h-gradings.

**Proof.** Let n bound the number of twist classes. In the finite full
subcategory on the support of M, choose a simultaneously homogeneous basis
of morphisms. Put b=dim_k M and let H be the largest absolute h-degree
of those basis vectors. Choose a prime p>max(n,bH), different from char k,
and a primitive pth root ζ.

Twisting by ζ permutes the finite set of twist classes with orbit sizes one
or p. Thus M is isomorphic to its ζ-twist. The isomorphism can be chosen
of g-degree zero. Indeed, decompose an isomorphism and its inverse into
homogeneous parts. The degree-zero part of their composite is the identity,
so at least one product of opposite-degree parts is a nonzero scalar in
End_B(M)_0. That homogeneous map is an isomorphism, since source and target
have equal finite dimension. Its degree is zero because the twist has the
same finite g-graded dimension vector as M.

Let u be the resulting semilinear operator. Its pth power is B-linear
of g-degree zero, hence a nonzero scalar. Rescale u to arrange u^p=1.
Its eigenspaces give a Z/p-grading compatible with g and the vertices.

Make a finite multigraph whose vertices are the nonzero joint subspaces
for the vertex, g and u-eigenvalue decompositions. For every nonzero action
block of a basis morphism a, put an edge of integer weight h(a), with
opposite weight for reverse traversal. Every closed walk has weight
divisible by p. There are at most b graph vertices, so every simple cycle
has absolute weight at most bH<p, and therefore weight zero. This includes
loops and the two-edge cycles arising from parallel edges. Decomposing
walks into simple cycles shows that every closed walk has weight zero.

The graph is connected, since a union of its connected components is a
direct-summand submodule of M. An integer assigned at one vertex therefore
extends consistently along all edges. These integers give the required
h-grading. No cyclic covering category has been constructed.

For uniqueness, let u_t and v_t be the scaling operators for two compatible
gradings. The operator v_t u_t^(-1) is B-linear of g-degree zero, hence scalar.
Its scalar and inverse are Laurent polynomials in t. It is therefore a
constant times a monomial; its value at t=1 is one. The gradings differ by
the exponent of that monomial, which is an integer shift. ∎

If M is a brick, take g to be the trivial grading. The lemma then requires
only finite twist orbit and End_B(M)=k. If B is representation-finite, the
finite-orbit condition is automatic. It is also automatic for a fixed
finite support when every finite full subcategory of B is representation-finite:
restriction to that support preserves indecomposability and detects
isomorphisms between modules supported there.

The same proof already underlies the integer-weight lifting lemma in
weights-and-parameters.tex.
Putting this common statement before scalar normalization permits its use
there without a forward dependency on ray normalization or parameter weights.

## 2. Killing first homology without a second cover

Retain the notation of
scalar-normalization.tex.
The mesh-walk complex K has a universal cover K̃. Its lifted mesh category
C̃ is directed by height. Let L be the opposite projective subcategory.
The earlier evaluation argument already establishes

    C̃ ≃ ind(mod L),

and finite representation type of every finite full subcategory of L.
The thin-category homology argument already gives H_1(L;Z) free abelian.

**Proposition.** Every integer degree function on the nonzero morphism
lines of L, additive on nonzero products, is an object coboundary.
Consequently H_1(L;Z)=0.

**Proof.** Let h be such a degree function. Every indecomposable L-module
is a brick: by evaluation its endomorphism ring is C̃(X,X)=k, because every
nonidentity path strictly increases height. Its twists have fixed finite
support and hence only finitely many possible isomorphism classes.
The lemma equips every indecomposable with an h-grading. Choose the regular
h-grading at every projective module.

These choices grade all Hom spaces in ind(mod L). Its radical is homogeneous:
between distinct indecomposables every morphism is radical, and each
endomorphism ring consists only of scalar identities. The radical square is
therefore homogeneous as well. Each irreducible space is one-dimensional,
so it has a single integer weight w(a).

The quadratic relation kernel from the tensor square of J/J² to J²/J³ is
homogeneous. At a mesh its relation line is one-dimensional and has nonzero
coefficient at every mate pair. All terms (σa)a consequently have a common
weight ν_X. Put this weight on the added edge t_X:τX→X. We obtain an
integer one-cocycle on K̃, since

    w(σa)+w(a)−ν_X = 0

on every triangle. Simple connectedness of K̃ gives integer object values
q_X with w(a)=q_target(a)−q_source(a).

Choose homogeneous representatives of the irreducibles. They generate all
radical morphisms: successive expansion modulo higher radical powers
terminates, by the uniform nilpotence already inherited from the original
finite mesh category. Every path of these representatives from X to Y has
weight q_Y−q_X. Thus every nonzero Hom from X to Y is concentrated in that
weight.

For a ray r:x→y of L, the corresponding map of regular projectives is
P_y→P_x and has degree h(r). The preceding equality gives

    h(r)=q_(P_x)−q_(P_y).

Setting b_x=−q_(P_x) makes h(r)=b_y−b_x, as claimed.

Finally, if the free group H_1(L;Z) were nonzero, it would have a nonzero
homomorphism to Z. This extends to C_1(L) while vanishing on triangle
boundaries: the quotient of C_1 by its cycle subgroup is a subgroup of
the free group C_0 and is free. The extension is an additive degree function
whose value on some one-cycle is nonzero. An object coboundary has value
zero on every one-cycle, a contradiction. ∎

### Exact saving and remaining dependencies

This replaces the existing finite cyclic-cover contradiction in the lemma
`first-homology-zero`. There is no need to construct L′, classify its
indecomposables by shifts, prove that all shifts are distinct, identify a
cover of Auslander–Reiten quivers, or extend that cover to K̃. The polynomial
pth-root correction for a general local endomorphism ring also disappears:
the relevant indecomposables are already bricks.

The initial walk cover, evaluation equivalence, thin-category homology and
free-deck-group descent remain. In particular, this is not a proof that all
covering techniques can be removed. It is a shorter proof of the one global
step that previously introduced a second cover.

The common grading lemma also proves the later lift of ray weights to mesh
weights, by its compatible-g version. Hence the replacement consolidates
two gradability arguments rather than adding a new theory.

## 3. Completeness of lifted modules by elementary homological algebra

The integral section already uses the following criterion. It can also
replace the second realization-theorem application in the positive
deformation argument.

**Lemma.** Let B be a finite-dimensional algebra over a field and let G be
a finite generator-cogenerator. If End_B(G), with the convention giving
Hom_B(G,−) its right action by precomposition, has global dimension at most
two, then mod B=add G.

**Proof.** An injective copresentation 0→X→I⁰→I¹ gives

    0→Hom(G,X)→Hom(G,I⁰)→Hom(G,I¹).

The last two terms are projective End_B(G)-modules because the injectives
belong to add G. Thus Hom(G,X) is a second syzygy and is projective. It is
isomorphic to Hom(G,Y) for some Y∈add G. The functor Hom(G,−) is fully
faithful because B∈add G: its component on the regular module determines
a B-linear map X→Y, and naturality on maps from the regular module to G
determines all the other components. Therefore X≅Y. ∎

Now let B be a positive filtered deformation of A_0. The existing
nonnegative Ext-vanishing argument lifts all normalized modules M_i and
their homogeneous maps. Let G be the sum of these lifts. At projective
labels take the actual regular projectives; at injective labels take the
appropriately shifted duals of the left regular projectives. Their associated
gradings are the corresponding normalized modules, so uniqueness of lifting
identifies them with the constructed lifts. Thus G is a generator-cogenerator.

The endomorphism algebra Λ=End_B(G) has associated grading the corresponding
endomorphism algebra of the graded module generator. That graded algebra
has global dimension at most two, by the almost split and boundary
resolutions of its simple modules.

For completeness, this bound passes through a finite filtration. Lift a
graded projective presentation of a simple and choose lifts of generators
of its graded kernel. Surjectivity onto the actual kernel follows by
successively removing its least-degree term. Repeat once. The second graded
kernel is projective; a lift of its homogeneous projective basis gives an
isomorphism onto the actual second kernel, because its associated graded
map is an isomorphism and the filtrations are finite. This constructs a
projective resolution of length at most two for each simple of Λ. Hence
gl.dim Λ≤2, and the lemma proves mod B=add G.

This proves the density conclusion of the positive-module-lifting
proposition in
positive-deformations.tex
using the already constructed modules. It bypasses the detour through
recognition of their category as a strict τ-category and a second application
of Iyama realization. Initial graded reconstruction still uses the accepted
Iyama inputs. The separate theorem that arbitrary higher mesh presentations
are flat may be retained for its other uses; this density proof no longer
depends on it.

## Canonical implications

The compatible-grading lemma is an independently reusable proved/agent
result. The direct first-homology proof and the generator-cogenerator density
proof replace arguments for conclusions already proved in the thread; they
do not enlarge those conclusions or change their evidence status.

Together with the earlier local homogeneous-projection lemma, they remove
both auxiliary cyclic-cover constructions currently used in different parts
of the paper. The universal mesh-walk cover remains. These replacements have
been checked by the authoring agent; no independent audit or manuscript
integration is claimed.
