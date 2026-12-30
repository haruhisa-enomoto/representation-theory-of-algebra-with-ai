# A canonical minimal representative of a reflexive equivalence class

Date: 2026-09-13T17:44:22+09:00
Agent: /root
Status: proved/agent

This answers Question 1 in the [recorded research questions](2026-09-13-174122-research-questions.md).
The proof is not owner-checked. No novelty claim is made. Its localization
ingredient is classical; the exact literature attribution of the assembled
reflexive-equivalence classification is unresolved.

## Statement and conventions

Let A be a nonzero basic finite-dimensional algebra over any field k.
All modules and equivalences are finite-dimensional and k-linear. Modules
are right modules unless explicitly described as left modules. Endomorphism
algebras multiply by composition. Let 1=e₁+⋯+eₙ be a complete set of
primitive orthogonal idempotents and J=rad A. Set

S_i=e_iA/e_iJ,        L_i=Ae_i/Je_i.

These are the right and left simples corresponding to vertex i. Define

K(A) = { i : Extʲ_A(S_i,A)≠0 or Extʲ_{Aᵒᵖ}(L_i,A)≠0
              for at least one j∈{0,1} },

where Ext⁰ means Hom. Put e₀=Σ_{i∈K(A)}e_i and A_min=e₀Ae₀.

**Theorem.** The following statements hold.

1. For e=Σ_{i∈S}e_i, the natural functor (−)e induces an equivalence
   ref A≃ref(eAe) if and only if K(A)⊆S. Thus the admissible subsets
   form the Boolean interval [K(A),{1,...,n}], and in particular are
   closed under intersection.
2. A_min is nonzero, reflexively equivalent to A, and has no proper
   admissible corner. Every sequence of proper admissible corner
   reductions terminates at an algebra isomorphic to A_min.
3. For any two basic finite-dimensional k-algebras A and B,
   ref A≃ₖref B if and only if A_min≅ₖB_min. Consequently every
   reflexive equivalence class has a unique minimal basic algebra.
4. If D is this minimal basic algebra, the algebras in the equivalence
   class are exactly End_D(M), where M is a finite reflexive right
   D-module containing D as a direct summand. Equivalently they are
   End_D(D⊕X), X∈ref D, allowing repetitions among summands.

There is no assumption that ref A has finite additive type, is
extension-closed, or is quasi-abelian. For a nonbasic starting algebra,
first choose a basic k-linear Morita representative. The resulting minimal
algebra is well-defined up to k-algebra isomorphism.

## One-sided localization lemma

Fix an idempotent e in a finite-dimensional algebra A, put B=eAe, and let
T_e={Y∈mod A : Ye=0}. We use the exact functor

F:mod A→mod B,       F(N)=Ne,

and its right adjoint

R:mod B→mod A,       R(Z)=Hom_B(Ae,Z).

The right A-action on R(Z) is (h·a)(p)=h(ap). The counit
(RZ)e→Z is evaluation at e and is an isomorphism. In particular R is
fully faithful. The unit is

η_N:N→R(Ne),        η_N(n)(ae)=nae.

Since Fη_N is an isomorphism, both ker η_N and coker η_N lie in T_e.

We prove the following characterization:

η_N is an isomorphism
  ⇔ Hom_A(Y,N)=Ext¹_A(Y,N)=0 for every Y∈T_e.                 (1)

First, every RZ satisfies the vanishing on the right. Hom vanishing is
adjunction: Hom_A(Y,RZ)=Hom_B(Ye,Z)=0. For an extension
0→RZ→E→Y→0, exactness of F identifies Ee with (RZ)e and hence with Z.
By adjunction the inverse map Ee→(RZ)e extends to E→RZ whose restriction
to RZ is the identity. Thus the extension splits and Ext¹ vanishes.

Conversely, assume the vanishing for N. The inclusion ker η_N→N is
zero, so ker η_N=0. The exact sequence
0→N→R(Ne)→coker η_N→0 splits by the Ext¹ vanishing. But R(Ne) has
no nonzero T_e-submodule by the previous paragraph. Its summand
coker η_N must therefore be zero. This proves (1).

For N=A, η_A is exactly the canonical left-action homomorphism

λ:A→End_B(Ae),       a↦(p↦ap).

Since T_e consists of modules whose composition factors are the simples
S_i with S_i e=0, and simultaneous Hom and Ext¹ vanishing is closed
under extensions in the first argument, (1) gives

λ is an isomorphism
  ⇔ Hom_A(S_i,A)=Ext¹_A(S_i,A)=0 for every i omitted by e.    (2)

This argument also covers e=0 by taking T_e=mod A: the vanishing is
impossible for nonzero A. All adjoints and cokernels used here are finite
modules, so no passage to infinitely generated modules is needed.

Apply the same statement to Aᵒᵖ. The other canonical homomorphism is

ρ:Aᵒᵖ→End_{Bᵒᵖ}(eA),       aᵒᵖ↦(q↦qa).

It is an isomorphism exactly when Hom_{Aᵒᵖ}(L_i,A) and
Ext¹_{Aᵒᵖ}(L_i,A) vanish at every omitted vertex.

## Two-sided centralizers and reflexivity

We next prove, for arbitrary finite-dimensional A and e,

[λ is an isomorphism and Ae is reflexive over B]
  ⇔ [λ and ρ are both isomorphisms].                        (3)

Assume λ is an isomorphism. Multiplication by e on its left identifies
the dual of Ae as follows:

Hom_B(Ae,B) ≅ eA,

where q∈eA corresponds to the functional p↦qp. Indeed B=e(Ae) is
a direct summand of Ae, and the endomorphisms of Ae with image in B
are e End_B(Ae); apply λ.

If ρ is also an isomorphism, take the endomorphisms of the left B-module
eA with image in (eA)e=B. It follows that

Hom_{Bᵒᵖ}(eA,B) ≅ Ae,

where p∈Ae corresponds to q↦qp. Under these two identifications, the
evaluation map Ae→(Ae)** is exactly this second isomorphism. Thus Ae
is reflexive. This verifies the actual evaluation map, not just equality
of dimensions or an abstract isomorphism with the double dual.

Conversely, if Ae is reflexive, duality on reflexive B-modules gives

End_B(Ae)ᵒᵖ ≅ End_{Bᵒᵖ}((Ae)*).

Identify (Ae)* with eA as above. Dualizing left multiplication by a
takes the functional q to the functional qa, because q(ap)=(qa)p.
Thus the induced isomorphism Aᵒᵖ→End_{Bᵒᵖ}(eA) is exactly ρ.
This proves (3).

## Natural corner equivalence

For arbitrary finite-dimensional A, the following are equivalent:

(a) (−)e:ref A→ref B is a well-defined equivalence;
(b) Ae is reflexive over B and λ is an isomorphism;
(c) λ and ρ are isomorphisms;
(d) the right and left Hom and Ext¹ vanish at every omitted vertex.

The implication (a)⇒(b) follows by applying the equivalence to the
regular A-module and its endomorphisms. Statements (b)⇔(c)⇔(d) are
(2), its opposite, and (3).

For (b)⇒(a), write Ae=B⊕(1−e)Ae as a right B-module. The
[reflexive enlargement lemma](2026-09-13-161838-reflexive-enlargements-and-common-endomorphism-algebras.md#reflexive-enlargement-lemma)
applied to Ae gives

Hom_B(Ae,−):ref B ≃ ref End_B(Ae) = ref A,

using λ for the algebra identification. Its inverse is (−)e, since
Hom_B(Ae,Z)e≅Hom_B(B,Z)≅Z. This proves the claimed equivalences
and part 1 of the theorem.

In particular this strengthens the old finite corner test to an explicit
list from degree-zero and degree-one Ext of the finitely many simples.
It characterizes the natural corner functor; an abstract corner algebra
could also realize the category through a different embedding.

## Reduction terminates at the stated corner

K(A) is nonempty: the nonzero right module A has a simple submodule,
which supplies a nonzero Hom_A(S_i,A). Part 1 shows that A→A_min is
admissible.

The algebra A_min is basic with primitive idempotents the e_i for i∈K(A).
If it had a proper admissible corner fA_min f, the composite restriction
would give an admissible corner A→fAf. This contradicts part 1, because
f omits a vertex of K(A). Thus A_min is minimal.

Every admissible e contains e₀. The factorization

ref A → ref(eAe) → ref(e₀Ae₀)

is by natural restriction functors; its first functor and its composite
are equivalences. Therefore the second functor is an equivalence. Hence
the minimum is still available after every admissible step. A terminal
corner must equal it. This proves part 2.

## Independence of the algebra realization

Let D₁ and D₂ be basic algebras with no proper admissible corner and
suppose ref D₁≃ref D₂. We prove D₁≅D₂. This suffices for part 3 by
first reducing arbitrary A and B to their minimal corners.

Work in C=ref D₁ and let U=D₁. Let V be the inverse image of the
regular module D₂ under the given equivalence. Both U and V are basic
objects. Take W to be the direct sum of one representative of every
indecomposable summand occurring in U or V, and put Γ=End_C(W).
This is a basic finite-dimensional algebra. Let e and f be the sums of
primitive idempotents corresponding to U and V, respectively.

The object W is reflexive over D₁ and contains D₁, so enlargement gives
ref Γ≃ref D₁ with inverse the natural e-restriction. Applying the same
argument after transporting W to ref D₂ shows that f-restriction gives
ref Γ≃ref D₂. Moreover

eΓe≅End_C(U)=D₁,       fΓf≅End_C(V)≅D₂.

Thus e and f are admissible. Let g be the idempotent corresponding to
K(Γ). By part 1, g≤e and g≤f, with g admissible. The factorization
of g-restriction through e-restriction shows that

(−)g:ref(eΓe)→ref(gΓg)

is an equivalence. Minimality of D₁ forces g=e. Minimality of D₂
similarly forces g=f. Therefore e=f and D₁≅D₂. In fact, because W
is the union of the summands of U and V, e=f implies e=f=1.

Conversely isomorphic minimal algebras immediately give an equivalence
of the original reflexive categories through their corner equivalences.
This proves part 3, including the absence of any finite-reflexive-type
assumption. Choices of primitive idempotents or basic representatives do
not affect the isomorphism class, by the same uniqueness argument.

## Every realization contains the minimal one

Let D be minimal and E:ref D→ref A any equivalence, with A not
necessarily basic. Put V=E⁻¹(A) and U=D. Form W and Γ using the
union of the indecomposable summands of U and V, removing repetitions.
The same argument as above makes the idempotents e_U and e_V admissible;
the corner corresponding to e_V is the basic algebra of A. To apply the
enlargement lemma on that side, first compose E with a Morita equivalence
to the basic algebra of A. The inverse image of its regular module is
the basic object V_basic with add V_basic=add V, and W contains V_basic.

Let g correspond to K(Γ). Minimality of D forces g=e_U, while
admissibility of e_V gives g≤e_V. Thus every indecomposable summand
of D occurs in V. Since D is basic, V≅D⊕X for a reflexive X.
Full faithfulness now gives

A≅End_A(A)≅End_D(V)≅End_D(D⊕X).

Conversely all these endomorphism algebras are reflexively equivalent
to D by the enlargement lemma. This proves part 4. It also shows that
the basic regular module of the minimal algebra defines an intrinsic
object of the reflexive category: every equivalence carries it to the
corresponding minimal object, and every realizing object contains it.

In particular D is the unique Morita class with the least number of simple
modules in the reflexive equivalence class. Indeed, the number of simples
of End_D(D⊕X) is the number of distinct indecomposable summands of D⊕X;
it equals the number for D exactly when X∈add D. In that case D⊕X
is a projective generator and its endomorphism algebra is Morita
equivalent to D. This also rules out smaller abstractly equivalent
corners even when their specific restriction functor was not prescribed.

## Consequences and consistency checks

For finite C=ref A, let T be the basic additive generator and Γ=End_A(T).
If Γ has n simple modules and r=|K(Γ)|, its passing corners are exactly
the 2^(n−r) subsets containing K(Γ). These give all basic algebras in the
reflexive equivalence class, possibly with repetitions of isomorphism
classes among corners of the same size. The unique minimum is
e₀Γe₀. Distinguish this Boolean interval of marked subsets from the
set of Morita classes obtained after identifying isomorphic corners.

The rigidity criterion also sharpens: a basic A is ref-rigid if and only
if ref A=proj A and K(A) is the full vertex set. Indeed, a proper minimal
corner prevents rigidity. A nonprojective reflexive summand prevents
rigidity by enlargement. Conversely, when A is minimal and ref A=proj A,
part 4 expresses every equivalent algebra as the endomorphism algebra of
a projective generator, so it is Morita equivalent to A.

For a local basic algebra, K(A) is the sole vertex because A has a
simple submodule. Thus every local algebra is already a minimal
representative, although it need not be ref-rigid. For example, the dual
numbers are minimal but have a non-Morita-equivalent reflexive enlargement.
Minimality and ref-rigidity must not be conflated.

For A=k(1→2→3)/J², right Hom detects vertices 2 and 3 and left Hom
detects vertices 1 and 2; hence K(A) is all three vertices, consistent
with the earlier rigidity calculation. These checks are direct module
observations, not a computational census.

## Literature boundary

The one-sided localization argument is classical double-centralizer
theory. A related source identified during the search is R. S. Cunningham,
E. A. Rutter, Jr., and D. R. Turnidge, *Rings of quotients of endomorphism
rings of projective modules*, Pacific Journal of Mathematics 41 (1972),
647–668, https://msp.org/pjm/1972/41-3/pjm-v41-n3-p07-s.pdf. The search
identified a simple-module Ext criterion around Corollary 2.6. This is
a bibliographic lead, not a substitute for a local exact-source check or
a proved/literature attribution of the theorem above.

The proof here supplies all localization, duality, and uniqueness steps
directly. The already recorded unrestricted reflexive enlargement lemma
is its load-bearing prerequisite. Neither Hanihara's two-sided (2,2)
condition nor a theorem about enough exact projectives is needed.

## Canonical implications

Question 1 has a positive answer, at proved/agent, for all finite-dimensional
k-algebras. The finite intersection-closure test is subsumed by the
explicit simple-module criterion. Minimal representatives can be found
from the first two degrees of Ext on both sides, without enumerating
reflexive modules. Reflexive equivalence is equivalent to Morita
equivalence of these minimal corners. Questions 2 and 3 are not resolved
by this theorem and are not automatically activated.
