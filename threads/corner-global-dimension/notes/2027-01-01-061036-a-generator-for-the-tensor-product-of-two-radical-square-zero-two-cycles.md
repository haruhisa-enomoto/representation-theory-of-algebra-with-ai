# A generator for the tensor product of two radical-square-zero two-cycles

Date: 2027-01-01T06:10:36+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Here we verify the auxiliary hypotheses of
[the two-degree resolution](2027-01-01-060936-resolving-complexes-supported-on-the-stable-auslander-quotient.md)
for B=B₃⊗B₃. Write D for k-duality in this note.

The quiver of B has vertices v∈(ℤ/2)² with arrows x,y changing
the first and second entries respectively, and relations

    x²=y²=0,             xy=yx

at each starting vertex. Write v̄ for the opposite vertex
v+(1,1), and call vertices even and odd according to the sum
of the entries. Write H for the path algebra with only the
arrows from even to odd, keeping all vertices. Use right
modules and regard H-modules as B-modules by killing arrows
from odd to even. Put

    T=H⊕DH,                 V=B⊕T.

Then gl.dim End_B(V)≤3, and the stable endomorphism algebra
Δ of V has a generator L such that every finite Δ-module has
a proper add L resolution of length at most one.

## The generator over B

The indecomposable B-projective P_v has top v and simple
socle v̄, with middle layer the two adjacent vertices. These
projectives are also injective. Thus any indecomposable
nonprojective is killed by the radical square, since any map
from a projective nonzero on its socle splits as a monomorphism.
Splitting off vector-space complements of the radical at each
vertex shows that any such indecomposable is an H-module
or a module for the opposite orientation with all arrows
from even to odd killed. Indeed the top spaces at even
vertices and the radical spaces at odd vertices form one
summand and the remaining spaces the other.

The H-projectives are S_o at odd o and P_e/soc P_e at even e,
where S denotes a simple. The H-injectives are S_e and
I_o=rad P_{ō}. Stable Hom between H-modules over B is just
ordinary H-Hom. In fact a map through P_o vanishes since
every map out of P_o to an H-module kills its radical, and
a map into P_o from an H-module lands in that radical. For
P_e, a map from an H-module lands in the radical and hence
in the socle, since the two middle vertices have nonzero
outgoing arrows to the socle while the corresponding arrows
are zero on the source. Every map to an H-module kills that
socle. Consequently

    Δ = End_H(T).                                                   (1)

An indecomposable H-module outside add T has a projective
cover over H with projective kernel, since H is hereditary.
This is proper for T: any map from an injective has injective
image since quotients of injectives are injective over a
hereditary algebra, hence is zero on such a target. It is
proper also for V over B since maps from B lift. This proves
the length-one bound on all H-modules, including the analogous
bound over H for T itself.

Let X be an indecomposable nonprojective for the other
orientation outside add V. It is nonsimple. Put Y=Ω_B X.
It is an H-module, being a submodule of a sum of radicals
of the odd projectives. Its socle contains only odd simples:
an even simple submodule would split off an H-module with
no incoming arrows at that vertex, forcing Y to be that
simple by indecomposability, in which case X∈add V. Take
its H-injective coresolution

    0 → Y → I⁰ → I¹ → 0.

Here I⁰ is a sum of the I_o. We claim that the triangle
I⁰→I¹→X→Ω_B⁻¹ I⁰ in the stable category is proper on Hom
from V at the map to X. For S_o there is no map to X,
as X has only even simples in its socle. For P_e/soc P_e
we have Ext_B¹(P_e/soc P_e,I⁰)=0 by the syzygy S_{ē}.
For the H-injectives M we also have Ext_B¹(M,I⁰)=0.
Indeed an extension splits over the subalgebra H. The
remaining arrows can act only from the odd spaces in M
into the even spaces in I⁰. For M=S_e there are no such
source spaces, and for M=I_o the unique one-dimensional
odd space is generated separately by an incoming x and
an incoming y. Both outgoing maps must therefore be zero
by the square relations. This proves the claim.

Representing the triangle by a short exact sequence, adding
B-projectives if necessary, gives the required proper step:
projective errors lift along an epimorphism. The generator
bound follows.

## A one-sided generator over Δ

There are no projective-injective H-summands, so Hom_H(DH,H)
is zero by the injective-image argument. In view of (1) a
right Δ-module is a triple

    (X,N,φ),          φ:N⊗_H DH → X

of right H-modules with the indicated map. Indeed the two
diagonal endomorphism rings are H, and the off-diagonal
bimodule is Hom_H(H,DH)=DH. Write νM=M⊗_H DH.
Take L given by the following finite classes:

    (A,0),          A∈add T,
    (0,P),          P projective over H,
    (νP,P,id),      P projective over H.

The omitted structure maps are zero. The first and third
classes include the projectives.

For a triple let K be the kernel of the adjoint map

    N → Hom_H(DH,X).

The target is projective over H since it embeds into the
corresponding module for an injective envelope of X, and
H is hereditary. Thus we can write N=K⊕N′ with N′ projective.
Map to the triple from the sum of

* (νN′,N′,id) by inclusion on N′ and φ on νN′,
* (0,P_K) by a projective cover of K,
* (A,0) by a right add T approximation of X.

This is a right add L approximation: the three kinds of maps
can be read respectively on N, K and X, and the indicated
maps are onto on those tests. In its kernel the N-component
is projective and lies in the second summand alone, so the
structure map is zero. On X we have a proper step for T
since νN′ is injective. Its kernel is in add T by the
length-one bound over H proved above, using the relative
Schanuel lemma or splitting off redundant summands.
Thus the full kernel belongs to add L, proving the assertion.

The additional finite-list hypothesis on B in the two-degree
resolution is [the finite-list assertion for B₃⊗B₃](2027-01-01-052723-two-cubic-variables-and-one-square-zero-variable.md#enlarging-finite-lists-over-b₃⊗b₃).
