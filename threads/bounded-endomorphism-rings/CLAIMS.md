# Durable claims: bounded endomorphism rings

### 1. Self-module-length criterion for all Artin algebras

Status: proved/literature

Statement: Let `Lambda` be an Artin algebra. Then `Lambda` has infinite
representation type if and only if the composition lengths of
`End_Lambda(M)`, viewed as left or right modules over themselves, are
unbounded as `M` ranges through the finitely generated indecomposable
`Lambda`-modules. This solves the self-module-length alternative in
Auslander--Reiten--Smalø problem `P10` in the book's full scope.

Evidence:
- [`2026-08-02-000011-p10-full-literature-resolution.md`](notes/2026-08-02-000011-p10-full-literature-resolution.md)
- Smalø--Venås, *Archiv der Mathematik* 70 (1998), 182--186, abstract and
  theorem on p. 182; proof completed on p. 185

Dependencies: none

### 2. Ground-ring-length criterion for all Artin algebras

Status: proved/agent

Statement: Let `Lambda` be an Artin algebra over a commutative Artin ground
ring `R`. If the composition lengths `length_R End_Lambda(M)` are uniformly
bounded over all finitely generated indecomposable `Lambda`-modules `M`, then
`Lambda` has finite representation type. Thus the ground-ring-length
alternative in `P10` also holds in the book's full scope.

Evidence:
- [`2026-08-02-000011-p10-full-literature-resolution.md`](notes/2026-08-02-000011-p10-full-literature-resolution.md)

Dependencies: 1

### 3. Radical endomorphisms of prescribed nilpotency index

Status: proved/literature over arbitrary fields (`hexagon:2612.04906v1`, `brauer-thrall-ii-simpler-proof:17`); proved/agent for general Artin algebras

Statement: Let A be a representation-infinite Artin algebra. For every n ≥ 1 there are infinitely many pairwise nonisomorphic finite indecomposable left A-modules whose endomorphism rings contain radical elements of nilpotency index exactly n.

Evidence:

- [`brauer-thrall-ii-simpler-proof:17`](../brauer-thrall-ii-simpler-proof/CLAIMS.md) (`hexagon:2612.04906v1`, `proved/literature` for finite-dimensional algebras over arbitrary fields).
- [Artin proof](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md) and [individual nilpotence](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-012729-prescribed-individual-nilpotence.md).
- [Split-algebra proof](notes/2026-08-01-235400-p10-k-split-resolution.md)
- [Tang's perfect-field deduction and source check](notes/2026-12-03-101712-tang-endomorphism-loewy-length.md#individual-endomorphisms-and-ext)

Dependencies: brauer-thrall-ii-simpler-proof:12.

### 4. Endomorphism Loewy-length criterion for all Artin algebras

Status: proved/literature over arbitrary fields (`hexagon:2612.04906v1`, `brauer-thrall-ii-simpler-proof:17`); proved/agent for general Artin algebras

Statement: An Artin algebra A has finite representation type if and only if some integer H ≥ 1 satisfies rad(End_A(M))^H = 0 for every nonzero finitely generated indecomposable left A-module M. Equivalently the Loewy lengths of these rings as regular modules are uniformly bounded. This includes Atlas FDA23-003 over every field.

Evidence:

- Claim 3 supplies arbitrarily long nonzero radical powers in infinite type. Finite type gives a common bound by taking the maximum. The [deletion issue](../brauer-thrall-ii-simpler-proof/notes/2026-12-16-012548-deletion-and-the-first-family.md) in the following preprint has a replacement argument for its application in Claim 5.
- [Tang, hexagon:2612.00224v1, theorem and proof audit](notes/2026-12-03-101712-tang-endomorphism-loewy-length.md)
- [Independent Galois-descent proof for separable semisimple quotients](notes/2026-09-06-090457-endomorphism-loewy-lengths-under-galois-descent.md)

Dependencies: 3

### 5. The first family after deletion in rectangular problems and connections

Status: proved/agent

Statement: In the rectangular matrix problem of a finite bimodule
over a perfect field, suppose that after geometric extension one
coefficient category has an ordering with scalar endomorphisms modulo
earlier objects. Infinite type is equivalent to unbounded central
endolength, to infinitely many classes at every positive multiple of
one central endolength, and to existence of a generic. Over algebraically
closed fields the conclusion extends to the specified extra connection
coordinates. This replaces the deletion inference for the constant
category used in Tang's matched case.

Evidence: [Retained categories, linear pencils and normalization](notes/2026-12-31-214421-the-first-family-after-deletion-in-rectangular-problems-and-connections.md)

Dependencies: brauer-thrall-ii-simpler-proof:11, 13, 15.
