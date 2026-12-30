Date: 2026-09-09T10:25:25+09:00
Audit completed: 2026-09-09T10:22:43+09:00
Agent: Codex /root/ext_submodule_audit

# Independent audit of the separated-cycle extension detector

Audited proof: [2026-09-09-102525-simple-extension-detectors-from-separated-cycles.md](2026-09-09-102525-simple-extension-detectors-from-separated-cycles.md),
read as a frozen scratch candidate before durable promotion.
The argument was checked directly from the radical-square-zero presentation,
projective covers, and the previously checked block/subbimodule construction.
No graph or representation-type classification, computational result, or
canonical claim was used as evidence. No computation or canonical edit was
performed.

## Verdict and scope

The general descent lemma and its cycle corollary pass as stated, including
characteristic two. The lifted radical endomorphisms act trivially on Ext
with the claimed right-module orientation. The cycle construction remains
valid when both separated copies of an original vertex occur, and extra
arrows cause no obstruction. The exact endpoint lengths and inflated
family lengths are correct.

This is a sufficient detector criterion. It does not establish that an
arbitrary representation-infinite algebra has an appropriate separated
cycle or a suitable pair of endpoints. The closing comparison with a
previous barbell example is not a dependency of the proof and was not used
to certify any new classification statement.

## Reconstruction and the endomorphism algebra

Because B is split basic and J²=0, its Gabriel arrows can be chosen as a
basis of the primitive components of J. Right multiplication by an arrow
i→j acts from the vertex-i space to the vertex-j space. The reconstructed
module has spaces `Vi=Ti⊕Ri`; the specified arrows map T to R and kill R.
All products of two radical elements therefore act as zero, as required.

The assumption that the incoming images span every Ri gives exactly
`VJ=⊕Ri`. This is essential: it makes the designated R-part an intrinsic
submodule preserved by every endomorphism. Such an endomorphism induces
maps on the quotient T and on R, and their arrow commutation equations
are precisely those for an endomorphism of the separated representation X.
Conversely any such pair lifts by the block diagonal map for the fixed
splittings. Thus the map `End_B(V)→End(X)` is a surjective algebra map.

Its kernel consists of all vertexwise maps Ti→Ri, with zero restriction
to R. Any such map commutes with every arrow because both composites
with an arrow are zero. Products of two kernel maps vanish, so the kernel
N has N²=0. As End(X)=k, the endomorphism algebra is local and its radical
is exactly N. In particular V is indecomposable. End(X)=k, or alternatively
the assumed h≥2, ensures that V is nonzero.

This reasoning does not require an exact functor from separated-quiver
representations to B-modules. It uses only the explicitly reconstructed
object and its endomorphisms.

## Hom vanishing and the Ext dimension

For the right simple `U=S_s`, a map U→V is a vector in the vertex-s
part of the socle of V. This socle is the kernel of all outgoing radical
actions at that vertex. Since Rs=0, it is precisely the joint kernel of
`Ts→⊕_(a:s→j)Rj`. Assumed injectivity makes this kernel zero. If Ts=0,
the same conclusion is immediate. Thus the claimed one-sided Hom
vanishing is valid even when the original vertex s also appears as a
positive separated vertex.

Choose top lifts from each Tj. They define the surjection
`P=⊕j(ejB)^(dim Tj)→V`, because those lifts and their arrow images
generate V. It is an isomorphism on tops, so it is a projective cover
with kernel Ω contained in PJ. Since J²=0, both PJ and Ω are semisimple.
The restriction `PJ→VJ` is surjective. At vertex s its domain has
dimension `Σ_(a:j→s)dim Tj`, counting every Gabriel arrow separately;
its target has dimension Rs. Hence
`dim Ω_s=Σ_(a:j→s)dim Tj−dim Rs=h`.

Every map P→S_s kills PJ, since S_sJ=0, so it has zero restriction to Ω.
The Hom exact sequence of this projective cover consequently identifies
`Ext_B^1(V,S_s)` with `Hom_B(Ω,S_s)`. Because B is split basic and Ω is
semisimple, the latter space has dimension exactly dim Ω_s=h. This
uses the correct right-module orientation: a projective ejB contributes
to Ω_s through arrows j→s.

## The radical lift and pullback action

Take n∈N. It has image in VJ and kills VJ. If π:P→V is the chosen cover,
then nπ has image in VJ and vanishes on PJ. It therefore factors as a
B-linear map `top P→VJ`. Both top P and VJ are semisimple.

The surjection `PJ→VJ` is also a map of semisimple B-modules and hence
splits as a B-map. Lifting `top P→VJ` through this surjection and composing
with `P→top P` gives a B-linear map
`ñ:P→PJ⊂P` satisfying `π ñ=nπ`. This map vanishes on PJ, and therefore
on Ω. No lifting through an arbitrary nonsplit sequence has been assumed:
the relevant sequence lies wholly in the semisimple category.

The natural contravariant action of n on Ext is computed by restricting
this projective-cover lift to the syzygy and precomposing representatives
in `Hom_B(Ω,S_s)`. Since that restriction is zero, pullback by n is zero.
Thus `E rad End_B(V)=EN=0`. The other endpoint has End(S_s)=k, so its
radical is zero. The whole endpoint-bimodule radical of E vanishes, and
its whole top indeed has dimension h. The ordinary block construction
therefore gives the claimed Kronecker embedding.

## Removing a negative vertex from a simple cycle

A simple cycle of length 2r≥4 has r distinct positive and r distinct
negative separated vertices, with alternating signs. Removing one
negative vertex s− and its two chosen cycle edges leaves a connected
path on 2r−1 vertices. Its two endpoints are distinct positive vertices.
Since r≥2, the path contains at least three vertices, so each endpoint
has an incident retained edge.

The separated quiver has no paths of length two: every arrow goes from
a positive to a negative vertex. Thus assigning one-dimensional spaces
to the retained path vertices, identity maps to its chosen edges, and
zero to every other space and arrow defines a representation without
any additional relations to verify. An endomorphism is a scalar at each
nonzero separated vertex. Identity edges force adjacent scalars to be
equal, and connectivity forces a single scalar. Zero arrows add only
the equation 0=0. Therefore End(X)=k.

Every retained negative vertex has an incoming identity edge, so its
R-space is generated by incoming images. Every retained positive vertex
has an outgoing identity edge. In particular, if s+ is among the retained
positive vertices, its Ts is one-dimensional and its joint outgoing map
has a nonzero component, hence is injective. If s+ is not retained,
Ts=0. In either event Rs=0 because s− was removed. This checks the
Hom-vanishing hypothesis in the potentially troublesome case in which
the two separated copies of the same original vertex occur in the cycle.

The two distinct positive neighbors of the removed negative vertex
remain on the path. Their two cycle arrows into s− are still arrows of
the algebra, though their representation maps are zero because Rs=0.
Each contributes one to the incoming count h. Thus h≥2.

Extra graph edges do not interfere. Edges between retained vertices
assigned zero impose no additional scalar constraints on End(X). Edges
from or to a zero-dimensional separated space are necessarily zero.
Additional arrows into s− from retained positive vertices add further
summands to h; they cannot remove either of the two guaranteed summands.
Parallel arrows are counted independently, as required by the projective
radical calculation.

## Lengths, inflation, and the parallel-arrow boundary

The total dimension of V is one for each retained separated vertex,
hence 2r−1. If a positive and a negative retained vertex have the same
original name, they contribute two direct-sum factors at that original
vertex and still contribute two to this count. As B is split basic,
all its simples have dimension one, so this total dimension is exactly
the composition length. U has length one. The Kronecker objects used
for the Jordan families have dimension vector (q,q), yielding length
`q(1+2r−1)=2rq`. If h>2, use two of the arrows and put zero on the
remaining Kronecker arrows.

For a split basic finite-dimensional A, the quotient `B=A/J_A²` has
radical square zero and the same Gabriel arrows, with multiplicities.
Inflation is exact and fully faithful. It preserves these endpoint
dimensions and composition lengths, since the simple modules of B and A
are the same. It preserves their End algebras, Hom vanishing, and
indecomposability. Its natural map on Ext^1 is an injective endpoint
bimodule map, so the constructed E becomes a stable subbimodule of the
ambient Ext with unchanged own radical quotient. The previously checked
subbimodule criterion therefore gives the corrected detector over A.
The affine dependence of the block family is unchanged by restriction
along the quotient map. A statement about the whole ambient Ext top
would require more and is correctly omitted.

For parallel arrows j+→s− with j≠s, take V=S_j and U=S_s. Their Hom
vanishes, both endpoint End algebras are k, and the projective cover
gives `dim Ext_B^1(S_j,S_s)` equal to the number of arrows j→s. Thus
two such arrows give the claimed direct criterion, with length-2q
families. The same simple-simple Ext formula also holds over A by its
Gabriel quiver. When j=s, the proposed pair has nonzero Hom and fails
the stated hypotheses. This excluded parallel-loop case does not create
an exception for the simple-cycle construction of length at least four,
whose injectivity check was given above.

Every argument uses ordinary vector-space splitting of semisimple modules,
identity arrow maps, and nilpotent endomorphism ideals. None uses a
characteristic restriction or a division by 2.
