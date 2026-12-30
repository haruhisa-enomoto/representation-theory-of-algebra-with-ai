# Durable claims: ZFC independence

These claims concern independence in module categories and the logical
complexity of finite-dimensional homological conjectures.

### 1. Whitehead independence begins beyond countable groups

Status: proved/literature

Statement: Every countable abelian group G with Ext¹_Z(G,Z)=0 is free.
Assuming ZFC is consistent, the assertion that every abelian group with
this vanishing is free is independent of ZFC, as is its restriction to
groups of cardinality ℵ₁. ZFC+V=L implies the unrestricted assertion.

Evidence:
- [Shelah source checks](notes/2026-09-25-235043-source-checks.md#whiteheads-problem).

Dependencies: none.

### 2. A countable product of fields detects the continuum hypothesis

Status: proved/literature

Statement: For the commutative ring R=∏_(n∈N) F₂, interpreted as the full
product in the ambient universe, gl.dim R=2 if and only if the continuum
hypothesis holds. Global dimension is taken over all R-modules. Thus this
assertion is independent of ZFC relative to consistency of ZFC.

Evidence:
- [Osofsky source check](notes/2026-09-25-235043-source-checks.md#a-global-dimension-determined-by-the-continuum).

Dependencies: none.

### 3. Arithmetic forms of four finite-field conjectures

Status: proved/agent

Statement: Fix a finite field F_q and quantify over finite-dimensional
unital F_q-algebras and finitely generated left modules. The universal
Cartan determinant conjecture has a Π⁰₁ formulation, Auslander–Reiten
and Gorenstein symmetry have Π⁰₂ formulations, and little finitistic
dimension has a Π⁰₃ formulation. These sentences are invariant under
set forcing. If the displayed finite-field Cartan sentence is independent
of ZFC, it is true in the standard natural numbers. The complexity
assertions are upper bounds only.

Evidence:
- [Finite tests, quantifier calculations and arithmetic absoluteness](notes/2026-09-25-235043-logical-complexity-and-forcing.md#four-quantifier-calculations-over-a-fixed-finite-field).

Dependencies: none.

### 4. Forcing invariance over arbitrary fields and over C

Status: proved/agent

Statement: Each universal assertion ARC, little FDC and GSC for
finite-dimensional unital algebras over all fields is equivalent in ZFC
to a Π¹₁ sentence and is invariant under set forcing. The same holds
when fields have any specified characteristic, when they are required
to be algebraically closed, and for the universal assertions over C.
ARC and little FDC concern finitely generated left modules; GSC compares
the two regular injective dimensions. No conclusion of ZFC provability
or independence follows from this invariance.

Evidence:
- [Countable descent and analytic absoluteness](notes/2026-09-25-235043-logical-complexity-and-forcing.md#descent-of-failures-over-arbitrary-fields).
- [Verified logical input](notes/2026-09-25-235043-source-checks.md#absoluteness).

Dependencies: none.

### 5. Splitting against direct sums of a Kronecker module

Status: proved/agent

Statement: Let A be the two-arrow Kronecker algebra over ℂ or 𝔽₂ and let B=(k[t],k[t];1,t). The assertion that Ext¹_A(X,B)=0 implies Ext¹_A(X,B⁽ᴵ⁾)=0 for every module X and every set I is independent of ZFC+GCH relative to consistency of ZFC. It holds in ZFC for X of at most countable dimension over any field. Over 𝔽₂ independence already holds with dim X ≤ ℵ₁ and |I|=ℵ₁.

Evidence:

- [Statement, proof and literature](notes/2026-11-21-150155-whitehead-splitting-for-kronecker-modules.md).

Dependencies: none.
