# Reconstruction boundaries for cluster-tilting algebras

Date: 2026-09-13T16:11:09+09:00
Agent: /root

## Exact scope

FDA23-013 asks whether the algebra End_C(T)^op determines a Hom-finite,
idempotent-complete, K-linear 2-Calabi–Yau triangulated category C with a
2-cluster-tilting object T. The frozen Atlas, pp. 116–117, uses the weak
Calabi–Yau convention: the second suspension is a Serre functor. It does
not assume algebraicity. Its later no-loop hypothesis concerns mutation,
not the reconstruction question.

The following deductions close two construction routes. They do not
resolve FDA23-013 and make no novelty claim.

## Self-injective endomorphism algebras

Let Γ=End_C(T), and take T basic without changing add(T). If Γ is
self-injective, then T[2] is isomorphic to T. Furthermore, under
Hom_C(T,-): add(T) → proj-Γ, the functor [2] corresponds to the Nakayama
functor -⊗_Γ DΓ. Here proj-Γ means finite right projective modules.

To prove the first assertion, use the quotient equivalence

C/[add(T[1])] ≃ mod-Γ

from Atlas Theorem 4.49. The image of T[2] is DΓ, by Serre duality.
Since Γ is basic and self-injective, DΓ is a basic projective generator,
so it is the image of an object U with add(U)=add(T).
Neither T[2] nor U has a nonzero summand in add(T[1]). For T[2], such
a summand would imply that T[1] and T share an indecomposable summand,
contrary to Hom_C(T,T[1])=0. For U the same rigidity gives the conclusion.
The quotient equivalence therefore lifts the isomorphism to T[2]≅U:
on objects without summands in add(T[1]), maps factoring through add(T[1])
belong to the categorical radical, so inverse maps modulo that ideal are
actual inverse isomorphisms after correcting by units. Basicness gives
U≅T. Thus [2] preserves add(T).

For the functorial assertion, Serre duality gives, for U in add(T),

Hom_C(T,U[2]) ≅ D Hom_C(U,T).

The right side is precisely the Nakayama functor on the projective
right Γ-module Hom_C(T,U). Thus [-2] corresponds to tensoring with the
inverse of the invertible bimodule DΓ. This bimodule is determined by
Γ; it is not independent reconstruction data in this case.

Consequently, suppose C_1,C_2 are algebraic categories satisfying the
Atlas hypotheses, their basic cluster-tilting endomorphism algebras
are isomorphic to a self-injective algebra Γ, and Γ/J(Γ) is separable
over K. Then C_1 and C_2 are triangle equivalent. Indeed, the preceding
argument makes both objects 2Z-cluster tilting and identifies their
[-2] bimodules. Apply Jasso–Muro's injectivity theorem, with d=2.
The separability condition holds in particular over perfect fields.
No Jacobian presentation is required for this deduction.

Checked source: Jasso–Muro, *The Derived Auslander–Iyama Correspondence*,
arXiv:2208.14413v6, `source/main.tex`, lines 5856–5878 (injectivity
theorem), with the correspondence at lines 141–173. Its algebraicity
and separability hypotheses have not been removed here.

## Semisimple endomorphism algebras without algebraicity

Over any field K, if Γ is semisimple, C is triangle equivalent to the
homotopy category of 2-periodic complexes of finite projective right
Γ-modules. In particular Γ alone determines C, even without algebraicity
or separability assumptions.

For any X in C, a right add(T)-approximation exists because T has finitely
many indecomposable summands and the Hom spaces are finite-dimensional.
Complete it to a triangle

T_1 → T_0 → X → T_1[1].

Surjectivity on Hom_C(T,-) and rigidity imply
Hom_C(T,T_1[1])=0, hence T_1 belongs to add(T) by the cluster-tilting
condition. Since Γ is semisimple, the first map, viewed in proj-Γ,
is a direct sum of an isomorphism and zero maps. Its cone is therefore
a direct sum of objects in add(T) and add(T[1]). Thus
C=add(T⊕T[1]).

Every finite-dimensional semisimple K-algebra is symmetric, including
over imperfect fields. To see this, for each simple factor use the reduced
trace to its center, followed by a nonzero K-linear functional on that
center; the resulting symmetric associative pairing is nondegenerate.
The preceding self-injective argument now identifies [2] on add(T) with
the identity functor. Rigidity also gives zero morphisms in both
directions between add(T) and add(T[1]). Consequently the additive
category is proj-Γ × proj-Γ, and suspension exchanges the two factors
up to natural isomorphism.

Every morphism in this semisimple additive category is a direct sum of
isomorphisms and zero maps. The triangulated axioms therefore force every
triangle to be a direct sum of the standard trivial triangles and their
rotations. The additive equivalence commuting with suspension is exact.
This is the split triangulated structure on 2-periodic complexes over Γ;
all such complexes split into their homology and contractible complexes.

## Why the finite nonstandard examples do not help

Amiot, *On the structure of triangulated categories with finitely many
indecomposables*, arXiv:math/0612141v2,
`source/cattrianglaisfin2.tex`, lines 1839–1883, constructs triangulated
categories of projectives over deformed preprojective algebras whose
suspension is the Nakayama functor. These are 1-Calabi–Yau categories;
the discussion at lines 1888–1908 explicitly uses that convention.

A nonzero rigid object cannot exist in a 1-Calabi–Yau category:
Hom(T,T[1])≅D End(T) is nonzero for T≠0. In particular these examples
cannot supply the cluster-tilting object required by FDA23-013.
The assertion does not concern stable module categories of the same
algebras or every possible nonstandard triangulated category.

## Canonical implications

The FDA23-013 dossier can state reconstruction from the algebra alone
for the algebraic self-injective case with separable semisimple quotient,
and for the semisimple case over arbitrary fields without algebraicity.
The elementary deductions above have status proved/agent; their main
external reconstruction input is the checked Jasso–Muro theorem.

The alternative screen produces no counterexample and no full resolution.
A counterexample in the algebraic, separable-quotient setting must have
non-self-injective cluster-tilting endomorphism algebra. Outside that
setting, the semisimple and the displayed 1-Calabi–Yau constructions
are excluded. The primary FDA23-066 campaign and the Atlas count remain
unchanged.
