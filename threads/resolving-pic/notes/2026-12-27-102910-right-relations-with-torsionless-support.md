# Right relations with torsionless support in an endomorphism algebra

Date: 2026-12-27T10:29:10+09:00
Agent: Codex /root/hom
Status: proved/agent. No independent audit or owner check.

Over a finite field let A be a basic finite-dimensional algebra, H a basic
module containing A and the basic injective cogenerator, Γ=End_A(H)ᵒᵖ
and F=Hom_A(H,−). Let e be the sum of the Γ idempotents corresponding
to A. Use a complete hereditary pair (C,V) over Γ with every member of C
in the image of F. This situation can be arranged starting with any
contravariantly finite resolving class over A, preserving the difference of
the counts, by [finite additive enlargement](2026-12-26-115644-discrepancy-under-finite-additive-changes.md#adjoining-arbitrary-objects).
In that construction include the ambient injective cogenerator among
the designated projectives, adjoining its missing summands. One can
designate any further finite set of ambient modules at the same time.
There may be additional summands in H.

Put Q equal to the first left perpendicular of C. Write

    0 → C_X → Q_X → X → 0,       C_X ∈ C, Q_X ∈ Q,

for a minimal special Q-precover. Put tX equal to the largest submodule
of X killed by e. Write r(X) for the sum of the images of all maps
from simples to X factoring through C.

**Theorem.** If p=s(Γ)>i=|C∩V|, the right Hom relations of
[the bounded quotient argument](2026-12-27-102910-bounded-extra-summands-after-a-quotient.md)
can be obtained with both tX=0 and r(X)=0 for every support object X.
Every such X and Q_X is torsionless. In particular for every submodule
S⊆X, writing K=ker(Q_X→X/S), the minimal left C-approximation λ of K
is monic. The additional Q-object R=coker λ in that argument now
occurs in a short exact sequence

    0 → Q_X → E → R → 0.

The size bound on R for a simple S remains valid, with no splitting
assumption.

## Proof

F is right adjoint to restriction by e, with eF equal to the identity
up to isomorphism. Indeed Γe and eΓ represent respectively the left
and right adjoints in the tensor and Hom descriptions, and eΓ is H
as a left A-module with its natural right action. For any injective
I over A, F(I) is injective by exactness of restriction, and is
projective since I belongs to add H. Applying F to an injective
copresentation over A gives an injective copresentation of F(Y)
for every A-module Y, by left exactness. Hence

    Hom_Γ(Z,C) = Ext¹_Γ(Z,C) = 0        whenever eZ=0.

In particular the map tQ_X→tX is an isomorphism. Given S⊆tX,
the unique lift of S to Q_X identifies S with a submodule there
disjoint from C_X. From the exact sequence with kernel C_X for
Q_X/S→X/S we get

    Q_{X/S} ∈ add(Q_X/S),         C_{X/S} ∈ add(C_X).

Indeed Ext¹_Γ(Q_X/S,C)=0 by Hom_Γ(S,C)=0 and Q_X∈Q. Also
t(X/S)=tX/S by exactness of restriction.

Use the construction of the bounded quotient argument, enlarging the
list to include the following operations on its indecomposable members.

* At any X with tX≠0 take the summands of X/S for every simple S⊆tX.
* Only at X with tX=0 take the summands of X/S for every simple
  S⊆r(X).

Here are details that ensure finiteness even for simple submodules
with nonzero projections on several direct summands of Q_X.
Begin with the prescribed finite list and all Q-objects up to
the bound on the extra term R for simple S. Close under summands
of minimal Q-precovers and under the first operation only.
This is finite. A Q-precover step weakly decreases length of t
and cannot be followed by a further nontrivial Q-precover step.
A quotient step strictly decreases length of t. The branching
is finite. Fix the resulting finite set of indecomposable Q-labels.

From every t-free module encountered, use the second operation,
then the first until t is zero, and continue. Quotient-only chains
are finite by ordinary length decrease. No new Q-label is needed.
In fact, starting at tX=0 and taking the second operation along S,
we have Q_{X/S} a direct summand of Q_X⊕R by the split case of
the bounded quotient argument, where R is one of the bounded
objects. All subsequent quotients by simples killed by e, up to the
next t-free module, have Q-precovers which are direct summands of

    Q_X ⊕ (R/U),        U⊆tR.

This follows by induction, since tQ_X=0, so a lifted simple in any
summand of the displayed sum is contained entirely in t(R/U)=tR/U.
The summands of R/U again belong to the fixed finite set since
R/U∈Q and its length is bounded by that of R. This proves the
closure assertion.

The dimension count gives the same space bound and auxiliary
equations as before. If t is nonzero on the support, choose a
simple in the t-part of a support object annihilated by all
radical maps into the support, by nilpotence of the radical.
The first operation gives the usual contradiction to a nonzero
coefficient. Now that the support is t-free, use the same argument
on r and the second operation.

Finally, tX=0 means that the unit X→F(eX) is monic, since its
kernel is killed by e and the target has zero t. Thus X embeds
in F(I) for an injective envelope eX→I. The same argument applies
to Q_X since tQ_X=0. Therefore every K as in the statement embeds
in a projective, proving monicity of λ. The pushout sequence
in the statement follows.

## Scope

The support still need not lie in the image of F. Even when
tX=0, the unit need not be onto. Nor does monicity by itself
split the last displayed extension.
