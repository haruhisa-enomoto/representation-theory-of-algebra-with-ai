# Brick families from square-zero compositions between corner summands

Date: 2026-11-18T17:32:38+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let i be loopless, e=1−eᵢ and B=eAe for a finite-dimensional basic
algebra over an algebraically closed field. Let F be the coinduction
quotient at i. For a finite list of distinct indecomposable B-modules
Vⱼ put H=End_B(⊕Vⱼ) and J=rad H. Suppose J²=0. Thus any two
composable radical maps among the selected modules have zero composite.
Individual Hom spaces may be large; there is no bound on the number
or lengths of the modules. The statements about subspaces and
ordinary brick families also apply with F a single radical layer
of the coinduction quotient at a looped deletion.

**Theorem.** If infinitely many A-bricks restrict at i to sums from
such a fixed list consisting entirely of nonbricks, A has an infinite
semibrick of one ordinary dimension vector. If some list members are
bricks, the same conclusion holds whenever a fixed infinite subfamily
has the source and sink conditions below on its occurring types.
The quiver used for the test is computed from the actual corner maps.

## Complements to the radical image

Work on a fixed occurring support and choose the cogenerated
orientation, dualizing the generated one. Except for single
intermediate extensions of corner bricks, F is faithful on all
Hom spaces among the occurring modules. Indeed an element of the
corner endomorphism ring acting by zero preserves the chosen
subspace and the nonzero full coefficient detects scalars.

Write Gⱼ=F(Vⱼ) and set Zⱼ to be the sum of the images in Gⱼ of all
radical maps on the support, with Tⱼ=Gⱼ/Zⱼ. Since J²=0, the block
Jₖⱼ of radical maps Vⱼ→Vₖ is identified faithfully with a space
Lₖⱼ⊆Homₖ(Tⱼ,Zₖ). Write tⱼ=dim Tⱼ and sⱼ=dim Zⱼ. Define Q with
one vertex per type and with

    aₖⱼ = tⱼ sₖ − dim Lₖⱼ

arrows from j to k, including loops when j=k. For multiplicity
spaces Eⱼ put T=⊕Tⱼ⊗Eⱼ, Z=⊕Zⱼ⊗Eⱼ and M=⊕Vⱼ⊗Eⱼ. Using splittings
Gⱼ=Tⱼ⊕Zⱼ, the subspaces U⊆F(M) complementary to Z are the graphs
of arbitrary linear maps β:T→Z.

The full category of these complementary lifts, over all
multiplicities, is equivalent to the category of finite-dimensional
representations of Q. For a map between two graphs the semisimple
entries are gⱼ:Eⱼ→E'ⱼ, acting simultaneously on T and Z. The radical
entries must give the difference

    β' (⊕1⊗gⱼ) − (⊕1⊗gⱼ) β.

They exist precisely when each block of this difference vanishes
in Hom(Tⱼ,Zₖ)/Lₖⱼ tensor Hom(Eⱼ,E'ₖ), and then are unique. Choosing
bases of the quotient spaces gives exactly the Q-morphism equations.
Representatives of the chosen arrow basis yield all Q-representations
as graphs, with only the diagonal entries on morphisms between these
representatives. This embedding into mod A is exact. On the corner
part and intermediate extensions it is tensoring fixed modules by
the Eⱼ; the remaining quotient is the graph, identified naturally
with T on these morphisms. Each of these pieces is exact on a
vertexwise exact sequence, giving exactness of the full sequence.
In particular the lifts X(Vⱼ,Tⱼ) form a semibrick, even when the
Vⱼ have nonzero Hom in both directions.

A non-Dynkin underlying multigraph of Q already supplies an infinite
fixed-vector A-semibrick. A loop, a pair of parallel edges in either
orientation, or a longer undirected circuit gives the scalar family
with one-dimensional spaces on the circuit, all circuit maps equal
to one except for one parameter λ≠0, and all other maps zero.
A map on this family is determined by a common scalar on the
spanning path, and distinct parameters force that scalar to vanish.
In the remaining case of a non-Dynkin tree use a stable fixed-vector
family for its acyclic path algebra. [Pfeifer, path algebra example,
versioned source lines 699–705](https://arxiv.org/abs/2308.09576v1).
The graph embedding fixes the corner multiplicities and the added
dimension dim T, giving a fixed A-vector.

If the indicated simple lifts are stable at a common A-weight with
independent ordinary classes on the selected subgraph, this family
can be chosen stable for one A-weight. On an acyclic quiver all
objects are filtered by its vertex simples. Exactness and full
faithfulness identify subobjects of an image that are in the
common semistable category: lift a simple subobject with one of the
listed labels, divide by it and induct in this length category.
Extend a stabilizing quiver weight from the independent classes and
add a large multiple of the common weight to control all other
submodule vectors. [The subobject and weight argument](2026-11-18-162625-hereditary-quivers-on-orthogonal-bricks-and-their-yoneda-obstructions.md#ordinary-families-and-a-common-ambient-weight).
On a circuit set the variable edge to zero first. The resulting
object is filtered by the indicated simples. On its spanning path
the vertex weight outdegree minus indegree makes every nonzero
proper subobject strictly negative, since its support receives
an edge from the complement and sends none back. For a loop the
specialization is a single stable brick. Thus the specialization
in every case is stable after the weight extension. Stability is
open in this algebraic family, giving the same weight for an
infinite set of distinct nonzero parameters.

## When every brick must be a complement

Suppose a source k of Q has sₖ>0 and a sink j has tⱼ>0, and take
all multiplicities on this support positive. All radical blocks
into k fill Hom(Tₗ,Zₖ), since their codimensions are zero. If
the projection of U onto T is not surjective, some nonzero
linear map T→Zₖ⊗Eₖ kills its image. This is available as a
radical endomorphism, contradicting brickness. All blocks out
of j likewise fill Hom(Tⱼ,Zₗ). If U meets Z nontrivially there
is a nonzero rank-one map from Tⱼ⊗Eⱼ into that intersection.
It is again an available radical endomorphism preserving U.
Thus every brick U is complementary to Z, and the equivalence
above accounts for all of them.

For nonbrick Vⱼ, its nonscalar endomorphism algebra has nonzero
radical. Faithfulness on that diagonal block forces both tⱼ and
sⱼ positive, since it acts from Tⱼ to Zⱼ. If Q is Dynkin, it is
acyclic with a source and a sink, and has only finitely many
indecomposable representations. Hence on this support all brick
lifts are finite. Otherwise Q itself gave the fixed-vector
family. There are finitely many supports and two orientations,
which proves the theorem. This source and sink argument includes
unbalanced tⱼ,sⱼ and nonorthogonal types.

## Necessary size and incidence conditions for the mixed case

Define t=Σtⱼ nⱼ, s=Σsⱼ nⱼ, nⱼ=dim Eⱼ, v=dim U, and
q_Q(n)=Σnⱼ²−Σaₖⱼ nⱼ nₖ. For any brick, its corner endomorphisms
map to Homₖ(U,F(M)/U) with scalar kernel. Using
dim End_B(M)=Σnⱼ²+ts−Σaₖⱼ nⱼnₖ gives

    1 ≥ q_Q(n)+(v−t)(v−s).                                        (1)

In an ordinary BT II counterexample Q must be Dynkin from the
complement construction. Its positive form gives q_Q(n)≥c Σnⱼ²
on this fixed support. Thus unbounded brick multiplicities require
|t−s| proportional to the Euclidean multiplicity norm, by minimizing
the last product over v. In particular equality of the two total
dimensions bounds all brick sizes even if both kinds of endpoints
are present.

More precisely if w=t−v>0 then for every k with sₖ>0,

    sₖ w ≤ Σⱼ aₖⱼ nⱼ.                                               (2)

Indeed let L be the projection of U in T. Any map T/L→Zₖ⊗Eₖ
belonging to the available radical blocks would be a radical map
killing U. The vector space of all these maps injects into the
quotient by the available blocks, of dimension nₖΣⱼaₖⱼ nⱼ.
Its dimension is at least w sₖ nₖ. Dually, if v−t>0 then for
every j with tⱼ>0,

    tⱼ(v−t) ≤ Σₖ aₖⱼ nₖ,

since U∩Z has dimension at least v−t and the maps into it from
Tⱼ⊗Eⱼ must inject into the quotient by the outgoing blocks.
In a brick-discrete algebra a selected type with sⱼ=0 or tⱼ=0
has scalar endomorphisms and its nonzero coefficient is one line:
faithfulness gives the first assertion and distinct coefficient
lines would otherwise give a fixed-vector semibrick. Thus a
noncomplementary brick on a Dynkin support requires ordinary
corner bricks at all sources or at all sinks where the corresponding
full-block argument would have forced a complement.

## A projective-injective corner summand makes the list finite

Suppose A is minimal brick-infinite, so that every proper quotient
is brick-finite. If B has even one nonzero indecomposable
projective-injective Q, there are only finitely many indecomposable
B-types occurring as the entire restriction of an A-brick. Indeed
write Q=Beₐ and choose 0≠c in its simple socle. If cX≠0 then
Q embeds into eX by evaluating at a vector in eₐX on which c acts
nontrivially. The kernel must be zero since any nonzero kernel
would contain the socle, and the embedding splits by injectivity.
When eX is indecomposable this gives eX≅Q. All other bricks of
this kind factor through the fixed brick-finite quotient A/AcA.
[Projective-injective summands under restriction](2026-11-18-172207-projectives-and-injectives-in-a-brick-restriction-at-a-loopless-vertex.md#minimal-brick-infinite-algebras-and-selfinjective-corners).

Consequently the finite-list assumption in the nonbrick theorem
may be dropped for such A,B. It suffices that infinitely many
brick restrictions have only nonbrick summand types and the radical
on their basic sum has square zero. For each occurring type V the
graph over T_V constructed above is itself an A-brick: any radical
endomorphism preserving the complement kills it and also kills the
radical image, hence vanishes by faithfulness. Thus V belongs to the
finite list just proved, even when B is representation-infinite.
The same finite-list argument applies when all occurring types have
commutative endomorphism algebras. For a faithful action of a local
commutative H on F(V), every complement of (rad H)F(V) generates
F(V) over H. A radical endomorphism preserving the complement kills
it, then kills all of F(V) by commutativity. This gives a brick lift
of each individual type. The zero full coefficient already requires
a single corner brick. In particular the [mixed two-type theorem](2026-11-18-172959-eliminating-a-corner-brick-and-its-maps-to-and-from-the-other-summands.md)
also applies here without prescribing a finite list in advance.
