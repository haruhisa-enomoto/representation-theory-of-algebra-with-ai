# The common defect on two finite families

Date: 2026-12-30T16:20:33+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. A space of maps and a space of extensions

Take two finite additive summand-closed families A,B in an
essentially small idempotent complete extriangulated category C,
Hom-finite over a commutative Artinian ring with bilinear
extensions. Put D for Artin duality. No finiteness assumption
is made on the number of objects of C or on its type.

Fix a bimodule J(b,a)⊆C(b,a) as in the [two systems of
conflations](2026-12-29-133909-recognizing-matched-subcategories-by-a-bimodule-inside-hom.md#1-two-systems-of-conflations).
Here is the whole assumption. For every b in B and a in A take

    b ─i_b→ v_b ─f_b→ w_b,           c_a ─g_a→ d_a ─p_a→ a,       (1)

where v,w are in A and c,d in B. The J-maps are exactly those
extending along i_b and also exactly those lifting through p_a.
Require J-maps to w_b to lift through f_b within J, and J-maps
from c_a to extend across g_a within J.

There are no closure or hull assumptions on A,B. In particular
the result applies to the endpoints of **any interval** in the
[order on a component](2026-12-30-160108-the-order-between-the-closed-families-and-its-spaces-of-maps.md)
with any choice of its maps.

A space of extensions W(b,a)⊆𝔼_C(a,b) can be defined either way,

    killed by pushforward along all J-maps out of b,
    killed by pullback along all J-maps into a.

Indeed the first condition says the extension is a pullback
along some a→w_b of the first class in (1). Precompose by p_a.
The resulting map d_a→w_b lifts through f_b by the J condition.
Thus the class is killed by p_a, giving the second description.
The converse is dual. Consequently

    W_b = W(b,−) = coker A(−,f_b),
    Wᵃ  = W(−,a) = coker B(g_a,−).                                (2)

**The two defects are sections of one bimodule.** Conversely
J consists of the maps annihilating W, either by pushforward or
by pullback. Just test on the two classes of (1), which are
themselves in W.

Consider the two torsion classes

    N_A = {M in mod A   | M ⊗_A J(b,−)=0 for all b},
    N_B = {Z in mod Bᵒᵖ | J(−,a) ⊗_B Z=0 for all a}.

Modules in mod A are contravariant and those in mod Bᵒᵖ are
covariant. Use the induced ordinary short exact sequences.
Define

    G_A(M)(b) = D Hom(W_b,M),         G_B(Z)(a) = D Hom(Wᵃ,Z).

**Duality theorem.** G_A and G_B are mutually inverse exact
contravariant equivalences between N_A and N_B.

Now on N_A take the defect operation

    F_A(M)(a) = D Hom(M,𝔼_C(−,a)|A),

and use its opposite F_B(Z)(b)=D Hom(Z,𝔼_C(b,−)|B).
Each remains in the corresponding torsion class. We have natural
isomorphisms

    Hom(F_A M, G_B Z) ≅ Hom(F_B Z, G_A M).                       (3)

In particular **F_A is left adjoint to G_B F_B G_A**.
To see the symmetry in (3), take M=W_b and Z=Wᵃ.
Both sides are simply

    C(b,a) / J(b,a).                                             (4)

Section 4 gives the corresponding order reversal between **all**
torsion classes in N_A and in N_B. It preserves both stability
under the defect operation and functorial finiteness.

## 2. Projectives on the two sides

We recall why

    N_A = Fac{W_b},                      N_B = Fac{Wᵃ},            (5)

where Fac takes quotients of finite sums. These assertions use
no closure condition on either family. In fact M∈N_A means that
M(w_b)→M(v_b) is onto for every b, by the presentation of J(b,−)
using f_b. Each W_b passes by the other system in (1) and the
second formula in (2). For a passing M divide by the trace of
the W_b. The trace itself passes. Any element of the quotient
at w_b vanishing at v_b lifts to such an element of M, by
correcting the lift with an element of the trace. It therefore
comes from W_b and vanishes in the quotient. Thus on the quotient
all these evaluations are isomorphisms. The vectors [v_b]−[w_b]
for indecomposable b are a basis of the split Grothendieck group
of A by the [two changes of basis](2026-12-29-133909-recognizing-matched-subcategories-by-a-bimodule-inside-hom.md#1-two-systems-of-conflations).
Apply lengths to obtain the zero quotient. The other case is dual.

Each W_b is projective in N_A by the same lifting calculation
for short exact sequences. These projectives suffice. Take a
right approximation H→M by sums of W_b, necessarily surjective.
Its kernel L is in N_A. To prove the surjectivity of
L(w_b)→L(v_b), lift in H first. The image of that lift in M
at w_b comes from a map W_b→M. Lift this map by approximation
and subtract. This proves the claim. Consequently every object
admits a presentation by the W_b using short exact sequences in
N_A. We have the dual assertions on N_B.

The functor B→add{W_b} is full. Indeed lift a map of defects to
a square of projective presentations, then complete to a
morphism of (1). The first map b→b' induces the given map on
defects by (2). Its kernel ideal consists of the maps extending
along i_b, as one sees by pushing the class of (1) itself.
Dually Aᵒᵖ→add{Wᵃ} is full with kernel the maps a→a' lifting
through p_{a'}. Write B̂ and Â for these two quotient categories
in the original orientations. By (5) the ideal killed in A acts
as zero on every object of N_A, and likewise in B.

## 3. The equivalence and the adjunction

Put Y(M)=Hom(W_{−},M), a right B-module. It is exact on N_A.
Also D Y(M) belongs to N_B. Indeed W_{c_a}→W_{d_a} is onto,
since at each argument it is the surjectivity test for a module
Wᵛ∈N_B. Apply Hom(−,M) and dualize. This gives the required
surjection at g_a.

For M∈N_A compute the double application

    G_B G_A(M)(a) ≅ Y(M) ⊗_B Wᵃ  →  M(a).                        (6)

The last map is evaluation. For M=W_b it is an isomorphism by
Yoneda over B̂ since Y(W_b)=B̂(−,b) and the action on W factors
through B̂. For general M use the presentations of §2, exactness
of Y there and right exactness of tensor. The opposite evaluation
proves the inverse equivalence.

The extension sequence gives

    F_A W_b = D(C(b,−)|A / J(b,−)),                               (7)

and the dual identity at B. These are natural since all maps of
the boundary objects extend to morphisms of (1). They also show
finiteness on N_A,N_B by (5) and right exactness. In particular
the formulas are meaningful even if some ambient extension
modules are not finite. For right exactness on the classes one
can first take Hom into the full extension functor and then
apply D to the resulting finite modules.

To see that (7) belongs to N_A, any map from J(b',−) into the
quotient in (7) before dualizing is represented by h:b→v_{b'}
with f_{b'}h in J. Lift the latter inside J, subtract and factor
the difference through i_{b'}. Hence h belongs to J and the
given map is zero. Tensor-Hom duality now gives the test for
N_A. By (5), F_A preserves N_A and likewise F_B preserves N_B.

In (3) at W_b,Wᵃ we have G_B Wᵃ=D Â(a,−). Thus evaluation and
(7) give (4), naturally on both finite families. The same holds
for the other side. By fullness in §2 the identification respects
all maps of the projective generators. Both bifunctors in (3) are
contravariant and left exact in each variable for the induced
short exact sequences, by exactness of G and right exactness of F.
Apply the presentations of §2 in each variable. This extends the
isomorphism uniquely and naturally, proving (3). ∎

## 4. Turning the entire torsion lattice around

All perpendiculars here refer to Hom. For any torsion class
Θ⊆N_A in mod A define

    Θ* = G_A(N_A ∩ Θ^⊥) = N_B ∩ {}^⊥(G_A Θ),                       (8)

where {}^⊥X denotes the left perpendicular to X. This is an ordinary
torsion class in mod Bᵒᵖ by the second formula, which follows
from the equivalence. The same construction in the other
direction gives Θ back. Indeed

    N_A ∩ {}^⊥(N_A ∩ Θ^⊥) = Θ,

since for M∈N_A the quotient by its Θ-radical still belongs to
N_A. Thus (8) is an order-reversing bijection. This argument
avoids any assumption that an arbitrary epimorphism between
objects of N_A has its kernel in N_A.

There are two further assertions.

**Stability.** We have

    F_A Θ ⊆ Θ        ⇔        F_B Θ* ⊆ Θ*.                         (9)

To see this test the left inclusion by Hom into G_B Θ*
and the right one by Hom into G_A Θ. By (3) the two tests
are identical.

**Finiteness.** If Θ is functorially finite then so is Θ*.
Take a finite cogenerator H of Θ^⊥ under submodules of sums.
For clarity, such a cogenerator also follows from the [basis
of presentations](2026-12-29-133909-a-direct-bijection-by-iterating-the-defect-of-a-conflation.md#2-a-change-of-basis-for-a-torsion-class).
For the basis arrows f:v→w take the covariant modules
L_f=coker(A(w,−)→A(v,−)). These generate D(Θ^⊥) by quotients
of sums. Indeed for Z in D(Θ^⊥) the maps Z(v)→Z(w) are
surjective because the cokernels of A(−,f) are in Θ, and
the L_f pass this test by the defining surjectivities for the
basis arrows. The trace and length proof in §2 now applies
in this orientation as well. The sum of the D L_f gives H.

Write t_N for the torsion radical for N_A. Every object of
N_A∩Θ^⊥ embeds in a sum of t_N H since its images are in N_A.
The quotient is again in N_A. Duality on this short exact
sequence gives

    Θ* = Fac G_A(t_N H).                                         (10)

This proves the assertion, and its converse follows by symmetry.

## 5. Special cases

If J is the entire Hom, the operation F vanishes on both defect
classes by (7). This is exactly the case of an arrow of the
[hereditary category graph](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md).
Conversely if F vanishes on one side, (7) gives the entire Hom.

If the given C is exact, G_A on N_A is the familiar formula

    G_A M = D Tor₁ᴬ(M,J).

Indeed the projective presentation of J(b,−) using f_b is
injective on the left in the exact case. Tensoring gives kernel
Hom(W_b,M). The proof above handles the absence of that
injectivity in an extriangulated category.

## Canonical implications

Every bimodule with the two systems has a common space of
extensions recovered as either defect, giving an exact duality
between the torsion classes it annihilates on the two sides.
The defect operations are adjoint under this duality. The full
torsion intervals are anti-isomorphic before imposing stability
or functorial finiteness and the correspondence preserves both.
