# Reflexive rigidity of the radical-square-zero three-vertex line

Date: 2026-09-13T16:39:44+09:00
Agent: /root
Status: proved/agent

## Statement

Let k be any field and A = k(1 → 2 → 3)/J², where J is the arrow ideal.
For every nonzero finite-dimensional k-algebra B,

ref B ≃ₖ ref A if and only if B is k-linearly Morita equivalent to A.

Thus A is the unique basic representative. Writing P_i = e_i A, all
algebra isomorphism classes are

End_A(P₁^{m₁} ⊕ P₂^{m₂} ⊕ P₃^{m₃}), with m₁,m₂,m₃ ≥ 1.

Modules are finite right modules, displayed as representations with maps
in the direction of the arrows. Path concatenation in the explicit dual
calculation below is from left to right. No software computation is used.

## Reflexive modules

The indecomposable projectives, displayed by top and socle, are

P₁ = [S₁ / S₂],   P₂ = [S₂ / S₃],   P₃ = S₃.

The other indecomposable modules are S₁ and S₂. Completeness follows by
splitting a pair of vector-space maps V₁ → V₂ → V₃ with zero composite:
choose complements to the kernels and images, yielding copies of the two
length-two representations and the three simple representations.

The simple modules have projective resolutions

0 → P₃ → P₂ → P₁ → S₁ → 0,
0 → P₃ → P₂ → S₂ → 0,

and S₃ is projective. Thus gl.dim A = 2.

For any finite-dimensional algebra H with gl.dim H ≤ 2, every reflexive
module M is projective. Indeed, dualizing a finite projective presentation
of M* gives 0 → M → Q₀* → Q₁*, with projective terms. If N is the
cokernel of Q₀* → Q₁*, then M is a second syzygy of N. Dimension shifting
gives Ext¹_H(M,X) = Ext³_H(N,X) = 0 for every X. Conversely projectives
are reflexive. Hence ref A = proj A = add(P₁ ⊕ P₂ ⊕ P₃).

One can also see the failure of reflexivity explicitly. Put α:1→2 and
β:2→3. The right socle of A contains S₂ and S₃, but no S₁, so S₁* = 0.
The dual S₂* is the left submodule kα, which is isomorphic to Ae₁.
Consequently S₂** ≅ e₁A = P₁, and evaluation is the proper socle inclusion
S₂ ↪ P₁. Thus neither of the two nonprojective indecomposables is reflexive.

## Exhausting the candidates

For a basic B and an equivalence ref A → ref B, pull the regular B-module
back to a basic projective P over A. Its indecomposable summands form a
nonempty subset S of {P₁,P₂,P₃}; full faithfulness identifies
B ≅ End_A(P) = eAe, with e the corresponding sum of vertex idempotents.

The complete list of possible corners is:

| Selected vertices | Corner | Number of indecomposable reflexives |
|---|---|---:|
| Any singleton | k | 1 |
| {1,2} or {2,3} | k(• → •) | 2 |
| {1,3} | k × k | 2 |
| {1,2,3} | A | 3 |

For the {1,3} corner the only potential connecting path is zero by the
relation, so the corner is semisimple. Every proper corner is hereditary;
its reflexive modules are its projectives. An equivalence preserves the
number of indecomposable objects, so no proper corner can have reflexive
category equivalent to ref A. Only A survives.

For an arbitrary B, the inverse image of B has repeated projective summands.
Its endomorphism algebra is Morita equivalent to the corner obtained by
removing those repetitions. If a vertex is omitted this corner is hereditary
and has fewer than three indecomposable reflexives, so B does too. Therefore
every projective P_i must occur, giving the stated multiplicity description.
Conversely such a P is a projective generator; its endomorphism algebra is
Morita equivalent to A and has global dimension two. The equivalence of
projective categories therefore identifies the reflexive categories.

This classification proof does not depend on the unrestricted enlargement
lemma. It realizes the finite corner criterion by counting indecomposables
instead of computing double-centralizer maps individually.

## Auslander-correspondence interpretation

Let R = k(1 → 2), let U be its nonsimple indecomposable projective, and
write L₁,L₂ for its simple modules. The indecomposables of mod R are
L₂, U, L₁, with nonidentity maps L₂ ↪ U ↠ L₁ and zero composite.
Their endomorphism algebra is A, up to naming the three vertices. Thus A is
the classical Auslander algebra of R, and the additive-generator equivalence
gives

ref A = proj A ≃ₖ mod R.

This also follows from the Morita–Tachikawa interpretation of reflexive
categories in Norihiro Hanihara, *Reflexive modules and Auslander-type
conditions*, arXiv:2412.19625v1, proposition labeled `mt` and its proof:
`references/items/arxiv/2412.19625v1/source/reflexive.tex`, lines 715–733.
Public source: https://arxiv.org/abs/2412.19625v1.

The equivalence with mod R does not make A reflexively equivalent to R:
ref R = proj R has two indecomposables, while mod R has three. The abelian
structure transported to proj A is its categorical structure; it is not
the assertion that ambient module cokernels of maps between projectives
are projective.

## Canonical implications

The relation killing the length-two path leaves this example rigid under
reflexive equivalence, despite making it nonhereditary. It gives a second
explicit rigid case alongside acyclic path algebras and an elementary
Auslander-correspondence illustration of ref A ≃ mod R versus ref R.
