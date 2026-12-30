# Wide-poset and relative-finiteness boundaries in the received collection

Date: 2026-09-12T21:39:00.827546+09:00
Agent: /root

Status: mixed; exact statuses below
Provenance: received AI-assisted collection, Q33–34, 37, 45–46

<a id="eno-033"></a>
<a id="eno-034"></a>
## Q33–34: accepted family proofs and missing certificates

The general strong-Sperner and symmetric-Boolean questions remain open.
The attachment’s radical-square-zero Nakayama proof is `proved/agent`:
for a linearly oriented path on n≥1 vertices or oriented cycle on n≥2
vertices, A=kQ/J² over any field, semibricks are pairs (M,T) with M a
matching of arrows and T a subset of the unused vertices. The length-two
arrow modules P_e are projective-injective, and two of them are
Hom-orthogonal exactly when their endpoint sets are disjoint. A vertex
simple is orthogonal to P_e exactly off its endpoints.

The corresponding wide category contains the vertex simples of T, the
P_e for e∈M, and those P_e whose two endpoints lie in T. These are all its
indecomposables, by length two and the semibrick–wide correspondence.
Inclusion holds precisely when T⊆T′ and each e∈M either belongs to M′ or
has both endpoints in T′. Covers increase |M|+|T| by one: adjoining a
matching edge, adjoining an unused simple, or replacing an old edge by
both endpoints are the possible minimal increases. For fixed M one
obtains a Boolean piece of dimension n−2|M| shifted by |M|. Its extreme
ranks sum to n. The pieces are disjoint and exhaustive, so their symmetric
chain decompositions prove the Peck/strong-Sperner property too.
The two-arrow two-vertex cycle is included, with the two different edges
as distinct matching choices; its rank polynomial is 1+4t+t².

The brick-annihilating quotient lemma also passes. If an ideal I kills
every brick, A and A/I have the same bricks and Hom spaces, hence the
same semibricks. For an A/I-module, an A-filtration by such bricks is
exactly an A/I-filtration. Testing membership of simple objects of one
wide category in the other’s filtration closure proves both preservation
and reflection of inclusion. Thus W↦W∩mod(A/I) is an order isomorphism
and preserves its intrinsic simples. For a connected split Nakayama
algebra on n vertices, indecomposables of length >n have a nonzero
nilpotent endomorphism, so J^n kills every brick and wide A≅wide(A/J^n).
This reduction is a proof, not a verification of the remaining finite cases.

The following partial literature matches were checked in versioned sources:

- Hereditary Dynkin wide lattices identify with noncrossing lattices:
  Enomoto 2201.00595v1, `arxiv-source.tex`, lines 1634–1647. Mühle
  1509.06942v2, `decompositions_r2.tex`, lines 89–101, proves strongly
  Sperner for all well-generated groups and symmetric Boolean
  decompositions for G(d,d,n), giving type D. Petersen 1108.5761v2,
  `arxiv-source.tex`, lines 63–68, includes the type-A noncrossing result.
- Ordinary preprojective type A over algebraically closed fields has a
  symmetric Boolean decomposition: Enomoto 2201.00595v1, lines 1661–1665,
  gives the wide/shard identification and Petersen’s same theorem gives
  the symmetric-group shard decomposition. This avoids reliance on an
  unchecked citation to Hanson’s later paper.
- The same source identifies preprojective wide lattices with shard
  orders in all simply-laced Dynkin types. For D and E this is only a
  reduction, not a proof of either conjecture.
- Rank symmetry and unimodality in the finite-dimensional τ-tilting finite
  scope are already sourced in the brick thread to Aoki et al.
  2203.15213v4, `arxiv-source.tex`, lines 574–591. Neither property alone
  proves strong Sperner or a Boolean decomposition.

The asserted all-split-Nakayama result through five simples and the
hereditary E₆ Boolean decomposition depend on absent `verification/` code
and certificates. Their status is `unverified`. The referenced checker
filenames are not runnable commands in this repository. No E₆ result is
promoted on the strength of its claimed passing output. Existing
[brick Claim 34](../../brick-conjectures/CLAIMS.md#34-quadratic-string-wide-lattices-of-rank-four-have-symmetric-boolean-decompositions)
has its own proved scope and certificates; it is not a substitute for the
missing cases. This migration does not rerun the sender’s unspecified census.

<a id="eno-037"></a>
## Q37: the unrestricted compactness obstruction

The attachment’s Kronecker proof passes at `proved/agent`. For any Artin
algebra Γ, the top of wide Γ is compact for directed joins. A directed
union of wide categories is wide. If it contains all finite Γ-modules,
one member contains Γ and therefore all finite projectives and their
cokernels, hence all modules.

For the two-arrow Kronecker algebra over C, let W_F require the first
arrow a and each b−λa, λ∈F, to be invertible, for a finite F⊆C.
Commuting-square kernels/cokernels and the short five lemma show W_F
is wide. It is nonzero by choosing a=1,b=μ outside F, and
W_F∩W_G=W_(F∪G). Their intersection over all finite F is zero: a⁻¹b on
a nonzero finite complex vector space has an eigenvalue. Thus the bottom
is not compact for filtered meets. An order-reversing realization as
wide Γ would contradict compactness of its top.

This concerns all wide subcategories of the representation-infinite
Kronecker algebra. It does not satisfy the owner’s separately recorded
τ-tilting finite input restriction. That stronger restricted target is
already refuted in finite-dimensional scope by
[brick Claim 33](../../brick-conjectures/CLAIMS.md#33-finite-wide-lattices-need-not-have-realizable-order-duals),
using its own finite witness. The two results have different scopes and
remain separately identifiable.

<a id="eno-045"></a>
<a id="eno-046"></a>
## Q45–46: finite split projectives versus all Ext-projectives

These items are exactly the two parts of
[AUS-036](../../auslander-questions/status/AUS-036.md), whose general
Artin question remains unresolved. The attachment’s following lemma passes.
For an additive summand-closed covariantly finite E, choose a minimal left
E-approximation a:A→U. If p:E₀→U is onto, lift a through p using projectivity
of A, factor the lift through a, and use left minimality to split p.
Every X∈E is a quotient of U^m because an epimorphism A^m→X factors
through a^m. Therefore the split-projective objects of E are exactly add U.

This gives finitely many split projectives. It gives finitely many
Ext-projectives only if E is also extension-closed and closed under kernels
of its epimorphisms: otherwise the kernel of U^m→P need not belong to E.
The dual argument uses a minimal right approximation of an injective
cogenerator and requires cokernel closure to exhaust Ext-injectives.

The displayed obstruction is correct over every field:
A=k(1→2→3)/(the length-two path), E=add(P₁⊕P₂⊕P₃⊕S₁).
Using ΩS₁=S₂ and ΩS₂=P₃, the Hom complex of the displayed resolution
gives Ext¹(S₁,N)=0 for each of the four summands N. Thus E has split
inherited exact structure, is functorially finite, and all four summands
are relative projective and injective. But P₁→S₁ is a nonsplit epimorphism
with kernel S₂∉E. There are four Ext-projectives, but only three split
projectives and three ambient simples. This does not refute finiteness.

For n≥2, an n-cluster tilting subcategory is functorially finite and rigid
in Ext¹, so its inherited exact structure is split. Therefore a universal
positive answer to either Q45 or Q46 would imply that every such category
has a finite additive generator. This is a necessary special case, not an
equivalence or a resolution. Exact Artin duality exchanges the two relative
families after changing E to DE and A to A^op; it does not compare the two
cardinalities inside a fixed E. For Q47, [AUS-037](../../auslander-questions/status/AUS-037.md)
records the finite-count equality question.

The current Auslander thread already contains substantially stronger class
results and reductions. They retain primary ownership; the elementary
split-projective lemma is recorded here, not
as a claim to have superseded that work or answered AUS-036.

## Canonical implications

Promote the analytic radical-square-zero decomposition, brick-quotient
transport and unrestricted wide-dual obstruction with their exact scopes.
Keep the two absent-certificate assertions unverified. Link Q45–47 to
Auslander rather than creating competing current mathematical state.
