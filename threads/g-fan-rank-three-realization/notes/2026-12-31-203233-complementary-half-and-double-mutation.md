# The complementary half under silting mutation and the two double mutations

Date: 2026-12-31T20:32:33+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

The [September note](2026-09-09-210722-gluing-and-half-fan-rotation.md)
records the arbitrary-rank half-fan isomorphism of AHIKM I and II. We
give an algebraic description of the *other* half and compute what remains
on mutating back. The arguments apply to basic finite-dimensional algebras
over arbitrary fields, in any rank at least two. No priority claim is made.

## Notation and results

Use right projectives, maps multiplied by composition and cohomological
degrees. Fix a primitive idempotent e at vertex i, put f=1−e, and write

    A = [ R  X ]        R=eAe,  S=fAf,
        [ Y  S ]        X=eAf,  Y=fAe.

The symbols L(A), D(A) mean the endomorphism algebras in the bounded
homotopy category of projectives of the left and right silting mutations
of A at e, respectively. At each step **restart at the stalk complex
of the new algebra** and keep the label i on the new summand. This
distinction matters for mutating back. Write Σ⁺ and Σ⁻ for the parts
of the fan in x_i≥0 and x_i≤0. The common coordinate section is Σ(S)
by corner restriction. We use sign decomposition and the annihilator
quotient criterion as in the September note, also AHIKM I
[arXiv:2203.15213v4](https://arxiv.org/abs/2203.15213v4),
`source/arxiv-source.tex` lines 2847–2878.

First, **Σ⁻(L(A)) depends only on S and the incoming S-module Y
with the action of R**. One can discard X and both pairings before
computing this half. Section 1 gives an explicit algebra for the
answer in terms of a projective cover of Y. The other half is already
Σ⁻(A) in the AHIKM coordinates.

Second, put

    Y₀={y∈Y : yX=0},     X₀={x∈X : Yx=0},
    A⁺=A/(Y₀+XY₀),       A⁻=A/(X₀+X₀Y).                     (1)

Products of subspaces mean their additive spans. The sums in (1) are
the two-sided ideals generated respectively by Y₀ and X₀. Indeed these
are sub-bimodules, Y₀X=YX₀=0, and the remaining products stay in the
displayed sums. Then as algebras with labelled idempotents,

    L(D(A)) ≅ A⁺,           D(L(A)) ≅ A⁻.                    (2)

In particular A is in the image of L iff Y₀=0, and in the image of
D iff X₀=0. If A is in the image of L and X is projective as a right
S-module, a complete Σ⁺(A) suffices to obtain A as the left mutation
endomorphism algebra of an algebra with complete fan. The dual
assertion uses D and a projective left S-module Y.

## 1. A projective-cover formula

Write Q=fA and choose a minimal left add(Q)-approximation
d:eA→M. Then P=Hom_A(M,Q) is a left S-projective, and

    π:P→Y,     p↦pd

is a projective cover. Indeed Hom_A(−,Q) identifies add(Q)
contravariantly with the projective left S-modules. Approximation
gives surjectivity, and left minimality gives minimality. Set
H=ker π and P*=Hom_S(P,S). Use the following local ring

    C={(r,h)∈R × End_S(P)ᵒᵖ : π(h(p))=π(p)r for every p}.

Projection onto R is surjective by projectivity. The kernel consists
of maps into H⊆rad P, so is nilpotent. Put

    B = [ C   P* ].
        [ H    S ]

Here C acts on H on the right by h and on P* on the left by
precomposition with h. Use the natural S-actions, and the products

    yx=x(y),           xy=(0, p↦x(p)y)        (x∈P*, y∈H).     (3)

Then

    Σ⁻(L(A)) = Σ⁻(B).                                       (4)

In particular if Y is left projective, this half consists of the
cones of Σ(S) and their cones to −e_i. In general (4) gives a
criterion for completeness together with AHIKM. If Σ(A) is complete,
L(A) has complete fan iff the indicated negative half of B covers
its half-space.

To prove (4), first use the subalgebra A' with X=0, keeping R,S,Y.
The approximation d uses exactly the same entries. In the mutation
complex T=[eA→M] in degrees −1,0 the maps out to Q are precisely
p∈H. The maps from Q are Hom_A(Q,M)=P* modulo the maps d u with
u:Q→eA. With X=0 the latter maps vanish. Chain endomorphisms are
pairs (r,b) with bd=dr, corresponding to C via h(p)=pb. With X=0
there are no homotopies on these pairs either. Composition with the
maps to and from Q gives exactly (3), so B=L(A').

For A itself, maps T→Q and maps Q→Q are unchanged. There is a
surjection B→L(A) on these four blocks, now factoring out the maps
d u from Q to T and the null-homotopic pairs (td,dt) with
t:M→eA. The chain-map multiplications before these quotients are the
same as for A'. The kernel on C lies in its radical since td∈rad R.
On the block P* the kernel is off-diagonal. In a sign with i negative,
neither kernel block contributes to the positive-to-negative Peirce
space. On the negative diagonal they annihilate that space on the
right, since p d=0 for p∈H and the other incoming entries are in S.
Thus the sign quotient criterion gives (4).

Even the action of R can be replaced by its image on Y if Y≠0.
Passing from C to the induced lift ring deletes a radical kernel
acting trivially on H and P*. When Y=0 the stated projective case
already applies. The formula can be iterated. At each new step the
incoming module is exactly the next syzygy over the unchanged corner
S, and its right action is the restriction of the lifts in C. The
homotopies above act by zero on H.

## 2. Right mutation followed by left mutation

For this proof let d:M→eA be a *right* minimal add(Q)-approximation.
Write T=[M→eA] in degrees 0,1. Its projection u:T→M represents
a minimal left add(Q)-approximation in the homotopy category. In
fact every map T→Q has a representative M→Q. If b u=u then
b−1=t d for some t:eA→M, a radical map since eA is not a summand
of M. Thus b is invertible.

The category add(T⊕Q) in this homotopy category is equivalent to the
projectives over D(A) via Hom(T⊕Q,−). For the next mutation form
W=[T→M], differential u in degrees −1,0, **in complexes over this
additive category**. In the outer homotopy category we now calculate
End(W⊕Q). At the inner level we use the following descriptions.

* Maps Q→T are maps a:Q→M with da=0, without homotopy ambiguity.
  The same holds with M as domain in place of Q.
* Maps T→Q are maps M→Q modulo those of the form y d with
  y:eA→Q. The same holds with target M in place of Q.
* Endomorphisms of T are pairs (b,r) with db=rd, modulo the pairs
  (t d,d t) with t:eA→M.

The outer Q-corner is S. Outer maps W→Q are maps c:M→Q
with cu=0 in the inner category, hence are exactly the maps y d,
identified with Y/Y₀ because every x:Q→eA factors through d.
Outer maps Q→W are maps a:Q→M modulo the kernel of a↦d a.
Thus they are identified with X by d a.

For r∈R choose h:M→M with d h=r d. Such h exists by right
approximation. Send r to the outer endomorphism of W given by

    ([h,r], h).                                               (5)

Brackets in the first component denote the inner homotopy class.
This is independent of h. A change by b with d b=0 comes from the
outer homotopy M→T represented by b, since composing it with u in
the two orders gives ([b,0],b). The assignment is a ring map.
It is onto. For any outer endomorphism ([b,r],h) the commutation
condition says h−b=t d. Replace (b,r) by (h,r+d t), which represents
the same inner morphism, to obtain (5).

If (5) is null-homotopic, comparison of second components forces the
outer homotopy to be represented by h with d h=0. In the first
component one then needs [h,r]=[h,0], equivalently r=d t with
t d=0. Such t are precisely the maps with every component in Y₀.
Their composites d t span XY₀. For the reverse inclusion in this last
equality, factor each x through d and use y d=0 for y∈Y₀.
Conversely if r=d t and t d=0, take h=0 in (5). Its class vanishes.

The identifications respect multiplication. For x=d a and the
class of y, one order gives y d a=yx in S. In the other order
the outer pair is (0,a y d), which is (5) for xy since
[a y d,d a y]=0 by the inner homotopy a y. The R-actions follow
from d h=r d and the S-actions from composition with Q. This proves
the first formula of (2). Opposite algebra and complex duality give
the second.

## 3. Consequences

For every L(A), the incoming H embeds in Hom_{Sᵒᵖ}(P*,S)
by evaluation, since P is projective. The discarded maps d u in
§1 all annihilate H, so this embedding still tests products against
the actual outgoing block of L(A). Thus its Y₀ is zero. Conversely
if Y₀ vanishes in A then (2) realizes A as L(D(A)). The opposite
argument gives the assertion for D. In particular

    L D L = L,          D L D = D

up to labelled isomorphism. Also A→A⁺ preserves Σ⁺. In each such
sign its kernel lies outside the cross block and the positive
diagonal portion kills that block, by Y₀ X=0. Similarly A→A⁻
preserves Σ⁻.

Finally, the outgoing block of D(A) is the kernel of the projective
cover Hom_A(Q,M)→X in §2. If X is right projective it vanishes.
Hence the positive half of D(A) is coned from the S fan to e_i.
If Σ⁺(A) covers its half-space, then Σ(S) covers the coordinate
section and the negative half of D(A) is complete as a half by AHIKM
and (2). This proves the asserted completeness of the starting
algebra, and the dual case follows by taking opposites.
