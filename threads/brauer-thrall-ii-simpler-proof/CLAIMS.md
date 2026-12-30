# Durable claims: a simpler proof of Brauer–Thrall II

### 1. Classical Brauer–Thrall II and the accepted proofs

Status: proved/literature

Statement: A representation-infinite finite-dimensional algebra over an algebraically closed field is strongly unbounded. The classical proofs identified by Bongartz use multiplicative bases, ray categories, coverings and the structure theory of large simply connected algebras.

Evidence: [Classical proof strategy](notes/2026-09-02-210603-classical-btii-proof-strategy.md), Sections 1–4.

Dependencies: none

### 2. The stronger representation embedding

Status: proved/literature

Statement: For a basic representation-infinite k-split finite-dimensional algebra A there is a representation embedding from finite-dimensional k[T]-modules to finite-dimensional A-modules.

Evidence: [Classical proof strategy](notes/2026-09-02-210603-classical-btii-proof-strategy.md), Section 3.

Dependencies: none

### 3. Counting degree equations

Status: proved/agent

Statement: Let B be basic finite-dimensional over an algebraically closed field, discrete or with all proper quotients of finite type. Suppose B has a basis in the vertex map spaces of primitive identities and radical maps, with nonzero products proportional to basis maps and cancellative on both sides up to scalars. If every integer grading homogeneous on this basis comes from vertex weights, B is triangular and separated.

Evidence: [Single-source degree count](notes/2026-12-16-002747-counting-degree-equations.md).

Dependencies: none

### 4. Finite graded supports

Status: proved/agent

Statement: A basic finite-dimensional algebra over an algebraically closed field with a cancellative basis as in Claim 3 and only finitely many indecomposables up to isomorphism in each dimension is representation-finite. The proof uses no classification or existence theorem for ray covers.

Evidence: [Finite graded supports and roots](notes/2026-12-16-003656-discrete-algebras-with-cancellative-bases.md).

Dependencies: 3

### 5. Artin amplification

Status: proved/agent

Statement: Let A be finite over a central commutative Artin local ring O with residue field k. Suppose its strict henselization has infinitely many indecomposable classes of one fixed base length. For infinite k there is a radical projective pencil over A whose Jordan substitutions at lifts of |k| parameters give pairwise nonisomorphic indecomposable cokernels at every positive size, with composition vectors proportional to size. At each such parameter the residue division ring is constant on sizes divisible by a fixed q, with q=1 in residue characteristic zero and a p-power in residue characteristic p. For finite k every multiple of a fixed positive endolength supports infinitely many indecomposable classes.

Evidence: [Every multiple of one endolength](notes/2026-12-16-042355-every-multiple-of-one-endolength.md) and [the fixed-pair reduction](notes/2026-12-16-005719-one-family-and-large-endolengths.md).

Dependencies: none

### 6. Classical proof using local multiplicative bases

Status: proved/agent

Statement: Over an algebraically closed field k every representation-infinite finite-dimensional algebra has |k| indecomposable classes in each of infinitely many dimensions. The proof needs only twisted multiplicative bases for distributive minimal representation-infinite algebras from the classical ray theory.

Evidence: [Classical BT2 with a local input](notes/2026-12-16-005821-classical-bt2-with-a-local-input.md).

Dependencies: 4, 5

### 7. Split descent and the last ideal

Status: proved/agent

Statement: Representation infinity forces a first family after passage to a separable closure for finite-dimensional algebras with separable semisimple quotient. In general an Artin algebra of infinite type with no such family over its strict henselization would give a discrete connection problem of infinite type over a separably closed field. If the semisimple quotient there is split the field of the connection problem can be taken algebraically closed.

Evidence: [One socle layer and split descent](notes/2026-12-16-012621-one-socle-layer-and-split-descent.md).

Dependencies: 6 for the field conclusion only

### 8. Individual radical elements

Status: proved/agent

Statement: Under the first-family hypothesis of Claim 5, every positive integer is the nilpotency index of a radical endomorphism on infinitely many pairwise nonisomorphic finite indecomposables. Over an infinite residue field k one gets |k| classes at one common length for each index.

Evidence: [Individual nilpotence](notes/2026-12-16-012729-prescribed-individual-nilpotence.md).

Dependencies: 5

### 9. Discrete subspace problems over algebraically closed fields

Status: proved/agent

Statement: For any Hom-finite idempotent-complete additive category with an additive generator over an algebraically closed field and any linear functor F to finite-dimensional spaces, finiteness of orbits of U→F(X) at each fixed dim U and X implies finiteness of the indecomposable maps altogether. The same holds for the subspace category. Each nonzero fibre of an indecomposable has dimension at most three. On the effective category the radical operations admit bases of individual and paired entries. At most two independent short pairs enter or leave a triple in either direction.

Evidence: [The discrete subspace theorem](notes/2026-12-16-091449-a-proof-of-the-discrete-subspace-theorem.md), Sections 1 and 3–5, with [finite approximations](notes/2026-12-16-083407-the-root-equation-by-finite-approximations.md) and [the numerical bound](notes/2026-12-16-090803-grow-two-roots-inside-one-multiplicity-vector.md).

Dependencies: 16

### 10. Return from constants for equal residue fields

Status: proved/agent

Statement: In the discrete effective problem of Claim 11, suppose all nonzero labels have residue field D. In suitable position bases there is one finite list of raw maps over the algebraic closure of the prime field giving all indecomposables without identifications, both with and without the derivations on tied triples. If S is the constant endomorphism algebra of a sum of these maps extended to K and E its twisted endomorphism algebra, then J(E)=E J(S) and E/J(E)=(S/J(S))⊗_K D.

Evidence: [Two shifts and normalization](notes/2026-12-16-033453-two-shifts-and-normalization.md) and [return from constants by matrices](notes/2026-12-16-033559-return-from-constants-by-matrices.md), following Tang, hexagon:2612.00327v2. The [shorter proof](notes/2026-12-16-035327-eliminate-quotients-killing-scalar-derivatives-first.md) compares one shape at a time.

Dependencies: 9, 14 for the shorter comparison

### 11. The subspace theorem over separably closed residue fields

Status: proved/agent

Statement: Let K be separably closed and D/K finite. Let F be a linear functor from an idempotent-complete additive category with an additive generator and finite-length Hom over a commutative Artin local ring of residue K to finite-dimensional D-spaces with central action through K. Finitely many isomorphism classes of U→F(X) for each X and dim_D U imply finite type. Unequal fields are allowed. In the effective problem, removing the scalar derivations on tied triples gives a direct-sum preserving bijection of isomorphism classes at each matrix shape. Corresponding classes have a common representative.

Evidence: [The discrete subspace theorem](notes/2026-12-16-091449-a-proof-of-the-discrete-subspace-theorem.md) and [choosing a complement](notes/2026-12-16-090349-removing-a-scalar-derivation-by-choosing-a-complement.md) for common representatives. See also [the Artin companion](notes/2026-12-16-043103-the-artin-case-with-the-same-grading-proof.md) and [intervals after restriction](notes/2026-12-16-040334-intervals-after-restriction.md). For the finite-type conclusion over a field see also [Hexagon 2612.04906v1, finite.tex 92–114 and Appendices B–E](../large-indecomposable-modules/notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md#the-finite-input-over-a-separably-closed-field).

Dependencies: 9, 16

### 12. Brauer–Thrall II for Artin algebras

Status: proved/agent

Statement: In infinite representation type over a commutative Artinian local base O with residue field k, the first family of Claim 5 exists over the strict henselization. Every representation-infinite Artin algebra has a positive integer b with infinitely many indecomposable classes at endolength nb for every n≥1, a generic module and infinitely many classes realizing each prescribed positive radical nilpotency index. For infinite k one can fix b and a nonzero composition vector d with |k| indecomposable classes of simultaneous endolength nb and vector nd for every n≥1, each selected class admitting a radical endomorphism of index n. Infinite ordinary-length families exist exactly when some infinite-type block has infinite central residue field.

Evidence: [Consolidated classical proof and Artin guide](notes/2026-12-16-035030-brauer-thrall-by-grading-one-subspace-at-a-time.md), [Artin companion](notes/2026-12-16-043103-the-artin-case-with-the-same-grading-proof.md), [every multiple of one endolength](notes/2026-12-16-042355-every-multiple-of-one-endolength.md) and [Artin proof and block criterion](notes/2026-12-16-031309-brauer-thrall-for-artin-algebras.md).

Dependencies: 5, 8, 11, 15 and Crawley–Boevey for generic existence

### 13. A linear pencil with a split projection on morphisms

Status: proved/agent

Statement: For a representation-infinite finite-dimensional k-algebra A with split semisimple quotient there are radical maps b,w:P→Q of finite projective left modules such that (V,T)↦coker(b⊗1+w⊗T) preserves indecomposability and reflects isomorphisms on all k[t]-modules. Morphisms project functorially onto the intertwiners with the given functor as a section and a uniformly nilpotent kernel. The functor is exact on modules over some k[t,1/h] for h≠0. For infinite k there is a representation embedding on finite k[t]-modules and |k| finite indecomposable classes at every positive multiple of a fixed nonzero composition vector.

Evidence: [One linear pencil with a nilpotent kernel](notes/2026-12-16-034630-one-linear-pencil-with-nilpotent-kernel.md).

Dependencies: 9 and the algebraically closed first-family step in the proof of Claim 12

### 14. Finite affine orbits and scalar derivatives

Status: proved/agent

Statement: Let k₀⊆K⊆D be infinite fields with D/K finite purely inseparable. Let R be a finite k₀-algebra split modulo its radical, M a finite central bimodule and d:R→M a k₀-linear derivation. For central ω_i∈M and K-derivations δ_i on D, put θ=d_D+Σ ω_i δ_i with derivatives taken on coefficients. Finiteness of the orbits θ(g)+gX−Yg=0 for units of R_D is equivalent to that of the constant problem over k₀. In that case the constant orbits map bijectively to the twisted ones. At each constant point the twisted stabilizer algebra E is free of rank [D:K] on the right over the constant stabilizer extended to K, denoted S, and J(E)=E J(S).

Evidence: [Elimination away from the scalar derivatives](notes/2026-12-16-035327-eliminate-quotients-killing-scalar-derivatives-first.md).

Dependencies: Tang's central-target argument and matrix absorption as recorded in the evidence.

### 15. Reduction by a right socle summand

Status: proved/agent

Statement: Let A be an Artin algebra, e an idempotent such that Fac(Ae) and W=mod(A/AeA) have finite type. The quotient of mod A by maps through W is obtained from Fac(Ae) by one subspace category over a division ring for each indecomposable of W, in increasing length order. Discreteness of A gives finitely many classes over each fixed lower object at every step. Such an e exists for every minimal representation-infinite A with at least two simple modules.

Evidence: [From a right socle to a subspace problem](notes/2026-12-16-041132-from-a-right-socle-to-a-subspace-problem.md).

Dependencies: Tang's passage from extensions to subfunctors and successive subspace problems.

### 16. Diameter of a root of a weighted form

Status: proved/agent

Statement: Let Q be an integral quadratic form positive on nonzero nonnegative integral vectors, with polar form B. Suppose each weight m_i=Q(e_i) divides B(e_i,−) and lies in {1,p,…,p^h} for a fixed integer p≥2. Draw edges at nonzero pairings of distinct vertices. Suppose every connected induced subgraph of equal weights with no positive off-diagonal pairing has diameter at most H, a nonnegative integer. For every nonnegative integral z with Q(z)=1, the graph induced on its support has diameter at most 3^h(2H+4)−1.

Evidence: [Grow two roots inside one multiplicity vector](notes/2026-12-16-090803-grow-two-roots-inside-one-multiplicity-vector.md), Sections 1–2.

Dependencies: the BT3 root chain reproduced in the proof

### 17. Simultaneous progressions with prescribed Jordan blocks over fields

Status: proved/literature

Statement: Let A be a finite-dimensional algebra of infinite representation
type over a field k. For infinite k there are positive integers a,b and a
composition vector v giving |k| sequences of finite indecomposables X_N
(N≥1), pairwise nonisomorphic at each N, of dimension aN, endolength bN
and composition vector Nv. Each X_N is filtered by N copies of X₁ and
the endomorphism residue division algebra is constant along each sequence.
For k of order q there are positive integers a,d,C,m₀ such that for each
m≥m₀ and ℓ=dm there are at least (q^ℓ−C q^(ℓ/2))/(Cℓ) sequences, pairwise
nonisomorphic at each N, of dimension aℓN, endolength aN and endomorphism
residue field of order q^ℓ. These four constants are bounded by a recursive
function of dim_k A. In both cases each X_N admits a nilpotent endomorphism
with all Jordan blocks of size N.

Evidence: [Hexagon 2612.04906v1, jets.tex 1–355 and uniform.tex 122–297](../large-indecomposable-modules/notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md#finite-dimensional-consequences).

Dependencies: none.

### 18. Uniform bounds and definability of representation type

Status: proved/literature

Statement: For each n≥1, infinite representation type of unital
n-dimensional algebras over arbitrary fields k is defined by an
existential field formula in the multiplication constants and unit.
There is a total recursive bound in n alone on the number of finite
indecomposable classes and their dimensions in finite type. In infinite
type the same bound suffices for the dimension of a k(t)-representation
with action matrices affine-linear in t whose independent copies in
variables x and y are nonisomorphic over k(x,y), and for an endolength
attained by infinitely many finite indecomposable classes.

Evidence: [Hexagon 2612.04906v1, uniform.tex 1–121](../large-indecomposable-modules/notes/2026-12-21-092918-arbitrary-field-brauer-thrall-iii.md#finite-dimensional-consequences).

Dependencies: none.

### 19. Explicit uniform bounds and a radical test over every Artin base

Status: proved/agent

Statement: There are explicit primitive recursive bounds in the base length of an Artin algebra on the nilpotence exponent of its module category radical, the number of indecomposables and their base lengths in finite type. In infinite type a single radical endomorphism of a bounded free presentation acts on its cokernel with nonzero power at the indicated exponent. This gives an existential formula for infinite type using the algebra and its evaluation pairing with the Artin dual.

Evidence: [Subspace sizes, descent and the bounded search](notes/2026-12-23-143231-an-explicit-uniform-bound-in-finite-type-over-an-artinian-base.md) and [one presentation and existential certificates](notes/2026-12-23-143231-detecting-infinite-type-by-one-bounded-presentation.md).

Dependencies: Claims 11, 15 and 16. Compare Claim 18 over fields.
