# Countable witnesses and radical obstructions to the lattice property

Date: 2026-09-24T22:56:16+09:00
Agent: /root
Status: proved/agent for the deductions below; the general finiteness question remains open here

## Scope and outcome

The owner authorizes attacking the remaining dualizing case of the
representative-lattice question. Let A be a finite-dimensional algebra over
an arbitrary field k, with finite-dimensional right-module convention.
Write E=ref A and suppose E is dualizing. Let P(E) be the poset of
compatible full replete additive summand-closed representatives inside E;
embeddings into E are retained. Its least representative L has finite
additive type.

The preceding
[reduction](2026-09-24-220942-lattice-finiteness-under-submodule-closure.md#reduction-for-a-dualizing-reflexive-completion)
gives

    P(E) is a lattice
      ⇔ every full additive summand-closed X⊆E is functorially finite in mod A.

This investigation does not establish that these conditions force finite
additive type. It supplies two further deductions:

1. Any failure is already witnessed by a countable increasing chain of
   finite algebra representatives with no supremum in P(E).
2. In a hypothetical infinite lattice example, every infinite full
   additive summand-closed subcategory has nonzero intrinsic infinite
   radical. Consequently an infinite family with Hom vanishing consistently
   in one direction rules out the lattice property, without a bound on lengths.

The radical argument also gives a finiteness criterion for arbitrary
functorially finite module subcategories without requiring them to contain
A or DA. This is an agent deduction; no publication novelty is asserted.

## A radical criterion using a finite cover and cocover

For a Krull–Schmidt category X, write r_X for its categorical Jacobson
radical and r_X^∞=⋂_{n≥1}r_X^n. Powers allow factorizations only through
objects of X. In particular r_X^∞ is not automatically the restriction
of the infinite radical of a larger category.

A finite cover G of X means that every object of X is a quotient of a
finite sum of G. A finite cocover I means that every object embeds into
a finite sum of I. Both G and I must belong to X.

**Theorem.** Let X⊆mod A be full, additive, summand-closed and
functorially finite. Choose a left X-approximation A→G and a right
X-approximation I→DA, where D=Hom_k(−,k). Then

    X has finite additive type
      ⇔ r_X is nilpotent
      ⇔ r_X^∞=0
      ⇔ r_X^∞(G,I)=0.

**Proof.** First G is a finite cover. If A^s→M is a module surjection
with M∈X, factor it through A^s→G^s. The resulting G^s→M is surjective.
Dually, factor a module embedding M→(DA)^t through I^t→(DA)^t; the
map M→I^t is injective. Thus I is a finite cocover. Minimality of the
approximations is not needed.

Assume r_X^∞(G,I)=0. The descending chain of subspaces r_X^n(G,I)
stabilizes because Hom_A(G,I) is finite-dimensional. Hence
r_X^N(G,I)=0 for some N. If f∈r_X^N(M,M′), choose a surjection
p:G^s→M and an embedding i:M′→I^t. The ideal property gives

    ifp ∈ r_X^N(G^s,I^t)=0.

Since p is surjective and i is injective, f=0. Therefore r_X^N=0
on the whole category.

Functorial finiteness gives left almost split morphisms in X. Starting
with the finitely many indecomposable summands of G, collect recursively
the summands of their left almost split targets, through depth N−1.
This produces a finite set F of indecomposable labels. If an indecomposable
M lies outside F, each map from a summand of G to M factors through its
left almost split map. Repeat this at each resulting indecomposable
target. At depths less than N every encountered object is nonisomorphic
to M, so the next factorization is available. After N steps every term
belongs to r_X^N and vanishes. Thus Hom_A(G,M)=0. This contradicts
the existence of a surjection from a finite sum of G onto nonzero M.
Every indecomposable therefore belongs to F, proving finite type.

Conversely, if X=add T, then X≃proj End_A(T), and the Jacobson radical
of the finite-dimensional algebra End_A(T) is nilpotent. This gives
nilpotence of r_X. The remaining implications are immediate. The zero
subcategory satisfies the statement as well. ∎

Only the finite cover, finite cocover and existence of left almost split
morphisms are used in this proof. Functorial finiteness supplies all three.

For E=ref A, the regular module A itself is a finite cover and a finite
cocover, since reflexive modules are torsionless. The same argument gives
the particularly small test

    ref A has finite additive type ⇔ r_E^∞(A,A)=0

when E is dualizing. This condition concerns factorizations through all
reflexive modules. It is not the assertion that the ordinary radical
of End_A(A) has nonzero infinite intersection: intermediate objects in
those two constructions are different.

### Relation to the checked literature

Raziyeh Diyanatnezhad and Alireza Nasr-Isfahani,
*The radical of functorially finite subcategories*,
[arXiv:2207.04225v2](https://arxiv.org/abs/2207.04225v2), revised
21 December 2023. The local source is
references/items/arxiv/2207.04225v2/source/arxiv-source.tex.
The theorem labeled “main”, lines 412–466, proves finite type iff
vanishing infinite radical under the additional containment of A or DA.
The proof above replaces the contained regular module or injective
cogenerator by a finite cover and cocover obtained from approximations.
It also reduces vanishing to the single pair (G,I).

The almost split input is classical: Auslander–Smalø,
*Preprojective modules over Artin algebras*, Journal of Algebra 66 (1980),
61–122, Proposition 3.10, printed page 82, physical PDF page 22;
[DOI](https://doi.org/10.1016/0021-8693(80)90113-1).
The extracted statement and proof were checked at lines 2950–3009 of
references/derived/text/auslander-smalo-preprojective-modules-over-artin-algebras.txt.
The source's phrase “C is covariantly finite over D” means D is
covariantly finite in C in current terminology. Alternatively, compose
an ambient left almost split map with a left X-approximation of its
target and discard redundant summands.

## Obstructions from infinite subfamilies

**Corollary.** Suppose E=ref A is dualizing. If E contains a full
additive summand-closed X of infinite additive type with r_X^∞=0,
then P(E) is not a lattice.

**Proof.** If P(E) were a lattice, the preceding reduction would make
X functorially finite in mod A. The theorem would then force finite
type, a contradiction. ∎

In particular, suppose X₁,X₂,… are pairwise nonisomorphic indecomposable
reflexive modules and either

    Hom_A(X_i,X_j)=0 for every i<j,

or the same vanishing holds for every i>j. Then P(E) is not a lattice.
To see this from the radical criterion, put X=add{X₁,X₂,…}. A nonzero
composition of radical maps between a fixed pair X_i,X_j can pass only
through indices in the finite interval between i and j. It is therefore
a composition in the radical of the endomorphism algebra of a fixed
finite direct sum. Sufficiently long compositions vanish, proving
r_X^∞=0. Matrix decompositions give the same conclusion for arbitrary
objects of X.

There is also a direct approximation proof. In the first orientation,
no finite collection of the X_i generates all later X_j, so X has no
finite cover and A has no left X-approximation. In the second orientation,
no finite collection cogenerates all later X_j, so DA has no right
X-approximation. An infinite pairwise Hom-orthogonal family satisfies
both obstructions.

Thus the radical obstruction detects some families of unbounded lengths;
it is not restricted to the earlier bounded-length obstruction. No
assertion is made that every infinite reflexive category contains such
a family.

## Countable witnesses to failure of approximation

**Lemma.** Let C be a Hom-finite k-linear Krull–Schmidt category, X⊆C
full, additive and summand-closed, and M∈C. If M has no right
X-approximation, there is a countable family of pairwise nonisomorphic
indecomposables X₁,X₂,… in X such that M has no right
add{X₁,X₂,…}-approximation. The dual statement holds for left
approximations.

**Proof.** Every finite additive subcategory has a right approximation
of M: use bases of its finite-dimensional Hom spaces into M. Suppose
X₁,…,X_n have been chosen. Their finite additive closure cannot provide
a right X-approximation, so there is a map f:X_{n+1}→M from an
indecomposable in X which does not factor through that closure. One
may choose an indecomposable source by decomposing any source witnessing
failure. The new label differs from all previous labels.

If the resulting countable subcategory had a right approximation
Q→M, all summands of Q would occur among X₁,…,X_N for some N.
The map chosen at step N+1 would then factor through those objects,
a contradiction. The opposite argument proves the dual. ∎

Consequently, for E=ref A dualizing, it suffices to test functorial
finiteness in mod A of subcategories with countably many indecomposable
labels. This is a cardinality reduction, not a finite algorithm.

## A countable chain of finite representatives without a supremum

**Theorem.** For E=ref A dualizing, the following are equivalent:

1. P(E) is a lattice.
2. Every increasing sequence of finite additive representatives in P(E)
   has a supremum in P(E).

If these conditions fail, one can choose a sequence of finite algebra
representatives whose union is the intersection of two representatives
and is not itself a representative. Those two representatives have no meet.

**Proof.** If P(E) is a lattice, the earlier Booleanity theorem makes
it a complete Boolean lattice, giving (2).

Suppose P(E) is not a lattice. The dualizing reduction supplies an X⊆E
which is not functorially finite in mod A. Apply the lemma in mod A
at an object lacking the relevant approximation, and replace X by the
resulting countable witness add{X₁,X₂,…}. Set

    U_n=add(L∪{X₁,…,X_n}),       U=⋃_{n≥1}U_n.

Each U_n is a finite adjoining of the least representative and hence
represents E. It is equivalent to the projective category of a
finite-dimensional algebra. But U does not represent E. Otherwise
the coherent-intermediate criterion would make U functorially finite
in E and therefore in mod A. Deleting the finitely many labels in
ind L outside ind X would make X functorially finite in mod A, by
Auslander–Reiten's finite-deletion theorem, a contradiction.

The two-colouring lemma in the
[Booleanity proof](2026-09-24-210132-global-lattice-property.md#consequence-for-coherent-completions-with-a-least-representative)
gives functorially finite C,D⊆E with C∩D=U. They contain L, so both
represent E. Any supremum V of the U_n would satisfy

    U⊆V⊆C∩D=U.

This forces V=U, which is not a representative. Thus no supremum
exists. The same intersection obstruction shows that C,D have no meet. ∎

This does not contradict the lattice of finite algebra representatives:
that smaller poset has binary joins and meets, but need not have
suprema of countable chains. The theorem detects failure even after
all categorical representatives are allowed as possible upper bounds.

## What the attack did not prove

The missing implication remains

    every additive summand-closed X⊆ref A is functorially finite in mod A
       ⇒ ref A has finite additive type.

The new radical criterion says that it would suffice to find an infinite
subcategory X with r_X^∞=0. No theorem producing such an X from an
arbitrary infinite dualizing ref A was proved or located here. Vanishing
of r_E^∞(A,A) would also settle the question, but has not been deduced
from the lattice hypothesis.

The following literature checks explain why the other tested routes
do not currently supply that deduction:

- The Auslander–Smalø obstruction used in the previous note needs
  closure under images. Mere functorial finiteness does not supply it.
- In the radical paper above, the condition labeled “c1”, source lines
  346–348, asks for survival of nonzero functor elements at objects where
  every nonmonomorphism kills them. Closure under images supplies this
  condition, but the lattice hypothesis has not been shown to do so.
- Birge Zimmermann-Huisgen, *Strong preinjective partitions and
  representation type of Artinian rings*, Proceedings of the AMS 109
  (1990), 309–322, Proposition 7, printed pages 316–317, requires closure
  under quotients by rejects. The reject of B in M is the intersection
  of kernels of all maps M→B. This closure condition has not been
  established for ref A. The checked derivative is
  references/derived/text/huisgen-zimmermann-strong-preinjective-partitions.txt,
  physical pages 8–9; the original remains in the owner's Benson archive.
- Birge Huisgen-Zimmermann and Manuel Saorín, *Direct sums of
  representations as modules over their endomorphism rings*, Journal of
  Algebra 250 (2002), 67–89, archival
  [arXiv:1407.2364v1](https://arxiv.org/abs/1407.2364v1), Lemmas F and G,
  source lines 787–935, require right or left semi-T-nilpotence in
  addition to the corresponding endomorphism-module finiteness of
  cofinite subsums. That nilpotence has not been obtained here.

Accordingly, the general dualizing assertion remains open in our records.
These checks are not a claim that the assertion is a recognized open
problem in the literature. No counterexample with infinite ref A and a
lattice of representatives was found.

## Canonical implications

The dualizing lattice problem now has a countable obstruction theorem
and an intrinsic radical obstruction for infinite subfamilies. The
finite-type radical criterion above needs no containment of A or DA in
the subcategory. The established finite-type equivalence under submodule
closure is unchanged; the unrestricted dualizing implication is still
unproved. No manuscript or publication-priority claim is changed.
