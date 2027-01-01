# Splitting and identifying nodes in level-two corners

Date: 2027-01-01T01:59:30+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R be split basic over any field. At a node v, every composition of
two arrows through v is zero. Split v into a source s and a sink t,
moving outgoing arrows to s and incoming arrows to t. In particular a
loop becomes an arrow s→t. Write Rˢ for the split algebra. Then

    c.gldim R≤2    iff    c.gldim Rˢ≤2.

In this range the minimum host sizes satisfy |n₂(R)−n₂(Rˢ)|≤1, and
both signs of the difference occur. Either branch deletion, retaining
only s or only t, preserves level at most two. We also obtain a sharp
self-orthogonal summand bound for corners whose oriented cycles all
meet nodes, and a Cartan test covering more cases.

## Splitting in the host

The elementary splitting calculation applies to a basic algebra A even
when only the node is split over k. Write e for the node idempotent and
J=rad A. Thus eAe/eJe=k and JeJ=0. Writing u=1−e, the split algebra is

    Aˢ = [ k     eJu     eJe ]
         [ 0     uAu     uJe ]
         [ 0      0       k  ],

with multiplication from A on the indicated entries. We have
gl.dim Aˢ≤gl.dim A. We give the resolution argument also for nonsplit
ambient labels, following the [split-node
calculation](../../self-orthogonal-pathologies/notes/2026-12-04-135750-self-orthogonal-families-at-a-node.md).

The exact functor merging the two spaces at s,t sends all projectives
except Pₜ to their vertex projectives, with Pₛ going to Pᵥ. It sends Pₜ
to Sᵥ. Take a minimal projective resolution of a simple other than Sₜ.
No radical component lands in Pₜ because t is a sink. After merging,
replace each occurrence of Pₜ by the corresponding shift of a minimal
projective resolution of Sᵥ, composing the outgoing map from its degree
zero term with the augmentation. There are no other incoming maps to
these inserted resolutions. This is a resolution since its map onto the
merged complex has kernel a sum of shifted acyclic augmented resolutions.
It is minimal. Previously radical entries between the unchanged terms
remain radical and all maps out of an inserted degree zero term land in
the radical, including those corresponding to s→t entries. Thus the
original Aˢ-resolution is no longer than this A-resolution. The simple
Sₜ is projective, proving the claim.

Now choose a minimum host for R and use the
[reduced projective category](2026-12-31-190321-corner-dimension-two-by-torsionless-modules-with-specified-duals.md#proof-from-a-host).
We get a basic host B of the same minimum size with the following
properties, for P the sum of the retained indecomposable projectives.
Every projective embeds into a finite sum of P. A map between
projectives is zero if all its precompositions with maps from P vanish.

The retained node v is still a node upstairs. For radical maps
Q→Pᵥ→Q' of indecomposable projectives, precompose with any map from P
and postcompose with the components of an embedding Q'→Pᵃ. All resulting
composites vanish by the node condition of R, since composition on
either side preserves radical maps. The two properties just listed
detect the original composite. Also the residue algebra at v is still k.
Splitting v in B now gives a host for Rˢ with one more vertex.

## Identifying the two vertices

Conversely take a reduced minimum host B for Rˢ. The distinguished s,t
are still a source and sink upstairs. Indeed any radical map out of Pₛ
is detected after embedding the target into copies of the distinguished
projective, and radical maps into Pₜ are detected by precomposition from
that projective. Both tests vanish in Rˢ.

Adjoin v and arrows a:t→v and b:v→s, using traversal-order multiplication.
Impose ab=0, with the old multiplication unchanged. More explicitly, for
the old identity f the new algebra C has

    fCf = B,          fCeᵥ = B eₜ a,          eᵥCf = b eₛ B,
    eᵥCeᵥ = k eᵥ ⊕ b eₛ B eₜ a.

The displayed copies are free copies of the indicated spaces, multiplied
by concatenation with the given zero relation. Keeping v and the old
retained labels except s,t recovers R, including its radical products.

As a left B-module fC=B⊕B eₜ is projective. Inducing the old simple
resolutions therefore remains exact and gives projective resolutions
over C. Except at t the induced simples are the old simples inflated
by zero. The simple at t has resolution

    0 → Pₛ → Pᵥ → Pₜ → Sₜ → 0

by prefixing b and a, respectively. The map Pₛ→Pᵥ identifies its image
with rad Pᵥ, so the simple at v has projective dimension at most one.
This proves gl.dim C≤2 and the other minimum-size inequality.

For the radical-square-zero oriented two-cycle n₂(R)=4 by the [exact
host-size formula](2026-12-05-005133-minimum-hosts-for-radical-square-zero-algebras.md).
Splitting one vertex gives a three-vertex directed algebra of global
dimension two. For the three-vertex line with its unique length-two
path killed, splitting the middle vertex changes the minimum from
three to four, since both algebras already have global dimension at
most two.

## A bound using the remaining vertices

Take any set D of nodes and write H for the remaining vertices and
R_H for their full corner. Form the Hom-dimension Cartan matrix C_H on
the projectives of R_H and set

    W = ker C_H ∩ ker C_Hᵗ     over ℚ.

For each v∈D take the two vectors on H

    aᵥ = (dim eᵥ R eᵢ)ᵢ,      bᵥ = (dim eᵢ R eᵥ)ᵢ.

If c.gldim R≤2, every basic self-orthogonal module M satisfies

    |M| ≤ n(R) + max dim {x∈W : cᵥ·x=0 for every v∈D},

where the maximum ranges over the choices cᵥ∈{aᵥ,bᵥ} independently.

Indeed the [branch deletion theorem](../../self-orthogonal-pathologies/notes/2026-12-04-135750-self-orthogonal-families-at-a-node.md)
transfers the whole family injectively to one of the two branch
deletions. This is a corner of the split algebra, so the level-two
hypothesis persists. Repeat at every selected node, leaving a source or
sink at each, with isolated vertices allowed. The operations can also
be performed at a vertex which has already become a source or sink by
just keeping its existing branch. No space between H and a surviving
branch changes through deleting arrows at another node, since every
path through an internal node already vanishes.

Apply the [two Cartan kernels bound](../../self-orthogonal-pathologies/notes/2026-12-04-161753-self-orthogonal-modules-over-corners-in-global-dimension-two.md#the-sharp-bound-for-finite-global-dimension-and-nonsingular-cartan-corners)
to the resulting algebra. A vector in both kernels is zero at every
source and sink by the corresponding unit row or column. The remaining
conditions are precisely those displayed for the chosen branches.
If every oriented cycle meets D, the corner R_H has acyclic quiver and
triangular Cartan matrix, giving |M|≤n(R).

## Canonical implications

At level two, node splitting and its reverse preserve the corner
condition, with the optimal one-vertex size tolerance. For CGD-020 the
sharp bound follows whenever the displayed maximum vanishes, in
particular when deleting nodes removes all oriented cycles.
