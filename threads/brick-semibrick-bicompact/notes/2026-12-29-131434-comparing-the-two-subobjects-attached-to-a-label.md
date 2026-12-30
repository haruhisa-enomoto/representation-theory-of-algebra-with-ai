# Comparing the two subobjects attached to a label

Date: 2026-12-29T13:14:34+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use [the two subobjects in the tilted heart](2026-12-29-131434-the-exact-simples-after-removing-the-isolated-positive-list.md). Write
X=E_R(A), Y=E_S(B), where A,B∈D₀. The notation below distinguishes
ordinary subobjects and quotients:

    0 → A → X → R → 0,        0 → X → Â → C → 0,
    0 → A → Â → J → 0,        0 → R → J → C → 0,

and similarly for B,Y,S,B̂,K,D in place of A,X,R,Â,J,C. Thus
J=J_A and K=J_B belong to W, as do R,S,C,D. Put i:R→J,
q:K→D, π:Â→J, and let η∈Ext¹(K,B) denote the class of B̂.

## An exact sequence

There is a natural exact sequence

    0 → Hom(X,Y) → Hom(J,K)
      → Ext¹(Â,B) ⊕ Hom(R,D) → Ext¹(X,Y),                       (1)

with no surjectivity claimed in the last spot. The second arrow
sends u to (ηuπ, qui). For the third arrow, pull the first
component back to X and push it out to Y. Subtract the boundary
of the second component precomposed with X→R, using the sequence
of Y with quotient D.

Indeed ηuπ=0 precisely when u=J_a for some a:A→B. Such an a is
unique by faithfulness on D₀. The other vanishing then says the
induced map on J takes R into S, giving Hom(X,Y). Commutativity
of the pullback square defining Y shows that the two components
of the third arrow cancel for any u.

Conversely suppose (z,w) maps to zero by the last arrow.
Restrict the equality to A. Since Hom(A,S)=0, the map
Ext¹(A,B)→Ext¹(A,Y) is injective and z restricts to zero on A.
Thus z=ηuπ for some u by the ordinary long exact sequence of
Â and representability on J. Subtract the resulting pair.
The remaining w′:R→D lifts after precomposing with X→R to
a map X→B̂. Every such lift is the restriction of a map
Â→B̂, determined by its induced a:A→B. In fact the lift takes
A into B since Hom(A,K)=0, the map on R is dictated by J_a,
and Hom(R,B)=0. Thus w′=q J_a i, proving (1).

## Two nonnegative quantities

Define

    δ(A,B) = ext¹(Â,B) − hom(J,K) + hom(A,B).

This is nonnegative and additive in each argument. It is the
dimension of the image of Ext¹(Â,B)→Ext¹(A,B), by the proof
of (1) and the restriction sequence. For a sufficiently long
label X, put

    ε(X) = hom(R,C) − end(A) + 1.

This too is nonnegative, since the stabilizer of R in End(A)
is End(X)=k. Then

    δ(A,A)+ε(X) ≤ ext¹(X,X) ≤ dimₖ B₀,                          (2)

where B₀ denotes the original minimum-model algebra. The first
bound is (1) and the second is the injective
[infinitesimal trace for bricks in 𝒦](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md).
In particular if A_i,A_j are summands of A with multiplicities
whose product exceeds dimₖ B₀, then δ(A_i,A_j)=0. Every extension
of Â_i by A_j splits upon restriction to A_i. Here D₀ is closed
under direct summands by additivity of the completion.

By (4) of the [orthogonal lists note](2026-12-29-124702-orthogonal-lists-and-the-shortest-compatible-successor.md), ε(X) also has a
second interpretation. It is the dimension of the image of
Hom(R,C)→Ext¹(R,R) from the short exact sequence of J. In fact
hom(R,J)−end(R)=end(A)−1 by that formula. This interpretation
separates changes of the W-subobject from changes of the other
subobject Â→J in the tilted heart.

## A fixed negative label with large Hom spaces on both sides

The subcategory D₀ is closed under ordinary images. More generally
if A∈D₀ and Z∈D∩f, then the image I of any map A→Z belongs to
D₀. Indeed I∈D∩f. The image of Â→Î contains I and belongs to t.
The quotient by that image is a quotient of J_I, hence belongs to t,
giving Î∈t.

The nonzero objects U of D₀ with no proper nonzero ordinary quotient
in D₀ are exactly its negative labels at the original cut. In fact
any f-quotient of U is in g, has no maps to W, and automatically
belongs to d^⊥∩W^⊥. Thus it belongs to D₀ by the image assertion.
This proves both implications.

Choose U of minimum nonzero ordinary size in D₀. This choice is
possible since all sufficiently long labels yield nonzero A_X∈D₀.
Then U is negative, and all nonzero maps from U into D₀ are
monic while those from D₀ into U are epic. For every sufficiently
long X of either sign we have

    Hom(U,A_X) ≅ Hom(U,X),          Hom(A_X,U) ≅ Hom(X,Ũ).

The first follows from orthogonality to W and the second from
representability. Both dimensions are bounded below by c|X|
for some fixed c>0 since U is a negative label and Ũ is a
nonzero t-object. By [joint evaluation](2026-12-20-050045-joint-injectivity-from-variation-of-an-extension.md)
the composition map

    Hom(U,A_X) ⊗ Hom(A_X,U) → End(A_X)

is injective. Here U is sufficiently long because U is orthogonal
to 𝒫 and the initial lists may be taken sufficiently long.
In particular end(A_X)≥c²|X|².

In addition every nonzero t-subobject T of Ũ contains U.
Indeed a positive sublabel of T receives a map from every sufficiently
long X. The induced composite X→T→Ũ corresponds to a nonzero map
A_X→U, hence to a surjection. It follows that T contains U.
Equivalently, a nonzero t-subobject of Ũ has the form E_R(U)
for some R⊂J_U in W. In the last step use the upper image test
on T→J_U. Consequently every first R with p(R)>p(U), meaning
inclusion-minimal with this property, gives a positive label
E_R(U).
