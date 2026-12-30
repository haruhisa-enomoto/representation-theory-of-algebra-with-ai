# Terminal exact diagrams need not embed in the raw right Kan extension

Constructing author: `/root/paper_candidates`, 2026-09-27.
Status: `proved/agent` counterexample to an abstract sufficient lemma.
This is not a counterexample to Gorsky–Nakaoka–Palu Conjecture 5.41.
The argument is symbolic, valid over every field, and was not independently
audited or owner-checked. No computational inference is used.

## The proposed implication that fails

The earlier right-Kan reduction represents mixed connected sequences as
linear representations of a graded operation category D. The canonical map
from a terminal delta-functor F to the right Kan extension R of its positive
part would prove the conjecture if it were monic. A possible abstract route
was to impose the required exact sequences through a universal abelian
category or a Serre quotient, and then deduce monicity from terminality.

The following implication is false, even for a finite acyclic quiver:

> If a representation F is genuinely terminal among representations with a
> fixed nonnegative part and specified exactness conditions, then F embeds
> in the right Kan extension of that part computed in the original operation
> category.

Moreover, arbitrarily long negative support can occur while all raw paths
have length at most one. Thus an abstract proof cannot infer a degree bound
solely from exactness, terminality, and nilpotence of raw raising operations.

## A finite family of countermodels

Fix a field k, an integer L >= 1, and a nonzero vector space H over k.
Let D_L be the k-linear path category with objects

    p = b_0, and a_j, b_j for -L <= j <= -1.

Give p degree zero and a_j, b_j degree j. The only nonidentity arrows are

    u_j: a_j -> b_j,          degree zero,
    v_j: a_j -> b_(j+1),      degree one.

All b_j, including p, are sinks. Consequently there is no composable pair
of nonidentity arrows. In particular every operation containing two raising
arrows is zero. Taking the additive hull does not change any calculation
below.

A representation G is called admissible here if each sequence

    0 -> G(a_j) --G(u_j)--> G(b_j) -> 0

is exact. Equivalently, each G(u_j) is invertible. There is no condition on
G(v_j). The term "admissible" refers only to these explicit exact-diagram
conditions; no extriangulated realization is asserted.

Let M_H be the category of such admissible representations with a specified
identification G(p)=H. Morphisms are natural transformations whose component
at p is the identity of H.

Define F by setting every F(a_j), F(b_j), and F(p) equal to H, with every
F(u_j) and F(v_j) the identity.

### Genuine terminality

For any G in M_H, define a natural transformation phi:G->F by downward
recursion. Set phi_(b_0)=id_H. Once phi_(b_(j+1)) has been defined, set

    phi_(a_j) = phi_(b_(j+1)) G(v_j),
    phi_(b_j) = phi_(a_j) G(u_j)^(-1).

These equations give naturality at v_j and u_j, respectively. There are no
other generating arrows, so phi is a natural transformation. Conversely,
naturality forces exactly these equations, hence phi is unique. Therefore
F is terminal in M_H, with uniqueness, not merely weak terminality.

There are many other objects in M_H: its representations amount to arbitrary
chains of vector spaces

    G(b_(-L)) -> ... -> G(b_(-1)) -> H,

whose arrows are G(v_j)G(u_j)^(-1). Terminality is thus not an artifact of
all admissible objects being isomorphic.

### The raw right Kan extension

The nonnegative full subcategory consists of p alone, with endomorphism
ring k. Let i denote its inclusion and R=Ran_i H. For a vertex w,

    R(w) = Hom_k(D_L(w,p), H).

The only vertices admitting a nonzero path to p are p and a_(-1).
Therefore

    R(p)=H,   R(a_(-1))=H,
    R(b_j)=0 for all j<0,
    R(a_j)=0 for j<-1.

In particular R(v_(-1)) is the identity, while R(u_(-1)) is H->0.
The canonical transformation F->R is the identity at p and a_(-1) and
zero at every other vertex. It is not monic at any b_j. If L>=2, it is
also not monic at a_(-L), despite the absence of any raw raising path from
that degree to the nonnegative part.

R is not admissible: R(u_(-1)) is not invertible. The invisible kernel is
not admissible either: at u_(-1), its map is 0->H. The quotient by that
kernel is R, which again is not admissible. This calculates, rather than
assumes, the failure of the invisible-kernel/quotient exactness route.

The same failure persists if one additionally requires each sequence
0->G(a_j)->G(b_(j+1))->0, using v_j, to be exact. F remains terminal by
the same recursion, though this more restrictive variant has all objects
isomorphic to F.

## What localization adds

In the category where the horizontal arrows u_j are inverted, one obtains
new degree-one morphisms

    b_j --u_j^(-1)--> a_j --v_j--> b_(j+1).

Their composites give a nonzero path from b_(-L) to p of total degree L.
Inverting the u_j identifies D_L with the usual line quiver at the level
of admissible representations. The terminal object above is the right Kan
extension computed after this localization. The raw right Kan extension
omits all these new paths.

Encoding exactness using a universal abelian category and killing the
homology objects of the prescribed short sequences has the same issue:
the images of u_j become isomorphisms, so the newly created morphisms must
be controlled. Nilpotence in the original operation category supplies no
such control. This statement concerns the explicit localization; it does
not presume that arbitrary right Kan extensions or arbitrary Serre
quotients preserve the desired exactness.

## Precise boundary for the GNP attack

This construction does not realize the full bifunctor Hom of an
extriangulated category, its distinguished triangles, or their Yoneda
extension operations. It therefore cannot refute GNP5.41, nor the more
specific statement that the GNP canonical map F->R is monic.

It does show that a proof of that specific statement must use additional
extriangulated structure. One required new ingredient would be a theorem
reducing the degree of paths created by exactness/localization to the raw
positive Yoneda operations, or a detection theorem exploiting the degree
zero representable bifunctor. The previously established raw bound on
operation length does not establish either result. Simply passing to the
universal abelian category cannot close the existing gap.

The source conjecture remains open in this strand. There is no new
candidate allocation, source fetch, finite computation, data output,
canonical edit, or manuscript edit associated with this argument.

## A separate source-hypothesis reminder

Conjecture 5.41 assumes the whole preceding existence statement, including
the prescribed values on injective objects in the first variable and
projective objects in the second variable. In the v1 source
`references/items/arxiv/2103.12482v1/source/Extensions_in_extriangulated_categories-arXiv.tex`,
the normalization is at 3374–3376 and the two one-variable duals are
defined at 1980–2008. If positive extensions vanish in degrees greater
than n, those duals vanish in degrees less than -n.

Consequently, in the additional case where C has enough projective
objects, the 2n bound follows by dimension shifting, without monicity:
choose a projective resolution of Y of length at most n. In each conflation
Omega^(i+1)Y -> P_i -> Omega^iY, the long exact F-sequence identifies

    F^(-m+i)(X,Omega^i Y)
      = F^(-m+i+1)(X,Omega^(i+1)Y)

for m>2n and 0<=i<n, since both intervening terms evaluated at P_i vanish.
After n steps the resulting group is evaluated at the projective object
Omega^nY, in degree -m+n<-n, and hence is zero. The usual positive
dimension-shifting identity gives projectivity of Omega^nY because
E^(n+1)(Y,-)=0. The dual argument uses enough injective objects.

This is a sufficient-case observation, not a full resolution: the
unrestricted conjecture does not assume enough projective or injective
objects. It does not prove monicity of F->R even in those cases.
