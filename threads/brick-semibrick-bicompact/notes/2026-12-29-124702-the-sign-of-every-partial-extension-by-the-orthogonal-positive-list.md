# The sign of every partial extension by the orthogonal positive list

Date: 2026-12-29T12:47:02+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use the notation and hypotheses of
[Orthogonal lists and the shortest successor preserving a list](2026-12-29-124702-orthogonal-lists-and-the-shortest-compatible-successor.md).
Thus 𝒩 is a nonempty negative antichain, 𝒫=𝒫(𝒩) is the nonempty
list of maximal positives orthogonal to 𝒩, 𝒱=𝒩(𝒫) the maximal
negatives orthogonal to 𝒫, and

    d=t∩{}^⊥𝒫,      g=tors(𝒩∪𝒫),      W=Filt 𝒫.

In particular W is a wide finite module category. Use that a g-object
mapping to a member of W has kernel in g and image in W. This follows
from the simple case in (2) of the cited note, by induction in W.
Equivalently W is a Serre subcategory of the upper finite tilted
heart where its ordinary simples are simple.

## Subobjects of the representing module

Take any negative label U orthogonal to 𝒫. Since Hom(W,U)=0, the
contravariant left exact functor Ext¹(−,U) on W is represented by
a finite module J_U in W, naturally in U. For a W-subobject R⊂J_U
let E_R=E_R(U) be the middle in the sequence

    0 → U → E_R → R → 0

corresponding to the inclusion R⊂J_U. Put Ũ=E_(J_U). Every E_R
has zero Hom from W. If R⊂R′ we have E_R⊂E_R′ by pullback.

For two such subobjects R,R′, the Hom space E_R→E_R′ is zero unless
R⊂R′, when it is one-dimensional. Indeed Hom(U,W)=0 gives the
restriction to U, necessarily a scalar. This scalar determines the
induced map R→R′ by representability, and the lift if it exists is
unique by Hom(W,U)=0. In particular these are bricks in 𝒦. Two
subobjects of equal class in W are equal by the oriented equal-class
test. Thus the lattice of subobjects is finite and distributive
since a diamond in a modular submodule lattice has equal-class
middle terms. In particular J_U is uniserial for a singleton 𝒫.

## The sign dichotomy

Every E_R belongs to t or f. In fact if it admits a nonzero
f-quotient, the composite from U is nonzero, hence monic. Its
torsion radical is therefore disjoint from U and embeds into R.
A t-subobject of R is in W by the kernel and image test above.
This contradicts Hom(W,E_R)=0 unless the radical is zero.

Thus p(R) is never p(U), and E_R belongs to t precisely when
p(R)>p(U), taking p(0)=0. There are two refinements.

* For U∈𝒱, every E_R belonging to f is itself a negative label.
  Use induction on the W-length of R. If E_R has a proper
  nonzero f-quotient, pass to a negative quotient L. It contains
  U strictly, since a retraction would split the extension.
  Hence L maps nontrivially to 𝒫 by maximality of U.
  The composite E_R→P factors through a nonzero W-map R→P,
  with kernel R′ in W. The nonzero kernel of E_R→L lies in E_R′
  and is disjoint from U. This gives a proper nonzero f-quotient
  of E_R′, impossible by induction.
* For U∈𝒩 and R inclusion-minimal with p(R)>p(U), E_R is a
  positive label. A nonzero t-subobject T maps onto a subobject
  R′⊂R in W with kernel in g. This kernel lies in U, and hence is
  zero or U since U is positive at g. The former option would
  give T∈W. Therefore T=E_R′, and minimality forces T=E_R.

More generally for any such minimal R, without U∈𝒩, every nonzero
t-subobject T of E_R surjects onto R. Its image R′ lies in W and
its kernel T∩U is nonzero by the same argument. Thus E_R′ is an
extension of U/(T∩U) by T and belongs to t by negativity of U.
Minimality gives R′=R.

## A finite test independent of the long label

For every sufficiently long label X of either sign use its canonical
sequence

    0 → A_X → X → B_X → 0,         B_X∈W,   A_X∈f∩{}^⊥W,

and the corresponding monomorphism b_X:B_X→J_(A_X) in W.
Then restriction gives

    Hom(A_X,U) ≅ Hom(X,Ũ).

Indeed a:A_X→U gives J_a b_X:B_X→J_U, specifying exactly the
required map on quotients, and Hom(W,U)=0. As a consequence:

* If p(J_U)<p(U) then Hom(A_X,U)=0.
* If p(J_U)>p(U) then hom(A_X,U)≥c_U |X| for some c_U>0.

Use the sign of Ũ and the long-label bounds, choosing a positive
submodule of Ũ in the latter case. The second alternative occurs
for at least one member of 𝒱 by the nonzero middle in the last
section of the cited note, which maps to some member of 𝒱.
It is upward closed among all negatives orthogonal to 𝒫, by
composition with embeddings.

There is also a simultaneous orientation result. For a fixed U,
the maps E_R→X identify with the a:U→A_X with

    J_a(R) ⊆ b_X(B_X).

The maps X→E_R identify with the c:A_X→U with

    J_c b_X(B_X) ⊆ R.

For p(R)<p(U) the first space has dimension at least c|X|
and the second is zero. For p(R)>p(U) the assertions reverse.
Use a fixed negative quotient of E_R in f for the first lower
bound and a fixed positive submodule in t for the second. These
hold simultaneously for all the finitely many U,R.

## The next lower torsion class

Set d′=d∨tors 𝒫. Then d′∩d^⊥=W. Indeed any nonzero Y in the
intersection receives a map from 𝒫. This map is monic with
cokernel still in d^⊥ as in the proof of (2) of the cited note.
Induct on length. In particular d′ is still below t and is
functorially finite, by the oriented test and finite generation.

For every V∈𝒱, the universal extension Ṽ is a maximal negative
at d′. It lies in d′^⊥ because V,J_V are in d^⊥ and Ṽ has no
maps from 𝒫. A proper nonzero quotient in d′^⊥ would be monic
on V, by negativity of V at d. Write Q for this quotient.
Removing V from Q keeps Q/V in d^⊥, as V is maximal negative
at d. But Q/V is a quotient of J_V, hence lies in d′ and
therefore in W. The kernel of the map J_V→Q/V belongs to W
by wideness, and equals the kernel of Ṽ→Q. This is impossible
since Ṽ receives no nonzero map from W.

Finally suppose Ṽ⊂Y with Y∈d′^⊥ and T=Y/Ṽ∈d′. The preimage of
the d-radical of T belongs to d^⊥. Removing successive simple
factors of Ṽ in Filt(𝒫∪𝒱) from this preimage keeps the quotient
in d^⊥ as in (2) of the cited note. Thus the d-radical vanishes
and T∈W. Now Y/V is an extension in W of T by J_V. The sequence
with middle Y and subobject V represents a map Y/V→J_V. This
map is monic since Hom(W,Y)=0, and its restriction to J_V is
the identity. This forces T=0, proving maximality.
