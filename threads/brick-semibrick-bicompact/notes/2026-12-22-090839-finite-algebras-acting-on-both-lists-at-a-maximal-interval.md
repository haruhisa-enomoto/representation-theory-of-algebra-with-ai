# Finite algebras acting on both lists at a maximal interval

Date: 2026-12-22T09:08:39+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional E-finite over any field k. Fix a
maximal interval I=[u,s] in tors A avoiding functorially finite
classes. Write W=s∩u^⊥, f=s^⊥ in mod A and D for k-duality.
Use the [two lists of labels](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md)

    N = {nonzero Y∈f : all proper quotients are in s},
    P = {nonzero X∈u : all proper submodules are in u^⊥}.

Pass to B=A/J_I with the [common annihilator](2026-12-22-073844-annihilator-ideals-of-infinite-labels-and-corank-under-algebra-quotients.md)
of the two lists. This retains both lists and the corank.
In this note we write u,s,W,f for the **restricted** categories.
In particular W here means W∩mod B. Both lists have arbitrarily
long members, where length comparisons use k-dimension.
Every sufficiently long member of either list is faithful over B.
Thus B∈f and D(B_B)∈u by [evaluation](2026-12-22-074005-invariance-of-infinite-almost-torsion-bricks-under-surviving-algebra-quotients.md).

## The construction

Take the product of Endₖ X over representatives X on the two
lists and divide by the ideal of families zero on all sufficiently
long members. Write Ω for this algebra. We have B⊆Ω. Call a
finite-dimensional unital subalgebra C⊆Ω containing B a stage if

    C/B ∈ u,            D(C/B) ∈ f,                              (1)

using the left and right B-actions respectively. We prove:

* Every stage is properly contained in another one. The sum
  of two stages is a stage.
* Every stage acts faithfully on **each** sufficiently long
  member of **either** list. There is just one such action
  extending B on each of these members.
* The simple C-modules restrict to members of P, members
  of N or W-simples. There is at least one of each of the
  first two kinds. For each restriction the action is unique.
  A finite module with any of these actions has the same
  endomorphisms over B and C.

This extends the [operator method of Claim 95](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md).
The possible W-simples and the distinction between the two
endpoints are essential here. We do not assume minimal rank,
minimal dimension, a splitting field or rational independence
of any weight. The only use of silting below is in the finite
enlargement lemma. All algebras act on the left.

## The two lists detect actions

Every fixed N₀∈N embeds into every sufficiently long member
of either list. Dually every fixed P₀∈P is a quotient of
every sufficiently long member. Indeed Hom from N₀ has at
least linear growth on both lists by the two-list theorem
and [interpolation](2026-12-22-025235-interpolation-of-torsion-classes-by-functorially-finite-ones.md#finite-estimates).
A nonzero map to a negative is monic. For a large positive
X write 0→L→X→X′→0 with L∈W of bounded dimension and X′
simultaneously positive at both ends, as in that theorem.
Any nonmonic map N₀→X has image in s so has zero composite
to X′, since |X′|>|N₀| and a nonzero map from s to X′
would be epic. The space of maps into L has bounded dimension,
proving the assertion. Use finite duality for P₀.

Fix C. By finite dimension its multiplication table and the
prescribed B-action hold on all sufficiently long members
using any common lifts of a basis. For C-modules Y,Z the
defect of C-linearity of a B-map a:Y→Z is the B-map

    (C/B)⊗_B Y → Z,       (c+B)⊗y ↦ c a(y)−a(cy).

It vanishes if Y∈s or Z∈u^⊥ by (1). Also for any Y
sufficiently long on either list (C/B)⊗_B Y=0, by testing
against D(C/B)∈f. Maps from negatives to a fixed member
of f must be monic or zero, and positives are in u. Dually
Hom_B(C/B,Z)=0 for all sufficiently long Z on either list.
In particular all the action uniqueness assertions follow.

Choose finitely many sufficiently long members on which the
combined C-action is faithful. This is possible beyond any
fixed threshold by the definition of Ω and finite dimension.
Each negative so chosen embeds into each sufficiently long
member and each chosen positive is a quotient of it. The
defect tests show that these are C-maps. Hence faithfulness
holds on **each** member eventually. In particular C∈f and
D(C_C)∈u on restriction, by faithful evaluation using one
negative and one positive.

A B-submodule in s of any C-module is C-stable: the action
modulo that submodule factors through the same zero tensor.
Dually the kernel of any quotient in u^⊥ is stable. Thus
the ordinary torsion decompositions for u and s restrict
to mod C. The same arguments force a simple C-module with
nonzero u-radical to belong to P on restriction, one with
nonzero s-free quotient to belong to N, and all others to be
W-simple. A faithful long negative has a simple C-submodule
necessarily of negative kind, and dually a faithful long
positive gives a positive simple. The defect argument gives
the endomorphism assertion.

Finally the product of two stages modulo their sum factors
through the tensor over B of their quotients by B, zero
by (1). Thus the sum is an algebra, and (1) follows by
quotient closure on the respective sides.

## A finite enlargement lemma

We give details of this step to handle nonsplit fields,
nonbasic algebras and arbitrary W. Take a [separator](2026-12-22-063043-wide-intervals-and-multiplicities-of-simples-in-the-tilted-heart.md)
θ, zero on W, strictly positive on nonzero u, strictly
negative on nonzero f. Thus u is given by strictly positive
weights of all nonzero quotients, s by nonnegative weights.
Use real projective coordinates, so a projective P represents
the function dimₖ Hom(P,−). They give all weights, also in
the nonsplit case. Denote by i the homomorphism on projective
groups induced by C⊗_B−. Let

    b(x,y) = (i x)[i y],

using the ordinary composition class of the projective
combination in the second argument. Its matrix is rational,
and iθ≠0 by evaluation on any long negative carrying the
C-action.

Here are the two facts about nearby weights needed for the
argument.

1. b(θ,θ)>0.
2. There are functorially finite torsion classes α⊆β in
   mod C with

       α|_B ⊆ u,       (β^⊥)|_B ⊆ f,

   containing all sufficiently long members of both lists
   in H=β∩α^⊥ with their C-actions. There are rational g,h
   arbitrarily close to θ such that α and β are their
   respective strict torsion classes on restriction, with
   b(g,h)>0. A positive multiple of i h is represented by
   a classical tilting module M generating β. The opposite
   statement holds for α^⊥ and −g under projective duality.

The last assertion uses a tilting module of projective
dimension at most one. We verify the facts, using the
arbitrary-field silting preliminaries
(Section on the fan and stability, in particular the basis
theorem, completion and Proposition labelled prop:covered-indep).
For every integral x sufficiently close in direction to θ
let R be the two-term presilting of class x over B. By
strict inequalities on the finitely many quotient classes,
C/B and D(C_C) belong on restriction to the strict torsion
class of x. Thus

    Hom(R,(C/B)[1])=0=Hom(R,D(C_C)[1])

in the derived category. In fact to test this vanishing one
can also use the cokernel of Hom on the differential, or
the nonnegative quotient test for the weak torsion class.

Then C⊗_B R is presilting. Indeed the tensor triangle from
B→C and derived adjunction reduce the assertion to the
vanishing of Hom(R,((C/B)⊗_B R)[1]). For this use the two
terms of the tensor complex, finite summands of sums of
C/B in degrees −1,0. The second displayed vanishing shows
that the differential after extension to C is monic, by
testing it against the injective cogenerator. The induced
class i x is nonzero sufficiently near θ. Thus b(x,x) is
the positive endomorphism dimension by the Euler formula.
This holds on all nearby rational directions by scaling.
If b(θ,θ)=0, nonnegativity in a neighborhood would put θ
in the kernel of the rational polar form, giving rational
zeros arbitrarily close, impossible. This proves 1.

For 2 choose nearby rational g,h respectively strictly below
and above θ on **every ordinary B-simple**, and in the interiors
of full silting cones. This is possible by E-finiteness and
completion, by small perturbation of rational choices. We use
positive multiples giving integral classes. Their induced
complexes are silting by thick generation, so the corresponding
classes are interior also for C. The torsion classes over C
are exactly the strict quotient tests over B on restriction:
indeed Hom from the induced complex to a module shifted by
one is computed by adjunction, and for a full silting complex
this vanishing is the strict torsion test. Alternatively the
u-type submodule argument above applies to these torsion
radicals, since D(C/B) has strictly negative values on all
nonzero submodules for both nearby weights. Their free
classes are also the restricted ones, by this stability.
This proves the inclusions and order. For long labels use
a finite generator of the lower torsion class and a finite
cogenerator of the upper free class over B. Maps from
the former to long labels vanish since it lies in u, and
those from long labels to the latter vanish since it lies
in f, by the same length arguments as before. The induced
complex at h gives the stated M by monicity. For the dual
argument at g, C and D(C/B) on restriction belong to f,
so that projective duality over C followed by shift gives
a complex with monic differential on the opposite side,
with class represented by −g in dual coordinates. The
torsion class there is D(α^⊥). Finally b(g,h)>0 for
sufficiently close choices by 1.

## Enlarging by natural operations

Take α,β,H as above. Write S for the algebra of natural
endomorphisms of the underlying k-space functor on H.
Here are the needed [interval algebra](2026-12-07-052430-the-algebra-of-natural-operators-on-an-interval-of-torsion-classes.md)
and [relative bimodule](2026-12-07-055502-the-relative-bimodule-of-an-interval-algebra.md)
arguments in this generality. Write bar for the quotient
by the α-radical. For a finite projective C-module Q take
a coresolution

    0 → Q → M₀ → M₁ → 0             with M_j∈add M.

Indeed take a left add M approximation Q→M₀. Its cone
L is two-term in projectives. We have Hom(L,M[1])=0 by
approximation, Hom(M,L[1])=0 and Hom(L,L[1])=0 by the
triangle, since maps from two-term projectives to Q[2]
vanish. Thus L∈add M by the silting summand count. Taking
cohomology gives the coresolution.

On H the functor Hom_C(Q,−) has a presentation by the
representables of M̄₁ and M̄₀, since Ext¹_C(M,β)=0. Thus
the natural transformations from this functor to the underlying
space functor are exactly the elements of

    K_Q = ker(M̄₀ → M̄₁).

This uses M̄_j∈H. In particular S=K_C is finite-dimensional,
with the identification C-linear on the left, and C→S
is the natural comparison of kernels. It is injective by
faithfulness on a long negative. The map M̄₀→M̄₁ is epic,
so the snake lemma gives S/C∈α. Also S∈α^⊥. Use the dual
argument over the opposite algebra for D(S/C)∈β^⊥, noting
that duality reverses composition of the natural operations.

If S=C we obtain a contradiction as follows. By additivity
on projectives and naturality under maps among them, K_Q
would equal Q under the comparison for every Q. On the
basis of indecomposable summands of M in the projective
group define a linear map to the composition group by
sending each summand to the class of its bar quotient.
The coresolutions and K_Q=Q show that this map sends
every projective to its ordinary class. Hence [M̄]=[M].
But M̄∈α^⊥ has nonpositive g-weight, whereas the g-weight
of M is a positive multiple of b(g,h). This proves S≠C.

Restrict the actions of S to the long labels in H and take
their image C′ in Ω. It contains C, and (1) holds for C′
by the bounds on S/C and D(S/C), followed by extensions.
If C′=C, the kernel of S→C′ would be isomorphic on the
left over C to S/C∈α, yet be a submodule of S∈α^⊥.
It would be zero, contradicting S≠C. This proves strict
enlargement and finishes the construction.
