# Durable claims: Reflexive categories

## Conventions

Finite-dimensional algebra statements use finite right modules over a field k,
unless another domain is stated. The dual * is Hom into the regular module;
D=Hom_k(−,k) is the vector-space dual. Reflexivity concerns canonical evaluation.
GP and Gproj both denote Gorenstein-projective modules.
Ref-rigid means ref A=proj A; Morita rigidity of a reflexive-equivalence class
is a separate property. Category modules are contravariant additive functors;
P_X=C(−,X), P^X=C(X,−), and mod₁ denotes finite presentation.
The completion ref_fp requires finite presentation of both a functor and its
conjugate; ref_lf requires both to be pointwise finite-dimensional instead.
Compatible representatives retain their Yoneda embeddings in a fixed completion.
For an algebra A, Ψ_{p,q}(A) abbreviates Ψ_{p,q}(proj A).
Dated evidence notes retain the claim numbering in use when they were written.

## Completion, enlargement and canonical algebra representatives

### 1. Higher finitely presented reflexive completions and absorption

Status: proved/agent

Statement: Let C be essentially small, additive and idempotent complete.
Modules are additive Ab-valued functors. For p,q≥0 let Ψ_{p,q}(C)
consist of F∈ref_fp C with
Ext_C^i(F,P_c)=0 for 1≤i≤p and Ext_{Cᵒᵖ}^j(F*,P^c)=0 for 1≤j≤q,
for every c. Ext is computed in the large module categories. Then
E=Ψ_{p,q}(C) has the same ambient properties and contains C via Yoneda;
it also preserves k-linearity and Hom-finiteness when these are given.
For p'≥p,q'≥q, Yoneda E→Ψ_{p',q'}(E) is an equivalence. In particular
each Ψ_{p,q} is idempotent and gives a canonical maximum for equivalence
of its values, under compatible Yoneda embeddings. Moreover
Ψ_{p,q}(C)ᵒᵖ≃Ψ_{q,p}(Cᵒᵖ). For finite-dimensional A,
Ψ_{0,n−2}(proj A)≃TF_n(A), n≥2; Ψ_{0,0}=ref_fp has the canonical
inclusion into ref_lf, not necessarily an equivalence. No weak-kernel,
weak-cokernel, dualizing or finite injective-support hypothesis is required.
Functoriality on arbitrary k-linear functors is not asserted.
On the Hom-finite k-linear domain, if E has finite additive type and
G is its basic additive generator,
End_E(G) is the maximum algebra representative and every finite-dimensional
algebra representative is Morita equivalent to a corner of it. On the
Hom-finite k-linear domain, p≥1 makes Ψ_{p,q}(C) extension-closed in
Mod C; for p,q≥1 the displayed duality is exact for the inherited structures.

Evidence:

- [Finite-presentation restriction proof and comparison of dualities](notes/2026-09-13-213135-finitely-presented-completion-and-duality-analogies.md).
- [Finite-degree Ext comparison, higher idempotence and absorption](notes/2026-09-14-081316-higher-reflexive-completions-and-finite-maxima.md).
- [Additive-domain audit with Ab-valued conjugacy](notes/2026-09-23-215946-ring-extension-and-failure-of-least-representatives.md).
- [Finite-type corollary and proof](notes/2026-09-14-081316-higher-reflexive-completions-and-finite-maxima.md).
- [Extension-closure proof](notes/2026-09-14-111421-symmetric-completions-and-unbounded-gaps.md#the-algebra-only-operation-and-its-extension-closure).
- [Isbell and Avery–Leinster Set-enriched analogue](notes/2026-09-26-121210-priority-check-for-a-paper.md#findings-for-the-categorical-part).

Dependencies: none.

### 2. Maximality through two-sided density and finite presentation

Status: proved/agent

Statement: Let i:C→D be fully faithful between essentially small Hom-finite
additive idempotent-complete k-categories. Suppose X↦D(i−,X) and
X↦D(X,i−) are fully faithful into Mod C and Mod(Cᵒᵖ), respectively,
and all their values are finitely presented. Then X↦D(i−,X) induces a
fully faithful D→ref_fp C extending Yoneda, unique up to natural
isomorphism among fully faithful extensions. The Yoneda embedding
C→ref_fp C itself satisfies these hypotheses.

Evidence:

- [Proof and comparison with Isbell conjugacy and Auslander correspondence](notes/2026-09-14-075242-two-sided-density-and-the-auslander-comparison.md).

Dependencies: reflexive-categories:1.

### 3. Equivalence induced by a reflexive enlargement

Status: proved/agent

Statement: Let A be a ring, M∈ref_fp A and A∈add M, with ref_fp requiring
finite presentation of both M and M*=Hom_A(M,A). Put Γ=End_A(M).
If Γ is two-sided coherent, Hom_A(M,−) induces ref_fp A≃ref_fp Γ.
The conclusion also holds whenever A is an algebra finitely presented
over a central commutative coherent ring k₀; in that case Γ is finitely
presented over k₀ and both rings are two-sided coherent. This includes
every finite-dimensional algebra and every algebra finite over a central
commutative Noetherian ring. Equivalences respect the given scalar action;
reflexivity uses each ring's regular module, with no chosen exact structure.

Evidence:

- [Reflexive enlargement lemma and proof](notes/2026-09-13-161838-reflexive-enlargements-and-common-endomorphism-algebras.md#reflexive-enlargement-lemma).
- [Derivation from Ma–Sauter's dualizing-summand results](notes/2026-09-13-192934-literature-for-the-degree-zero-one-criterion.md#unrestricted-enlargement-from-dualizing-summands).
- [Coherent intermediates and coherent central-base extension](notes/2026-09-23-215946-ring-extension-and-failure-of-least-representatives.md).

Dependencies: reflexive-categories:5.

### 4. Common preserving enlargements for reflexive and higher equivalence

Status: proved/agent

Statement: Let k₀ be commutative coherent and let A,B be k₀-algebras
finitely presented as k₀-modules. Then ref_fp A≃ref_fp B k₀-linearly
if and only if there are X∈ref_fp A and Y∈ref_fp B with a k₀-algebra
isomorphism End_A(A⊕X)≅End_B(B⊕Y). Equivalently, reflexive equivalence
in this domain is generated by R↝End_R(R⊕U), U∈ref_fp R, and their
inverses; every equivalence admits two such enlargement steps through a
common ring. For finite-dimensional algebras ref_fp agrees with ref.
For fixed p,q≥0, any equivalence Ψ_{p,q}(A)≃Ψ_{p,q}(B) of
finite-dimensional algebras also admits a common finite endomorphism
enlargement preserving that higher completion on both sides. This does
not assert preservation under arbitrary finite adjoining in Ψ_{p,q}.

Evidence:

- [Common-enlargement theorem and proof](notes/2026-09-13-161838-reflexive-enlargements-and-common-endomorphism-algebras.md#proof-of-the-common-enlargement-characterization).
- [Extension over a commutative coherent base](notes/2026-09-23-215946-ring-extension-and-failure-of-least-representatives.md).
- [Common enlargement theorem and Ext-comparison proof](notes/2026-09-14-092626-general-higher-enlargements-and-third-torsionfree-corners.md#common-enlargements-preserve-the-higher-category).

Dependencies: reflexive-categories:3, reflexive-categories:1.

### 5. Compatible representatives, enlargement and lattice operations

Status: proved/agent

Statement: Let C be essentially small, additive and idempotent complete, put
E=ref_fp C, and let C⊆U⊆E be full additive and summand-closed through
Yoneda. Restriction embeds ref_fp U into E with image exactly the Y
for which E(−,Y)|U and E(Y,−)|U are finitely presented. It is an
equivalence if U has weak kernels and weak cokernels. Finite adjoining
also gives an equivalence when C is linear over commutative coherent k₀
with all Hom modules finitely presented over k₀, including Hom-finite
k-categories. If ref_fp C≃ref_fp D, their compatible images in E have
common preserving enlargement add(C∪D).
Full replete additive summand-closed compatible representatives form
P(E), ordered by inclusion, with greatest element E and binary join
add(C∪D). Abstract representatives are its Aut(E)-orbits. In the
Hom-finite k-linear setting a family has a meet exactly when its
intersection represents E; a family has a join exactly when the
intersection of its common upper representatives represents E. Those
intersections are the respective bounds. If E has both weak properties,
an intermediate U containing a representative represents E exactly when
it is functorially finite in E, equivalently when it has both weak properties.

Evidence:

- [Restriction criterion, finite adjunctions and common enlargement proof](notes/2026-09-13-222231-categorical-enlargements-and-failure-of-minima.md).
- [General additive scope and coherent sufficient hypotheses](notes/2026-09-23-215946-ring-extension-and-failure-of-least-representatives.md).
- [Poset and orbit formulation](notes/2026-09-24-132515-posets-and-classification-inside-a-reflexive-class.md#the-poset-requires-compatible-embeddings).
- [Every existing meet is the intersection](notes/2026-09-24-193249-meets-and-a-kronecker-nonlattice.md#a-meet-must-be-the-literal-intersection).
- [Approximation and coherence tests; arbitrary joins](notes/2026-09-24-203925-criteria-for-joins-and-meets.md).

Dependencies: reflexive-categories:1.

### 6. Equivalences of intermediate categories extend to ref

Status: proved/agent

Statement: Let C_A and C_B be full additive subcategories of finite modules
with proj A⊆C_A⊆ref A and proj B⊆C_B⊆ref B. Every k-linear equivalence
C_A→C_B extends, up to natural isomorphism on C_A, to an equivalence
ref A→ref B. In particular, for any n≥2, equivalence of the categories
TF_n(A)={X:Ext^i_{Aᵒᵖ}(Tr X,A)=0, 1≤i≤n} implies reflexive equivalence.

Evidence:

- [Common enlargement and extension](notes/2026-09-13-190728-torsionfree-equivalences-and-extension-detection.md#equivalences-inside-ref-extend-to-ref).

Dependencies: reflexive-categories:3.

### 7. Simple-module criterion for natural reflexive corner equivalences

Status: proved/agent

Statement: Let A be a nonzero basic finite-dimensional k-algebra with
primitive idempotents e_i, right simples S_i, and corresponding left
simples L_i. Let K(A) consist of the vertices i where
Extʲ_A(S_i,A)≠0 or Extʲ_{Aᵒᵖ}(L_i,A)≠0 for some j∈{0,1}.
Equivalently K(A) is the set of simples occurring in
soc(I⁰⊕I¹)⊕top(P₀⊕P₁), where I⁰,I¹ begin the minimal injective
resolution of A_A and P₀,P₁ begin the minimal projective resolution
of the right module DA.
For e_S=Σ_{i∈S}e_i, the natural restriction (−)e_S induces an
equivalence ref A≃ref(e_SAe_S) if and only if K(A)⊆S. No finite
additive type, extension-closure, or quasi-abelianity hypothesis is needed.

Evidence:

- [Localization, both centralizers, and evaluation-map proof](notes/2026-09-13-174422-minimal-reflexive-representative.md#one-sided-localization-lemma).
- [Right-module formulation and resolution terms](notes/2026-09-13-180112-homological-characterization-of-minimal-algebras.md#first-two-terms-of-the-resolutions).
- [Classical simple Ext test and literature-derived corner criterion](notes/2026-09-13-192934-literature-for-the-degree-zero-one-criterion.md).
- [Fuller's one-sided smallest corner and priority check](notes/2026-09-26-121210-priority-check-for-a-paper.md#findings-for-the-minimal-algebra-theorem).

Dependencies: reflexive-categories:3.

### 8. Canonical minimal algebra and all its reflexive realizations

Status: proved/agent

Statement: For a basic finite-dimensional algebra A, put
A_min=e₀Ae₀ with e₀=Σ_{i∈K(A)}e_i and K(A) as in claim 7.
Every sequence of proper natural corner reductions preserving ref ends
at A_min, up to k-algebra isomorphism. For basic A and B,
ref A≃ₖref B if and only if A_min≅ₖB_min. If D is the resulting
minimal basic algebra, all algebras in its reflexive equivalence class
are precisely End_D(D⊕X) for finite reflexive X. Under any equivalence
ref D→ref A, the inverse image of A contains D as a direct summand.
D is the unique Morita class attaining the least number of simple modules.

Evidence:

- [Termination, independence of realization, and endomorphism normal form](notes/2026-09-13-174422-minimal-reflexive-representative.md#reduction-terminates-at-the-stated-corner).

Dependencies: reflexive-categories:3, reflexive-categories:7.

### 9. Compulsory categorical support and least representatives

Status: proved/agent

Statement: Let E=ref_fp B for an essentially small Hom-finite additive
idempotent-complete k-category. Let Σ(E) consist of indecomposable U
whose right or left simple functor has nonzero Hom or Ext¹ into some
representable, in the large module categories. Every compatible
representative contains add Σ(E). If E≃ref A for a finite-dimensional
algebra with basic minimum D, then add Σ(E)=proj D is the least
representative among all such categories. A finite additive representative
therefore exists exactly when a finite additive least representative exists.
With I=ind E and K=ind(proj D), the finite compatible representatives
are add T for finite K⊆T⊆I. They form the lattice of finite subsets of
I minus K, with a top exactly when I is finite. If I is finite, all
representatives form the Boolean interval [K,I]. For arbitrary T⊇K,
add T represents E exactly when both restricted Hom functors in claim 5
are finitely presented. There also exist classes with an infinite least
representative and no finite-dimensional algebra representative.

Evidence:

- [Restriction, compulsory simple support, and infinite examples](notes/2026-09-23-211850-least-categorical-representatives-and-algebra-minima.md).
- [Finite-subset classification and the infinite presentation condition](notes/2026-09-24-132515-posets-and-classification-inside-a-reflexive-class.md#exact-classification-in-a-class-containing-a-finite-dimensional-algebra).
- [Finite corner criterion and proof](notes/2026-09-13-162603-finite-corner-criterion-and-dual-numbers.md#a-finite-list-from-a-finite-reflexive-category).
- [Intersection closure and explicit compulsory vertices](notes/2026-09-13-174422-minimal-reflexive-representative.md#consequences-and-consistency-checks).

Dependencies: reflexive-categories:12, reflexive-categories:1, reflexive-categories:5.

### 10. Symmetries, algebra realizations and finite reflexive type

Status: proved/agent

Statement: Let D be a basic reflexive-minimal finite-dimensional k-algebra.
Restriction induces Pic_k(D)≅Aut_k(ref D), where
autoequivalences are taken up to natural isomorphism, and these groups
are isomorphic to Out_k(D). For basic finite reflexive generators M,N
containing D, End_D(M)≅ₖEnd_D(N) exactly when N is an automorphism
twist of M. For arbitrary such generators, Morita equivalence of their
endomorphism algebras is equivalent to a twist carrying add M onto add N.
If ref D has finite type, basic realizations are the Out_k(D)-orbits
on subsets of its nonprojective indecomposables.
For a finite-dimensional A, finite reflexive type is equivalent to each of:
finitely many Morita classes of finite-dimensional algebras reflexively
equivalent to A; bounded numbers of simple modules among those algebras;
existence of a ref-rigid algebra in the class. That ref-rigid algebra is
unique up to Morita equivalence and is End_A(M), where add M=ref A.
If n=|ind(ref A)| is finite and r is the number of simples of A_min,
the possible numbers of simples in the class are exactly r,r+1,...,n.

Evidence:

- [Symmetry theorem and orbit classification](notes/2026-09-13-194110-symmetries-realizations-and-next-questions.md).
- [Finite reflexive type, class size and the unique ref-rigid algebra](notes/2026-09-27-213026-finite-reflexive-type-and-algebra-realizations.md).

Dependencies: reflexive-categories:1, reflexive-categories:3, reflexive-categories:8.

## Recognition and categorical finiteness

### 11. Intrinsic completeness and finite-type recognition

Status: proved/agent

Statement: For an essentially small Hom-finite idempotent complete
k-linear additive category C, put P_X=C(−,X) and F*=Hom_C(F,C),
so F*(X)=Hom_C(F,P_X), with the dual definition for covariant functors.
The condition that every F∈mod₁ C
with F*∈mod₁(Cᵒᵖ) and invertible evaluation F→F** be representable
is equivalent to: in every four-term complex whose two Hom sequences
are exact at both middle terms when tested on every object of C,
the middle map b has an inner inverse u with bub=b. Every ref A
for finite-dimensional A satisfies these conditions. If C has finitely
many indecomposable isomorphism classes, either condition is also
sufficient for C≃ref A for some finite-dimensional A. Without that
finiteness hypothesis, the category of finite-dimensional nilpotent
k[t]-modules satisfies both conditions but has no such realization.

Evidence:

- [Functor duality, splitting, and finite-type recognition](notes/2026-09-13-201444-unpointed-functor-recognition.md).

Dependencies: reflexive-categories:1.

### 12. Recognition by locally finite completeness and injective support

Status: proved/agent

Statement: Let C be nonzero, essentially small, Hom-finite, additive,
idempotent complete and k-linear. Write P_X=C(−,X), P^X=C(X,−),
I_U=D P^U and J_U=D P_U for indecomposable U. The finite injective
support condition means that the first two minimal injective terms of
every P_X and P^X in the large module categories are finite sums of
I_U and J_U, with finitely many labels across both sides. Let Σ be
exactly the set of labels that occur.
Then C≃ref A for a finite-dimensional A exactly when this condition
holds and ref_lf C=proj C. Under finite injective support alone,
ref_lf C≃ref End_C(⊕Σ). In the realizable case End_C(⊕Σ) is the
minimal basic algebra. With both weak kernels and weak cokernels,
finite injective support implies ref_lf C=ref_fp C.
Under finite injective support, realization is also equivalent to every
fully faithful dense and codense k-linear functor C→E being an equivalence,
where E has the same ambient hypotheses as C. Density and codensity mean
full faithfulness of the two restricted Hom functors; no finite-presentation
condition is imposed on them.

Evidence:

- [Restriction, conjugacy, recognition, and minimum reconstruction](notes/2026-09-13-203841-finite-injective-support-and-realization.md).
- [Recognition by kernels on the canonical finite support](notes/2026-09-13-230717-recognition-by-kernels-of-finite-support-diagrams.md).
- [Equivalent representability and dense–codense maximality formulations](notes/2026-10-18-220411-recognition-by-dense-and-codense-maximality.md).
- [Module-category support and comparison with Auslander recovery](notes/2026-09-13-232550-auslander-recovery-and-reflexive-minima.md).
- [Finite injective terms and the finite-presentation argument](notes/2026-09-13-205415-dualizing-varieties-and-finite-presentation-recognition.md#recognition-inside-dualizing-varieties).

Dependencies: reflexive-categories:8, reflexive-categories:6.

### 13. Algebra representatives recognized on the input category

Status: proved/agent

Statement: Let C be nonzero, essentially small, Hom-finite, additive,
idempotent complete and k-linear. Then ref_fp C≃ref A for a
finite-dimensional algebra A if and only if C has finite injective
support in the sense of claim 12 and ref_lf C=ref_fp C. If C has
weak kernels and weak cokernels, finite injective support alone is
equivalent to algebra representability of its class. If C is dualizing,
this is equivalent to finiteness of the indecomposable labels U for
which the right or left simple functor at U has nonzero Hom or Ext¹
into some representable. In every positive case the endomorphism algebra
of the basic sum of the support labels is the canonical minimum algebra.
No assumption ref_fp C=proj C is imposed, and no terminating algorithm
for arbitrary infinite C is asserted.

Evidence:

- [Direct recognition, weak-kernel reduction and dualizing simple-Ext test](notes/2026-09-23-212936-algebra-representatives-from-the-input-category.md).

Dependencies: reflexive-categories:12, reflexive-categories:9.

### 14. Finite injective support does not recognize finitely presented maxima

Status: proved/agent

Statement: Over every field k there is an essentially small Hom-finite
additive idempotent-complete k-category V with ref_fp V=proj V and
finite injective support in the exact sense of claim 12, but V is not
k-linearly equivalent to ref B for any finite-dimensional algebra B.
One construction is V=ref_fp U, where U⊆mod k(1⇉2) is generated by
all preprojectives and the indecomposable injectives. There is a natural
realization of V as a proper full subcategory of mod k(1⇉2), containing U,
whereas ref_lf V≃mod k(1⇉2). In particular ref_fp V⊊ref_lf V under
Yoneda, and V is neither dualizing nor equipped with both weak kernels
and weak cokernels. Thus claim 12's locally finite completeness cannot
be replaced by finitely presented completeness in the unrestricted scope.

Evidence:

- [Explicit modules, Hom obstruction and nonrealizability proof](notes/2026-09-13-225050-algebra-representatives-and-finite-injective-support-obstruction.md).

Dependencies: reflexive-categories:6, reflexive-categories:12, reflexive-categories:13, reflexive-categories:1, reflexive-categories:5.

### 15. Double locally finite reflexivity and the largest Hom-finite representative

Status: proved/agent

Statement: Let C be essentially small, Hom-finite, additive, idempotent
complete and k-linear, and let Φ=ref_lf, also defined on non-Hom-finite
essentially small categories by the same conjugacy and local finiteness
conditions. Put E=Φ(C) and let B⊆E consist of F with E(X,F) and
E(F,X) finite-dimensional for every X∈E. Then Φ²(C)≃B, Φ(B)≃E,
and C embeds canonically into B. Thus Φ³(C)≃Φ(C), and T=Φ²
is an idempotent Hom-finite enlargement up to equivalence. Every
Hom-finite C' with Φ(C')≃E embeds into B through that equivalence
and Yoneda; B is the canonical largest representative in this sense.
If E is Hom-finite, E→Φ(E) is an equivalence. In general Φ need
not preserve Hom-finiteness or be idempotent, even for dualizing
semisimple C. These assertions do not specify functoriality on arbitrary
k-linear functors.

Evidence:

- [Restriction formulas, iteration, and the infinite semisimple example](notes/2026-09-13-211653-locally-finite-reflexivity-without-finite-support.md).

Dependencies: none.

### 16. A categorical reflexive equivalence class with no minimal representative

Status: proved/agent

Statement: For any field k, let E be the finite-dimensional nilpotent
k[t]-modules, M_n=k[t]/(t^n), and C_S=add{M_s:s∈S}. The compatible
representatives of E are exactly C_S for unbounded S⊆N_{>0}, and
restricted Yoneda gives E≃ref_fp C_S. Every essentially small Hom-finite
additive idempotent-complete k-category with this completion is equivalent
to exactly one such C_S. Deleting any one length preserves the completion.
Thus this class has no minimal representative, and intersections of
representatives need not preserve the completion.

Evidence:

- [Nilpotent-module completion, classification and failure of minima](notes/2026-09-13-222231-categorical-enlargements-and-failure-of-minima.md#nilpotent-modules-all-unbounded-length-sets-have-the-same-completion).

Dependencies: reflexive-categories:1, reflexive-categories:5.

### 17. Injective copresentations and localization preserving representables

Status: proved/agent

Statement: Let M be a locally small k-linear abelian category and I an
injective object with finite-dimensional B=End_M(I). The objects admitting
0→F→I⁰→I¹ with I⁰,I¹∈add I form copres(I), equivalent to mod B
via D Hom_M(−,I). For M=Mod E and I=D E(G,−), with E essentially
small, Hom-finite, additive and idempotent complete, this is evaluation
at G, with inverse N↦Hom_B(E(G,−),N) and B≅End_E(G).
For any essentially small additive k-linear E, the largest localizing
subcategory T_E⊆Mod E whose quotient is fully faithful on representables
consists of the T orthogonal under Hom to the first two minimal injective
terms of every representable. If E is Hom-finite and idempotent complete
and these terms use a common finite set Σ_r of standard-injective labels,
then G_r=⊕Σ_r gives Mod E/T_E≃Mod End_E(G_r). Its right adjoint
identifies finite modules with copres(D P^{G_r}).

Evidence:

- [Reconstruction lemma, double dual and both specializations](notes/2026-09-13-235008-injective-copresentation-reconstruction.md).
- [Maximality proof, finite realization and Auslander formula](notes/2026-09-14-000357-localization-preserving-representables.md).

Dependencies: none.

## Projective reflexives and Morita rigidity

### 18. Formal Auslander–Bridger reformulation of projective reflexives

Status: proved/literature

Statement: For every finite-dimensional k-algebra A, ref A = proj A if
and only if every finite right A-module N satisfying Ext¹_A(N,A)=0 and
Ext²_A(N,A)=0 is projective.

Evidence:

- [Exact Ringel–Zhang source check and direct proof](notes/2026-09-13-170407-ext-tests-and-extension-closure.md#the-projectivity-test).

Dependencies: none.

### 19. Projective reflexives under a first-injective bound

Status: proved/agent

Statement: Let A be a finite-dimensional k-algebra whose right and left
regular injective envelopes have projective dimension at most one on
their respective sides. Then ref A=Ω²(mod A), and ref A=proj A
if and only if gl.dim A≤2. This applies to QF-3 algebras, hence every
Nakayama algebra, and to the two-sided (2,2) class. Without the
first-injective hypothesis, gl.dim A≤2 still implies ref A=proj A.

Evidence:

- [First-injective bound, Nakayama specialization and Kupisch test](notes/2026-09-26-094603-nakayama-and-monomial-tests-for-projective-reflexives.md).

Dependencies: none.

### 20. Radical-square-zero recognition of projective reflexives

Status: proved/agent

Statement: Let Q be a finite quiver, allowing loops and parallel arrows,
and A=kQ/J² over any field. Count incoming and outgoing degrees d⁻,d⁺
with arrow multiplicities. Its nonprojective indecomposable reflexive right
modules are precisely the simples S_v for which an arrow u→v satisfies
d⁻(u)>0, d⁺(u)=1, d⁻(v)=1, d⁺(v)>0. Hence ref A=proj A exactly when
there is no such arrow, without a representation-finiteness hypothesis.
For every n≥0 there is a connected algebra A_n of this form with
ref A_n=proj A_n and gl.dim A_n=n; in particular neither finite global
dimension nor finitistic dimension is bounded by this property.

Evidence:

- [Simple duals, exact quiver criterion and dimension family](notes/2026-09-23-202800-structural-criteria-for-projective-reflexives.md#exact-quiver-classification-when-the-radical-squares-to-zero).

Dependencies: none.

### 21. Structural literature criteria over short local algebras

Status: proved/literature

Statement: Let A be a split local finite-dimensional k-algebra with J³=0,
e=dim_k J/J² and a=dim_k J². If A is not self-injective, existence of a
nonprojective reflexive module implies 2≤a≤e−1 and solidity of both
radical modules; solidity means every endomorphism is scalar on the socle.
If k is algebraically closed and (e,a)=(3,2), a nonprojective reflexive
module exists exactly when J²=soc({}_A A)=soc(A_A) and A has no uniform
left ideal of length three. Equivalently, failure of that conjunction
characterizes ref A=proj A in this Hilbert type. Uniform means having
simple socle for these finite-length modules.

Evidence:

- [Ringel–Zhang Theorem 1.1 and Ringel's dimension-six Theorem 1.1, with exact source checks](notes/2026-09-23-202800-structural-criteria-for-projective-reflexives.md#structural-literature-results).

Dependencies: none.

### 22. Finite path classification of reflexives over monomial algebras

Status: proved/agent

Statement: Let A=kQ/I be finite-dimensional monomial over any field,
with paths multiplied in traversal order. For a nonzero path q:u→v put
R(q)={r∈e_vA:qr=0} and L(q)={l∈Ae_u:lq=0}. The indecomposable
reflexive right modules are exactly the isomorphism classes qA for
paths satisfying {b∈Ae_v:bR(q)=0}=Aq and
{a∈e_uA:L(q)a=0}=qA, allowing trivial paths and repeated isomorphism
classes. Thus ref A has finite additive type, and ref A=proj A iff
no positive-length path satisfies both equalities. This is a finite
test on allowed path concatenations, independent of the field for a
fixed monomial presentation.

Evidence:

- [Classical second-syzygy reduction and the canonical annihilator proof](notes/2026-09-26-094603-nakayama-and-monomial-tests-for-projective-reflexives.md#3-monomial-algebras-reduce-to-finitely-many-path-ideals).

Dependencies: none.

### 23. Projective reflexives from Betti growth and normal-local quotients

Status: proved/agent

Statement: A commutative Noetherian local ring R is BNSI if every finitely
generated nonfree module M satisfies β_1(M)<β_2(M)<β_3(M)<⋯, where
β_i(M)=dim_{R/m} Tor_i^R(M,R/m). Every finitely generated reflexive
module over a BNSI ring is free. If (S,m) is a Noetherian normal local
domain and 0≠I⊆m is contained in no height-one prime, then S/(mI) is
BNSI. In particular, for S=k[[x₁,…,x_r]], r≥2, and any proper
m-primary ideal I, the finite-dimensional algebra S/(mI) has only
projective reflexives. These include k[x₁,…,x_r]/(x₁,…,x_r)^n for
all r≥2 and n≥2.

Evidence:

- [Ramras's classical results, with explicit agent proofs and source locators](notes/2026-09-26-104554-sufficient-classes-for-projective-reflexives.md#2-ramrass-sufficient-condition-from-betti-numbers).

Dependencies: none.

### 24. Exact criterion for reflexive equivalence to force Morita equivalence

Status: proved/agent

Statement: Let A be a nonzero basic finite-dimensional k-algebra with a
complete set of primitive orthogonal idempotents. Every finite-dimensional
k-algebra B with ref B ≃ₖ ref A is Morita equivalent to A if and only if
ref A=proj A and K(A) from claim 7 is the full vertex set. Equivalently,
ref A=proj A and at each vertex at least one of Hom or Ext¹ of the right
simple into A, or Hom or Ext¹ of the left simple into A, is nonzero.

Evidence:

- [Exact rigidity criterion and proof](notes/2026-09-13-164721-rigidity-criteria-and-auslander-correspondence.md#an-exact-criterion-for-a-basic-algebra).
- [Simple-module criterion and minimal representative](notes/2026-09-13-174422-minimal-reflexive-representative.md#consequences-and-consistency-checks).

Dependencies: reflexive-categories:3, reflexive-categories:7, reflexive-categories:8.

### 25. Rigidity from corners with projective reflexives; quasi-tilted algebras

Status: proved/agent

Statement: Let A be a nonzero basic finite-dimensional k-algebra. If
ref(eAe) = proj(eAe) for every nonempty sum e of primitive orthogonal
idempotents, including e=1, then every finite-dimensional B with
ref B ≃ₖ ref A is Morita equivalent to A. In particular it suffices that
gl.dim(eAe) ≤ 2 for every such e. Every finite-dimensional quasi-tilted
algebra, including hereditary, tilted, and canonical algebras, has this
rigidity property.

Evidence:

- [Corner criterion, quasi-tilted case, and checked literature inputs](notes/2026-09-13-164721-rigidity-criteria-and-auslander-correspondence.md#a-sufficient-condition-preserved-under-taking-corners).

Dependencies: none.

### 26. Local and commutative Morita rigidity

Status: proved/agent

Statement: For a nonzero finite product A of finite-dimensional local
k-algebras, every finite-dimensional B with ref B≃ₖref A is Morita
equivalent to A exactly when ref A=proj A. This includes all
finite-dimensional commutative k-algebras. More generally, if A is any
finite product of local rings with ref_fp A=proj A, every ring B with
ref_fp B≃ref_fp A is Morita equivalent to A.

Evidence:

- [Local criterion and explicit family](notes/2026-09-13-164721-rigidity-criteria-and-auslander-correspondence.md#local-and-commutative-algebras).
- [General local-ring sufficiency](notes/2026-09-24-103113-positive-minimum-classes-over-rings.md#two-other-sufficient-mechanisms).

Dependencies: reflexive-categories:24.

### 27. Exact rigidity criterion through Morita–Tachikawa

Status: proved/agent

Statement: Let A be a finite-dimensional k-algebra with dominant dimension
at least two, and write A ≅ End_R(M) with M a generator-cogenerator in
mod R under Morita–Tachikawa. Every finite-dimensional B with ref B ≃ₖ ref A
is Morita equivalent to A if and only if mod R = add(R ⊕ DR), where
D = Hom_k(−,k). Equivalently every indecomposable R-module is projective
or injective. In this case R is representation-finite and hereditary, and
A is Morita equivalent to its classical Auslander algebra.

Evidence:

- [Morita–Tachikawa criterion and proof](notes/2026-09-13-164721-rigidity-criteria-and-auslander-correspondence.md#an-exact-answer-in-the-moritatachikawa-setting).

Dependencies: none.

## Coherence, exact structures and reconstruction

### 28. Finite presentation of conjugates and weak cokernels

Status: proved/agent

Statement: For an essentially small additive k-linear category C, the
following are equivalent: C has weak cokernels; every finitely presented
contravariant F has finitely generated conjugate F*; every such F has
finitely presented F*. The opposite statement characterizes weak kernels.
There exists a Hom-finite idempotent-complete C and a reflexive finitely
presented right C-module F of projective dimension one whose dual F*
is not even finitely generated. Thus finite presentation of F* is not
a consequence of finite presentation and reflexivity of F.
There also exists such a Hom-finite category with a reflexive F for
which F and F* are finitely generated and F* is finitely presented,
but F is not finitely presented.

Evidence:

- [Direct weak-cokernel criterion](notes/2026-09-13-215616-finitely-presented-functor-with-nonfinite-conjugate.md).
- [Finitely presented reflexive module with non-finitely-generated dual](notes/2026-09-13-225050-algebra-representatives-and-finite-injective-support-obstruction.md#a-finitely-presented-reflexive-module-whose-dual-is-not-finitely-generated).
- [Finite generation on both sides with infinitely many relations](notes/2026-09-26-174854-finitely-generated-reflexive-functors-with-infinite-relations.md).

Dependencies: none.

### 29. Dualizing module subcategories and functorial finiteness

Status: proved/agent

Statement: For a finite-dimensional k-algebra A and a full additive,
summand-closed subcategory X⊆mod A containing proj A, X is a dualizing
k-variety if and only if X is functorially finite in mod A. In particular
this equivalence applies to X=ref A, and functorial finiteness of ref A
in mod A is invariant under abstract k-linear reflexive equivalence.

Evidence:

- [Approximation proof and checked classical inheritance theorem](notes/2026-09-13-205415-dualizing-varieties-and-finite-presentation-recognition.md#when-a-module-subcategory-is-dualizing).

Dependencies: none.

### 30. Coherent representatives, enlargements and extremal obstructions

Status: proved/agent

Statement: On the essentially small additive idempotent-complete domain,
weak kernels and weak cokernels each descend from U to C whenever
C⊂U⊂ref_fp C.
Thus every representative has weak kernels and weak cokernels exactly
when the canonical maximum E does. The common enlargement add(C₁∪C₂) of
representatives in a fixed reflexive completion has either weak property
if and only if both representatives have it. On the Hom-finite k-linear
domain, finite adjoining of objects of ref_fp C preserves each weak
property; more generally this holds over commutative coherent k₀ when
all Hom modules are finitely presented over k₀. Two-sided coherence,
meaning both weak properties, is nevertheless not invariant under
reflexive equivalence: proj R is
coherent while ref R lacks both weak properties for the six-dimensional
commutative R of claim 31. Within either domain just specified,
in a class containing a coherent representative,
the coherent representatives have a maximal member exactly when the
canonical maximum E is coherent; then E is their greatest and only maximal
member under compatible embeddings. Claim 16's nilpotent-module class
has no minimal representative even in the coherent domain: all of its
representatives are two-sided coherent.

Evidence:

- [Descent, coherent enlargements and the extremal consequences](notes/2026-09-23-214405-coherent-representatives-and-reflexive-completion.md).
- [General descent and coherent-base enlargement](notes/2026-09-23-215946-ring-extension-and-failure-of-least-representatives.md).

Dependencies: reflexive-categories:31, reflexive-categories:1, reflexive-categories:5, reflexive-categories:16.

### 31. A Frobenius reflexive category without weak kernels or weak cokernels

Status: proved/agent

Statement: For any field k, put S=k[y,z]/(y²,yz,z²) and
R=S[x]/(x²), of k-dimension six. The finite reflexive R-modules
are exactly the R-modules free over S, and exactly the finite
Gorenstein-projective R-modules. With its inherited exact structure,
ref R is extension-closed and Frobenius with projective-injectives
add R. Nevertheless ref R has neither all weak kernels nor all
weak cokernels, and neither mod₁(ref R) nor mod₁((ref R)ᵒᵖ) is abelian.

Evidence:

- [Duality, periodic resolutions, and Takahashi's Theorem 37](notes/2026-09-13-202907-reflexive-category-without-weak-kernels.md).

Dependencies: reflexive-categories:26.

### 32. Exact Ext and Tor criteria for extension-closure of reflexives

Status: proved/agent

Statement: Let A be a finite-dimensional k-algebra and let
E₂(A)={N∈mod A : Ext¹_A(N,A)=Ext²_A(N,A)=0}, with right modules.
Let I⁰,I¹ be the first two injectives in a minimal injective resolution
of the left regular module. The following are equivalent: ref A is
extension-closed in mod A; every reflexive Y has
s.grade_{Aᵒᵖ} Ext¹_A(Y,A)≥2; every N∈E₂(A) has
s.grade_{Aᵒᵖ} Ext³_A(N,A)≥2; every N∈E₂(A) satisfies
Tor³_A(N,I⁰⊕I¹)=0. The strong-grade condition means Hom_{Aᵒᵖ}(U,A)=0
and Ext¹_{Aᵒᵖ}(U,A)=0 for every left submodule U of the indicated Ext
module.

Evidence:

- [Extension defect and proof of the equivalences](notes/2026-09-13-170407-ext-tests-and-extension-closure.md#an-exact-extension-closure-criterion).

Dependencies: none.

### 33. Hoshino's sufficient conditions for extension-closed reflexives

Status: proved/literature

Statement: Let A be a finite-dimensional k-algebra and I⁰,I¹ the first
two injectives in a minimal injective resolution of the left regular
module. If pd({}_A I⁰)≤2 and pd({}_A I¹)≤2, then reflexive right
A-modules are extension-closed in mod A. The same conclusion holds if
the right regular module A_A has injective dimension at most two.

Evidence:

- [Hoshino Proposition 1.6, checked sides and inequalities](notes/2026-09-13-170407-ext-tests-and-extension-closure.md#weaker-sufficient-hypotheses-than-the-two-sided-22-condition).

Dependencies: none.

### 34. Hanihara's intrinsic characterization of the two-sided (2,2)-condition

Status: proved/literature

Statement: For a finite-dimensional k-algebra A, ref A is quasi-abelian
if and only if the first two injectives in the minimal injective resolution
of each regular module A_A and {}_A A have projective dimension at most
one on their respective sides. In this case all categorical kernel–cokernel
pairs form its maximum exact structure; categorical kernels are ambient
kernels and categorical cokernels are double duals of ambient cokernels.

Evidence:

- [Hanihara theorem and checked source locators](notes/2026-09-13-172352-intrinsic-exact-structure.md#haniharas-intrinsic-characterization).

Dependencies: none.

### 35. Ambient and intrinsic exact structures are different data

Status: proved/agent

Statement: Over an algebraically closed field there are finite-dimensional
algebras A,C with ref A≃ₖref C such that ref A is not extension-closed
in mod A whereas ref C=proj C is extension-closed in mod C.
Over every field there is also an algebra with ref A=proj A whose
intrinsic category is abelian with a nonsplit maximum exact structure,
while its inherited exact structure is split; its regular module is not
projective for the maximum exact structure.

Evidence:

- [Ringel's example and the reflexive enlargement construction](notes/2026-09-13-170407-ext-tests-and-extension-closure.md#ambient-extension-closure-is-not-invariant-under-reflexive-equivalence).
- [Intrinsic sequence and direct categorical verification](notes/2026-09-13-172352-intrinsic-exact-structure.md#a-nonsplit-intrinsic-sequence-between-ambient-projectives).

Dependencies: reflexive-categories:3.

### 36. Submodule-closed subcategories determine the Morita class

Status: proved/agent

Statement: Let E_A⊆mod A and E_B⊆mod B be full additive subcategories
containing all projectives and closed under submodules, for finite-dimensional
k-algebras A and B. Every k-linear equivalence E_A≃E_B restricts to
proj A≃proj B and implies Morita equivalence. Each E has all categorical
kernels and cokernels; categorical cokernel maps are exactly ordinary
module surjections between its objects, and the objects projective with
respect to these maps are exactly the ordinary projectives. In particular
Sub A≃Sub B if and only if A and B are Morita equivalent.

Evidence:

- [Intrinsic reconstruction proof](notes/2026-09-13-190728-torsionfree-equivalences-and-extension-detection.md#torsionless-categories-reconstruct-the-algebra).
- [General submodule-closure theorem](notes/2026-09-14-001351-assignments-submodules-syzygies-and-gp.md#submodule-closure-gives-intrinsic-morita-recovery).

Dependencies: none.

### 37. Ambient exact data can recover the Morita class

Status: proved/agent

Statement: For every finite-dimensional A,
proj A={X∈ref A:Ext¹_A(X,Y)=0 for all Y∈ref A}. Thus an additive
k-linear equivalence of reflexive categories preserving their ambient
Ext¹ bifunctors forces Morita equivalence. Independently, let
E_A⊆mod A and E_B⊆mod B be full additive subcategories containing
projectives, with all categorical kernels in E_A. Any k-linear
equivalence E_A≃E_B preserving and reflecting ambient short-exact
diagrams forces Morita equivalence. Extension-closure is not required.

Evidence:

- [Projective recognition and proof](notes/2026-09-14-095217-bimodule-reflexivity-and-independent-minima.md#a-different-modification-that-collapses-to-morita-equivalence).
- [Recovery lemma and seven-dimensional counterexample](notes/2026-09-13-185347-obstructions-to-categorical-degree-generalizations.md#remembering-ambient-short-exact-sequences-can-recover-the-algebra).

Dependencies: none.

## Representative posets and lattices

### 38. Module-category representatives and the global lattice criterion

Status: proved/agent

Statement: Let B be a finite-dimensional k-algebra. A full replete additive
summand-closed subcategory C⊆mod B gives an equivalence
mod B≃ref_fp C by restricted Yoneda if and only if C is functorially
finite and contains proj B and inj B. Thus add(B⊕DB) is the least
compatible representative, where D=Hom_k(−,k). The full categorical
poset P(mod B) is a lattice if and only if B is representation-finite;
then it is the finite Boolean lattice on indecomposables that are neither
projective nor injective. If B is representation-infinite, P(mod B)
has pairs without meets and directed families of finite representatives
without joins; it is neither upward closed nor closed under directed
unions. These assertions hold over any field. In particular, for a
self-injective finite-dimensional A, P(ref A) is a lattice exactly when
A is representation-finite.

Evidence:

- [Approximation classification and explicit Kronecker obstruction](notes/2026-09-24-132515-posets-and-classification-inside-a-reflexive-class.md#classification-when-the-completion-is-a-module-category).
- [Two representatives without a binary meet](notes/2026-09-24-193249-meets-and-a-kronecker-nonlattice.md#two-representatives-whose-meet-does-not-exist).
- [A directed family without a join](notes/2026-09-24-203925-criteria-for-joins-and-meets.md#arbitrary-joins).
- [Global criterion over any field](notes/2026-09-24-210132-global-lattice-property.md#complete-classification-when-emod-b).

Dependencies: reflexive-categories:5, reflexive-categories:39.

### 39. Booleanity of lattices under almost split morphisms and an infinite example

Status: proved/agent

Statement: Let E be an essentially small Hom-finite k-linear
Krull–Schmidt reflexive completion with weak kernels, weak cokernels,
left and right almost split morphisms at every indecomposable, and a
least compatible representative L. Then P(E) is a lattice if and only
if every full replete additive summand-closed L⊆U⊆E represents E.
In that case P(E) is the complete Boolean lattice on ind E\ind L.
More generally, without these additional hypotheses, any P(E) which
is a lattice is distributive. The abelian category E of bounded complexes
of finite-dimensional k-vector spaces, with chain maps, has P(E)≅2^ℤ:
the least representative consists of finite sums of the two-term identity
complexes, and each stalk complex is an independent optional label.
This E is connected and has infinitely many indecomposables; its class
has no finite-dimensional algebra representative.

Evidence:

- [Almost split decomposition, global Booleanity and bounded-complex example](notes/2026-09-24-210132-global-lattice-property.md).

Dependencies: reflexive-categories:5, reflexive-categories:9.

### 40. Lattice finiteness under submodule closure and the dualizing reduction

Status: proved/agent

Statement: Let A be a finite-dimensional k-algebra and P(ref A) the full
compatible categorical representative poset. If every torsionless right
A-module is reflexive, equivalently ref A is closed under submodules
or images, then P(ref A) is a lattice exactly when ref A has finite
additive type. In that case it is the finite Boolean lattice on the
nonprojective indecomposable reflexives; in infinite type there are
pairs without meets and directed families of finite representatives
without joins. A sufficient hypothesis is inj.dim(_A A)≤1, including
two-sided 1-Iwanaga–Gorenstein algebras. More generally, if ref A is
dualizing, then P(ref A) is a lattice exactly when every full replete
additive summand-closed X⊆ref A is functorially finite in mod A,
equivalently in ref A. This forces finitely many indecomposable reflexives
of each bounded composition length. Whether the dualizing hypothesis
alone makes the lattice property force finite type remains open here.

Evidence:

- [Dualizing reduction, submodule-closure theorem and bounded-length obstruction](notes/2026-09-24-220942-lattice-finiteness-under-submodule-closure.md).

Dependencies: reflexive-categories:29, reflexive-categories:9, reflexive-categories:56, reflexive-categories:39.

### 41. Countable failures and radical obstructions in dualizing algebra classes

Status: proved/agent

Statement: Let A be a finite-dimensional k-algebra. For any full additive
summand-closed functorially finite X⊆mod A, choose a left X-approximation
A→G and a right X-approximation I→DA. Then X has finite additive type
iff its categorical radical is nilpotent, iff r_X^∞=0, iff
r_X^∞(G,I)=0. No containment of A or DA in X is required. If E=ref A
is dualizing, P(E) is a lattice iff every increasing sequence of finite
additive representatives has a supremum in P(E). Any failure is witnessed
by such a sequence whose union is a nonrepresentative intersection of
two representatives. The lattice property also forces r_X^∞≠0 for
every infinite full additive summand-closed X⊆E.

Evidence:

- [Radical criterion, countable approximation witnesses and missing suprema](notes/2026-09-24-225616-countable-witnesses-and-radical-obstructions.md).

Dependencies: reflexive-categories:9, reflexive-categories:39, reflexive-categories:40.

### 42. Gabriel–Roiter obstructions for dualizing representatives

Status: proved/agent

Statement: Let A be a finite-dimensional k-algebra, E=ref A, D its basic
reflexive minimum and L=proj D. Call U∈P(E) a dualizing representative
if U is functorially finite in mod D. If P(E) is a lattice, then every
full additive summand-closed subcategory of every dualizing representative
U is functorially finite in mod D. Moreover, for every length function ℓ on
mod D, with Gabriel–Roiter measure μ_ℓ and comeasure μ*_ℓ(X)=μ(DX), every
nonempty set of indecomposables of U has an element of largest μ_ℓ and one
of largest μ*_ℓ. Hence ind U has no infinite strictly μ_ℓ- or
μ*_ℓ-ascending sequence, no infinite sequence X_0→X_1→⋯ of proper
monomorphisms, and no infinite sequence ⋯→X_1→X_0 of proper epimorphisms
between indecomposables. For nonprojective indecomposable Y in such U,
minimal left and right almost split morphisms in U are nonsplit
monomorphisms and epimorphisms respectively. These obstructions apply to E
itself when E is dualizing.

Evidence:

- [Dualizing representatives, Gabriel's main property and greedy paths](notes/2026-09-25-100003-gabriel-roiter-obstructions-and-a-noncoherent-nonlattice.md#1-dualizing-representatives-and-the-lattice-property).

Dependencies: reflexive-categories:29, reflexive-categories:5, reflexive-categories:39, reflexive-categories:40, reflexive-categories:41.

### 43. Stable morphisms obstruct hereditary approximation

Status: proved/agent

Statement: For a finite-dimensional k-algebra A, write Hom̲_A for Hom modulo
maps through projectives. If pairwise nonisomorphic nonprojective
indecomposables X_i satisfy Hom̲_A(X_i,X_j)=0 for i<j, then A has no left
add{X_i}-approximation. If all X_i are reflexive and the vanishing holds
for i>j instead, A has no right add{X_i}-approximation. Consequently,
if a functorially finite U⊆mod A contains proj A, lies in ref A, and
contains either family, P(ref A) is not a lattice. Independently, a
covariantly finite additive summand-closed U⊆mod A has finite additive type
whenever, for each nonprojective indecomposable G∈U, only finitely many
nonprojective indecomposables X∈U have Hom̲_A(G,X)≠0.

Evidence:

- [Stable approximation obstructions and finite support](notes/2026-09-25-105343-stable-morphisms-and-frobenius-representatives.md#1-a-map-through-projectives-cannot-cover-a-module-from-nonprojectives).

Dependencies: reflexive-categories:5, reflexive-categories:39, reflexive-categories:42.

### 44. Representatives of a Frobenius completion via its stable category

Status: proved/agent

Statement: Let A be a finite-dimensional k-algebra and suppose E=ref A
has a Frobenius exact structure with projective-injectives proj A. Put
T=E/[proj A]. For every additive summand-closed proj A⊆U⊆E, U represents
E iff U is functorially finite in E iff its image in T is functorially
finite. No coherence of E is assumed. If T has left and right almost split
morphisms, the interval [proj A,E] of representatives is a lattice iff
every additive summand-closed subcategory of T is functorially finite;
then the interval is the complete Boolean lattice on ind T. If each object
of T has finite incoming and outgoing indecomposable Hom support, this
Boolean conclusion holds directly. It describes the full P(E) whenever
proj A is the least representative, in particular for nonzero local A.

Evidence:

- [Frobenius interval theorem and conditional Boolean mechanism](notes/2026-09-25-105343-stable-morphisms-and-frobenius-representatives.md#2-frobenius-completions-need-only-stable-approximations).

Dependencies: reflexive-categories:5, reflexive-categories:9, reflexive-categories:39.

### 45. Reflexivity for a triangular extension of a Frobenius algebra

Status: proved/agent

Statement: Let B be a finite-dimensional Frobenius k-algebra and M a
finite-dimensional right B-module. Put A=[B 0; M k] and let
Q=(M,k,id) be its new-vertex projective. The finite-dimensional reflexive
right A-modules are precisely Q^r⊕(C,0), where r≥0 and C∈mod B satisfies
Hom̲_B(C,M)=0; stable Hom is modulo maps through B-projectives.
This characterizes invertibility of canonical evaluation, not just
isomorphism with the double dual.

Evidence:

- [Triangular evaluation calculation](notes/2026-09-25-113329-seven-dimensional-boolean-counterexample.md#1-reflexivity-for-a-triangular-algebra).

Dependencies: none.

### 46. Two socle directions give tensor-product nonlattices

Status: proved/agent

Statement: Let S be a finite-dimensional commutative local k-algebra with
residue field k and dim_k soc S≥2. Let B=kQ/I be split basic, connected,
nonsemisimple and Frobenius, and put A=S⊗_k B. For every finite-dimensional
quotient C of the path algebra obtained by doubling every arrow of Q,
the construction F:mod C→ref A in the evidence gives an intersection-
preserving order embedding X↦add(A⊕F(X)) on additive summand-closed
subcategories. Its image is a representative iff X is functorially finite
in mod C. There is a representation-infinite choice of C over every field,
so ref A has infinite additive type and P(ref A) has two representatives
without a meet. If in addition (rad S)²=0 and dim_k rad S≥2, then for
every split basic Frobenius B, allowing disconnected B, P(ref(S⊗_k B))
is a lattice iff ref(S⊗_k B) has finite additive type iff B is semisimple.
In the semisimple case the representative poset is a singleton.

Evidence:

- [Doubled-quiver construction, adjunctions and the tensor-family classification](notes/2026-09-25-110357-two-socle-directions-and-tensor-product-nonlattices.md).

Dependencies: reflexive-categories:29, reflexive-categories:5, reflexive-categories:20, reflexive-categories:38.

### 47. Infinite Boolean representative lattice for a seven-dimensional algebra

Status: proved/agent

Statement: Over any field k, set B=k⟨x,y⟩/(x²,y²,xy+yx),
M=B/(x), and A=[B 0; M k], of dimension seven. For V∈mod_fd k[t],
let L(V) have zero new-vertex component and old-vertex module
k[x]/(x²)⊗_k V, with y acting as x times the t-action. The indecomposables
of E=ref A are its two projectives P,Q and L(k[t]/(p^n)) for monic
irreducible p∈k[t] and n≥1. Here E=Gproj A and has no weak kernels.
The compatible representatives are exactly all full replete additive
summand-closed proj A⊆U⊆E. Thus P(E) is the complete Boolean lattice
2^(Irr(k[t])×N_{>0}), while E has infinite additive type. In particular
over F₂, P(E)≅2^N. This refutes the unrestricted lattice–finiteness
conjecture for finite-dimensional algebras.

Evidence:

- [All-field exterior presentation, classification and stable morphisms](notes/2026-09-25-120000-field-independence-via-the-exterior-algebra.md).
- [Classification, stable approximations, compulsory projectives and full poset](notes/2026-09-25-113329-seven-dimensional-boolean-counterexample.md).
- [Finite QPA audit, with its strictly bounded scope](../../results/reflexive-categories/triangular-tube-lattice.md).
- [Finite sign audit over GF(3)](../../results/reflexive-categories/triangular-tube-signs.md).

Dependencies: reflexive-categories:44, reflexive-categories:45.

### 48. Characteristic dependence for the commutative triangular example

Status: proved/agent

Statement: For any field k, put B=k[x,y]/(x²,y²), M=B/(x), and
A=[B 0; M k]. Then P(ref A) is a lattice if and only if char k=2.
In characteristic two it is an infinite complete Boolean lattice.
In every other characteristic, including zero, there are two compatible
representatives with no meet, even though ref A=Gproj A still has the
same indecomposable labels P,Q,L(k[t]/(p^n)) as in claim 47.

Evidence:

- [The sign twist and two representatives without a meet](notes/2026-09-25-120000-field-independence-via-the-exterior-algebra.md#4-why-the-original-commutative-presentation-fails-when-char-k2).

Dependencies: reflexive-categories:44, reflexive-categories:45, reflexive-categories:47.

## Rings and orders

### 49. Minimal representatives of complete normal local domains

Status: proved/agent

Statement: Let R be a complete Noetherian normal local domain. The nonzero
rings A with ref_fp A≃ref R are exactly End_R(N) for nonzero
N∈ref R, as abstract rings. Minimal compatible categorical representatives
are exactly add M for indecomposable reflexive M, and every representative
contains one. A least representative exists exactly when R is regular
of dimension at most two, equivalently ref R=proj R. There is a unique
minimal ring Morita class exactly when every indecomposable reflexive
R-module has rank one. For a DVR or a regular local ring of dimension
two, all ring representatives are matrix rings over R, even without
completeness.
For any Noetherian normal domain R, the compatible representatives in
ref R are exactly its nonzero full replete additive summand-closed
subcategories with weak kernels and weak cokernels. In the complete
local case finite representatives form the poset of nonempty finite
subsets of ind(ref R); in finite type the whole poset is Boolean with
its bottom removed.

Evidence:

- [Normal-domain classification, leastness and rank criteria, and surface examples](notes/2026-09-23-223726-dimension-and-minima-over-complete-local-domains.md).
- [All categorical representatives via coherence](notes/2026-09-24-132515-posets-and-classification-inside-a-reflexive-class.md#a-second-exact-description-the-class-of-a-normal-domain).

Dependencies: reflexive-categories:1, reflexive-categories:5, reflexive-categories:30.

### 50. Shifted simple Ext support for constant families over regular bases

Status: proved/agent

Statement: Let B be a nonzero basic finite-dimensional k-algebra,
R_d=k[[t₁,...,t_d]] and Λ=R_d⊗_k B, with d≥0. For each right B-simple S,
inflated to Λ, Ext_Λ^q(S,Λ)=0 for q<d and
Ext_Λ^(d+j)(S,Λ)≅Ext_B^j(S,B) for j≥0, and likewise on the left.
For the lifted primitive idempotents, let K_d(Λ) be the labels detected
by right or left simple Ext in degrees d,d+1. Natural restriction to the
corner e_TΛe_T is a reflexive equivalence exactly when K_d(Λ)⊆T.
Thus its passing corners form the same Boolean interval as those of B,
and the least passing corner is R_d⊗_k B_min. This does not assert
leastness in the whole unpointed equivalence class. The unshifted
degree-0,1 simple criterion already fails for d=1 and B=k(1→2→3).

Evidence:

- [Koszul change of rings, scalar extension of centralizers, and the DVR obstruction](notes/2026-09-23-223726-dimension-and-minima-over-complete-local-domains.md).

Dependencies: reflexive-categories:3, reflexive-categories:7.

### 51. Closed and generic simple tests for reflexive corners over a DVR

Status: proved/agent

Statement: Let R be a complete DVR with fraction field K and Λ a nonzero
module-finite R-algebra, allowing R-torsion. For an idempotent e, natural
restriction ref Λ→ref(eΛe) is an equivalence exactly when all omitted
right and left Λ-simples have vanishing Ext in degrees 0,1 into the
regular module and the generic corner of Λ_K is a natural reflexive
equivalence. The latter condition is the finite-dimensional degree-0,1
simple test over K. For basic Λ, its passing subsets are precisely those
containing the closed critical labels and meeting the supports, on the
original primitive idempotents, of all critical generic simples on both
sides. Thus there is a finite description by intersection requirements,
and every Λ has a minimal compatible corner; a least passing corner
exists exactly when the intersection of all passing subsets itself passes.

Evidence:

- [DVR localization proof, finite intersection requirements and minimal existence](notes/2026-09-23-225720-module-finite-dvr-algebras-and-minima.md).

Dependencies: reflexive-categories:3, reflexive-categories:7.

### 52. Canonical minima from abelian localizations off the closed point

Status: proved/agent

Statement: Let R be henselian Noetherian local and Λ a nonzero basic
module-finite R-algebra with central R-action. Assume ref Λ_p is
abelian for every nonmaximal p, equivalently dom.dim Λ_p≥2 whenever
Λ_p≠0. Then S=R/ann_R Λ has dimension at most one. The condition is
vacuous over an Artinian local base and includes semisimple and
self-injective generic algebras over a one-dimensional base. Let C be
the labels detected by right or left Λ-simple Ext in degrees 0,1.
Passing corners form the Boolean interval of subsets containing C.
The subcategory add(e_CΛ) is least among all compatible R-linear
additive categorical representatives of ref Λ. Its basic endomorphism
algebra D=e_CΛe_C is independent of the starting basic representative
up to R-algebra isomorphism and gives the unique minimal Morita class
of module-finite algebra representatives. All such algebras are End_D(D⊕X) for
X∈ref D, allowing repetitions. If dim S=1 and a parameter t of S is
regular on Λ, then C is the union of the right and left socle labels
of Λ/tΛ. In particular this includes classical orders over complete DVRs.

Evidence:

- [Generic fullness, common-enlargement argument and socle formula](notes/2026-09-23-225720-module-finite-dvr-algebras-and-minima.md).
- [Parameter proof over henselian bases with abelian generic reflexive categories](notes/2026-09-24-103113-positive-minimum-classes-over-rings.md#one-dimensional-henselian-bases).
- [Effective dimension, Artinian specialization and removal of the dimension hypothesis](notes/2026-09-26-180443-abelian-localizations-and-effective-dimension.md).
- [Leastness among all categorical representatives](notes/2026-09-26-184339-categorical-leastness-over-henselian-bases.md).

Dependencies: reflexive-categories:3, reflexive-categories:4.

### 53. Height-one corner detection and minimal existence for free orders

Status: proved/agent

Statement: Let R be a Noetherian normal domain of positive dimension and
Λ a module-finite R-algebra reflexive as an R-module. Natural restriction
by e is a regular-module reflexive equivalence exactly when it is so
after localization at every height-one prime of R. If Λ_K is semisimple,
the local conditions are vanishing Ext¹ into the regular module for all
omitted right and left Λ_p-simples, equivalently retention of the two
socle supports of Λ_p/pΛ_p. For an R-free order with central simple
generic fiber, only finitely many height-one primes impose nontrivial
conditions on nonzero corners. Over a complete Noetherian local base,
every finite free algebra has a minimal compatible representative obtained
by a finite sequence of natural corner reductions, remaining R-free.
More generally every semiperfect ring has a minimal compatible
representative for ref_fp, without a Noetherian or central-base hypothesis.

Evidence:

- [Reflexive centralizers, localized socle tests and termination](notes/2026-09-24-081502-free-orders-height-one-corners-and-minima.md).
- [Minimal existence for arbitrary semiperfect rings](notes/2026-09-24-103113-positive-minimum-classes-over-rings.md#minimal-existence-for-semiperfect-rings).

Dependencies: reflexive-categories:3, reflexive-categories:1, reflexive-categories:51.

### 54. Nonunique minima for free DVR algebras and higher-dimensional orders

Status: proved/agent

Statement: Over every complete DVR R there are R-finite free algebras with
equivalent R-linear reflexive categories which are distinct minimal
compatible representatives and are not Morita equivalent even as abstract
rings. Their generic fibers can be the same hereditary algebra, and
their common class has no least representative.
Over every complete regular local ring R of dimension at least two,
a single R-linear reflexive-equivalence class has infinitely many
pairwise non-Morita-equivalent minimal local R-free orders with
center R, split central simple generic fibers and isolated singularities
in Auslander's sense. Minimality holds among unrestricted compatible
representatives. Their class has no least member. In dimension two
the intrinsic reflexive modules are exactly the R-free modules.

Evidence:

- [Cube presentations, free endomorphism orders and isolated singularities](notes/2026-12-31-200905-absolutely-minimal-isolated-split-orders-in-dimension-at-least-two.md). Constructing subagent coxeter, no independent audit or owner check.
- [Explicit matrix orders, tensor common order and coordinate conditions](notes/2026-09-24-081502-free-orders-height-one-corners-and-minima.md).
- [Isolated singularities in dimension two, explicit nonprojective lattices and Auslander's theorem](notes/2026-09-24-083012-isolated-order-singularities-and-nonunique-minima.md).
- [Explicit algebras, common matrix algebra, socle proof and intrinsic torsion-length invariant](notes/2026-09-23-225720-module-finite-dvr-algebras-and-minima.md).

Dependencies: reflexive-categories:51, reflexive-categories:53.

### 55. Azumaya rigidity within the class of free orders

Status: proved/agent

Statement: Let R be complete regular local and A Azumaya over R. If an
R-free algebra B satisfies ref B≃_Rref A, then B is Morita equivalent
to A. Under every such equivalence the image of B is an A-progenerator,
so all R-free representatives have the same compatible projective
subcategory. In particular every R-free algebra reflexively equivalent
to R is a matrix algebra over R. More generally, a finite free R-algebra
with central simple generic fiber that is Azumaya at every height-one
prime is Azumaya over R. These assertions do not extend the rigidity
conclusion to arbitrary module-finite representatives in dimension at
least three.

Evidence:

- [Determinant extension, étale splitting and rank-one reflexive modules](notes/2026-09-24-081502-free-orders-height-one-corners-and-minima.md).

Dependencies: none.

### 56. Submodule closure forces a least representative over coherent rings

Status: proved/agent

Statement: Let A be two-sided coherent and suppose every finitely
presented torsionless right A-module is reflexive. Then proj A is the
least compatible representative in its entire categorical ref_fp
equivalence class. Under any equivalence F:ref_fp B≃ref_fp A for a
ring B, the module M=F(B) satisfies A∈add M and B≅End_A(M). A sufficient
condition is Ext²_{Aᵒᵖ}(N,A)=0 for every finitely presented left module N;
in particular inj.dim(_A A)≤1 suffices. This includes two-sided Noetherian
rings with both self-injective dimensions at most one. If in addition
ref_fp A=proj A, every such B is Morita equivalent to A; this applies
to two-sided semihereditary rings, including Noetherian hereditary rings
and commutative Prüfer domains.

Evidence:

- [Categorical cokernels, compulsory projectives and the evaluation sequence](notes/2026-09-24-103113-positive-minimum-classes-over-rings.md#submodule-closure-forces-a-least-representative).

Dependencies: none.

## Higher and modified completions

### 57. Degree-tested corner operations and their canonical minima

Status: proved/agent

Statement: Let A be a basic finite-dimensional algebra, e a sum of primitive
idempotents, and B=eAe. Let K_r(A) detect nonzero Extʲ of the corresponding
right or left simple into A for some 0≤j≤r. Then K_0(A)⊆supp(e) iff
both action maps A→End_B(Ae) and Aᵒᵖ→End_{Bᵒᵖ}(eA) are injective.
Also K_2(A)⊆supp(e) iff both maps are isomorphisms and
Ext¹_B(Ae,Ae)=Ext¹_{Bᵒᵖ}(eA,eA)=0. Equivalently in the latter case,
restriction preserves Hom and Ext¹ between projectives on both sides.
Its inverse operations are B↝End_B(M), where M is a reflexive generator
containing B and Ext¹_B(M,M)=Ext¹_{Bᵒᵖ}(M*,M*)=0.
For r∈{0,1,2}, the equivalence relation on basic finite-dimensional
algebras generated by corners retaining K_r and algebra isomorphisms
has a unique terminal basic algebra, characterized by full K_r support.
Repeated cuts to K_r terminate independently of choices and compute
the unique representative with the least number of simples. One-step
termination is not asserted for r=0,2.

Evidence:

- [Corner criteria and inverse operations](notes/2026-09-13-181451-degree-truncations-and-cover-minima.md#what-the-degree-conditions-mean).
- [Factoring, diamonds, and termination](notes/2026-09-13-181451-degree-truncations-and-cover-minima.md#unique-minima-for-the-operation-equivalences).

Dependencies: reflexive-categories:3, reflexive-categories:7.

### 58. Obstructions to the adjacent torsionfree-category interpretations

Status: proved/agent

Statement: The two-sided degree-zero simple test need not preserve torsionless
categories, and the degree-0,1,2 test need not preserve 3-torsionfree
or ordinary third-syzygy categories. Over every field, degree-0,1,2
operation equivalence is strictly between Morita and reflexive equivalence,
and degree-zero operation equivalence is strictly coarser than reflexive
equivalence. For every r≥2, full K_r support is insufficient for
minimality in additive (r+1)-torsionfree equivalence.
If proj A⊆C(A)⊆torsionless A are full k-linear subcategories for
all finite-dimensional A, equivalence C(B)≃C(kQ) for finite acyclic Q
forces B Morita equivalent to kQ. Consequently full K_0 support is
not necessary for minimality under any such assignment.

Evidence:

- [Symbolic examples and strictness proofs](notes/2026-09-13-181451-degree-truncations-and-cover-minima.md#degree-0-does-not-give-torsionless-equivalence).
- [Direct obstruction to the categorical minimum characterization](notes/2026-09-13-183714-categorical-minimality-question-correction.md#k_2-sincerity-does-not-characterize-minimal-3-torsionfree-realizations).
- [Ordinary third-syzygy obstruction](notes/2026-09-14-074325-non-ig-gp-transport-and-syzygy-obstruction.md#ordinary-third-syzygies-the-next-support-cutoff-fails).
- [Projective endomorphism and corner proof](notes/2026-09-13-185347-obstructions-to-categorical-degree-generalizations.md#degree-zero-a-whole-class-of-module-subcategories-cannot-work).

Dependencies: reflexive-categories:57.

### 59. Right-only degree conditions and operation minima

Status: proved/agent

Statement: For a finite-dimensional A and idempotent e, vanishing of
Hom_A(S,A) and Ext¹_A(S,A) for every right simple S killed by e is
equivalent to A→End_{eAe}(Ae) being an isomorphism. Its inverse operations
are exactly B↝End_B(B⊕X) with X an arbitrary finite right B-module.
The equivalence relation generated by these operations, their inverses,
and Morita equivalences is strictly coarser than reflexive equivalence.
Each class has a unique basic representative with the least number of
simples, computed by repeated cuts to the vertices detected by right
Hom or Ext¹ into the regular module. Terminality means every vertex is
detected; no one-step termination assertion is made.

Evidence:

- [Generator description, strict example, and diamond proof](notes/2026-09-13-192007-one-sided-degree-conditions.md).

Dependencies: reflexive-categories:7, reflexive-categories:8.

### 60. Third and higher torsionfree transport

Status: proved/agent

Statement: Let M∈ref A contain A as a summand, Γ=End_A(M), and
F=Hom_A(M,−). For each X∈ref A, FX∈TF_3(Γ) if and only if the map
Ext¹_{Aᵒᵖ}(X*,M*)→Hom_k(Hom_{Aᵒᵖ}(M*,X*),Ext¹_{Aᵒᵖ}(M*,M*))
sending ξ to (u↦u*ξ), where u*ξ denotes pullback, is injective.
No self-orthogonality hypothesis is required.
For n≥3, if Ext^i_{Aᵒᵖ}(M*,M*)=0 for 1≤i≤n−2, F gives
{X∈ref A:Ext^i_{Aᵒᵖ}(X*,M*)=0, 1≤i≤n−2}≃TF_n(Γ).
This source is contained in TF_n(A), and F preserves the full TF_n
categories exactly when the displayed vanishing holds for every
X∈TF_n(A).

Evidence:

- [Extension-class identification and criterion](notes/2026-09-13-190728-torsionfree-equivalences-and-extension-detection.md#unrestricted-transport-at-degree-three).
- [Injective-resolution comparison](notes/2026-09-13-190728-torsionfree-equivalences-and-extension-detection.md#higher-transport-under-explicit-self-ext-vanishing).

Dependencies: reflexive-categories:3.

### 61. Abelian third-torsionfree classes and Auslander–Reiten transport

Status: proved/agent

Statement: For a finite-dimensional R, finite generator-cogenerator M,
Γ=End_R(M), and X∈mod R, one has
`D Ext¹_{Γᵒᵖ}(Hom_R(X,M),Γ)≅Hom_R(X,τM)/[M](X,τM)`,
where [M] denotes maps through add M and τP=0 for projectives.
Under Hom_R(M,−):mod R≃ref Γ, X maps into TF₃(Γ) exactly when
this quotient is zero; in particular TF₃(Γ)=ref Γ exactly when τM∈add M.
Put C₀(R)=add({R}∪{τʲ(DR):j≥0}). There is a finite-dimensional
B with TF₃(B)≃mod R exactly when C₀(R) has finite additive type.
All representatives are Morita equivalent to End_R(M) for finite
generator-cogenerators with τM∈add M. The endomorphism algebra of a
basic generator of C₀(R) is the unique basic minimum and a corner of
every basic representative. Every abelian TF₃(B) equals ref B and is
equivalent to some mod R; abelianness is equivalent to domdim B≥2
and both regular injective dimensions being at most two.

Evidence:

- [Classification, minimum proof and checked precluster tilting correspondence](notes/2026-09-14-090041-abelian-third-torsionfree-minima.md).
- [Quotient formula and proof](notes/2026-09-14-090041-abelian-third-torsionfree-minima.md#an-auslander–reiten-quotient-formula).

Dependencies: none.

### 62. The least algebra in every third-torsionfree class

Status: proved/agent

Statement: Let Γ be basic finite-dimensional over any field, K its
two-sided simple Hom/Ext¹ support, and H the vertices outside K whose
right simple is isomorphic to Ext¹_{Γᵒᵖ}(U,Γ) for some reflexive left
module U. Use the graph j→i when Ext²_{Γᵒᵖ}(L_i,Γe_j)≠0. Restriction
gives TF₃(Γ)≃TF₃(e_T Γe_T) exactly when T contains K∪H and is
graph-closed. For T⊇K, graph closure alone means restriction sends
TF₃(Γ) into TF₃(e_T Γe_T). The corner on the graph closure of K∪H
is the least basic algebra in the entire TF₃-equivalence class,
unique up to isomorphism. This includes infinite additive type.

Evidence:

- [General corner criterion and common enlargement](notes/2026-09-14-092626-general-higher-enlargements-and-third-torsionfree-corners.md).
- [Realization of simple quotients and unpointed leastness](notes/2026-12-31-195240-least-algebras-for-third-torsionfree-categories.md).

Constructing subagent coxeter, not independently audited or owner-checked.

Dependencies: reflexive-categories:7, reflexive-categories:1, reflexive-categories:32.

### 63. Bimodule reflexivity, independent corners and canonical minima

Status: proved/agent

Statement: Let _B U_A be a finite faithfully balanced bimodule, with
ref_U(A) the finite right modules having invertible U-bidual evaluation.
For vertex idempotents e∈A and f∈B, restriction on both sides gives
equivalences to the fUe-reflexive categories exactly when e and f
retain the respective right and left simple Hom/Ext¹ supports of U.
Then fUe is faithfully balanced and restriction commutes with duality.
Hom_A(A⊕U,−) identifies ref_U(A) with ref End_A(A⊕U).
Each such category E has a unique least faithfully balanced bimodule
realization, up to Morita equivalence on both sides carrying the bimodule,
obtained by those independent support cuts. Intrinsically, let P₀,I₀
be the basic sums of the separate right and left standard-injective
labels in the first two injective terms of all representables of E.
All realizations are (End_E(P),End_E(I),E(P,I)) with P₀∈add P and
I₀∈add I; the least is given by P₀,I₀. The least ordinary algebra
is End_E(basic(P₀⊕I₀)), and ref_fp E=proj E.

Evidence:

- [Independent corner theorem and ordinary realization proof](notes/2026-09-14-095217-bimodule-reflexivity-and-independent-minima.md).
- [Intrinsic support, minimum and enlargement classification](notes/2026-09-14-095217-bimodule-reflexivity-and-independent-minima.md#intrinsic-support-and-the-one-step-minimum).

Dependencies: reflexive-categories:12.

### 64. Additive GP and higher syzygy recovery have additional ambiguity

Status: proved/agent

Statement: Over every field there are non-Morita-equivalent finite-dimensional
algebras A,B with GP(A)≃GP(B) and Ωⁿ(mod A)≃Ωⁿ(mod B) for every
n≥2, where these syzygy categories contain projectives and are closed
under sums and summands. Every additive GP equivalence extends to
reflexive equivalence, but passing to the reflexive minimum need not
preserve GP. Equivalence of GP categories with their inherited exact
structures forces Morita equivalence.

Evidence:

- [Assignment examples, proofs and checked GP background](notes/2026-09-14-001351-assignments-submodules-syzygies-and-gp.md).

Dependencies: reflexive-categories:8, reflexive-categories:6.

### 65. Symmetric higher representatives classified by path vertex covers

Status: proved/agent

Statement: For every field k, s≥2 and N≥3, there is a nonabelian
finite additive category E having only the split exact structure whose
finite-dimensional algebra representatives under Ψ_{s−1,s−1}-equivalence
are classified, without Morita repetitions, by vertex covers of the path
on 1,…,N−1. Compatible passing corners correspond to inclusion of covers.
For N=3 there are two incomparable minimal representatives and a maximum,
so no least representative exists. For each fixed s, the number of Morita
classes minimizing the number of simples is unbounded as N varies.

Evidence:

- [Distance formula and unpointed classification proof](notes/2026-09-14-133944-no-least-symmetric-higher-representatives.md).
- [Certificate manifest for the specified GF(5) instances](../../results/reflexive-categories/symmetric-minimum-counterexamples.md).

Dependencies: reflexive-categories:6, reflexive-categories:1.

### 66. Perfect reflexive intermediate completions

Status: proved/agent

Statement: For an essentially small Hom-finite additive idempotent-complete
k-category C, let Θ(C) consist of F∈ref_fp C such that F and F* admit
finite resolutions by finitely generated projectives on their respective
sides, and set Θ_{p,q}(C)=Θ(C)∩Ψ_{p,q}(C), p,q≥0. Each assignment
preserves this category class and is idempotent through Yoneda; its values
are canonical maxima under compatible Yoneda embeddings. In finite additive
type a maximum algebra exists and every algebra representative is Morita
equivalent to a corner of it. Moreover ⋂_{n≥0}Θ_{n,n}(C)=proj C.
For finite-dimensional algebras, Morita equivalence implies Θ-equivalence,
which implies reflexive equivalence, and both implications are strict.
Θ(A)=ref A when A has finite global dimension and Θ(A)=proj A when A
is self-injective. There are algebras for which proj A⊊Θ(A)⊊ref A.

Evidence:

- [Finite-resolution restriction proof and strictness examples](notes/2026-09-14-140521-perfect-reflexive-intermediate-completions.md).

Dependencies: reflexive-categories:3, reflexive-categories:6, reflexive-categories:1.

### 67. Coherent intermediate rules under restriction and composition

Status: proved/agent

Statement: On essentially small Hom-finite additive idempotent-complete
k-categories, let T be an equivalence-invariant full replete additive summand-closed
selection proj C⊆T(C)⊆ref_fp C. Call (R) the condition that restriction sends T(U) into T(C)
whenever C⊆U⊆T(C). Under (R), T is idempotent via Yoneda. Such selections are
closed under arbitrary pointwise intersections, with bottom proj and top
ref_fp, and have canonical maxima and the finite-type algebra corner
reduction. The restriction condition is equivalent to closure under
composition of T-allowed embeddings, where a two-sided finitely presented
dense and codense full embedding j:C→U is T-allowed when U(j−,X)∈T(C)
for every X. The selections Ψ_{p,q}, Θ, and the separate one-sided
perfection variants satisfy this condition. For T≤S satisfying the condition,
T(S(C))≃S(C) through Yoneda.

Evidence:

- [Adequacy adaptation, restriction theorem and composition criterion](notes/2026-09-14-150315-coherent-intermediate-completion-rules.md).

Dependencies: reflexive-categories:1, reflexive-categories:2, reflexive-categories:66.

### 68. Isolated higher Ext tests do not give idempotent operations

Status: proved/agent

Statement: For d≥2 let Z_d(A) consist of X∈ref A with
Ext_A^d(X,A)=Ext_{Aᵒᵖ}^d(X*,A)=0; on categories use ref_fp and
Ext into all representables on each side. No Z_d is idempotent on the
Hom-finite additive idempotent-complete k-category domain: for every d
and every field there is a finite-dimensional algebra A with
Z_d(Z_d(A)) not additively equivalent to Z_d(A).

Evidence:

- [Uniform symbolic witness from the distance formula](notes/2026-09-14-150315-coherent-intermediate-completion-rules.md#isolated-higher-ext-degrees-fail-idempotence).

Dependencies: none.

### 69. Complete classification of rectangular projective-dimension bounds

Status: proved/agent

Statement: For a,b∈N∪{∞}, let B_{a,b}(C) consist of F∈ref_fp C
with finite resolutions by finitely generated projectives on both sides,
of lengths at most a for F and at most b for F*. The symbol ∞ allows
any finite resolution length, not infinite projective dimension. On
essentially small Hom-finite additive idempotent-complete k-categories,
B_{a,b} is idempotent if and only if a=0, b=0, or (a,b)=(∞,∞).
The first two cases are proj and the last is Θ. Every excluded parameter
pair has a finite-dimensional algebra counterexample over every field.

Evidence:

- [Uniform dimension-bound proof and the (1,1) witness](notes/2026-09-14-154338-projective-dimension-bounds-and-ext-degree-gaps.md#classification-of-rectangular-dimension-bounds).
- [GF(5) certificate for the (1,1) witness](../../results/reflexive-categories/bounded-pd-counterexample.md).

Dependencies: reflexive-categories:66.

### 70. Classification of coherent finite Ext rules with degree two unrestricted

Status: proved/agent

Statement: Let I,J be finite subsets of N_{>0}, and let T_{I,J}(C)
consist of F∈ref_fp C with Ext_C^i(F,P_c)=0 for i∈I and
Ext_{Cᵒᵖ}^j(F*,P^c)=0 for j∈J, for every c. If 2∉I∪J, this
assignment satisfies the restriction condition (R) of claim 67 on all
essentially small Hom-finite additive idempotent-complete k-categories
exactly when I,J⊆{1}. This statement does not impose perfection and
does not classify bare idempotence. Requiring the complements of I and J
in N_{≥0} to be closed under addition is not globally sufficient for (R).

Evidence:

- [Periodic obstruction and classification proof](notes/2026-09-14-163128-gapped-ext-counterexamples-and-low-degree-classification.md#classification-when-degree-two-is-unrestricted-on-both-sides).
- [QPA check of the periodic obstruction](../../results/reflexive-categories/gapped-ext-counterexamples.md).

Dependencies: reflexive-categories:1, reflexive-categories:67.

### 71. Derived generation in finite reflexive type and failure of leastness

Status: proved/agent

Statement: Let C and E=ref_fp C be essentially small Hom-finite additive
idempotent-complete k-categories of finite additive type. Equip E with its
intrinsic maximal exact structure and define
Δ(C)={F∈E:F[0]∈thick_{D^b(E)}(C)}, using the Yoneda image of C.
Then proj C⊆Δ(C)⊆ref_fp C, the rule satisfies restriction condition (R)
on all intermediate C⊆U⊆Δ(C), and Δ(Δ(C))≃Δ(C) through Yoneda.
Its classes have maximum algebra representatives. In a common finite
reflexive maximum E, unpointed Δ-equivalence is characterized by an additive
autoequivalence of E carrying the thick subcategory generated by one
projective image to that generated by the other. Both objectwise inclusions
can be strict for a connected finite-dimensional algebra. Idempotence for
general Hom-finite C is not asserted.
Over every field its class with value mod k[t]/(t³) has two
incomparable minimal Morita representatives and a maximum, so no least
representative exists. The operation also differs from Θ.

Evidence:

- [Definition, finite-type proof and connected example](notes/2026-09-14-164951-derived-generation-inside-reflexive-completion.md).
- [Class calculation and distinction from perfection](notes/2026-09-14-164951-derived-generation-inside-reflexive-completion.md#two-minimal-representatives-and-a-distinction-from-perfection).

Dependencies: reflexive-categories:3, reflexive-categories:6, reflexive-categories:66.

### 72. Kernel–cokernel generation and common preserving enlargements

Status: proved/agent

Statement: For every essentially small Hom-finite additive idempotent-complete
k-category C, let κ(C) be the smallest full replete additive summand-closed
subcategory of ref_fp C containing its representables and satisfying
two-out-of-three for all categorical kernel–cokernel pairs in ref_fp C.
Then κ satisfies restriction condition (R), Yoneda gives κ(κ(C))≃κ(C),
and κ(C)ᵒᵖ≃κ(Cᵒᵖ). Its classes have canonical maximum categories and,
when the value has finite additive type, maximum algebra representatives.
Each uniform subset of the three pair-completion implications also satisfies
(R) and is idempotent. Both inclusions proj C⊆κ(C)⊆ref_fp C can be strict
for a connected finite-dimensional algebra. No exact-structure, coherence,
dualizing or finite-type hypothesis is imposed on the general theorem.
For A finite-dimensional, M∈ref A with A∈add M, and Γ=End_A(M),
the natural reflexive equivalence preserves κ exactly when M∈κ(A).
Algebras A,B are κ-equivalent exactly when some X∈κ(A), Y∈κ(B)
give End_A(A⊕X)≅End_B(B⊕Y). These conclusions hold for every
uniform subset of the three implications, without finite completed type.

Evidence:

- [Pair detection, restriction proof and strictness example](notes/2026-09-14-171638-uniform-kernel-cokernel-completion.md).
- [Finite enlargement and two-step comparison proofs](notes/2026-09-14-171638-uniform-kernel-cokernel-completion.md#finite-enlargements-and-comparison-of-algebras).

Dependencies: reflexive-categories:3, reflexive-categories:6, reflexive-categories:1, reflexive-categories:67.

### 73. Minimum representatives for elementary generation rules

Status: proved/agent

Statement: For each nonempty subset J of the three kernel–cokernel
pair-completion implications in claim 72, the κ_J-class with value
mod R, R=k[t]/(t³), has exactly three Morita representatives: two
incomparable minima and a maximum. The same description holds for any
uniform intermediate assignment T containing one of the individual-rule
operations pointwise and satisfying T(R)=proj R.
Among prescriptions selecting any subset of those three pair rules and
the two closure rules for existing kernels or cokernels of arbitrary
maps, exactly proj and ref_fp give a least representative in every
finite-dimensional algebra equivalence class. The assertion holds over
every field and does not classify operations outside this five-rule language.

Evidence:

- [All-field exchange sequences, class completeness and endpoint classification](notes/2026-09-14-180452-minima-obstruction-for-elementary-generation.md).

Dependencies: reflexive-categories:8, reflexive-categories:6, reflexive-categories:72.

### 74. Perfect-reflexive representatives of entire module categories

Status: proved/agent

Statement: Let R be any finite-dimensional k-algebra. Put
Θ_r(A)={X∈ref A:pd_A X<∞}, Θ_l(A)={X∈ref A:pd_{Aᵒᵖ}X*<∞},
and Θ=Θ_r∩Θ_l. For each T∈{Θ_r,Θ_l,Θ}, a finite-dimensional algebra
A satisfies T(A)≃ₖmod R if and only if A≅End_R(M) for a finite
generator-cogenerator M with gl.dim End_R(M)<∞. Repetitions in M are
allowed. In particular the three assignments have identical algebra
representatives for each value mod R. For B=End_R(M) with M a
generator-cogenerator, T(B)=ref B is equivalent to gl.dim B<∞.
No representation-finiteness assumption on R is needed.

Evidence:

- [Second-syzygy argument and generator-cogenerator reconstruction](notes/2026-09-14-184225-perfect-reflexive-minima-and-enlargement-failure.md#module-category-values-and-finite-global-dimension).

Dependencies: reflexive-categories:6, reflexive-categories:66.

### 75. Perfection can have multiple minima and fail selected enlargement

Status: proved/agent

Statement: Over every field k, for R=k(0→1→0)/J³ and each
T∈{Θ_r,Θ_l,Θ}, the class with value mod R has exactly two minimal
Morita representatives and no least representative. There is a
finite-dimensional A and an X∈Θ(A) such that, for B=End_A(A⊕X),
T(B)=proj B and T(B) is not additively equivalent to T(A). Thus
all three idempotent operations can fail preservation under finite
enlargement by an object already selected by the operation.

Evidence:

- [All-field resolutions, minimum classification and periodic enlargement](notes/2026-09-14-184225-perfect-reflexive-minima-and-enlargement-failure.md).
- [Bounded QPA corroboration over GF(5) for three specified generators](../../results/reflexive-categories/perfect-reflexive-minima.md).

Dependencies: reflexive-categories:74.

### 76. Uniform fixed adjoining gives extrema and infinitely many intermediate rules

Status: proved/agent

Statement: Fix a Morita-invariant rule assigning each basic reflexive
minimum D a finite set S(D) of nonprojective indecomposable reflexives,
with basic sum Σ_D. For A=End_D(M), put
J_S(A)=add_A(A⊕Hom_D(M,Σ_D)). This is well defined up to compatible
Morita equivalence, Yoneda idempotent on finite additive categories, and
preserves selected finite enlargement, without finite reflexive type.
If M_- is the basic sum of the summands of M outside S(D), all basic
representatives of its class are End_D(M_-⊕Σ_U), U⊆S(D), allowing
isomorphism repetitions. The empty and full choices give the canonical
minimum and maximum; equivalence is characterized by isomorphic minima.
Taking S_m(D) to be the nonprojective indecomposable summands of
Ω_D^i(S), with S simple and 0≤i≤m, gives a strictly increasing chain
of equivalence relations, each strictly between Morita and reflexive
equivalence. The operations are defined on all finite-dimensional algebras;
no assertion on arbitrary infinite additive categories is made.

Evidence:

- [Invariance, adjoining theorem and explicit simple-module corner formula](notes/2026-09-14-185115-uniform-adjoining-completions-with-minima.md).
- [Canonical syzygy selection, tensor resolution and strict equivalence chain](notes/2026-09-14-185115-uniform-adjoining-completions-with-minima.md#a-uniform-syzygy-family).

Dependencies: reflexive-categories:7, reflexive-categories:8, reflexive-categories:6.

### 77. Conditional simple adjoining has minima without fixed selection

Status: proved/agent

Statement: For basic finite-dimensional A=End_D(M), with D its canonical
reflexive minimum and M basic, let Q(M) consist of nonprojective reflexive
simple D-modules S with Hom_D(X,S)≠0 for some nonsimple nonprojective
indecomposable summand X of M. Let Σ(M) be their basic sum. The uniform
rule T_top(A)=add_A(A⊕Hom_D(M,Σ(M))) is Morita invariant, has finite
additive output, is Yoneda idempotent, and preserves selected enlargement.
If M_- deletes the summands in Q(M), all basic representatives of the
unpointed T_top-class are End_D(M_-⊕Σ_U), U⊆Q(M), up to possible
isomorphism repetitions. The empty and full choices are canonical least
and greatest representatives, compatible with every equivalence. This rule
is monotone in reflexive generators and its equivalence lies strictly
between Morita and reflexive equivalence, but it cannot have the form
add_D(M⊕Σ_D) for a selection Σ_D depending only on D. Hence finite output, idempotence, selected-enlargement preservation
and canonical extrema do not force a fixed adjoining selection.

Evidence:

- [Uniform top rule, intrinsic extrema, corner formula, and all-field witness](notes/2026-09-15-213826-conditional-simple-adjoining-refutes-fixed-selection.md).

Dependencies: reflexive-categories:7, reflexive-categories:8, reflexive-categories:6.

## Morita classes and the reflexive preorder

### 78. Semiperfect antisymmetry and its failure for arbitrary rings

Status: proved/agent

Statement: For unital rings define [A]≤ref[B] on Morita classes by the
existence of an additive equivalence F:ref_fp A→ref_fp B such that
F(proj A)⊆proj B, up to isomorphisms. This is a preorder, and A and B
are reflexively equivalent exactly when their classes have a common upper
bound. If A and B are semiperfect, a common upper bound can also be
chosen semiperfect. Its restriction to semiperfect rings is a partial order, including
module-finite algebras over commutative henselian Noetherian local rings.
There are unital Q-algebras A,B with [A]≤ref[B] and [B]≤ref[A] which
are not Morita equivalent; both comparisons can be realized by reflexive
endomorphism enlargements. Thus antisymmetry fails on arbitrary rings.

Evidence:

- [General preorder, semiperfect proof and explicit Kronecker endomorphism rings](notes/2026-09-29-091437-reflexive-preorder-and-failure-of-antisymmetry.md).
- Manuscript, Proposition 2.20: common upper bounds within semiperfect rings.

Dependencies: reflexive-categories:5.

## Tensor products

### 79. Tensor threshold and failure of reflexive rigidity

Status: proved/agent

Statement: For nonzero split finite-dimensional k-algebras A_i of finite
global dimension whose regular injective envelopes on both sides are
projective, ref(tensor_i A_i)=proj(tensor_i A_i) exactly when
sum_i gl.dim A_i<=2. Over every field, H=k(1 -> 2) and H tensor H
are ref-rigid, while H tensor H tensor H has the nonprojective reflexive
module Omega^2(S_1 tensor S_1 tensor S_1), of dimension five and
projective dimension one. For A_d=H^{tensor d}, d>=3, this construction
has dimension (d-2)2^(d-1)+1 and projective dimension d-2.

Evidence:

- [Tensor-Hom mechanism, symbolic proof and exact QPA corroboration](notes/2026-10-02-170124-tensor-products-create-nonprojective-reflexives.md).

Dependencies: reflexive-categories:19.

## General recognition of ref-rigidity

### 80. Universality of stable reflexives and undecidability

Status: proved/agent

Statement: For every finitely presented unital k-algebra R there is a
connected split basic finite-dimensional A whose category of reflexives
modulo projectives is k-linearly equivalent to finite-dimensional R-modules.
Its reflexives without projective summands realize this category fully
faithfully and extension-closed in mod A. Both little finitistic dimensions
are at most one and all 3-torsionfree modules on either side are projective.
For every fixed field, neither ref-rigidity nor finite reflexive type is
recursively enumerable on prime-field inputs, even on a common family of
one-point extensions of a fixed Frobenius algebra on which the two coincide.
No computable bound on the least dimension of a nonprojective reflexive
when one exists is possible.

Evidence:

- [Stable Hom realization, higher vanishings and word reduction](notes/2026-12-30-225424-stable-reflexives-and-undecidable-recognition.md)

Dependencies: reflexive-categories:45, reflexive-categories:18, Slobodskoi's
theorem in Bridson–Wilton, arXiv:1401.2273v3.

### 81. Ref-rigidity from one map of perfect complexes

Status: proved/agent

Statement: Let P₃→P₂→P₁→P₀→DA→0 dualize the beginning of the right
regular injective resolution. Let σ be the sum of the overlap map
(P₂→P₁→P₀)→(P₃→P₂→P₁), identity in degrees 2 and 1, and
L[0]→(P₁→P₀) lifting a finite free surjection L→soc DA. Then ref A=proj A
iff B⊗_A σ is nonzero in the homotopy category for every k-algebra map
A→B with B nonzero PI. Equivalently in the finitely presented A-algebra
representing null-homotopies the values of every standard alternating
polynomial generate the unit ideal. The Capelli polynomial of degree n²+1
in the alternating slots fails this test exactly when some matrix base
change of size ≤n over a field extension kills σ. Ref-rigidity is invariant
under field extensions preserving the radical.

Evidence:

- [The map, tensor algebra, ideal criterion and exact size test](notes/2026-12-30-230409-ref-rigidity-from-the-first-four-regular-injectives.md)

Dependencies: reflexive-categories:18, Posner's theorem.

### 82. Extension generation and the role of finite-dimensionality

Status: proved/agent

Statement: Let C be the extension and summand closure of A, DA and ΩDA
in finite left modules. C is the whole category iff the universal algebra
in claim 81 is zero, equivalently iff all left modules Y of arbitrary
dimension with Ext¹(DA,Y)=Ext²(DA,Y)=0 are injective. This is also
equivalent to ref-rigidity plus right C-approximations of the simples.
For the realization in claim 80 from R, generation holds iff R=0,
while ref-rigidity holds iff R has no nonzero finite-dimensional modules.
Thus generation is strictly stronger over every field.

Evidence:

- [Universal extensions, approximation kernels and arbitrary modules](notes/2026-12-30-230409-extension-generation-and-the-finite-restriction.md)

Dependencies: reflexive-categories:80, reflexive-categories:81.

### 83. Two projective covers and the missing almost split sequences

Status: proved/agent

Statement: In mod A let E be the exact structure generated by the
first two short exact sequences of a projective resolution of DA.
Its projectives are precisely ref A. An almost split sequence is in
E iff obtained by a pushout of a pullback of one of the two. The
missing ones end precisely at the nonprojective indecomposable
reflexives. Ref-rigidity means E has nonsplit intersection with every nonsplit
exact structure. Finite reflexive type means the interval of structures
having split intersection with E is finite, then Boolean with the
missing sequences indexing its atoms. E has enough injectives iff the
extension and summand closure of A, DA and ΩDA on the right is
contravariantly finite. E is ordinary iff that closure is mod A.

Evidence:

- [Lifting, defect support, generation and approximation](notes/2026-12-30-231248-two-covers-and-the-missing-almost-split-sequences.md)

Dependencies: reflexive-categories:82, Enomoto’s fixed-structure theorem.

### 84. The double dual comparison and left–right symmetry of extension generation

Status: proved/agent

Statement: The generation condition of claim 82 is left–right symmetric.
It holds iff every countably generated right module X whose maps to
DA and ΩDA all factor through projectives is projective. Equivalently
test invertibility of the natural comparison DDX→X** in place of the
two lifting properties. Arbitrary modules give the same conditions.
The test by Ext¹,²(−,A)=0 implying projectivity on either side also
characterizes generation on arbitrary or countably generated modules.

Evidence:

- [Comparison on infinite projectives and dualizing presentations](notes/2026-12-30-231248-two-double-duals-and-left-right-symmetry.md)

Dependencies: reflexive-categories:81, reflexive-categories:82, reflexive-categories:83.

### 85. Extension inequalities over the quotient acting on J²

Status: proved/agent

Statement: Set B=A/ann_A(J²) for the right action. A fails ref-rigidity
iff the two subspace inequalities and strict dimension gap (4) in the
evidence have a nonnegative rational solution on some finite list of
B-modules. The list may consist of at most Σᵢ(dim Dᵢ+dim Ext²(Sᵢ,A))
distinct indecomposables in Fac J ∩ Sub J², where Sᵢ run through the
simples, S₀ sums those absent from soc A and
Dᵢ=Hom(S₀,Sᵢ) ⊕ Hom_k(Ext¹(Sᵢ,A),soc A). No computable bound on
their required dimensions exists on prime-field inputs.

Evidence:

- [Evaluation on the socle, Yoneda products, amplification and chain bound](notes/2026-12-30-231746-ref-rigidity-over-the-quotient-acting-on-the-radical-square.md)

Dependencies: reflexive-categories:18, reflexive-categories:80, matrix space blow-up theorem.

### 86. Uniform flags and Hom comparisons on a proper quotient

Status: proved/agent

Statement: For A nonzero, ref-rigidity is equivalent to the existence of
a pair of flags on the tuples Dᵢ and Ext²(Sᵢ,A) in claim 85 such that
system (3) in the evidence has no solution for any finite B-module Y.
For fixed flags this is a finite Boolean combination of integer Hom
dimension comparisons required at every Y. Equivalently one can use the
single lexicographic inequality (1) over all indecomposables, with weights
satisfying the simple constraints there. All flags are over k.

Evidence:

- [Separation, uncrossing, uniformity and presentations over the quotient](notes/2026-12-30-231746-two-flags-and-a-hom-dimension-inequality.md)

Dependencies: reflexive-categories:85.

### 87. Functorial finiteness in the reflexive category does not suffice

Status: proved/agent

Statement: Over every field some finite-dimensional A admits an intermediate
proj A⊆U⊆ref A, obtained by deleting one indecomposable from ref A,
which is functorially finite in ref A but fails to represent it by
restriction. For the omitted Y the functor Hom_A(−,Y)|U is finitely
generated and not finitely presented.

Evidence:

- [One deletion and a Kronecker obstruction](notes/2026-12-31-195554-one-deletion-defeats-simultaneous-approximation.md). Constructing subagent coxeter, not independently audited or owner-checked.

Dependencies: reflexive-categories:5, reflexive-categories:45, reflexive-categories:80.
