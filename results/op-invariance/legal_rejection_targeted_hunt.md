# Targeted legal-rejection hunt

Date: 2026-07-11T23:21:29.737743+09:00

## Outcome

No rooted total or coefficient-profile mismatch occurred in 137 exact legal pairs.
A mismatch would have supplied a weak-OP counterexample through inverse singleton insertion; this finite negative result does not prove OP or weak OP for the full representation-finite class.

## Exact scopes

- Exposed-path Dynkin quotients: 119 canonical legal bases (D5: 12, D6: 28, E6: 24, E7: 55); indecomposable counts 10--41, rooted totals 72--51,840.
- Chiral/binomial mesh presentations: 4 algebras, 8 legal pairs, indecomposable counts 17--36, rooted totals 840--97,920.
- Four socle rejections in Aus(kA4): 4 bases, each with 55 indecomposables; rooted totals 8,448,000--26,358,600.
- Chiral Brauer spider: 6 edge rejections, 41 indecomposables after each rejection, rooted totals 79,871--258,357; both cyclic orders have 36 strings and 378,000 closed string states.

These scopes were chosen for different mechanisms: guaranteed-representation-finite monomial Dynkin quotients, asymmetric binomial/direct-sum mesh closure, large non-string Auslander filters, and a selfinjective-origin chiral string family. They are not a random presentation census.

## Conventions and reproducibility

- QPA: right modules over GF(2), paths left-to-right.
- Fac closure: spans of all Hom images; Sub closure: joint kernels.
- Every marked QPA pair was checked by `rad P ~= I/soc I` in QPA.
- Full coefficient arrays and every bound-quiver presentation are in the paired JSON certificate.
- Command: `bash tools/uv-run python experiments/op-invariance/legal_rejection_targeted_hunt.py`.
