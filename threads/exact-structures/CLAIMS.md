# Durable claims: Exact structures

### 1. Incompatible exact structures over every field

Status: proved/agent

Statement: Over every field k there is an essentially small Hom-finite
k-linear additive category with |k| pairwise incompatible Quillen exact
structures, meaning no two have a common upper bound, even for their
deflation classes among Rump's left exact structures. It has at least
|k| maximal exact structures and no greatest one.

Evidence:

- [Counterexample and audit of Rump's Corollaries 1 and 2](notes/2026-12-16-104247-rump-and-two-incompatible-kronecker-exact-structures.md)

Dependencies: none.

### 2. Serre classification with an extension closure condition

Status: proved/agent

Statement: For a locally small additive category A, let K be its
idempotent completion with the stable exact structure M. Exact structures
on A correspond in inclusion order to the Serre subcategories H of the
contravariant defects of M such that every M-conflation with defect in H
and both ends in the replete image of A has middle term in that image.
The inverse selects the M-conflations in A with defect in H.

Evidence:

- [Completion and classification](notes/2026-12-16-104247-serre-classification-via-the-idempotent-completion.md)

Dependencies: exact-structures:3.

### 3. Stable sequences give the maximum under weak idempotent completeness

Status: proved/literature

Statement: In every weakly idempotent complete additive category the
kernel–cokernel pairs whose kernel remains a kernel under every pushout
and whose cokernel remains a cokernel under every pullback, with all
these base changes required to exist, form the greatest Quillen exact
structure.

Evidence:

- [Crivei, Theorem 3.5](https://arxiv.org/abs/1106.1606v1)
- [Proof audit](notes/2026-12-16-105051-crivei-weak-idempotent-completeness-audit.md)

Dependencies: none.

### 4. Enomoto’s classification under weak idempotent completeness

Status: proved/agent

Statement: For a skeletally small weakly idempotent complete additive A,
let C₂ consist of functors with a length-two resolution by representables
and vanishing Ext⁰ and Ext¹ into all representables. Exact structures on A
correspond by contravariant defects in inclusion order to Serre subcategories
of finitely generated right A-modules contained in C₂ whose Ext² duals are
Serre in finitely generated left A-modules. Joins are finite filtration
closures of unions.

Evidence:

- [Extension and proof](notes/2026-12-16-105424-enomoto-classification-under-weak-idempotent-completeness.md)

Dependencies: none.

### 5. Representable resolutions can fail to pass to summands

Status: proved/agent

Statement: Even for skeletally small Hom-finite weakly idempotent complete
additive categories over any field, C₂ defined by representable resolutions
need not be closed under direct summands. Allowing finitely generated
projectives instead can admit bi-Serre classes that are not defect classes
of any exact structure.

Evidence:

- [Example and verification](notes/2026-12-16-105424-enomoto-classification-under-weak-idempotent-completeness.md#why-the-proof-cannot-be-carried-over-verbatim)

Dependencies: none.
