# Audit of known positive classes and campaign pause

Date: 2026-07-23T02:55:30+09:00
Agent: codex

## Scope and provenance

The owner supplied the ChatGPT survey preserved at
`INBOUND.md` and asked that its
useful content be integrated into the Cartan-determinant thread.  The inbound
response is correspondence, not evidence.  This note checks its load-bearing
classwise claims against primary sources, records corrections and campaign
consequences, and parks the campaign under the owner's instruction not to
resume it without further direction.

No counterexample search was resumed.  The only computation material included
in the same repository checkpoint was work already completed before the pause.

## Audited class map

| Class or mechanism | Exact audited conclusion | Qualification |
|---|---|---|
| Acyclic bound quiver | For finite-dimensional split basic `kQ/I` with admissible `I` and acyclic `Q`, the Cartan matrix is unitriangular and the global dimension is finite. | Agent proof below; no finite-global-dimension hypothesis is needed for the determinant. |
| Global dimension at most two | Finite global dimension at most two implies determinant one. | Already source-checked in claim 2 from Zacharia's Theorem A. |
| Self-injective | Finite global dimension forces semisimplicity and hence Cartan matrix `I`. | Frobenius and symmetric algebras are included.  Larson--Sweedler's Frobenius theorem supplies the finite-dimensional Hopf consequence; for group algebras the group must be finite. |
| Positive grading | Wilson proves CDC for finite-dimensional split basic positive gradings with `rad A` equal to the positive-degree part. | This directly covers path-length-homogeneous and monomial bound-quiver algebras, classical split basic Koszul algebras, string algebras, and gentle algebras.  The unrestricted non-split wording in the inbound response was broader than the printed hypotheses checked here. |
| Cartan-filtered and `J^3=0` | CDC holds. | Already source-checked in claim 2 from Fuller--Huisgen-Zimmermann. |
| Strongly adequate monoid grading | CDC holds for an aperiodic commutative grading monoid. | Already source-checked in claim 2 from Saorin. |
| Truncated algebra | Beligiannis proves CDC for finite-dimensional `T_Gamma(M)/<M^(tensor(t+2))>` over an algebraically closed field with semisimple `Gamma`. | This is the paper's specialized truncated tensor/cleft extension; it is not a theorem about every object informally called truncated, and the cited proposition does not state a converse. |
| Left or right serial | `det C>=0`, and `det C=1` iff global dimension is finite. | The Artin-algebra form is Corollary 7 of the 1985 paper.  This includes Nakayama algebras. |
| Full left matrix-reducing series | `det C>0`, and determinant one is equivalent to finite left global dimension. | A single matrix-reducing idempotent is not enough; the theorem assumes a full reducing series. |
| Quasi-hereditary | Every member has finite global dimension and determinant one. | Calling this an iff inside the class is formally true but misleading: both properties are automatic rather than a diagnostic converse. |
| Quasi-stratified | `det C>0`, and determinant one, finite global dimension, and ultimate heredity are equivalent. | Standardly stratified algebras are included under Liu--Paquette's full chain of one-sided-projective ideals generated successively by primitive idempotents.  Do not silently broaden this to coarser uses of “stratified.” |
| Cellular | Over any field, `det C` is positive, and determinant one, finite global dimension, and quasi-heredity are equivalent. | Koenig--Xi work over a field, not an arbitrary commutative ground ring. |
| Gentle | The ordinary determinant is zero if an even full-relation cycle occurs and otherwise a power of two; determinant one is equivalent to finite global dimension. | Holm first proved the ordinary formula; Bessenrodt--Holm proved the graded normal form.  Their skewed-gentle determinant comparison alone does not supply the gentle global-dimension converse for skewed-gentle algebras. |
| Centralizer of one matrix | Chen--Xi give a positive product formula and prove quasi-hereditary iff finite global dimension iff global dimension at most two iff determinant one. | This is a June 2026 preprint over an arbitrary field and concerns one-matrix centralizers only. |
| Derived equivalence and recollement | The determinant is invariant under derived equivalence and factors across the suitable recollements used by Han--Qin. | Already source-checked in the launch note; the universal problem reduces to 1-derived-simple algebras. |
| Yoneda/idempotent deletion | If `A` and `Y(e)=Ext_A^*(S_e,S_e)` have finite global dimension, then `(1-e)A(1-e)` has finite global dimension and the same Cartan determinant. | Ingalls--Paquette, arXiv:1703.08725v2, source lines 400--422.  Both finiteness hypotheses matter. |
| Associated monomial algebra | Finite global dimension of the Green--Hille--Schroll associated monomial algebra implies determinant one for the original fixed-tip algebra. | Already source-checked in claim 2. |

## Formal arguments

For `A=kQ/I` with acyclic `Q`, choose a topological ordering of the vertices.
Every nontrivial path travels strictly in one direction in this order, while
admissibility and acyclicity give `e_iAe_i=k e_i`.  Thus
`dim_k(e_iAe_j)` is triangular with diagonal entries one.  The same strict
movement of composition factors along the order makes every minimal simple
resolution terminate, so the global dimension is finite.

For a finite-dimensional self-injective algebra, a module of finite
projective dimension is projective: otherwise a finite minimal projective
resolution would end in a nonzero projective syzygy, which splits one step
back because projectives are injective, contradicting minimality.  Finite
global dimension therefore makes every simple projective, so the algebra is
semisimple.  Larson--Sweedler show that every finite-dimensional Hopf algebra
is Frobenius in
`references/derived/text/larson-sweedler-hopf-frobenius.txt`, lines 452--454;
the load-bearing source page was visually checked.

## Primary-source locators and corrections

The exact sources for the new classwise claims are recorded in claims 10--13.
The source acquisition used two routes:

- arXiv source and PDF were filed for `math/0504547v1` and
  `math/0511610v1`, providing stable TeX locators for the gentle formulas and
  resolutions;
- the owner's Benson archive supplied the published originals used to prepare
  reusable derivatives for the 1985 serial theorem, the 1989
  quasi-hereditary theorem, the 1998 matrix-reducing theorem, Beligiannis's
  2000 truncated-extension theorem, Holm's 2005 gentle theorem,
  Butler--Ringel's string definition, and Larson--Sweedler's Hopf/Frobenius
  theorem.

Koenig--Xi's author-hosted published PDF was also preserved and prepared at
`references/derived/text/koenig-xi-when-cellular-quasi-hereditary-1999.txt`.
Liu--Paquette's paper was absent from the targeted Benson author directories
and its former author-hosted URL now returns 404; the primary indexed text was
checked, and the durable locator is the journal DOI, theorem number, and
pages recorded in claim 11.

The inbound response text remains unchanged apart from trailing-whitespace
normalization; its provenance header was completed.  Its useful mathematical
outline was largely correct, with these canonical guards:

- Wilson's checked printed scope is split basic; do not cite it here for
  arbitrary non-split Koszul algebras.
- Beligiannis's result is the specialized truncated tensor/cleft construction
  above and is CDC-only.
- Matrix reduction needs a full reducing series.
- “Standardly stratified” uses Liu--Paquette's primitive-chain convention.
- Quasi-hereditary algebras do not furnish a substantive converse test.
- The skewed-gentle determinant comparison was not promoted to a
  global-dimension converse.

## Campaign consequence

A hypothetical counterexample has determinant `-1`.  Claims 11--13 therefore
exclude it outright from every class whose Cartan determinant is always
nonnegative or positive: serial, full left matrix-reducing, quasi-stratified
(including the stated standardly stratified class), quasi-hereditary,
cellular, gentle, and one-matrix centralizer algebras.  Exact derived
invariance also excludes their derived-equivalence closures.

Claims 9--10 add conditional structural exclusions: a candidate cannot have
an acyclic split bound quiver, cannot be self-injective, and in the split
basic setting cannot lie in Wilson's homogeneous/monomial/string/Koszul
envelope.  These sharpen the search boundary but do not resolve the
conjecture.

The campaign is parked.  The coefficient-count-four fixed-tip layer and the
other opportunities recorded in the ledger are resumption options only.

## Canonical implications

- Claims 9--13 record the reusable formal, graded, structural, gentle, and
  centralizer statements.
- The ledger and thread index mark the campaign parked by owner direction and
  summarize the new positivity envelope.
- No new computation result was created by this audit.
