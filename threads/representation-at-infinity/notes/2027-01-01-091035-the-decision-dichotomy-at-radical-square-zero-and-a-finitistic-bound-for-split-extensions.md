# The decision dichotomy at radical square zero and a finitistic bound for split extensions

Date: 2027-01-01T09:10:35+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let A=kQ/(all paths of length two), for any finite quiver Q
with n vertices. In the separated quiver Qˢ there are vertices
i⁺,i⁻ for each i and arrows i⁺→j⁻ for every i→j of Q.

* If all components of Qˢ are Dynkin or Euclidean, then
  for **every** finite nonzero A-module G,

      findim End_A(G) ≤ (n+1)(dimₖ G+2)+2.                         (1)

  This holds on both sides with the same bound.
* Otherwise the three tests in
  [the acyclic quiver dichotomy](2027-01-01-090908-a-decision-dichotomy-for-endomorphism-algebras-over-acyclic-quivers.md)
  are Σ⁰₁-complete. These are finiteness of gl.dim End_A(G)
  for an input generator-cogenerator G, and finiteness of
  pd_{add G} X for one fixed X with G varying or for one
  fixed G with X varying. One can take X absolutely
  indecomposable and include **all** the simples in G.
  For the first two tests the number of indecomposable
  summands of the basic G can be fixed.

Thus on the first side of the dichotomy the three tests
are decidable by (1). On the second there is one fixed
generator-cogenerator with infinite relative finitistic
dimension, and finite relative dimensions at size ≤d
eventually exceeding every computable function of d.
The same field conventions and integral uniformity as in
the acyclic result apply. The hereditary exceptional and
brick assertions are not needed or claimed here.

## A bound for an ideal which is a sum of exterior tensor products

We use right modules and homological degrees. Let Λ be
finite-dimensional and suppose

    R=Λ ⋉ I,          I=⊕_{i=1}^r Lᵢ⊗ₖ Nᵢ,          I²=0,

with Lᵢ finite left and Nᵢ finite right Λ-modules. Discard
zero summands. If f=findim Λ<∞ then

    findim R ≤ (r+1)(f+1).                                        (2)

This argument uses the splitting R←Λ and the individual
bimodule decompositions. It does not assume projectivity
of either factor.

Let Z be a finite right R-module of finite projective
dimension with minimal projective resolution P. Write
Y=P⊗_R Λ, a bounded minimal projective complex over Λ,
and set

    W_{a i}=Hₐ(Y⊗_Λ Lᵢ).

The exact sequence I→R→Λ and restriction along Λ→R give
the triangle of Λ-complexes

    ⊕ᵢ (Y⊗_Λ Lᵢ) ⊗ₖ Nᵢ  →  Z|_Λ  →  Y  →  .

Indeed the first arrow is represented by multiplication
into P followed by the augmentation to Z. Split the
vector-space complexes in parentheses into homology and
contractible complexes. All homology summands of strictly
positive degree then map by **zero**, since the target is
a module in degree zero and the chosen representatives
are actual chain maps. Hence in the derived category

    Y ≅ C ⊕ ⊕_{a≥1,i} W_{a i} ⊗ₖ Nᵢ[a+1],                         (3)

where C is the two-term cone of
⊕ᵢ W_{0 i}⊗ₖ Nᵢ → Z|_Λ. The complex C and every Nᵢ
appearing on the right in positive shifts are perfect.
For example a direct summand of a bounded projective
complex has bounded minimal projective resolution, as
seen by tensoring with the semisimple quotient. Each
appearing Nᵢ has projective dimension at most f, and C
has a projective resolution ending in degree ≤f+1.
For the last assertion, use a minimal projective
resolution of C in nonnegative degrees. It is exact
in degrees above one. From degree one onwards its
terms resolve the cokernel of the map from degree two
to degree one, a module of finite projective dimension.

Applying derived tensor with Lⱼ in (3) therefore gives

    W_{b j} ≅ H_b(C⊗ᴸ_Λ Lⱼ)
          ⊕ ⊕_{a≥1,i} W_{a i} ⊗ₖ Tor^Λ_{b−a−1}(Nᵢ,Lⱼ),              (4)

where negative Tor degrees are zero. Mark i when W_{a i}
is nonzero for some a≥1. From each marked i draw an arrow
to j for every nonzero Tor degree t in (4), of weight
t+1≤f+1. Its target is marked, and each arrow propagates
nonvanishing at every positive input degree, increasing
that degree by its weight. Thus no marked cycle exists,
by boundedness of Y. Conversely every nonzero positive
degree W comes by a path from some nonzero first term
in (4), as is seen by strictly decreasing the degree
until such a term occurs. That term starts in degree
at most f+1. A path has at most r−1 arrows, so all the
positive degrees a are at most r(f+1).

By (3) the minimal projective complex for Y now ends in
degree ≤(r+1)(f+1). Reduction from R to Λ preserves
minimality and nonzero projective terms, since I lies
in the radical. This proves (2).

## The bound for all G

Write G=S⊕U with S the sum of its simple summands and U
without simple summands, passing to basic representatives
if desired. Put E=End_A(G). For each module in add U the
radical and socle coincide, since a simple submodule
outside the radical splits off. Splitting the top over
the vertex algebra identifies such a module with a
diagram on Qˢ, the top at plus vertices and the radical
at minus vertices. Conversely this construction recovers
exactly the diagrams with no simple summands, by the
joint kernel test at sources and the sum-of-images test
at sinks. Write T for the diagram of U.

Let a correspond to S. Multiplication identifies

    Ea ⊗_{aEa} aE ≅ EaE,

since aEa is split semisimple and the maps factoring
through S are exactly the indicated components from
the top to the socle. Thus this ideal is projective
on both sides, and E'=E/EaE has projective dimension
at most one on both sides. It follows that

    findim E ≤ findim E' + 2.                                     (5)

For clarity let X have finite E-projective dimension.
Then Y=X⊗ᴸ_E E' is perfect with homology in degrees 0,1
and has projective resolution length ≤findim E'+1 by
the argument for C above. The triangle

    Xa⊗_{aEa} aE → X → Y →

as complexes over E proves (5), since every projective
E'-module has E-projective dimension at most one.
When G is semisimple (1) is immediate, and when S=0
use E'=E directly.

The choice of vertex splittings gives a split extension

    E' = Λ ⋉ ⊕_{i not in S} T_{i⁻} ⊗ₖ D T_{i⁺},
    Λ=End_{kQˢ}(T).

In fact a homomorphism preserving the radicals is a
diagram homomorphism on its diagonal blocks, with
arbitrary entries from the top to the radical at the
same original vertex. These extra entries multiply to
zero, and just the listed ones survive modulo [S].
Now (2), (5) and the acyclic bound findim Λ≤dim T+1
give (1). Duality and reversing Q give the other side.

## The wild case

Choose a wild component of Qˢ in the graph sense of
the acyclic dichotomy. Use its §4 construction of the
fully faithful exact functor F from mod B into its
diagram category. Take G to be the sum of

* all the simples of A,
* all the nonsimple indecomposable projectives and
  injectives of A without repetitions,
* the radical-square-zero module of the diagram F(B).

There is no simple summand to remove from F(B), since
all its summands have negative Euler value. In E'
the diagram labels for the nonsimple projectives are
the vertex projectives at nonisolated sources. The
ones for injectives are the vertex injectives at
nonisolated sinks. This follows directly by writing
the action matrices for a projective and dually an
injective. Thus on the chosen component E' has three
upper triangular blocks

    sink injectives,       B,       source projectives.

The outer blocks are semisimple, since no arrows join
vertices of the same sign. As in §5 of the acyclic result
there are no reverse maps. Other components give only
the two outer blocks and have finite global dimension.
For a single-edge component remove the duplicate
projective-injective.

Choose B from the 36-simple construction and use the
fixed exceptional diagram of §4 of the acyclic result
to define X by the same radical-square-zero construction.
It is absolutely indecomposable since its endomorphism
ring modulo the extra square-zero maps is k. In this
case gl.dim E is finite on halting by the triangular
bound and the projective ideal. Explicitly, simples
away from a have E-projective dimension at most
gl.dim E'+1, and the projective radicals at a are
supported away from a. Moreover Hom_A(G,X) modulo
maps through S is the diagram Hom module over E'.
Its kernel is a sum of projectives at a, and
inflation from E' preserves Ext groups since
Tor_{>0}^E(N,E')=0 on E'-modules N by the ideal
resolution. As in (7) of the fixed-module theorem,
the diagram Hom module has projective dimension
at least gl.dim B by restriction at the middle block,
using vanishing at the injectives. This proves both
reductions and the unbounded finite answers as there.

Finally take the fixed B giving undecidable projective
dimension in
[the realization theorem](2027-01-01-090551-relative-syzygies-over-one-fixed-algebra-realize-ordinary-syzygies-over-every-algebra.md).
Write F also for the Qˢ functor followed by assembling
the radical-square-zero module. It is exact and multiplies
dimension by at most a fixed constant. For b the label
of F(B) we have

    Hom_A(G,FZ) ≅ Z⊗_B bE.

Indeed the diagonal diagram maps have this property by
full faithfulness on F(B), vanishing from the injectives,
and evaluation at the source projectives. The extra
maps, including those from S, are sums of evaluations
at minus vertices. All these functors are exact, hence
commute with tensoring Z as seen on finite presentations.
In particular bE is projective on the left over B. The
map B→bEb is split by projection onto diagram maps,
with square-zero kernel for that projection. Minimal
resolutions tensor to minimal resolutions and no nonzero
projective term disappears since bE contains B on the
left. Thus the relative dimension of FZ is pd_B Z.
Absolute indecomposability for the test modules descends
from their diagrams as for X. This proves the last
assertions.
