# Selfinjective resolving PIC and approximation-finite coaisles

Date: 2026-10-20T23:29:59+09:00
Agent: /root/nakayama_extension; integrated by /root
Status: proved/agent for the reduction; not independently audited.
Full resolving PIC remains open. This is a selfinjective equivalent-strength
reformulation, not a proof of its selfinjective case.

Let A be a finite-dimensional selfinjective algebra, and let T be its stable
module category. Write [1]=Ω^(-1), ν for the Nakayama equivalence, and
S=ν[-1] for the Serre functor. Orthogonals in this note are Hom-orthogonals
in T, without an implicit quantification over shifts.

## Reduction

The following are equivalent for A.

1. Every contravariantly finite resolving C in mod A satisfies resolving PIC.
2. Every such C is Frobenius, with projective-injectives proj A.
3. Every t-structure on T whose coaisle is contravariantly finite has zero
   heart.

For clarity, a t-structure can be specified by a torsion pair (U,D), where
T=U*D, Hom(U,D)=0, U[1]⊆U, and D[-1]⊆D. The associated heart may be
written U[-1]∩D; changing the indexing shifts this heart but does not
change whether it is zero.

Proof:

- A resolving C has relative projectives exactly proj A. Since A is
  selfinjective, every ambient projective is relatively injective. A
  contravariantly finite resolving C has a finite relative injective
  cogenerator. Thus equality of the two finite counts is equivalent to
  having no additional relative injectives. This proves (1) iff (2).

- Let D be the stable image of such a C. It is extension-closed,
  summand-closed, and satisfies D[-1]⊆D. Contravariant and covariant
  finiteness descend to T. The latter follows for C from the
  Krause–Solberg theorem already used in this thread.

- An extension-closed covariantly finite subcategory D of a Hom-finite
  Krull–Schmidt triangulated category has a torsion pair (⊥D,D).
  Indeed, complete a minimal left D-approximation X→D_X to a triangle
  U_X→X→D_X→U_X[1]; the triangulated Wakamatsu lemma gives
  U_X∈⊥D. Hence, putting U=⊥D, the pair (U,D) is a t-structure.
  The loop closure of D gives U[1]⊆U.

- The heart is zero exactly when D is also closed under [1].
  One standard proof is to apply the truncation triangle to objects of
  D[1]: the aisle term belongs to the heart, up to the indexing shift.
  If the heart is zero the triangle identifies that object with its
  coaisle term. The converse follows from orthogonality and shift closure.

- Closure of D under [1] is equivalent to closure of C under ambient
  cosyzygies, since C contains all projectives and is summand-closed.
  Ambient injective embeddings then show C is Frobenius with
  projective-injectives proj A.

- Conversely, take a t-structure with contravariantly finite coaisle D.
  Its inverse image C in mod A is resolving. A stable right
  D-approximation f:D_X→X can be lifted to a right C-approximation by
  adjoining a projective cover P_X→X. Indeed every morphism from an
  object of C factors through f modulo a map through a projective, and
  that residual map factors through P_X→X. Thus C is contravariantly
  finite. Applying (2) shows D is shift-closed, so the heart is zero.

This proves the equivalence.

## Correct core formula

With U=⊥D as above, the stable image J of the relative injective class is

    J = D ∩ D^⊥[-1]
      = D ∩ S U[-1]
      = D ∩ νU[-2].

The first equality is simply Ext^1_A(C,J)=Hom_T(C,J[1])=0.
Serre duality gives D^⊥=S(⊥D)=SU, proving the remaining equalities.

## What the known negative-Serre theorem supplies

Markus Linckelmann, *On abelian subcategories of triangulated categories*,
arXiv:2008.03199v2, source

    references/items/arxiv/2008.03199v2/source/arxiv-source.tex

lines 688–707, Proposition labelled `selfinj-not`, proves that every
ν-stable t-structure on stable mod A has zero heart.
Lines 710–727, Corollary labelled `sym-not`, gives the symmetric case.
The source has been fetched through the repository helper and read.
Public version: [arXiv:2008.03199v2](https://arxiv.org/abs/2008.03199v2).

The proposition assumes ν-stability; it does not prove that all t-structures,
or all approximation-finite coaisles, are ν-stable. Thus it gives another
explanation of the existing symmetric/Nakayama-stable result without
removing the outstanding hypothesis.

## Boundaries of this attempt

- In fact any one-sided bounded t-structure here is trivial. If every
  object belongs to some shift U[n], choose a common such shift for the
  finite set of ambient simple modules. Extension closure puts all of T
  in that shift of U, so U=T and D=0. Dually, if every object belongs to
  some shift D[n], then D=T and U=0. A t-structure relevant to a
  selfinjective counterexample therefore cannot be bounded on either
  side.
- A bounded t-structure on stable mod A must have zero heart: every
  A-module is built by a finite filtration from the finite set of simple
  A-modules. If the simples have bounded t-amplitudes, these amplitudes
  admit one common bound, and every module has that same bound. Shifting
  an object with nonzero cohomology contradicts the common bound.
  This argument does not apply to an unbounded t-structure.
- The associated t-structure above has not been proved bounded,
  nondegenerate, or ν-stable.
- Negative Calabi–Yau structure alone does not rule out co-t-structures.
  Holm–Jørgensen–Yang, arXiv:1108.2195, explicitly has negative-CY examples
  with nontrivial co-t-structures. The covariantly finite half and
  the resulting adjacent t-structure are essential to the proposed route.
- No argument presently turns the finite extension generators of C and
  its cotorsion complement into boundedness of this t-structure.
- No defect-preserving reduction from arbitrary Artin algebras to this
  selfinjective formulation has been obtained.

## Canonical implications

Extend the selfinjective AR entry with the coaisle formulation and preserve
the precise failure of boundedness and Nakayama-stability arguments.
This is a reformulation of the selfinjective case, not its resolution.
