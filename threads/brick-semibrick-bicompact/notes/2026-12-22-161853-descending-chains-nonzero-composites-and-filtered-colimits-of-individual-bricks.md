# Descending chains, nonzero composites and filtered colimits of individual bricks

Date: 2026-12-22T16:18:53+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Take any finite-dimensional algebra A over a field k, any
full image-closed subcategory H of finite modules and
the [mutual Hom-perpendicular lattice L(H)](2026-12-22-160208-mutual-hom-perpendiculars-in-image-closed-subcategories.md).
In particular there is no requirement of extension closure.
A filtered colimit of bricks means one with an **individual
finite brick** at each stage. No monicity of transition maps
is required. Work up to isomorphism.

## A criterion over any A

The following conditions on H are equivalent.

1. L(H) has an infinite strictly descending chain.
2. H contains an infinite semibrick or an infinite chain of
   proper monomorphisms of bricks.
3. H contains an infinite semibrick or a sequence of
   nonisomorphisms between bricks whose initial composites
   are all nonzero.
4. H contains an infinite semibrick or there exists an
   infinite-dimensional filtered colimit of bricks in H.

The analogues for ascending chains use arrows from right to
left, proper epimorphisms and filtered colimits of the dual
bricks. In particular, **infinitely many brick types** in H
are equivalent to an infinite semibrick, an infinite chain
of proper monomorphisms of bricks, or an infinite chain of
proper epimorphisms in reverse order. The assertion with
composites describes the two T-nilpotence conditions on the
radical of the category of bricks.

More precisely, any infinite-dimensional filtered colimit M
in 4 has no nonzero finite-rank endomorphism. Put

    r={}^⊥M∩mod A.

Consider all bricks N in H satisfying

    0≠N∈r^⊥,        every proper quotient of N is in r.          (1)

These are the negative labels at r belonging to H. All embed
in M. No finite sublist is cofinal under embeddings. In
particular their dimensions are unbounded if H has no
infinite semibrick.

## Proof

For a filtered system of finite modules with colimit M,
the image in M of any one stage is isomorphic to the image
of a transition to a sufficiently late stage. Indeed the
kernel can be killed by one arrow using a finite basis.
In particular these images belong to H in the situation of
4. Their union is directed by inclusion.

For colimits of bricks, if M has a nonzero finite-rank
endomorphism with image R, write it as M↠R↪M. Lift R↪M
through a stage and hence along all subsequent arrows.
These lifts are monic. Arbitrarily far out one can realize
the whole quotient onto R already at a stage, by choosing
preimages of a basis. At a common later stage the composite

    B → M ↠ R ↪ B

is a nonzero endomorphism of the brick B, so B has exactly
the dimension of R. This bounds the dimension of every stage
image in M by that of R, proving M=R. Applying this to the
identity in finite dimension also shows that every nonzero
finite-dimensional colimit obtained this way is a brick, isomorphic to
cofinally many stages in the sense that every stage admits
an arrow to such a stage. Together these arguments do not
require image closure.

In the sequence in 3 the colimit is nonzero since the kernels
of the composites on the first term stabilize and remain
proper. If the colimit were finite, the maps to it would
be surjective on a tail. A lift of its identity would then
make these maps split on a tail, hence isomorphisms by the
brick property. This proves 3⇒4. The implication 2⇒3
is clear.

Take an infinite-dimensional M as in 4. In L(H) let

    T=H∩r,                      F=T^⊥∩H.

This is a mutual pair, since the stage images belong to F,
and every map from an object of H to M factors through one
such image. Its relative negative labels are exactly the N
in (1). Indeed if N is a negative label of the pair, it
has a nonzero map to M and every such map is monic, by
taking a stage image. Hence N∈r^⊥ and no proper quotient
has any nonzero map to M. Conversely a member of (1) in H
belongs to F and any nonzero map to F is monic. Otherwise
its image belongs to T by image closure. This also shows
that all members of (1) in H embed in M.

Each nonzero stage image in M surjects onto some relative
negative label by taking a shortest nonzero quotient in F
belonging to H. If finitely many negative labels were cofinal,
lift their embeddings in M simultaneously through a stage.
Choose a later stage B with image larger than all of them.
Its map onto a negative label followed by inclusion into a
member of the cofinal list and then into B gives a nonzero
endomorphism of rank smaller than dim B. This is impossible.

By the dual lower-set quotient of Claim 336, the absence of
a finite cofinal list forces the point (T,F) to be
noncocompact. Thus there is a strictly descending infinite
chain. Also an infinite semibrick gives such a chain by
joining the labels of successive tails. This proves 4⇒1.

For 1⇒2 we may assume there is no infinite semibrick in H.
In this case H has only finitely many bricks up to each
length bound. Indeed take a first length with infinitely
many and choose countably many distinct such bricks. Every
nonzero map between two different ones has shorter image,
in H. By taking images of nonzero nonunits until impossible
we get a shorter brick in H which is both an epimorphic
image of the source and a subobject of the target. There
are just finitely many such shorter types. Thin the original
list to make both lists of shorter brick quotients and
shorter brick subobjects constant. These lists are disjoint
since our objects are bricks. Thus the thinned list is an
infinite semibrick, a contradiction.

Now the length quotients are finite. Each finite brick
therefore gives a cocompact meet label, by testing in the
quotient at its own length. In a complete lattice a strictly
descending infinite chain exists iff some point fails to be
cocompact. Indeed in the absence of such chains the set of
all finite partial meets of any family has a minimum.
Conversely the meet of a strictly descending infinite chain
is not cocompact. At a noncocompact point the relative
negative labels have no finite cofinal list, since they
cogenerate the free side. Choose them successively outside
the downsets of the preceding ones. Nonzero maps between
them are monic. By infinite Ramsey there is a chain of
proper embeddings, as required.

If there are finitely many bricks, L(H) is finite. Conversely
if neither kind of infinite chain occurs in L(H) then there
is no infinite semibrick and the length quotients are finite.
Every element is compact and cocompact, so all points are
isolated by testing finitely many brick generators on each
side. Finiteness follows by compactness of the inverse limit,
hence also for the brick types by their irreducible labels.
