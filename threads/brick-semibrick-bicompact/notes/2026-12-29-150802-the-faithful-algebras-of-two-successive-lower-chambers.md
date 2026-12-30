# The faithful algebras of two successive lower chambers

Date: 2026-12-29T15:08:02+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Use the algebraically closed [minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
with a non-functorially finite t⊆𝒦 and strict separator. Let d⊂d′⊂t
be a cover of sufficiently late lower chambers, both classical as
in the [tilting construction](2026-12-20-075625-operator-algebras-containing-each-fixed-stage-at-late-lower-chambers.md).
Write

    H=d^⊥∗d[−1],    H′=d′^⊥∗d′[−1],
    Λ=End_B(M_d)ᵒᵖ,   Λ′=End_B(M_(d′))ᵒᵖ,

using basic tilting generators. Thus H and H′ are the finite left
module categories of Λ and Λ′. Write T for the ordinary simple of
H labelling the cover. The heart H′ is the backward tilt at Filt T
in H, and T[−1] is the new simple. We use t∩d^⊥ and f∗d[−1]
for the two sides of the original cut in H, and similarly in H′.
Use the [change-of-heart and faithfulness tests](2026-12-16-002128-a-single-positive-simple-detecting-all-crossing-maps.md).
Put C,C′ for the respective quotients of Λ,Λ′ by the annihilators
of all sufficiently long labels. Each sufficiently long label
is faithful over each of these quotients, using its respective
coordinates in the two hearts. Both quotients have rank n and
the same simple modules as their source. We use the original
[tilting and brick mutation rule](2026-12-29-135725-finite-chains-of-new-exact-simples-after-one-mutation.md).

## Statement

There is a commuting square

    Λ′  →  D
    ↓      ↓
    C′  ↪  D₀

with the vertical arrows surjective. Here D is a tilting algebra
of C, possibly nonbasic, obtained by the same two-term mutation
as Λ′ over Λ, without deleting redundant summands. All four
algebras have rank n. With t₀ the vertex of T and also the vertex
of T[−1], write e for its idempotent and b=1−e in each algebra.
Use e in D for the whole replacement summand, including any
redundant copies.

* The right kernel J=ker(D→D₀) is in the radical, and bJ=0.
  Thus its composition factors on the left are supported on the
  unique simple of D outside the unchanged vertices.
* The image of Λ′ in D contains Db. In particular
  D₀/C′ is supported on the right only at the simple dual to
  T[−1], which has negative sign on the original side.
* The injections and quotients identify the unchanged corners

      bC′b = bD₀b = bDb = bCb.

No sign is asserted for D₀/C′ on the left or for DJ on the left.
The letter D in DJ denotes k-duality.

## The right projective replacement

Use finite right projectives P_i=e_iΛ. Take a minimal left
approximation

    u:P_(t₀) → V,       V∈add(bΛ).

Its cokernel Y replaces P_(t₀) for the right projective mutation.
The map is monic: the dual injectivity test is that every left
module map into the regular module from a module supported at T
vanishes. More explicitly, in left projectives take the dual map
V*→Λe. Its image contains the trace of Λb by the approximation
property, so its cokernel is supported at T. This has zero Hom
to Λ, since Λ is in the negative side f∗d[−1] and T is positive.
Indeed the projectives in H are shifts by −1 of members of d.
Hence u is monic. The same proof applies to u⊗_Λ C, since C
embeds into a sum of long negative labels by faithfulness and is
therefore on the negative side. The induced approximation property
holds as all maps between the projectives lift along Λ→C.

Set

    P=bΛ⊕Y,      P_C=P⊗_Λ C,      D=End_(Cᵒᵖ)(P_C).

Both P and P_C are classical right tilting modules. The two
short projective resolutions give generation, and self-orthogonality
follows by the approximation property, first against the unchanged
projectives and then against their quotient Y or Y⊗C. In
particular D has rank n. The endomorphism ring of P is Λ′ by
the simple tilt description, with the indexing supplied by the
approximation. Indeed P⊗ᴸ_Λ− identifies H′ with its ordinary module
category. The negative first cohomology on an ordinary Λ-module
is precisely the kernel of the map eX→V⊗_Λ X. This kernel vanishes
exactly when X has no submodule supported at T. The degree-zero
cohomology vanishes exactly for modules supported there. This
recovers the stated heart, and minimality gives the basic algebra.

## The two supports

The map Λ′→D is tensoring the endomorphisms with C. Every map
from an unchanged projective summand of P_C into P_C lifts:
use the epimorphism P→P_C and projectivity of the corresponding
summand of P. This proves the assertion about Db and the unchanged
corners before dividing by J.

For a sufficiently long label X in the old coordinates, the new
coordinates are

    X′=P⊗_Λ X=P_C⊗_C X.

In particular X′ carries the action of D. Let J be the common
annihilator in D of all such X′ on a tail. This gives the square
by definition of C′. Any component of J with both indices
unchanged is zero since the action on X is faithful over C.
For a component from Y⊗C to an unchanged projective, precompose
with V⊗C→Y⊗C. This gives a map between unchanged projectives
also acting by zero. The epimorphism shows the original component
is zero. Thus bJ=0 and all the claimed corner identifications
follow. The right support assertion follows similarly from Db
being in the image of Λ′.

Finally J lies in the radical. The unchanged indecomposable
summands of P_C are distinct. There is one more isomorphism
class of indecomposable summand because D has rank n. If the
quotient lost this last class then the dimension of eX′ would
be a fixed sum of the dimensions of the unchanged vertex spaces
of X′, for every label X on the tail. This is impossible since
each tail generates the original composition lattice, hence also
the one after the two integral changes of basis. Here use
[tail generation](2026-12-13-050212-long-labels-generate-each-stage-lattice-and-repair-the-rank-comparison.md).
The unchanged vertices survive by the unchanged corner, proving
the radical and rank assertions.

## Entries recovered by the approximation

There is an exact description of the columns Jb by linear equations.
Use the old labels X on the tail in H-coordinates and let ℛ be
the algebra of germs of families of k-linear endomorphisms of X,
identifying families that agree outside a finite set of bounded
sizes. The algebra C acts faithfully there. With b=1−e set

    S={z∈ℛ : bCz⊂C}.

This is the largest subalgebra of ℛ containing C whose quotient
by C is supported on the left only at T. It is finite-dimensional.
In fact bCz⊂bC, proving closure under multiplication. The condition
on b is equivalent to the indicated support. For z∈eS the entries
of uz are in C, where u denotes the column of elements of bCe
in the approximation after reduction. On X the induced map u_X
is injective because X lies in T^⊥ on the tail, or equivalently
because the new cohomology is concentrated in degree zero.
Hence multiplication by u embeds eS in a finite sum of copies
of C. This proves finiteness.

The identification

    (S/C)b ≅ Jb

holds as right bCb-modules. Indeed take a column z∈eSb, multiply
by u and use the result as a map from bC to V⊗C. Composing to
Y⊗C gives a member of Jb, since on X the image belongs to the
image of u_X. Conversely every map bC→Y⊗C lifts to V⊗C, and
if it belongs to Jb the resulting family factors uniquely
through u_X on a tail. Write z for this family of factors,
extended by zero outside the b-part of the source and with
values in the e-part of the target. All of bCe consists of
entries of composites of the approximation with maps to bC.
Thus bCz⊂C and z∈eSb. Finally its image in Jb vanishes precisely
when the lifted map factors through u over C, equivalently when
z∈eCb by uniqueness on the tail. The construction respects the
action on the right.

Here no right sign or rank condition on S is required. The
one-sided algebra may contain further entries in the e-column.

## The entries in the remaining column

In the new germs on X′ put

    S′={z′ : z′C′b⊂C′}.

Equivalently require z′D₀b⊂D₀ since D₀b=C′b. Then S′ contains
D₀ and

    b S′ e = b D₀ e,
    S′/D₀ ≅ e S e / (e C e + e S b C e)

as vector spaces. Thus the part of S/C left after quotienting by
its right submodule generated at b corresponds precisely to the
entries still missing from D₀ in the opposite construction.
In particular the two sides vanish simultaneously.

To prove the first equality compose z′∈bS′e with the column
presentation π:V⊗C→Y⊗C on the new vertex space. This composition
is represented by a matrix over the unchanged corner bCb since
the components of π belong to D₀b. The matrix kills u after
evaluation on every X on the tail, hence kills u over C by
faithfulness. Thus it induces a map Y⊗C→bC, proving the assertion
by surjectivity of π on the vertex spaces.

Consider now the subalgebra K of End_(Cᵒᵖ)(V⊗C) preserving the
image of u_X in (V⊗C)⊗_C X for each X on a tail. There are maps

    α:K→eSe,             β:K→eS′e

by restriction to that image and passage to the quotient.
Indeed uα(v)=vu and β(v)π=πv on the vertex spaces. For the
second inclusion use also that every map from an unchanged
projective to Y⊗C lifts through π. Both maps are onto. For α,
given z∈eSe, the entries of uz are in C and the resulting map
out of eC factors through u by the approximation property.
For β the components of z′π for z′∈eS′e lie in D₀b. Lift to
maps from unchanged projectives to Y⊗C, and then lift through
π to obtain v∈K. These maps give

    β(α⁻¹(eCe))=eD₀e,         α(ker β)=eSbCe.

For the first identity, a v with α(v)∈eCe takes u into u over C
by faithfulness, and hence induces an endomorphism of Y⊗C.
Every such endomorphism lifts to V⊗C and preserves the kernel
of π, giving the converse. For the second, β(v)=0 means that
v=u z on the tail for a row z with entries in eSb, by the
factorization proved for Jb. Thus α(v)=z u, and all of eSbCe
occurs since the entries of u generate bCe as a left bCb-module.
The two identities yield the displayed isomorphism.

## The opposite calculation

Repeat the construction from Λ′ and C′ in the reverse direction
on the opposite algebras, denoting by D₀⁻ the resulting algebra
in the old germs after taking opposites again. The right and left
approximations are interchanged by this operation. The required
injectivity argument applies since T[−1] is negative in H′ and
D C′ belongs to the positive class by the faithful long positive
labels. Thus D₀⁻ contains C and is contained in S, and the
preceding result gives

    S/D₀⁻ ≅ eS′e / (eC′e + eC′bS′e),
    eSb=eD₀⁻b.

In particular

    D₀ = C′ + C′ b S′,        D₀⁻ = C + S b C.

For this note that eCe+eSbCe⊆eD₀⁻e. The formula for S′/D₀
therefore gives dim(S′/D₀)≥dim(S/D₀⁻). The opposite result
reverses the inequality, so equality holds. This proves equality
of the indicated e-corners, and their opposite versions. All
other corners are already accounted for above. In particular both
intermediate algebras of rank n have this intrinsic description,
even if the one-sided algebras have further operators.
