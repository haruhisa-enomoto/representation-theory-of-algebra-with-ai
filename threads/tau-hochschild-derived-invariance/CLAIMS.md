# Claims: smooth derived invariance of tau-Hochschild theory

### 1. Tau-Hochschild cohomology is not a smooth derived invariant

Status: proved/agent

Statement: Let `k` be any field. There are derived-equivalent basic
finite-dimensional `k`-algebras `H` and `B`, with `gldim H=1`, `gldim B=2`,
and separable semisimple quotients, such that

`dim_k HH_tau^1(H)=0` and `dim_k HH_tau^1(B)=1`.

One may take `H` to be the path algebra of the outward-oriented `D4` quiver
and `B` to be the incidence algebra of the four-element diamond. Therefore
tau-Hochschild cohomology is not invariant under derived equivalence within
the class of finite-global-dimension algebras, giving a negative answer to
Armenta's Question 5.1 in arXiv:2607.10913v1.

Evidence:

- [Construction and proof](notes/2026-08-06-011503-d4-diamond-derived-invariance-counterexample.md)
- [QPA verification manifest](../../results/tau-hochschild-derived-invariance/d4-diamond-counterexample.md)

Dependencies: the classical tilting theorem; Cibils--Lanzilotta--Marcos--Solotar,
arXiv:2509.05135v2, Corollary 4.10 (source lines 803--811)

### 2. The naive Hochschild action on tau-Hochschild cohomology does not descend

Status: proved/agent

Statement: Let `k` be a field of characteristic different from two and let
`A=k[x]/(x^2)`. For the explicit Bardzell diagonal, the natural pairing

`HH_tau^p(A) x Z^q(A,A) -> HH_tau^(p+q)(A)`

does not factor through the Hochschild-cohomology class of the second
variable. In degrees `(p,q)=(1,2)`, the degree-two cocycle `x` is a
coboundary, but it sends the tau-class of the degree-one cochain `1` to the
nonzero tau-class `x` in degree three. Hence the displayed pairing cannot
define the proposed canonical graded `HH^*(A)`-module structure on
tau-Hochschild cohomology in general.

Evidence:

- [Dual-numbers counterexample](notes/2026-08-06-085819-tau-hochschild-module-action-counterexample.md)

Dependencies: the minimal Bardzell resolution and explicit diagonal for
quadratic monomial algebras
