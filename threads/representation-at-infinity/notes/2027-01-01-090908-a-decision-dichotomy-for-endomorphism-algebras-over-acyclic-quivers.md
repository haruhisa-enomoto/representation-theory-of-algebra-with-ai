# A decision dichotomy for endomorphism algebras over acyclic quivers

Date: 2027-01-01T09:09:08+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Fix a finite acyclic quiver Q. Use H=kQ with modules viewed
as representations in the direction of the arrows.

**Dynkin and Euclidean side.** If every component of the
underlying graph is Dynkin or Euclidean (extended Dynkin),
then for every finite nonzero H-module G, over any field,

    findim End_H(G) ≤ dimₖ G + 1.                                 (1)

Here findim is the supremum of finite projective dimensions
of finite right modules. The bound also holds on the left.
In particular all the following tests are decidable.

**Wild side.** If some component is neither Dynkin nor
Euclidean, each of the following tests is Σ⁰₁-complete.

* Given a generator-cogenerator G, is gl.dim End_H(G) finite?
* For **one fixed exceptional module X**, given a
  generator-cogenerator G, is pd_{add G} X finite?
* For **one fixed generator-cogenerator G**, given a module
  X, is pd_{add G} X finite? Even Hom-orthogonal bricks are
  enough as the hard sequence of inputs.

In the first two tests G can be basic with a fixed number of
summands. The finite answers to each dimension question have
no computable upper bound in terms of input size. In the third
test the maximum finite answer at dimension ≤d eventually
exceeds every computable function of d.

All decision statements use matrices over the prime field
with the question interpreted over an arbitrary fixed extension
field k. The first two reductions may even use the same
integral matrices in every characteristic. The relative
dimension uses proper right resolutions as in
[the fixed-module theorem](2027-01-01-090351-finite-relative-projective-dimension-of-one-fixed-module-is-undecidable.md).
In particular the existence of **one** generator-cogenerator
G of infinite relative finitistic dimension characterizes
the wild side among acyclic quivers. This concerns a single
choice of G. The supremum over varying choices can already
be infinite for the ordinary two-arrow Kronecker algebra
by [AUS-032](../../auslander-questions/notes/2026-09-07-111356-unbounded-relative-finitistic-dimension.md).

On the wild side we also obtain the full realization
[of relative syzygies and singularity categories](2027-01-01-090551-relative-syzygies-over-one-fixed-algebra-realize-ordinary-syzygies-over-every-algebra.md)
for every B, with the realizing functor fully faithful into
mod H. The computational inputs are those of the two linked
theorems. We give an elementary proof of the quiver facts
needed for the dichotomy, so no classification of families
over nonclosed fields is required.

## 1. Reflection and the graph

Write

    ⟨x,y⟩=Σᵢ xᵢyᵢ − Σ_{a:i→j} xᵢyⱼ,        q(x)=⟨x,x⟩.

For representations X,Y the Euler form is Hom dimension
minus first Ext dimension. Indeed a map is a tuple on vertices
satisfying the commutation equations, and the cokernel of
these same equations gives all first extensions by choosing
vertex splittings. Equivalently the projective presentation
using one copy of the appropriate vertex projective per
vertex basis vector and relations for all arrow images is
a length-one resolution, by the path basis. In particular
the algebra is hereditary.

At a source i, invert all its incident arrows and replace
the space at i by the cokernel of the outgoing map to
the direct sum of neighboring spaces, repeated according
to arrows. On objects with no summand the source simple,
the outgoing map is injective, since its kernel splits
off at the source. Dually at a sink take the kernel of
the incoming map. These two constructions are inverse
equivalences on the indicated subcategories by the exact
sequences at i. They preserve short exact sequences of
such objects by the kernel-cokernel lemma. They kill only
the specified simple among indecomposables. Dimensions change
by the reflection

    xᵢ ↦ Σⱼ aᵢⱼ xⱼ − xᵢ,

where aᵢⱼ counts undirected edges. The Euler form is
preserved between reflected objects, by substituting this
formula at the reversed arrows.

In a connected component, use a source order visiting
every vertex once, returning to the original orientation.
Let C be the product of these reflections in that order
of application. The reverse order uses sinks and gives
C⁻¹. Its fixed space is the radical of the symmetrized
Euler form, since each coordinate changes just once in
a round, so a fixed vector must be fixed at every step.

We recall why the only graphs needed are the following.
On Dynkin graphs q is positive definite. On Euclidean
graphs q is positive semidefinite with radical spanned
by a positive integral vector δ satisfying
2δᵢ=Σ aᵢⱼδⱼ. For a line use the sum of squared successive
differences with zeros appended at the ends for 2q. For
a tree with one trivalent vertex and arms of lengths
p−1,r−1,s−1, use the sum of squared differences on the
three arms from the central value c to an appended zero,
minus c². Its minimum at fixed c is
c²(1/p+1/r+1/s−1). Positive sign gives the remaining
finite types, and equality gives the three Euclidean E
types with integral δ after scaling the minimizing linear
interpolations. On a cycle, allowing the double edge, take
δ all ones. For the four-leaf star and the Euclidean D
trees (a path with two extra leaves at either end), take
twos on the core and ones on the leaves. In the presence
of such a δ one has

    2q(x) = Σ_{edges ij} δᵢ δⱼ (xᵢ/δᵢ−xⱼ/δⱼ)².

Every other connected graph contains either a pair joined
by at least three edges or a proper induced Euclidean
subgraph. Indeed otherwise a shortest cycle including a
double edge already decides the assertion. In a tree
first check degree at least four, then a shortest path
between two trivalent vertices. The remaining trivalent
case with ordered parameters p≤r≤s and negative sign
contains a proper subtree of type (2,3,6), (2,4,4) or
(3,3,3) according as p=2,r=3, or p=2,r≥4, or p≥3.

## 2. Counting the regular submodules needed in (1)

For the upper bound we may work over the algebraic closure.
Endomorphisms commute with extension of scalars, and every
finite projective dimension is preserved, by extension of
a resolution and nonvanishing of top Ext. Thus a uniform
upper bound there suffices.

In Dynkin type C has finite order, since it preserves a
positive definite form and the integral lattice. Every
indecomposable is killed after finitely many successive
source reflections. Otherwise summing its nonnegative
dimension vectors over a period would give a nonzero
fixed vector of C. These indecomposables are ordered by
their first killing step. At any step at most one is
killed up to isomorphism, its endomorphism ring is k,
and maps from it to later ones vanish. Indeed at the
step in question the source simple is injective, and
any nonzero map from it to another indecomposable would
split it off.

In Euclidean type use the defect ∂x=⟨δ,x⟩. It is invariant
under reflection with the changing orientation, and the
source and sink simples have respectively positive and
negative defect. On the quotient lattice by the primitive
δ the action of C has finite order h by positive definiteness.
Consequently

    Cʰ x = x + b(∂x)δ                                        (2)

for a scalar b. Indeed Cʰ−1 has image in the δ line and
commutes with C, and the space of fixed functionals is one
dimensional by the fixed space calculation. The coefficient
b is negative. A simple at a sink survives all source steps
by negative defect, so b cannot be positive by iteration.
If b=0, the sum of its dimensions over a period would be
fixed and of negative defect, impossible on the δ line.

It follows that the indecomposables of positive defect
are exactly the ones killed by successive source steps,
and those of negative defect are killed by successive sink
steps. For instance indefinite survival in the first case
would make some coordinate negative by (2). Each class
is directed in the corresponding order as above, with
the order reversed for the sink steps. Call the additive
category on the remaining indecomposables regular. There
are no maps from positive to regular or negative, nor
from regular to negative, by the same argument at the
killing step.

The regular objects form an extension-closed abelian
subcategory with ordinary kernels and cokernels. For a map
of regular objects the kernel has no positive-defect
summand and the cokernel has no negative-defect summand.
Their defects agree, hence both are regular. An extension
of regular objects also has no summands of either sign
by applying Hom from positive and into negative objects.
This is a length category by finite vector-space dimension.

We describe its simple objects just as far as needed.
A simple T in this category has q-value zero or one by
the Euler formula and algebraic closedness. At q=0 its
vector is proportional to δ. It has one-dimensional first
self-Ext and no first Ext to or from the other simples,
by the Euler formula on defect-zero vectors. At q=1 no
two different simples have the same vector, again by the
Euler formula. Source reflections through a round give
an equivalence on regular objects, hence permute their
simples. A simple with q=1 has finite orbit by (2) and
the uniqueness just proved. The sum of its orbit vectors
is fixed, hence proportional to δ. Pairing this sum on
either side with a simple gives zero. The Euler formula
therefore gives exactly one incoming and one outgoing
first Ext of dimension one within that orbit, and none
to other orbits.

Consequently the indecomposable regular objects are
uniserial **in the regular category**, unique given top
and length whenever they exist. Here are details.
For any such uniserial U of simple top T, and regular
simple S,

    Ext¹(S,U) → Ext¹(S,T)   is an isomorphism.

Prove this by induction on length, using the kernel U'
of U→T when the length is greater than one. The map
is onto by hereditariness. If Ext¹(S,U') is nonzero,
induction makes it one-dimensional and S must be the
unique predecessor of the top of U'. This is T by
the nonsplit extension U itself and induction. The
identity of T therefore hits a generator of Ext¹(S,U'),
proving injectivity.

Now take a simple quotient of an indecomposable, with
kernel a sum of uniserials by induction. All nonzero
components of its extension class require the same
simple top for those uniserials. Choose a longest
summand with nonzero component. All the others with
nonzero components are its quotients by induction.
The maps on first Ext induced by the quotient maps
are isomorphisms by the preceding calculation. Using
off-diagonal maps from that longest summand to the
others in an automorphism of the kernel, kill their
extension components. Indecomposability leaves just
one summand in the kernel. The nonsplit extension
is unique up to isomorphism for the required top and
length. It is uniserial because its pushout to the
top of the kernel is nonsplit, preventing any proper
subobject from surjecting onto the chosen simple quotient.
This finishes the induction.

For a regular module U, an indecomposable regular
subobject of any sum of copies of U embeds into one
indecomposable summand. Indeed one component is nonzero
on its simple socle, hence monic. There are thus at most
dimₖ U possible isomorphism types of such subobjects, by
adding the regular lengths of the indecomposable summands.

## 3. The finitistic bound

Let U be the regular part of G in a Euclidean component.
For Δ=End_H(U) the second syzygies are Hom_H(U,K) with
K a kernel between members of add U, by presenting
modules by representables. Such kernels are regular
subobjects as above. Thus each whole second syzygy
is a sum of modules from a list of at most dimₖ U
objects Hom_H(U,Kᵢ). Each nonzero such syzygy of finite
projective dimension realizes that projective dimension
on some member of the list. If pd Z=m≥2 then Ω² Z,
Ω³ Z,…,Ωᵐ Z are all nonzero whole second syzygies, with
projective dimensions m−2,m−3,…,0. This gives
findim Δ≤dimₖ U+1. The argument does not require
Hom_H(U,Kᵢ) to be indecomposable.

Any other diagonal blocks in End_H(G)
are directed by §2. A directed block with t distinct
indecomposable labels and scalar diagonal endomorphisms
has global dimension at most t−1 by resolving its
simples in order, with Morita reduction for multiplicities.
Combining two blocks in an upper triangular algebra costs
at most the sum of their little finitistic dimensions
plus one. Indeed on right modules a minimal projective
resolution restricts to a minimal resolution over the first
block, by the triangular radical formula. After one step
beyond the first bound only projectives supported at the
second block remain, giving a resolution over it. Use this
argument only on modules of finite projective dimension.
Adding the bounds gives (1). The same estimates apply to
left modules by reversing all orders or using duality and
the opposite quiver. Different components combine by
a maximum.

The finite bound gives the decision tests by resolving
through that degree, using (1) of the fixed-module theorem.
For global dimension on prime-field inputs one can for
instance test the diagonal as a bimodule. Over an algebraic
closure the simple bimodules have form Homₖ(S,T) on simples
and their Ext from the diagonal computes Ext(S,T) by the
bar resolution. Thus projective dimension of the diagonal
equals global dimension there. This equality also holds
over the prime field by separability of the semisimple
quotient and descent of projective dimension. All the
questions consequently admit finite linear tests in this
case and positive semidecision in general.

## 4. The wild component

First in the graph case of §1 find the full subquiver
on the pair with at least three arrows or on a Euclidean
subgraph and a neighboring vertex v. For the latter
change the orientation to make v a source by reflecting
at the sources preceding v in a topological ordering.
On the Euclidean subgraph alone find an exceptional
representation L of dimension at least three at a chosen
neighbor of v. Indeed the repeated source reflections on
a sink simple, returned to the subgraph orientation, give
dimensions unbounded at every vertex by (2), preserving
the scalar endomorphisms and q=1. These reflections and
the killing-step arguments work over any field.

This gives a full exact embedding from the m-arrow
Kronecker quiver, m≥3. In the pair case just take the
pair. In the other case put

    m=Σ_{a:v→j} dim Lⱼ.

Send a representation (U,W) with its m maps to U at v
and W⊗L on the Euclidean subgraph. Use the m maps as the
coordinates of the arrows out of v in fixed bases of Lⱼ.
It is fully faithful since End L=k, and preserves the Euler
form by q(L)=1. We will bring back the orientation by
the inverse sink reflections on this subquiver and then
extend by zero to Q. For the objects specified below none
of these inverse reflections kills a summand.

Use the matrix pair over B from the fixed-module theorem.
Write

    M=(V,V),        arrows 1,C₂,C₃,0,…,0.

In this paragraph M is over the m-arrow quiver. For every
right B-module Z the functor Z↦Z⊗_B M is fully faithful
and exact by the matrix-pair calculation. Every nonzero
indecomposable summand of an image has equal positive
dimensions at the two vertices, since the first arrow is
invertible. Its q-value is negative. This excludes all
simple, projective and injective summands throughout
the embedding and all the inverse reflections. Extension
by zero is fully faithful and exact and preserves q.
Denote the resulting functor into mod H by F. Its
composition with the underlying vector-space functor
is still exact. In particular F(B) is projective as
a left B-module, since F is naturally tensoring with
F(B) by applying it to finite presentations.

We also need a fixed exceptional test. On the m-arrow
quiver start with X₀=(k,0). Form Xⱼ₊₁ by reflecting at
the sink and interchanging the vertices to restore the
orientation. The dimensions are (dⱼ,dⱼ₋₁) where
d₋₁=0, d₀=1 and dⱼ₊₁=m dⱼ−dⱼ₋₁. These are exceptional
by reflection. Choose j so large that the vectors after
the embedding and throughout the inverse reflections
have total sizes larger than dim H. This is possible
and effective by the injective linear map on the two
dimension coordinates followed by fixed invertible
linear transformations, or just by search. Thus no
simple is killed and the final image X is exceptional
and is not injective.

For every j one has

    Hom(M,Xⱼ) ≅ (DB)^{tⱼ}       as right B-modules,   tⱼ>0.         (3)

Indeed apply j inverse steps simultaneously to both
arguments. Each inverse step on M forms the cokernel of
the map from its source into m copies of its sink and
interchanges vertices. The two spaces stay free nonzero
on the left over B, with at least one arrow a split
monomorphism of free cokernel. This holds initially,
and given such an arrow the next cokernel is the sum
of its free cokernel and m−1 copies of the old sink.
Any of those m−1 copies gives the required next arrow.
The final Hom into X₀ is the vector-space dual of the
remaining source. This proves (3). Full faithfulness
preserves (3) as Hom_H(F(B),X).

## 5. Consequences in the wild case

On this connected component take

    G=H ⊕ DH ⊕ F(B).

Here H denotes just its component algebra. In a hereditary
category maps from an injective to an indecomposable
noninjective vanish, since quotients of injectives are
injective. Dually there are no maps from nonprojective
indecomposables to projectives. No indecomposable
projective-injective exists on the wild component. In
fact for a vertex projective to coincide with a vertex
injective its support must be one directed path, with
no incident arrow extending outside that path. To see
this compare their dimensions at the starting vertex,
giving a unique path to the ending vertex. Every vertex
in the support is reachable from the start and reaches
the end, and either orientation of an extra incident
arrow contradicts this description of the common support.

Consequently E=End_H(G), ordered DH,F(B),H, is upper
triangular with middle block B and two hereditary outer
blocks. For prime-field B use the 36-simple algebras of
the fixed-module theorem. Then

    g ≤ pd_E Hom_H(G,X) ≤ gl.dim E ≤ g+4,       g=gl.dim B.        (4)

The lower bound uses (3) and pd_B DB=g there. Indeed the
Hom module vanishes at DH, so its resolution uses only
the two remaining blocks and restricts to a projective
resolution on the B block. The upper bound is the
triangular calculation, now on global dimensions. This
proves the first two tests. The basic summand count is
2n(H)+36 on this component by full faithfulness and
the absence of projective and injective summands of F(B).
The choices can be made over the integers simultaneously
on every field. Namely every reflected source map used
for a cokernel is injective in every fiber, and every
reflected sink map used for a kernel is surjective
in every fiber. Integral bases thus work by Smith form.
All choices of dimension vectors in §4 are independent
of the field.

For arbitrary B we have

    Hom_H(G,FZ) = Z ⊗_B Hom_H(G,F(B)).

The evaluation map is an isomorphism on the H label
by exactness, on DH by vanishing, and on F(B) by full
faithfulness. The second factor is projective on the
left and is the middle projective for E on the right.
As in [the realization proof](2027-01-01-090551-relative-syzygies-over-one-fixed-algebra-realize-ordinary-syzygies-over-every-algebra.md)
minimal resolutions lift, Ext is preserved by adjunction,
and maps between images factoring through other labels
vanish. This gives all the relative assertions of that
proof. For the singularity category the two outer blocks
can equally be removed. In the block at the right every
module has finite projective dimension. On the last two
blocks the induction comparison has perfect cone. For
a module over the first block, induce a finite projective
resolution over that block termwise. Its map to the
inflated module has cone supported in cohomology on the
last two blocks. Thus every module belongs to the
triangulated image, which is fully faithful by the stable
Hom and syzygy calculation of the realization proof.
Taking its fixed B with undecidable projective dimensions
proves the third test and the growth assertions.

On all other components add the projectives and injectives,
removing duplicates. Their endomorphism algebra has global
dimension at most three. Indeed projective covers of modules
without injective summands are proper by the directional
vanishing above, and their kernels are projective. Thus
these components do not affect the reductions or the
singularity realization. This proves the dichotomy.
