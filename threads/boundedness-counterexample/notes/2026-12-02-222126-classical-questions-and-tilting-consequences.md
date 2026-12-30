# Classical questions answered by the finite-interval example

Date: 2026-12-02T22:21:26+09:00
Agent: Codex, with /root/implications and /root/q_names (support and completions), /root/symmetric_consequence (symmetric transfer)
Status: proved/agent consequences of boundedness-counterexample:84. The interval proof and these deductions have not been independently audited or owner-checked.

## Auslander–Reiten and Happel

Auslander and Reiten asked whether a self-orthogonal module T can have more indecomposable summand types than there are simple modules, explicitly including the case of finite injective dimension. See [Applications of contravariantly finite subcategories](https://doi.org/10.1016/0001-8708(91)90037-8), Adv. Math. 86 (1991), p. 145, between Propositions 5.12 and 5.13. Happel discusses the finite-projective-dimension restriction on p. 257 of [Selforthogonal modules](https://doi.org/10.1007/978-94-011-0443-2_21) (1995). Schröer's [Atlas](https://www.math.uni-bonn.de/~schroer/fd-atlas-files/FD_Atlas.pdf#page=249) records it as Conjecture 13.46. Over an algebraically closed field (and in fact any field by [the general interval construction](2026-12-02-213437-finite-intervals-in-positive-characteristic.md)), every finite module over the finite-global-dimension interval algebra A has finite projective and finite injective dimension, so any oversized self-orthogonal module M (`|M| > n(A)`) refutes all these formulations. Passing to the opposite algebra reads right modules as left modules.

Happel also considered a condition on a thick subcategory C of Dᵇ(mod A) with finitely generated Grothendieck group: its rank should be at most n(A). See [Reduction techniques for homological conjectures](https://doi.org/10.21099/TKBJM/1496162134), §4.2, condition (3″), and [Homological conjectures in representation theory of finite-dimensional algebras](https://www.math.uni-bielefeld.de/~sek/dim2/happel2.pdf#page=10), §3.4, condition (5″). Taking C=thick(M), Kᵇ(add M)→C is an equivalence (since M has no nonzero-degree self-Hom), so K₀(C) is free of rank |M| > n(A) = rank K₀(mod A).

## Full rank, faithfulness and completion

No basic tilting module or silting complex over A can contain M, because each has exactly n(A) indecomposable summands.

There is also a symmetric-algebra consequence of [Aihara's Question 1.4](https://arxiv.org/abs/1012.3265). For a projective resolution P of M and S=A⋉DA, the induced complex Q=P⊗_A S is pretilting over S and has |M| summands. Indeed its Hom to its shift in degree i is the sum of the old Hom in degree i and the dual old Hom in degree −i. Its endomorphism ring is the trivial extension of End_A(M), with unchanged semisimple quotient. Since n(S)=n(A), Q has no tilting completion. A full-rank negative example already follows from Chang–Tang by the [same transfer](../../homological-implications/notes/2026-09-10-165729-symmetric-pretilting-completion-and-the-actual-dual-regular-complex.md). This is a result about complexes over S.

## Canonical implications

The [Atlas 13.46 dossier](../../fd-atlas-problem-resolution/status/FDA23-049.md) and the [Auslander–Reiten finite-injective-dimension dossier](../../auslander-questions/status/AUS-025.md) refer to the same finite-global-dimension resolution. The other consequences retain their independent source histories.
