# Decompositions with both endpoints retained in the orthogonal part

Date: 2026-12-29T13:57:25+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use D,D₀,H′,W and the intrinsic short exact sequences of D from
[the two tilted hearts](2026-12-29-131434-the-exact-simples-after-removing-the-isolated-positive-list.md).
Thus D is the part orthogonal to W on both sides, and D₀ consists
of A∈D∩f with completion Â∈t. The representing functor J is faithful
on D₀. Take nonzero U∈D₀ and consider the condition

    (i) every short exact sequence A→U→B in D with A,B∈D₀
        has A=0 or B=0.

This is equivalent to

    (ii) for every nonzero a:X→U with X∈D₀, coker a lies in t.

The cokernel in (ii) is ordinary. Condition (i) uses the intrinsic
structure of D and does not assume D₀ is closed under its extensions.

Indeed (ii) implies (i), since the ordinary cokernel of the first
map in such a sequence surjects onto B. Conversely assume (i) and
let I be the ordinary image of a, in D₀ by
[image closure](2026-12-29-131434-comparing-the-two-subobjects-attached-to-a-label.md).
If B=f(U/I) is nonzero then B∈D₀, again by the image argument there
since it is an f-quotient of U. Write K=ker(U→B). Then K belongs
to H′ since K/I belongs to t⊆g and K is a subobject of U. Write
K=E_R(A) with A∈D∩f and R⊂J_A in W. We have I⊆A since Hom(I,W)=0.
Now Â/I is an extension of J_A/R by K/I, thus lies in t. Also
the image of Î→Â contains I and lies in t. Quotienting Â by this
image proves Â∈t. Hence A∈D₀, and applying the corner functor to
the sequence K→U→B in H′ gives a nontrivial sequence contradicting
(i).

For any nonzero a as in (ii) we obtain θ[U]≥θ[X], with strict
inequality unless a is invertible, since the kernel lies in f.
Thus the objects satisfying (i) are bricks, with only finitely many
types by brick finiteness in D. For such U every E_R(U) is in t or f.
Indeed decomposing E_R(U) by the strict cut gives a short exact
sequence T→E_R(U)→F in H′. On the D side write it as A→U→B.
Here A∈f since it embeds into U, and Â∈t since T∈t. Also B∈D₀
since it is an f-quotient of U. By (i) one of A,B is zero and
hence T or F is zero.

Every J_U for (i) has a finite distributive subobject lattice, as
for the exact simples of D. Indeed U is a brick orthogonal to W
and the same equal-class argument applies verbatim to E_R(U).
Conversely any U∈D₀ with J_U simple in W satisfies (i). In a
nontrivial sequence the two induced maps J_A→J_U→J_B would be
nonzero by faithfulness and have zero composite, impossible.

Consequently when W consists of sums of a single brick P, condition
(i) is equivalent to J_U≅P. On this finite list the relation given
by nonzero Hom is a partial order. Every nonzero Hom space has
dimension one, and nonzero maps compose nontrivially. This follows
from faithfulness into W and the strict increase of θ on proper
arrows. In addition the width is at most three. Four incomparable
members U_i would give a semibrick with Ext¹(P,U_i) of dimension
one. Extending P² by the sum of the U_i using four pairwise
distinct lines of functionals on the multiplicity space would
give infinitely many bricks of one size, by varying their ordered
cross-ratio. In detail a map of middle terms acts on the four
U_i by scalars and on P² by a matrix, and is determined by this
data by the two Hom vanishings. The four functional equalities
exclude rank one since at most one target functional could
annihilate the image line. An invertible matrix preserves the
ordered cross-ratio. Distinct cross-ratios therefore give a
zero Hom, contrary to the equal-class test in 𝒦.
