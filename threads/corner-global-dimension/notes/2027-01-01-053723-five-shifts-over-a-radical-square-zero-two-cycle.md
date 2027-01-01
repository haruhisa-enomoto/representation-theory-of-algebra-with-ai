# Five successive shifts over a radical-square-zero two-cycle

Date: 2027-01-01T05:37:23+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let S be a finite-dimensional self-injective algebra of finite
representation type over k. Suppose its stable Auslander algebra
C is also of finite representation type. Write L for the path
algebra of a directed two-cycle modulo paths of length two.
Put A=S⊗L. Let P be the sum of one copy of every indecomposable
S-module placed at each single vertex of the two-cycle, with
both arrows zero.

There is a generator G over A with

    ⊕_{i=−2}² Ω_Aⁱ P ∈ add G,         gl.dim End_A(G) ≤ 4.          (1)

All modules in the proof are finite right modules. The shifts
may use any projective resolutions and injective coresolutions
since A, being a tensor product of self-injective algebras, is
self-injective. Its self-injectivity follows for example by
tensoring the expressions of the two regular modules as
summands of sums of dual regular modules.

## Recording the two arrows and the two extensions

Write 𝒦 for the stable category of S, considered just as an
additive category with the automorphism σ=Ω_S⁻¹. It identifies
with proj C by restricted Yoneda. The algebra C is self-injective:
stable Auslander–Reiten duality for a self-injective algebra
identifies the duals of stable representables with stable
representables via the stable Serre functor Ω_Sν_S. Equivalently
one can resolve a finite functor by a presentation and use
triangles. Indeed every map X→Y in 𝒦 completes to a triangle.
Applying Hom(−,Z) shows the representables are injective
functors: if a map Hom(−,X)→Hom(−,Z) kills the kernel of
Hom(−,X)→Hom(−,Y), then X→Z kills the preceding triangle arrow,
so extends to Y. Such presentations cover all subfunctors of
representables. This gives the same assertion.

Use basic C, choosing one copy of each stable indecomposable
in the defining generator. Since σ permutes the classes of
these summands it acts, up to equivalence, by twisting modules
by an algebra automorphism of C: choose an isomorphism of the
image of the generator with the generator and transport
endomorphisms. We shall use these twists on projectives, and
also on arbitrary finite C-modules.

An A-module X consists of S-modules X₀,X₁ and maps
dᵢ:Xᵢ→X_{i+1} with d_{i+1}dᵢ=0, indices modulo two. Put

    Lᵢ(X)=im d_{i−1},      Uᵢ(X)=Xᵢ/Lᵢ(X).

There are two maps out of Uᵢ in the stable category, namely

    Uᵢ → L_{i+1},                    Uᵢ → σ Lᵢ.                       (2)

They are the epimorphism induced by dᵢ and the extension class
of Lᵢ→Xᵢ→Uᵢ respectively. This defines a functor R to a
category 𝒟 of diagrams of projective C-modules. Its underlying
quiver is the bipartitely oriented four-cycle Q with sources
uᵢ and sinks lᵢ. Along one matching we twist by σ, as indicated
in (2). One can equally well put the inverse twist on the source
side of those arrows. Denote the underlying diagram of vector
spaces by |−|, forgetting the C-actions.

The functor R is full and dense. Given (2), choose modules
representing the four objects and add projective summands to
the Uᵢ to realize the first maps by epimorphisms. Represent the
two extension classes by short exact sequences and use the first
maps for the two differentials. To lift a diagram morphism,
choose representatives of its four component maps. Adjust the
maps of Uᵢ by projective errors to make the squares on the
epimorphisms commute on the nose, by lifting the errors along
the target epimorphisms. This preserves the squares of extension
classes, since projective modules are injective as well.
Equality of the pushed and pulled extension classes supplies
the required maps between the middle terms.

Maps killed by R factor through add(A⊕P). Indeed if the induced
map on Lᵢ factors through an S-projective J, extend its first
factor to Xᵢ by injectivity, and lift the second from J along
the target map onto its image at i. This realizes that map
on Lᵢ by a composite through the projective two-term module
with identity from J in position i−1 to J in position i. It
induces zero on the other image module. Doing this twice and
subtracting leaves a map killing both image modules, hence
factoring through a module with both arrows zero.

## Short intervals on the four-cycle

A diagram-projective is a sum of summands of the usual projective
stars, with projective C coefficients transported by the twists.
These stars include isolated sinks. Maps from them are determined
by the maps at their generating vertices. They are the projectives
for vertexwise split epimorphisms.

For j=0,1,2 take the interval on the infinite alternating line
with j+1 sources and j sinks, starting and ending at sources.
Map the line to the four-cycle, with the first source at either
choice a and successive vertices proceeding around the cycle in
a fixed direction. At each position use a projective C-module T
transported from the first source by the twists along the
interval, so that each arrow along it is an identification.
Sum at repeated vertices and use zero for missing arrows.
Denote this diagram by I_{j,a}(T), and the ordinary interval
with coefficients k by I_{j,a}. We use one orientation of
traversal throughout. The choices of first source give the
two possible intervals of the given length, since reversal
changes only that choice and the transported coefficient.

We need three facts about the ordinary diagrams.

1. No I_{i,a} maps nontrivially to a projective. There are no
   maps to I_{j,b} if i<j, and at i=j the Hom spaces are just
   the scalars between identical intervals.
2. For representations of Q, a right approximation by the
   projectives and these six intervals has kernel in their
   additive closure.
3. For X∈𝒟 there is a natural vector-space identification
   Hom_𝒟(I_{j,a}(C),X)=Hom_Q(I_{j,a},|X|).

For the third assertion evaluate the maps at 1 in each transported
copy of the regular module. The identity arrows of the interval
make exactly the same linear equations over k since a twist
preserves 1. For the first two assertions, push down to the
Kronecker quiver using the alternating arrow colors as in
[the four-cycle calculation](2027-01-01-052723-two-cubic-variables-and-one-square-zero-variable.md#enlarging-finite-lists-over-b₃⊗b₃).
The intervals become the projection blocks of indices 0,1,2
and projectives stay projective. The Hom statements follow,
including the identical-interval condition since a nonzero
endomorphism downstairs is a scalar and its identity lifts
only at the same placement. Pullbacks of the three projection
blocks are the sums of their two placements. Thus the pushdown
of the approximation is proper for these blocks and projectives
by adjunction. By Kronecker normal form, every other
indecomposable receives no maps from the three projection
blocks, so has a right approximation with projective kernel
using just its projective cover. This proves the kernel claim
downstairs for all approximations by splitting off redundancy.
Pullback and the summand property of pullback after pushdown
give the claim upstairs.

## Including all coefficients

Fix one of the six intervals, and temporarily write I(T).
Its natural projective presentation has the form

    0 → P₁(T) → P₀(T) → I(T) → 0,

where P₀ takes the projective stars on the source occurrences
and P₁ takes the sink kernels, with twists transported from T.
This is split at the vertices. Write
F_I(X)=Hom_𝒟(I(C),X) with the right C-action by precomposition.
It is the kernel of the map d_X:B₀(X)→B₁(X) where
Bᵢ(X)=Hom_𝒟(Pᵢ(C),X). Both Bᵢ are projective-injective
C-modules being sums of transported vertex modules.

For any finite right C-module M take an injective copresentation

    0 → M → T → T′,

with map h:T→T′. These terms are projective too. Put Z_I(M)
equal to the pushout of P₁(T)→P₀(T) along P₁(h). Its terms
are projective since the original sequence is split at vertices.
For projective M take h:M→0, so Z_I(M)=I(M). Use additive
choices from indecomposables. By the finite representation type
of C there are only finitely many summands to include in these
Z_I(M).

For every X there is a natural surjection

    Hom_𝒟(Z_I(M),X) → Hom_C(M,F_I(X))                             (3)

whose kernel consists of maps through diagram-projectives.
Indeed a map on the left is a pair b:T→B₀(X), c:T′→B₁(X)
with d_X b=c h. Extend a map on M to b using injectivity of
B₀(X), then extend the resulting map on im h to c using
injectivity of B₁(X). This proves surjectivity. If b vanishes
on M then b=b′h for b′:T′→B₀(X). Subtract the pair induced
through P₀(T′) by b′. The remaining pair is (0,c′) with
c′h=0. It factors through P₁(B₁(X)), using the evaluation
morphism into X. Conversely F_I vanishes on projectives by
the Hom computation.

Under forgetting C, Z_I(M) is a sum of copies of the ordinary
interval I, with multiplicity dimₖ M, and ordinary projectives.
To see this, split h as a vector-space map into a zero map on
its kernel, an isomorphism on complements and a zero source
for its cokernel. Along the interval one uses the same splittings
on transported copies, since twists leave the underlying linear
maps unchanged. Taking the pushouts for these three parts gives
respectively the interval summands, projective stars and sinks.
In particular

    F_{I_{i,a}}(Z_{I_{j,b}}(M))=0   for i<j or for i=j and a≠b,
    F_I(Z_I(M)) ≅ M.

The last identification is C-linear: the map to I(T) induced
by the pushout gives an inclusion on F_I, since its kernel
is P₁(T′). The image is M inside T by the vector-space
description and restriction to the transported copies of M.
Under this identification (3) is application of F_I to maps.

## Two approximation steps

Let 𝒲 consist of all diagram-projectives and all Z_I(M), up to
sums and summands. For a right 𝒲 approximation of X in 𝒟
the maps at vertices split since the projective stars are
included. Its kernel is therefore in 𝒟. On forgetting C the
approximation is proper for the projectives and the six ordinary
intervals, by the third interval fact and the tests I(C).
Consequently its kernel, after forgetting C, belongs to the
additive closure of the ordinary projectives and those intervals.

More precisely we may use one map Z_I(F_I(X))→X giving the
identity for each interval and supplement by a diagram-projective
epimorphism. This is a right approximation by (3), since any
map on F_I from M to F_I(X) is also realized by a map to the
chosen Z_I(F_I(X)), and projective errors lift. Its kernel has
F_I zero for both j=0 intervals, by the displayed vanishings
and left exactness. At the next step the same construction
leaves a kernel Y with F_I zero for j=0 and j=1. Also |Y| is
in the specified ordinary additive closure.

We claim Y belongs to 𝒲. Map the two objects Z_I(F_I(Y)) for
j=2 to Y by the same choices, and add a diagram-projective
epimorphism. The resulting map is an isomorphism on all six
tests F_I. On forgetting C, the only possible nonprojective
summands of |Y| are the two intervals at j=2. The map is an
isomorphism between the sums of those nonprojective summands
since their endomorphism spaces are scalars, there are no
maps between the two and no maps from them to projectives.
The sequence therefore splits over the ordinary quiver and
its kernel there is projective.

Any diagram in 𝒟 projective after forgetting C is a
diagram-projective. Indeed the direct sum of the incoming
transported source modules embeds at each sink, hence splits
over C by injectivity of projectives. The complement at the
sink is projective too. Furthermore every diagram-projective
is injective for sequences split after forgetting C. To see
this, the right adjoint of forgetting C puts Homₖ(C,N_v)
at each vertex of an ordinary diagram N. For an arrow written
as b:X_u→σ X_v with twist by an automorphism α (the twisted
action is z⋅a=zα(a)), the corresponding coinduced arrow sends
f to the function c↦N_b f(α⁻¹(c)). This follows by evaluation
at 1, or by the formula for adjunction sending an ordinary map
l to x↦(c↦l(xc)). For an ordinary projective star the result
is the corresponding twisted star with coefficient the dual
regular C-module. These contain every diagram-projective up
to additive closure by self-injectivity. The adjunction gives
the asserted injectivity. Applying it to the kernel just found
splits the epimorphism in 𝒟, proving Y∈𝒲.

## Returning to A

Choose lifts to A of the finitely many generators of 𝒲 using
density of R, and include A and all five shifts in (1). We
verify that these shifts already map into 𝒲. Write T for a
module placed at vertex i, j for the other vertex and use an
S-projective resolution with initial terms J₁→J₀→T. Then

* R(T) is the single source at i.
* Ω_A⁻¹ T is represented by an epimorphism from an injective
  envelope to its cokernel, with source at j. It gives a single
  sink at i. A further cosyzygy gives a projective star: indeed
  write this epimorphism I₀→V and embed the resulting two-term
  module in the sum of the identity modules on I₀ and an
  injective envelope I₁ of V. On taking the quotient the spaces
  are I₁ in position j and I₀⊕(I₁/V) in position i. The arrow
  from i includes the I₀-part into I₁ by the composite I₀→V→I₁,
  and the other arrow projects I₁ onto I₁/V up to signs.
  Thus the only stable source is at j and both outgoing maps
  are isomorphisms on the respective nonzero summands.
* Ω_A T is the inclusion Ω_S T→J₀ from i to j. Its diagram
  is the interval with two sources meeting at one sink and
  both maps isomorphisms.
* Ω_A² T has spaces Ω_S² T⊕J₀ at i and J₁ at j. Its arrow
  from i includes Ω_S² T into J₁ and its arrow from j is
  ± the differential J₁→J₀ into the second summand at i.
  These follow by covering the preceding inclusion with the
  identity modules on J₁ and J₀. Hence in (2) the source at i
  has summands Ω_S² T and T, the source at j has Ω_S T, and
  the sinks at i,j have Ω_S T and Ω_S² T respectively. The
  four interval arrows identify the appropriate summands after
  the twists, giving the interval at index two. Signs can be
  absorbed along the interval before summing at the vertices.

Call the resulting generator G. In taking a right add G
approximation we may realize the particular diagram approximation
constructed above. Indeed lift its source and map by fullness
and density, using summands if necessary. Every lift of an object
of 𝒲 belongs to add G, since a retraction in diagrams lifts to
one modulo maps through add(A⊕P), and adding those summands
corrects the retraction. To make the approximation proper over A
we detail the possible extra maps.

Supplement the lifted approximation by all necessary maps from

    add(A ⊕ P₀ ⊕ Ω_A⁻¹ P),

where P₀ consists of the pure S-projectives. This means taking
a right approximation by that finite additive class. In particular
the resulting map onto X is an epimorphism. The extra diagrams
are zero or isolated sinks. Hence the preceding diagram argument
applies unchanged: at either of its two steps, the extra maps do
not change the maps on any F_I.

Every map to X from a pure S-module T at i lifts. First lift
its diagram through the original diagram approximation and
realize that lift by fullness. Subtracting leaves a map
f:T→ker dᵢ with composite into Uᵢ stably zero. Factor this
composite through an S-projective J, as T→J→Uᵢ. Lift J→Uᵢ
to g:J→Xᵢ. Then the part of f induced by g factors through
the two-term module

    J → im(dᵢ g),

mapping to X by g and the inclusion. Indeed the given map
T→J has image in the kernel of this displayed epimorphism.
The remainder of f has image in Lᵢ. It factors likewise
through the two-term module J′→Lᵢ ending at i, for an
S-projective cover J′ of Lᵢ, by lifting J′ to X_{i−1}.
Both two-term modules are in the supplementary class, since
an epimorphism out of a projective splits into a projective
cover and a zero map on the excess projective summand.
A projective cover J′→V placed on an arrow is a cosyzygy
over A of its kernel placed at the ending vertex, up to
projectives: take the identity module on J′. Thus f lifts.

Every map from add G now lifts as well: lift its diagram first,
then use that maps killed by R factor through add(A⊕P). This
proves properness.

Finally, let K be the actual kernel of the resulting map W→X.
The maps ker dᵢ(W)→ker dᵢ(X) split over S by the pure tests.
Thus the induced image sequences

    0 → Lᵢ(K) → Lᵢ(W) → Lᵢ(X) → 0

are exact by the snake lemma. They split over S by the same
two-term test J′→Lᵢ(X) used above, which maps to X and lifts
to W. The induced Uᵢ sequences are then exact too. They split
over S since they split stably by the diagram approximation:
a projective error in a stable section lifts along the actual
epimorphism. Consequently R(K) is exactly the diagram kernel,
by functoriality of (2) and split exactness at every vertex.

After two such proper steps the resulting kernel therefore
has diagram in 𝒲 and belongs to add G. This proves (1) by
the proper resolution criterion for a generator-cogenerator.
