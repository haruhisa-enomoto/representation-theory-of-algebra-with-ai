# Bricks as subobjects after a two-sided socle cut

Date: 2026-11-18T12:48:44+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically closed
field and use finite left modules. Fix a nonzero a∈eⱼ(rad A)eᵢ killed
on the left and right by rad A. Put I=ka and B=A/I. Assume B is
brick-finite. There is a finite list of module categories and an object
E in each of them which describe *all* finite A-bricks on which a acts
nontrivially. Each description uses subobjects of E⊗ₖV, where V is an
ordinary vector space. Every morphism between modules in the same
description is determined by one linear map on V. The dimension of V
is the rank of a on the original module.

In particular, a minimal brick-infinite algebra with brick-finite proper
quotients satisfies ordinary second brick Brauer–Thrall exactly when
one of these finitely many problems has infinitely many nonisomorphic
bricks at one fixed multiplicity dim V. It has an infinite semibrick
exactly when one problem has an infinite semibrick. The [construction
for one quadratic path in a three-layer algebra](../../asai-bicompact/notes/2026-11-18-114649-reconstructing-modules-from-one-quadratic-path.md)
identifies the relevant objects as subobjects of the two-extension in
the quotient heart. The proof below extends that construction to any
two-sided socle line, including cases with a nonscalar endomorphism
algebra of E, by using the projective at the tail. The [finite quotient
fibre theorem](../../asai-bicompact/notes/2026-11-18-114523-brick-ranks-detect-finite-quotient-fibres.md)
identifies the same two membership conditions in terms of torsion classes.

## The finite list

For an A-module M write N=M[a]=ker(a:M→M), Y=M/aM and V=eᵢ(M/N).
The right socle condition makes N an A-submodule, the left one gives
aM≅Sⱼ⊗V, and M/N≅Sᵢ⊗V. Both N and Y are B-modules. If M is a brick
and aM≠0, then Hom_B(Y,N)=0. Otherwise the composite M→Y→N→M is a
nonzero endomorphism with proper image. Take the torsion class t generated
by Y in mod B, and put f=t⊥. Then Y∈t and N∈f. The quotient of Y onto
Sᵢ⊗V and the inclusion of Sⱼ⊗V into N give Sᵢ∈t and Sⱼ∈f. This also
shows that a diagonal such a acts by zero on every finite brick.

There are only finitely many torsion pairs in mod B, all functorially
finite, by the brick criterion for τ-tilting finiteness. Fix one with
Sᵢ∈t and Sⱼ∈f. In Dᵇ(mod B) its tilted heart H=f*t[−1] is a finite
module category. This convention places ordinary cohomology in degrees
zero and one. The [functorially finite heart theorem and conventions](2026-11-11-054912-tilting-natural-boundary-representations.md)
give the finite projective generator. No derived equivalence with its
realization is required here.

Let P=Aeᵢ, L=(rad A)eᵢ, and P̄=Beᵢ. The modules L and P̄ are B-modules:
a(rad A)=0. Define the fixed complex

    E = ( L → P̄ ),     in degrees 0 and 1.

Its map is inclusion into P followed by reduction modulo I. Its
cohomology is Sⱼ in degree zero and Sᵢ in degree one, with the
identification of the first simple specified by a. Thus E belongs to H.
Call a subobject K⊆E⊗V admissible if K≅Y[−1] for Y∈t and
(E⊗V)/K≅N for N∈f. A morphism of two such configurations is exactly
a k-linear map g:V→V′ satisfying

    (1_E⊗g) K ⊆ K′.                                                 (1)

The full subcategory of mod A defined by M/aM∈t and M[a]∈f is equivalent
to these finite configurations. In particular the scalar stabilizer
in Endₖ(V) is the endomorphism algebra of the associated A-module.

## Constructing the equivalence

For an M on that list, lift a basis of V to eᵢM. The resulting map
P⊗V→M restricts to a B-map h:L⊗V→N. Then M is the pushout of
L⊗V→P⊗V along h. Changing the lifts adds to h the restriction of
a map P̄⊗V→N. Because P̄ is B-projective, the triangle
P̄[−1]→E→L→P̄ gives

    Hom_H(E⊗V,N) =
      Hom_B(L⊗V,N) / res Hom_B(P̄⊗V,N).                             (2)

The heart map π:E⊗V→N given by h is epic with kernel Y[−1].
Indeed it is represented by the first component of a chain map
from E⊗V to the two-term complex N→Y. The other component P̄⊗V→Y
is induced by the lifts. The chain map identifies both ordinary
cohomology modules: the kernel is aM and the cokernel is M/N.
Thus it is a quasi-isomorphism. The triangle Y[−1]→(N→Y)→N→Y
is the asserted short exact sequence in H.

Conversely, represent the quotient π:E⊗V→N of an admissible
configuration by h in (2) and form its pushout over A. In ordinary
cohomology the triangle K→E⊗V→N→K[1] makes the restriction of h to
ka⊗V injective, since H⁰(K)=0. Hence the pushout has M[a]=N and
rank(a)=dim V. The two-term computation just given, which uses only
this injectivity, identifies K with (M/aM)[−1]. The module satisfies
both defining conditions. Its ordinary composition class is

    [M] = [N]+(dim V)[Sᵢ] = [Y]+(dim V)[Sⱼ].                        (3)

Given g satisfying (1), the quotient in H supplies a unique B-map
v:N→N′. By (2), vh−h′(1_L⊗g) extends to some P̄⊗V→N′. Correct the
map on P⊗V by this extension to obtain a map of the two pushouts.
Conversely every A-map induces g and v satisfying that equation and
hence (1). A map inducing zero on V kills aM and lands in N′, so
factors through Y→N′. This last Hom is zero since Y∈t and N′∈f.
This proves full faithfulness, including uniqueness of the constructed
map, and also shows independence of all choices of lifts.

## Finite tests

For admissible K⊆E⊗V and K′⊆E⊗V′ write N′=(E⊗V′)/K′. In particular
the space of maps between the corresponding A-modules is the kernel of

    Homₖ(V,V′) → Hom_H(K,N′) = Ext¹_B(Y,N′),
    g ↦ ( K → E⊗V → E⊗V′ → N′ ).                                   (4)

For a counterexample to the all-wide criterion the map (4) must always
have a nonzero kernel when (3) gives the same nonzero class for the two
objects. The [equal-class criterion](2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md)
applies even when the configurations are not bricks. For ordinary BT II,
one of the finitely many pairs must realize infinitely many scalar
stabilizers up to GL(V) at a fixed dim V. In fact length_H N≤(dim V)length_H E,
and the ordinary dimension of N is bounded by this length times a constant:
take the maximum total ordinary cohomology dimension of the finitely many
heart simples and use the cohomology sequence of a heart filtration.
Conversely, at a fixed ordinary module dimension there are only finitely
many possible ranks of a and pairs (t,f). The A-bricks killed by a form
the finite brick list of B. These observations prove the two equivalences
in the introduction, with full faithfulness giving the semibrick assertion.

One sufficient test for a fixed-dimension family is available at an
individual admissible K with scalar stabilizer and r=dim V>0. If

    rank [ End_H(E⊗V) → Hom_H(K,N) ] > r²−1,                          (5)

where the map is restriction followed by the quotient, there are
infinitely many nonisomorphic A-bricks of one dimension vector. To
see this, work in a basic module model of the finite heart. The
automorphism group of E⊗V acts on its submodule Grassmannian and
preserves the isomorphism types of K and N, hence admissibility.
The stabilizer is the open set of units in the linear subalgebra
preserving K. Thus the left side of (5) equals the orbit dimension
in every characteristic. The condition of scalar stabilizer under
GL(V) is open on this orbit by the linear incidence equations (1).
It holds at K. On that nonempty open set every GL(V)-orbit has
dimension r²−1. Finitely many such orbits cannot cover it when (5)
holds. All resulting bricks have the class (3) with the same quotient N.

There is another test when End_H(E)=k, in which case (5) itself can
never hold. Write d:N→Y for the quotient map restricted to N. For two
configurations the A-morphisms now identify with the ordinary B-linear
commuting squares between d and d′. Indeed a commuting square gives a
chain map of the two complexes. Its derived map lies in
Hom_H(E⊗V,E⊗V′), whose elements are exactly 1_E⊗g in this case,
and it preserves the two subobjects. The maps on both terms can be
recovered from the derived map by the inclusion of the kernel in H
and the epimorphism onto the quotient there. Conversely an A-map
induces that commuting square. Thus the test uses the kernel of

    Hom_B(N,N′) ⊕ Hom_B(Y,Y′) → Hom_B(N,Y′),    (u,v) ↦ d′u−vd.

If in addition dim Ext²_B(Sᵢ,Sⱼ)=1, any such brick for which

    dim Hom_B(N,Y) > dim End_B(N) + dim End_B(Y) − 1                  (8)

gives infinitely many bricks of one ordinary dimension vector.
In fact d is of maximal rank at every vertex, since its kernel is
Sⱼ⊗V and its cokernel is Sᵢ⊗V with i≠j. The same ranks hold in
an open neighborhood in Hom_B(N,Y). In local frames the resulting
two-extension class is an r-by-r matrix over the one-dimensional
Ext² space. Its entries are regular locally: lift the fixed first
projective of a resolution of Sᵢ into Y, lift the images of the next
projective generators into N using the chosen invertible minors of
the vertex maps, and evaluate their relations in the frame of ker d.
These calculations give cocycles and passage to their cohomology is
linear. The class of E is nonzero, since a zero class would split E
as the sum of its two nonzero cohomology objects. At d the matrix is
therefore invertible and remains so on a nonempty open set. Changing
bases in the endpoint multiplicities identifies the corresponding
complex with E⊗V, by the ordinary truncation triangle. The terms N,Y
already satisfy the two heart conditions. Hence these complexes all
give modules in the stated category, with their isomorphism classes
the orbits of Aut_B(N)×Aut_B(Y) on the maps. The scalar commuting
square condition is open and holds at d. Each orbit there has dimension
dim End_B(N)+dim End_B(Y)−1, proving (8). On a brick-discrete algebra
equality must hold, since the orbit through d already has that dimension.

For the two-arrow Kronecker algebra, take I to be one arrow and B the
remaining one-arrow algebra. In t=add Sᵢ and f=t⊥, one has
E≅Sⱼ⊕Sᵢ[−1]: the deleted arrow is a direct summand of L. The other
arrow gives Hom_H(Sᵢ[−1],Sⱼ)=Ext¹_B(Sᵢ,Sⱼ)=k. At V=k the graphs
of scalar multiples of this map are admissible subobjects with quotient
Sⱼ. Two distinct graphs are incomparable, so (1) gives zero Hom.
Their modules have arrow values (1,λ), with the first arrow the one
in I. This verifies the construction on a fixed-dimension semibrick.

For (8) take the path algebra of the diamond i→x→j and i→y→j, and
cut by the path i→x→j. Its quotient B is representation-finite: it
is a string algebra on an undirected cycle with one consecutive path
forbidden. A reduced walk must proceed around the cycle in one direction.
Two full turns necessarily include the forbidden path or its inverse.
Consequently string lengths are bounded and there are no bands, so the
Butler–Ringel string and band classification gives finite type. The
minimal resolution of Sᵢ over B has Pⱼ in degree two for this one
relation and Pₓ⊕Pᵧ in degree one. Thus Ext²_B(Sᵢ,Sⱼ)=k and
Ext¹_B(Sᵢ,Sⱼ)=0. The class of E is nonzero: ka occurs in the radical
of L, so the extension 0→ka→L→rad P̄→0 does not split. Dimension
shifting along P̄ identifies it with the two-extension class. An
endomorphism of E induces two scalars on its cohomology, equal by
compatibility with this nonzero class. Their common kernel on the
endomorphism space factors through Hom(Sᵢ[−1],Sⱼ)=0, giving End(E)=k.

Take the thin diamond module with all four arrow maps the identity.
Here N has its three lines at x,y,j and Y at i,x,y, with their two
internal arrows identities in each case. Both endpoints have scalar
endomorphisms, Hom_B(Y,N)=0 and Hom_B(N,Y) has dimension two, with
free scalars at x and y. Thus (8) reads 2>1. The detected family can
be seen by putting λ≠0 on i→y and identities on the other arrows;
the three identities force any between-member morphism to be scalar,
and distinct parameters force that scalar to vanish.

## Endpoints and thin coefficient objects

Write J₀=Sⱼ⊆E. Ordinary truncation gives the short exact heart sequence
0→J₀→E→Sᵢ[−1]→0. In the category of *all* configurations, use the
object D₀=(k,J₀). Then K is admissible precisely when

    Hom(D₀,(V,K)) = 0 = Hom((V,K),D₀).                              (6)

Indeed the torsion pair inside H is (f,t[−1]). The torsion part of K
maps into J₀⊗V, the torsion part of E⊗V. A monomorphism in H between
these two ordinary f-modules is monic as a B-map, by ordinary cohomology.
Thus any nonzero torsion part of K contains J₀⊗v for some v≠0. This
gives precisely the first test. The torsion-free part of the quotient
is a quotient of Sᵢ⊗V[−1]; an epimorphism between such shifted
t-modules is an ordinary surjection after shifting. If nonzero, it
surjects onto Sᵢ[−1], giving exactly the second test. This is the
rank-one test from the quadratic-path construction in the general
socle setting.

Suppose E is thin in a basic algebra model of H, meaning each vertex
space has dimension at most one. On its support put x≤y when there
is a path of arrows acting nontrivially from x to y. A directed cycle
of such arrows is impossible by nilpotence of the radical. Let U be
the support of J₀, an upward closed subset, and D its complement, the
support of Sᵢ[−1]. Both induced subposets are nonempty and connected:
each of the two modules has endomorphism ring k, whereas disconnected
support under the nonzero arrows would split it. Configurations are
subspaces Wₓ of V increasing along this order. Condition (6) reads

    ⋂_{x∈U} Wₓ = 0,                  Σ_{x∈D} Wₓ = V.                 (7)

Two consequences of this explicit test concern brick-finiteness.

* If the thin support has at most five vertices, the admissible
  category has only finitely many indecomposables. By
  [Kleiner's theorem on subspace representations](https://www.mathnet.ru/eng/znsl2510),
  the only critical full subposet on at most five vertices is the
  four-element antichain. If there is no such antichain the entire
  subspace problem has finite representation type. Its direct
  decompositions preserve (7). If there is a four-element antichain,
  at most one other vertex is available to connect vertices of either
  D or U. The side without that other vertex must be a singleton by
  connectedness (with only four vertices connectedness of both sides
  already excludes the antichain). If D is a singleton its space is
  forced to equal V and all vertices above it also have space V.
  Delete the forced vertices. The remaining support is a subset of
  the connected U, which has at most four vertices and cannot itself
  be a four-element antichain. The remaining subspace problem has
  finite representation type. Restoring fixed copies of V preserves
  morphisms and direct sums, and (7) passes to direct summands. If U
  is a singleton set its space and those below it to zero and apply
  the dual argument.
* In any rank, four incomparable vertices, two in D and two in U,
  give an infinite semibrick of one ordinary dimension vector. Assign
  the four lines ke₁, ke₂, k(e₁+e₂), k(e₁+λe₂) in k² to the four
  vertices, with λ≠0,1; at every other vertex take the sum of the
  assigned lines below it. Distinct lines on the two D vertices span
  k² and the two on U intersect trivially. The first three labelled
  lines force any intervening map to be scalar, and the fourth forces
  it to vanish for distinct parameters. The subspace dimensions at
  every vertex are constant. Hence (3) gives one ordinary composition
  vector for the family.

In particular, when A has at most five simple classes, every socle
cut with infinitely many bricks needs some quotient heart in which E
has a vertex of multiplicity at least two. The support order test in
larger rank also retains the two endpoint conditions.

## Canonical implications

For a least all-wide counterexample and for a minimal brick-discrete
counterexample to ordinary BT II or Enomoto, any one nonzero
off-diagonal radical two-sided socle line gives the finite list above.
In a connected nonsemisimple minimal example such a line exists:
every nonzero ideal contains a simple bimodule, diagonal socle lines
kill every brick, and a brick-infinite proper quotient is excluded.
The remaining finite problem is to produce a kernel-free pair in (4)
with equal ordinary classes, or bounded-multiplicity brick orbits,
from brick-infinitude of an admissible subobject category. Allowing
all subobjects without the two heart conditions changes that problem.
