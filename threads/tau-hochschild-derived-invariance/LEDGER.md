# Thread: smooth derived invariance of tau-Hochschild theory

Status: resolved (two negative answers; proved/agent)
Active mode: none
Last updated: 2026-08-06T08:58:19+09:00 by codex
Claim catalog: CLAIMS.md
Active state: none

## Owner direction

On 2026-08-05 the owner authorized a pivot to other conjectures when an active
route stalled and clarified that parked threads were available as sources of
new attacks. This thread records the resulting resolution of Marco Armenta's
finite-global-dimension derived-invariance question for tau-Hochschild
(co)homology. On 2026-08-06 the owner requested a next problem; the closest
sibling Operations question from the same source is also recorded here rather
than creating a new thread.

## Conventions

- Algebras are finite-dimensional over an arbitrary field `k`; modules are
  finitely generated right modules.
- Paths in the construction and QPA verifier are multiplied left-to-right.
  The Cibils--Lanzilotta--Marcos--Solotar formula is quoted in its own
  right-to-left path convention.
- `HH_tau^1(A)` denotes degree-one tau-Hochschild cohomology with regular
  coefficients.

## Resolution

Let `H=kQ`, where `Q` is the outward-oriented `D4` quiver with arrows
`2->1`, `2->3`, and `2->4`. There is a classical tilting right `H`-module

`T = S_1 direct-sum M_{1} direct-sum M_{1,3} direct-sum M_{1,4}`

whose endomorphism algebra `B` is the commutative-diamond algebra. Thus `H`
and `B` are derived equivalent, while `gldim H=1` and `gldim B=2`. The
degree-one formula gives

`dim_k HH_tau^1(H)=0`, but `dim_k HH_tau^1(B)=1`.

This holds over every field, and both semisimple quotients are `k^4`, hence
separable. Therefore tau-Hochschild cohomology, and consequently the combined
tau-Hochschild (co)homology package, is not a derived invariant even within
finite-global-dimension algebras. This answers Armenta's Question 5.1
(`q:derinv`) negatively in its first open case.

## Further resolved question: Hochschild operations

For `A=k[x]/(x^2)` over a field of characteristic different from two, the
natural cochain pairing

`HH_tau^p(A) x Z^q(A,A) -> HH_tau^(p+q)(A)`

does not factor through `HH^q(A)`. In the minimal Bardzell complex, the
degree-two cocycle `x` is a coboundary, but its cup action sends the
degree-one tau-class of `1` to the nonzero degree-three tau-class of `x`.
Thus the displayed pairing cannot define the proposed canonical
`HH^*(A)`-module structure in general. This answers the cohomological part of
Armenta's Operations question at arXiv:2607.10913v1, TeX lines 535--544,
negatively. The separate cap-action question remains open.

## Evidence

- [All-fields construction and proof](notes/2026-08-06-011503-d4-diamond-derived-invariance-counterexample.md)
- [QPA verification manifest](../../results/tau-hochschild-derived-invariance/d4-diamond-counterexample.md)
- Armenta, arXiv:2607.10913v1, source
  `tau-h-serre-tt.tex`, lines 510--520 (question and first open case)
- Cibils--Lanzilotta--Marcos--Solotar, arXiv:2509.05135v2, source
  `CLMS_tau_Happel_Han_052026.tex`, lines 803--811 (degree-one formulas)
- [Dual-numbers Operations counterexample](notes/2026-08-06-085819-tau-hochschild-module-action-counterexample.md)
- Artenstein--Letz--Oswald--Solotar, arXiv:2312.14699v2, source
  `the-hochschild-cohomology-ring-of-monomial-path-algebras-v2.tex`, lines
  447--476 and 685--742 (minimal diagonal and cup-product formulas)

## Durable claims

See `CLAIMS.md`.
