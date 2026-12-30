# One vector and all negative traces in an infinite simple

Date: 2026-12-22T18:58:31+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be split finite-dimensional E-finite over any field k.
Use the [lower operator algebra F](2026-12-22-091138-one-infinite-brick-determines-a-ring-epimorphism-and-two-semibricks.md)
at I=[u,s] maximal avoiding functorially finite classes, and
the [multiplicities](2026-12-22-184544-preserving-the-number-of-copies-of-a-negative-label-around-a-finite-submodule.md)
m_B(S,G) for B∈N, the negative labels at s. These count
copies of B needed around the finite part S of G. Let G
be any infinite almost torsion module at u with finite left
Hom annihilator s. Equivalently G is an infinite-dimensional
simple F-module. Write Tr_B(G) for the sum of images of all
maps B→G. For 0≠x∈G let m_B(x,G)=m_B(Ax,G).

## A dichotomy and a numerical invariant

For any two nonzero finite submodules of G the functions
B↦m_B(S,G) agree off a finite set, even allowing ∞.
Consequently exactly one of the following holds.

1. Every finite part of G lies in an internal direct sum
   of finitely many copies of a single B∈N. Equivalently
   G is a union of a chain of powers of negatives, with
   the negative types growing in dimension.
2. For each nonzero vector x of G only **finitely many**
   B∈N have x∈Tr_B(G).

Moreover for every nonzero x,

    w(G) = liminf_{|B|→∞} m_B(x,G),                             (1)

where w takes the least uniform bound over all finite parts,
as in the [construction of all values](2026-12-22-184912-the-minimum-number-of-copies-needed-around-finite-parts-of-an-infinite-simple.md).
If End G has finite dimension e over k, the finite values
m_B(x,G) are divisible by e outside a finite set. If it has
infinite dimension the liminf is ∞. In particular any finite
w(G) is divisible by dimₖ End G.

Indeed any finite part is contained in Cx for a sufficiently
large [finite stage](2026-12-22-090839-finite-algebras-acting-on-both-lists-at-a-maximal-interval.md)
C of F by simplicity. Each sufficiently long B carries the
C-action, and all maps B→G are C-linear by the defect test
since G∈u^⊥. Thus any sum of copies containing x also
contains that part. This proves the agreement of functions
by using nonzero vectors in both parts in turn. If x belongs
to infinitely many traces every finite part is enclosed
as in 1 by joint evaluation, using sufficiently long B.
Conversely if 1 holds, the enclosing labels for increasing
finite parts must be unbounded **when the number of copies
is bounded**, by dimension. Without a bound one must check
this separately. No finite set of labels suffices since
Tr_B(G)≠G for each B by joint evaluation and the infinite
brick property. Enlarge the finite part by one vector
outside each of these finitely many traces. This gives
arbitrarily large B with the required membership. Since G
has countable dimension, it also gives the chain by taking
a finite exhaustion and including the preceding power.
The same argument with the uniform bound proves (1), using
eventual agreement for the reverse inequality.

For finite e include the images of x under a basis of End G
in the finite part. For all long B with m_B(x,G) finite
the smallest multiplicity space in Hom(B,G) enclosing x
then also encloses those images. It is therefore stable
under End G, by slicing the evaluation tensor of x and
using postcomposition. This gives divisibility. For
infinite endomorphism dimension see the last argument
of the construction of all values.

## Realization of the second case

There are |k|^ℵ₀ pairwise Hom-orthogonal G in case 2, all
flat over F with End G=k. Each can have a vector lying in
**none** of the traces. This differs even from case 1 with
w(G)=∞. The finite submodule types in all cases are
identical by [Claim 245](2026-12-22-080217-the-least-definable-category-with-the-finite-submodules-of-an-infinite-brick.md).

Apply the [avoidance theorem](2026-12-22-185721-flat-simples-avoiding-a-family-of-right-ideals-at-infinity.md)
to the right ideals

    T_B = Tr_B({}_A F)           (B∈N).

They are right ideals by postcomposition. Let K be the least
nonzero ideal of F. If K⊆T_B then for any infinite simple Y
of F we obtain Y=KY⊆T_B Y⊆Tr_B(Y), impossible by joint
evaluation. For any fixed stage C all long B carry the
C-action. Every B→F is then C-linear since F∈u^⊥ by
[the restriction theorem](2026-12-22-090950-the-operator-algebra-at-an-infinite-label-and-its-finite-quotient.md),
giving the stability condition.

Fix a nonzero idempotent e∈K and choose a sufficiently
late C containing e. It acts nontrivially on each large
simple of C by faithfulness on the earlier stage of e.
If e∈T_B for a B carrying the C-action, then Tr_B(Y)
is C-stable and contains eY for each infinite simple Y.
Thus Y/Tr_B(Y) is a C-module whose finite C-submodules
have only W-simple factors. On restriction it belongs to
Ind W, by extension closure and filtered unions. But a
nonzero such module has a nonzero quotient in W since
W is a finite module category up to equivalence. This
contradicts Hom_A(Y,W)=0. Again Tr_B(Y)=Y is impossible,
proving e∉T_B for all long B. This checks the remaining
hypothesis.

Finally on the resulting G one has Tr_B(G)=T_B G. The
inclusion from right to left always holds. For the converse
each map B→G factors through one of the finite projective
stages of the construction by finite presentation. In the
coordinates of the embedding of that stage in a finite
power of F, the images belong to T_B. Equivalently use
the description of G as a filtered colimit of finitely
generated projective F-modules, where the equality follows
by direct summands from finite free modules. Thus the
marked vector avoids every trace.
