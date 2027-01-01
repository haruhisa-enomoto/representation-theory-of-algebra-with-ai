# Maurice Auslander: questions and problems

Date: 2026-12-30T20:06:29+09:00
Agent: /root

[Review of all 78 entries](notes/2026-12-30-200629-field-scope-and-approximation-criteria-in-the-auslander-catalog.md) against the repository on 2026-12-30. The [October comparison](notes/2026-10-12-164854-three-catalog-status-and-remaining-questions.md) records the earlier evidence. The original statements below are unchanged.

This catalog assumes familiarity with modules, Ext, almost split sequences and finite-dimensional algebras. Unless stated otherwise, A is an Artin algebra, modules are finitely generated left modules, τ=DTr, and [M] records composition multiplicities. Perpendicular categories use all positive Ext degrees. A finite-type subcategory has finitely many indecomposable isomorphism classes. Original ring and field hypotheses take precedence over these defaults.

The catalog includes questions posed by Maurice Auslander and coauthors, classical conjectures explicitly discussed in their papers, and one clearly labelled later attribution. It is an initial source-based extraction, not a claim that every question in every collected work has been found. The ARS book's terminal list remains in its existing thread. See [corpus](CORPUS.md), [reading audit](READING-AUDIT.md), [sources](SOURCES.md), and [pool crosswalk](RELATIONS.md).

“Historical question; current status not certified” records a genuine source question without asserting that it remains open today. Each full-scope or partial resolution is distinguished below and in the individual dossier. The date is an audit date, not certification of an exhaustive literature search through that date.

## AUS-001: Finiteness of representation dimension

Is the representation dimension of every Artin algebra finite?

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF pp. 55–56.

[Status dossier](status/AUS-001.md): Resolved: proved/literature.

## AUS-002: Representation dimension under arbitrary quotients

For every two-sided ideal I of an Artin algebra A, is repdim(A/I) ≤ repdim(A)?

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF p. 56, question 1.

[Status dossier](status/AUS-002.md): Resolved: refuted/literature.

## AUS-003: Representation dimension under square-zero quotients

Does repdim(A/I) ≤ repdim(A) hold whenever I²=0?

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF p. 56, question 2.

[Status dossier](status/AUS-003.md): Resolved: refuted/literature.

## AUS-004: Finiteness descending to quotients

Does finite repdim(A) imply finite repdim(A/I), for arbitrary I and, separately, for I²=0?

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF p. 56, questions 3–4.

[Status dossier](status/AUS-004.md): Resolved: proved/literature.

## AUS-005: Removing the last radical layer

If J=rad A has nilpotency index n, does repdim(A) ≤ 1+repdim(A/J^(n−1)) hold? The source assigns representation dimension 1 to semisimple algebras.

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF p. 58, first remark; convention on PDF p. 55.

[Status dossier](status/AUS-005.md): Refuted over every field, including the corrected normalization (proved/agent).

## AUS-006: Representation dimension versus global dimension

Does repdim(A) ≤ gldim(A)+2 hold for every Artin algebra A?

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF p. 58, final remarks (a).

[Status dossier](status/AUS-006.md): Refuted; proved/literature over algebraically closed fields of characteristic two, proved/agent over every field.

## AUS-007: Representation dimensions greater than three

Can an Artin algebra have representation dimension greater than 3? What values can occur?

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF pp. 58–59.

[Status dossier](status/AUS-007.md): Resolved: proved/literature.

## AUS-008: Representation equivalence and representation dimension

If mod A and mod B are joined by a finite zigzag of full dense additive functors reflecting isomorphisms (the source’s representation equivalences), must repdim(A)=repdim(B)?

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF p. 62, remark (a); definition on PDF pp. 21–22.

[Status dossier](status/AUS-008.md): Resolved: refuted by agent corollary.

## AUS-009: Representation dimension for additive categories

Extend representation dimension to skeletally small additive R-categories with finitely generated R-modules of morphisms, where R is commutative Artinian.

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF p. 62, remark (b).

[Status dossier](status/AUS-009.md): Constructive answer in full scope (proved/agent), no uniqueness assertion.

## AUS-010: Representation dimension of corners

How are repdim(A) and repdim(End_A M) related? In particular, is repdim(End_A M) ≤ repdim(A) when M is projective or injective?

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF p. 69, question (a).

[Status dossier](status/AUS-010.md): Both inequalities refuted over every field (proved/literature). General comparison remains open-ended.

## AUS-011: Representation dimensions of triangular matrix rings

Determine which values of repdim(T₂(A)) occur relative to repdim(A), where T₂(A) is the ring of two-by-two triangular matrices over A.

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF p. 69, question (b).

[Status dossier](status/AUS-011.md): Partial bounds, including repdim T₂(D/(πⁿ)) ≤ 3 for a discrete valuation ring D and n≥2 (proved/agent).

## AUS-012: Triangular matrices over Z/pⁿ

For a prime p and n≥4, is repdim(T₂(Z/pⁿZ)) equal to 3 or 4?

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF pp. 69–70, question (b).

[Status dossier](status/AUS-012.md): Value three for every prime p and n≥4 (proved/agent).

## AUS-013: Representation dimension of Auslander algebras

If A is representation-finite and M is the sum of one copy of each indecomposable A-module, determine repdim(End_A M).

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF p. 70, question (c).

[Status dossier](status/AUS-013.md): Bounded test for the finite-type case (proved/agent). General value undetermined.

## AUS-014: Auslander algebra versus triangular matrix algebra

For representation-finite A and an additive generator M of mod A, is repdim(End_A M)=repdim(T₂(A))?

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF p. 70, question (c).

[Status dossier](status/AUS-014.md): Literal semisimple exception (proved/agent). Nonsemisimple comparison open beyond finite type.

## AUS-015: Finite representation type of T₂(A)

Characterize representation-finite Artin algebras A for which T₂(A) is representation-finite.

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF p. 70, question (d); AUS-F039, PDF pp. 1–2 and §3.

[Status dossier](status/AUS-015.md): Bounded criterion for all Artin algebras (proved/agent). Covering classification over algebraically closed fields (proved/literature).

## AUS-016: A radical-square-zero obstruction for T₂

Is there a representation-finite Artin algebra A with (rad A)²=0 for which T₂(A) is representation-infinite?

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF p. 70, final part of (d); AUS-F039, §3.

[Status dossier](status/AUS-016.md): Resolved: affirmative in later source.

## AUS-017: Uniform iteration of triangular matrices

Does repeated application of T₂ eventually give representation-infinite type for every nonzero Artin ring? Can the number of iterations be bounded independently of the ring?

Source: [AUS-F093](CORPUS.md#aus-f093), Representation dimension of Artin algebras, PDF p. 70, question (e).

[Status dossier](status/AUS-017.md): Resolved: proved/literature.

## AUS-018: Auslander–Gorenstein conjecture

If an Artin algebra A is k-Gorenstein for every k (pd I^i≤i in the minimal injective resolution of the regular module), must A be Iwanaga–Gorenstein?

Source: [AUS-F036](CORPUS.md#aus-f036), K Gorenstein algebras and syzygy modules, PDF p. 2 and p. 25.

[Status dossier](status/AUS-018.md): Refuted over every field (proved/agent).

## AUS-019: Generalized Nakayama conjecture

Does every indecomposable injective module occur as a summand of a term of the minimal injective resolution of the regular module of an Artin algebra?

Source: [AUS-F038](CORPUS.md#aus-f038), On a generalized version of the Nakayama conjecture, PDF pp. 1–2.

[Status dossier](status/AUS-019.md): Refuted over every field (proved/agent).

## AUS-020: Auslander–Reiten conjecture

If a finite A-module M satisfies Ext^i_A(M,M⊕A)=0 for every i>0, must M be projective? Equivalently, must a self-orthogonal finite generator be projective?

Source: [AUS-F038](CORPUS.md#aus-f038), On a generalized version of the Nakayama conjecture, PDF p. 2; also AUS-F034, PDF p. 35 and AUS-F012, PDF pp. 11–12.

[Status dossier](status/AUS-020.md): Refuted over every field (proved/agent), with a separately audited external witness over F₂(q,H₁,H₂) and its extensions.

## AUS-021: Gorenstein symmetry

For an Artin algebra A, does finite injective dimension of the left regular module imply finite injective dimension of the right regular module?

Source: [AUS-F034](CORPUS.md#aus-f034), Applications of contravariantly finite subcategories, PDF p. 40.

[Status dossier](status/AUS-021.md): [Refuted over every field](../gorenstein-symmetry-counterexample/CLAIMS.md#255-gorenstein-symmetry-fails-over-every-field) (proved/literature).

## AUS-022: Little finitistic dimension

For every Artin algebra A, is the supremum of pd_A M over finitely generated modules M of finite projective dimension finite?

Source: [AUS-F034](CORPUS.md#aus-f034), Applications of contravariantly finite subcategories, PDF pp. 19–20 and 40; AUS-F069, §6.

[Status dossier](status/AUS-022.md): Refuted over every field (proved/literature).

## AUS-023: Nakayama conjecture

If every term of the minimal injective resolution of the regular module of an Artin algebra is projective, is the algebra self-injective?

Source: [AUS-F038](CORPUS.md#aus-f038), On a generalized version of the Nakayama conjecture, PDF p. 1; AUS-F012, PDF p. 11.

[Status dossier](status/AUS-023.md): Refuted over every field (proved/agent).

## AUS-024: Auslander’s bounded Ext-vanishing conjecture

For each finite module M over an Artin algebra A, does an integer b_M exist such that, for every finite N, eventual vanishing of Ext^i_A(M,N) implies its vanishing for every i≥b_M?

Source: Later attribution: JS, Jorgensen–Şega, arXiv math/0306001v2, source lines 129–167.

[Status dossier](status/AUS-024.md): Refuted over every field (proved/agent). Commutative counterexamples over fields not algebraic over a finite field (proved/literature).

## AUS-025: Rank bound for self-orthogonal modules

Must the number ν(T) of nonisomorphic indecomposable summands of a self-orthogonal finite A-module T be at most the number ν(A) of simple A-modules? What if id T is finite?

Source: [AUS-F034](CORPUS.md#aus-f034), Applications of contravariantly finite subcategories, PDF p. 35.

[Status dossier](status/AUS-025.md): Refuted even with finite injective dimension over every field (proved/agent), also over ℂ by literature.

## AUS-026: Rank of general cotilting modules

For a self-orthogonal T with C=^⊥T contravariantly finite and add T=C∩C^⊥, must ν(T)=ν(A)? Here both perpendiculars mean vanishing of all positive Ext groups.

Source: [AUS-F034](CORPUS.md#aus-f034), Applications of contravariantly finite subcategories, PDF pp. 34–35.

[Status dossier](status/AUS-026.md): Affirmative for split pairs, in particular over every algebraically closed field (proved/agent). Open for general Artin algebras.

## AUS-027: Perpendiculars of summands of general cotilting modules

If T is a direct summand of a general cotilting module in the sense of AUS-026, is ^⊥T contravariantly finite?

Source: [AUS-F034](CORPUS.md#aus-f034), Applications of contravariantly finite subcategories, PDF p. 35, first question paragraph.

[Status dossier](status/AUS-027.md): Resolved: refuted/literature.

## AUS-028: Finite Ext-injectives in a perpendicular category

If T is self-orthogonal and ^⊥T is contravariantly finite, does ^⊥T have only finitely many isomorphism classes of indecomposable Ext-injective objects?

Source: [AUS-F034](CORPUS.md#aus-f034), Applications of contravariantly finite subcategories, PDF p. 35.

[Status dossier](status/AUS-028.md): Affirmative for all Artin algebras (proved/literature). Exact count for split pairs (proved/agent).

## AUS-029: Full rank and finite injective dimension imply cotilting

If T is self-orthogonal, id T<∞, and ν(T)=ν(A), must T be a cotilting module?

Source: [AUS-F034](CORPUS.md#aus-f034), Applications of contravariantly finite subcategories, PDF p. 40.

[Status dossier](status/AUS-029.md): Refuted over every field (proved/agent), also over ℂ by dualizing Chang–Tang (proved/literature).

## AUS-030: Contravariant finiteness of modules of finite projective dimension

Characterize Artin algebras A for which P^∞(A), the category of finite modules of finite projective dimension, is contravariantly finite.

Source: [AUS-F034](CORPUS.md#aus-f034), Applications of contravariantly finite subcategories, PDF pp. 2 and 19; AUS-F035, PDF p. 32.

[Status dossier](status/AUS-030.md): Characterized by a tilting criterion for all Artin algebras (proved/literature).

## AUS-031: The left perpendicular to modules of projective dimension at most one

Describe the finite modules X such that Ext¹_A(X,Y)=0 for every finite module Y with pd Y≤1.

Source: [AUS-F034](CORPUS.md#aus-f034), Applications of contravariantly finite subcategories, PDF p. 22 (printed p. 132), after Corollary 4.3 and before Proposition 4.4.

[Status dossier](status/AUS-031.md): Bounded criterion for all Artin algebras, effective over computable algebraically closed fields and finite rings (proved/agent).

## AUS-032: Relative finitistic dimension

For an Artin algebra A and each finite-type additive subcategory C⊆mod A containing the projectives, let F_C consist of short exact sequences remaining exact under Hom_A(C,−), and let findim_F A=sup{pd_F M | M finite, pd_F M<∞}. Must rel.findim A=sup_C findim_F_C A be finite?

Source: [AUS-F069](CORPUS.md#aus-f069), Relative homology and representation theory II, PDF pp. 44–46, §6 and Proposition 6.1.

[Status dossier](status/AUS-032.md): Resolved: refuted (agent proof; literature-covered).

## AUS-033: Approximations over infinity-Gorenstein algebras

If A is k-Gorenstein for all k, is P^∞(A) contravariantly finite?

Source: [AUS-F036](CORPUS.md#aus-f036), K Gorenstein algebras and syzygy modules, PDF p. 25, final paragraph.

[Status dossier](status/AUS-033.md): Refuted over every field (proved/agent).

## AUS-034: Almost split sequences in P^∞

For every Artin algebra A and every indecomposable nonprojective M in P^∞(A), is there an almost split sequence in P^∞(A) ending in M?

Source: [AUS-F036](CORPUS.md#aus-f036), K Gorenstein algebras and syzygy modules, PDF p. 25, final sentence.

[Status dossier](status/AUS-034.md): Resolved: refuted by agent proof.

## AUS-035: Exhausting relative projectives by approximating the regular module

Let Y be covariantly finite and coresolving in mod A. In the sequence 0→A→T⁰→T¹→… obtained by successive minimal left Y-approximations, does every indecomposable Ext-projective of Y occur as a summand of some T^i?

Source: [AUS-F035](CORPUS.md#aus-f035), Homologically finite subcategories, PDF p. 36, paragraph before Proposition 4.9.

[Status dossier](status/AUS-035.md): Refuted over every field with Y the injectives (proved/agent).

## AUS-036: Finiteness of relative projectives and injectives

If C⊆mod A is extension-closed and functorially finite, are there only finitely many indecomposable Ext-projective objects and only finitely many indecomposable Ext-injective objects of C?

Source: [AUS-F062](CORPUS.md#aus-f062), Almost split sequences in subcategories, PDF p. 10, problem (a).

[Status dossier](status/AUS-036.md): Both finiteness assertions refuted over every field (proved/agent).

## AUS-037: Equality of the numbers of relative projectives and injectives

For an extension-closed functorially finite C⊆mod A, if its sets of indecomposable Ext-projectives and Ext-injectives are finite, must they have the same cardinality?

Source: [AUS-F062](CORPUS.md#aus-f062), Almost split sequences in subcategories, PDF p. 10, problem (a), final clause.

[Status dossier](status/AUS-037.md): Affirmative for split pairs, hence over every algebraically closed field (proved/agent). Open in general.

## AUS-038: Constructing relative Auslander–Reiten translation

For extension-closed functorially finite C⊆mod A, construct the left endpoint from the right endpoint, and conversely, of an almost split sequence in C by a method analogous to DTr and TrD.

Source: [AUS-F062](CORPUS.md#aus-f062), Almost split sequences in subcategories, PDF p. 10, problem (b).

[Status dossier](status/AUS-038.md): Both directions answered by [Kleiner](notes/2026-12-23-122416-kleiners-construction-of-relative-ar-translation.md) (1997), proved/literature.

## AUS-039: A converse for images of adjoint functors

For an adjunction F:C→D, G:D→C with F left adjoint, does G(Im F)=Im G imply that the inclusion Im F→D has a right adjoint? Images are full essential-image subcategories.

Source: [AUS-F035](CORPUS.md#aus-f035), Homologically finite subcategories, PDF p. 7, remark after Corollary 1.4.

[Status dossier](status/AUS-039.md): Resolved: refuted by agent proof.

## AUS-040: A module outside short chains and its composition factors

Let M,N be indecomposable finite modules over an Artin algebra with the same composition factors, including multiplicities. If there is no short chain X→M→τX of nonzero maps with X indecomposable, must M≅N?

Source: [AUS-F037](CORPUS.md#aus-f037), Modules determined by their composition factors, PDF p. 16.

[Status dossier](status/AUS-040.md): Resolved: proved/literature.

## AUS-041: Modules which do not start short chains

If neither indecomposable M nor indecomposable N is the start X of a short chain X→Y→τX, and [M]=[N] in K₀(mod A), must M≅N?

Source: [AUS-F037](CORPUS.md#aus-f037), Modules determined by their composition factors, PDF p. 16.

[Status dossier](status/AUS-041.md): Refuted over every field even for nonprojective noninjective witnesses (proved/agent).

## AUS-042: Hom-length functions determined by composition factors

Suppose M,N are indecomposable and both functions X↦length_R Hom_A(M,X) and X↦length_R Hom_A(N,X), on indecomposable X, depend only on [X] in K₀(mod A). Does [M]=[N] imply M≅N? Here R is the Artin base.

Source: [AUS-F037](CORPUS.md#aus-f037), Modules determined by their composition factors, PDF p. 16, last paragraph.

[Status dossier](status/AUS-042.md): Refuted over every field even for nonprojective noninjective witnesses (proved/agent).

## AUS-043: A nonprojective tau-rigid module and its composition factors

If M is indecomposable nonprojective and Hom_A(M,τM)=0, must every indecomposable N with [N]=[M] be isomorphic to M?

Source: [AUS-F037](CORPUS.md#aus-f037), Modules determined by their composition factors, PDF p. 17, first paragraph.

[Status dossier](status/AUS-043.md): Resolved: refuted by agent proof.

## AUS-044: Global tau-rigidity of nonprojectives and composition factors

If every indecomposable nonprojective A-module M satisfies Hom_A(M,τM)=0, are indecomposable nonprojective modules uniquely determined, among themselves, by their composition factors?

Source: [AUS-F037](CORPUS.md#aus-f037), Modules determined by their composition factors, PDF p. 17, first paragraph.

[Status dossier](status/AUS-044.md): Resolved: refuted by agent proof.

## AUS-045: Four middle summands in finite representation type

For a representation-finite Artin algebra A, does every almost split sequence have at most four indecomposable middle summands, counted with multiplicity?

Source: [AUS-F056](CORPUS.md#aus-f056), Uniserial functors, PDF p. 27; definitions on PDF pp. 1–2.

[Status dossier](status/AUS-045.md): Resolved: proved/literature.

## AUS-046: Three nonprojective middle summands in finite type

For a representation-finite Artin algebra A, are there at most three nonprojective indecomposable middle summands in every almost split sequence, and likewise over A^op?

Source: [AUS-F056](CORPUS.md#aus-f056), Uniserial functors, PDF p. 27; definitions on PDF pp. 1–2.

[Status dossier](status/AUS-046.md): Resolved: proved/literature.

## AUS-047: A local consequence of the bound alpha at most two

Assume α(A)≤2, where α counts all indecomposable middle summands in almost split sequences. For indecomposable projective P and a direct summand U of rad P, must α(P/U)≤1 whenever P/U is nonprojective?

Source: [AUS-F056](CORPUS.md#aus-f056), Uniserial functors, PDF p. 32.

[Status dossier](status/AUS-047.md): Literal wording refuted (proved/agent). Indecomposable-summand case open beyond known classes.

## AUS-048: Stable equivalence and the number of nonprojective simples

Do stably equivalent Artin algebras have the same number of isomorphism classes of nonprojective simple modules?

Source: [AUS-F056](CORPUS.md#aus-f056), Uniserial functors, PDF p. 37; also AUS-F047 and ARS C5.

[Status dossier](status/AUS-048.md): Open in general. Positive under grading or Loewy length hypotheses for k-linear equivalences over algebraically closed fields (proved/agent).

## AUS-049: Irreducible paths from projectives

If every indecomposable finite A-module can be reached from an indecomposable projective by a finite path of irreducible maps, must the Artin algebra A be representation-finite?

Source: [AUS-F046](CORPUS.md#aus-f046), Representation theory of Artin algebras VI, PDF p. 15, final paragraph before §3.

[Status dossier](status/AUS-049.md): Affirmative for all Artin algebras, proved/agent.

## AUS-050: Preprojective or preinjective exhausts the indecomposables

If every indecomposable finite module over an Artin algebra is preprojective or preinjective in the Auslander–Smalø partition sense, must the algebra be representation-finite?

Source: [AUS-F065](CORPUS.md#aus-f065), Preprojective modules an introduction and some applications, PDF p. 20.

[Status dossier](status/AUS-050.md): Resolved: proved/literature.

## AUS-051: Irreducible maps and strongly preprojective modules

If there is no irreducible map from a preprojective indecomposable to an indecomposable in the residual class P_∞, is every preprojective module strongly preprojective? Strongly preprojective means that M_∞=∩_{i<∞} tr_{P_i}(M) is contained in rad M.

Source: [AUS-F066](CORPUS.md#aus-f066), Preprojective modules over Artin algebras, PDF pp. 60–61, converse question after Theorem 10.8.

[Status dossier](status/AUS-051.md): Converse refuted over ℂ. Classification by irreducible paths acting on tops over all Artin algebras (proved/agent).

## AUS-052: Equal lengths of preprojective and preinjective partitions

Characterize representation-finite Artin algebras whose preprojective and preinjective partitions have equally many nonempty layers.

Source: [AUS-F071](CORPUS.md#aus-f071), A functorial approach to representation theory, PDF p. 25.

[Status dossier](status/AUS-052.md): Answered by the two minimum heights on a valued AR graph, proved/agent.

## AUS-053: Triangular matrices when all indecomposables are projective, injective or simple

If every indecomposable finite module over an Artin algebra A is projective, injective or simple, must T₂(A) be representation-finite?

Source: [AUS-F039](CORPUS.md#aus-f039), On the representation type of triangular matrix rings, PDF p. 5.

[Status dossier](status/AUS-053.md): Resolved: refuted/literature.

## AUS-054: Stable invariance of finite type for triangular matrices

If Artin algebras A and B are stably equivalent, is T₂(A) representation-finite if and only if T₂(B) is representation-finite?

Source: [AUS-F039](CORPUS.md#aus-f039), On the representation type of triangular matrix rings, PDF p. 5.

[Status dossier](status/AUS-054.md): Resolved: refuted/literature.

## AUS-055: Semisimplicity of Ext with a simple second argument

Characterize Artin algebras A for which Ext¹_A(C,S) is semisimple as an End_A(C)-module for every indecomposable finite C and every simple S.

Source: [AUS-F040](CORPUS.md#aus-f040), Representation theory of Artin algebras III, PDF p. 26, final question.

[Status dossier](status/AUS-055.md): Answered by finite type and exclusion of a triple on the valued AR graph, proved/agent.

## AUS-056: Localizing subcategories described by a finite module

Characterize rings Γ for which every localizing subcategory L of Mod Γ has the form {X | Hom_Γ(P,X)=0} for some finitely generated Γ-module P.

Source: [AUS-F094](CORPUS.md#aus-f094), Representation theory of Artin algebras I, PDF p. 31, note following Proposition 7.3.

[Status dossier](status/AUS-056.md): Resolved by a literature-based corollary.

## AUS-057: Minimal Wedderburn projectives

Characterize rings Γ for which Z(Γ)={X | Hom_Γ(X,I⁰Γ⊕I¹Γ)=0} equals {X | Hom_Γ(P,X)=0} for some finitely generated projective P. Here I⁰Γ,I¹Γ begin the minimal injective resolution of Γ.

Source: [AUS-F094](CORPUS.md#aus-f094), Representation theory of Artin algebras I, PDF pp. 36–37, questions following the definition of Z(Γ).

[Status dossier](status/AUS-057.md): Canonical ideal criterion for all rings, with depth and order specializations (proved/agent).

## AUS-058: Abstract characterization of radical-layer endomorphism algebras

Characterize abstractly the rings End_A(G)^op, where A is an Artin algebra, J=rad A has nilpotency index n, and G=⊕_{i=1}^n A/J^i, allowing Morita equivalence.

Source: [AUS-F094](CORPUS.md#aus-f094), Representation theory of Artin algebras I, PDF p. 41, paragraph after Theorem 10.3.

[Status dossier](status/AUS-058.md): Answered by an intrinsic finite criterion: proved/agent.

## AUS-059: Almost split relations and finite lattice type

Let R be a complete regular local ring and A an R-order regular outside the closed point. If the kernel of K₀^split(L(A))→K₀(mod A) is generated by [L₂]−[L₁]+[L₀] from almost split sequences 0→L₂→L₁→L₀→0 of A-lattices, must A have finite lattice type?

Source: [AUS-F026](CORPUS.md#aus-f026), Grothendieck groups of algebras and orders, PDF p. 13, converse question after Proposition 2.2.

[Status dossier](status/AUS-059.md): Partial, positive in dimensions ≤2 and for commutative orders over perfect residue fields (proved/agent).

## AUS-060: Classification of finite Cohen–Macaulay type

Classify complete Cohen–Macaulay local rings k[[x₁,…,x_n]]/I of finite Cohen–Macaulay representation type, with k algebraically closed.

Source: [AUS-F098](CORPUS.md#aus-f098), The what where and why of almost split sequences ICM1986, PDF p. 3.

[Status dossier](status/AUS-060.md): Classified by necessary and sufficient criteria (proved/literature).

## AUS-061: Injectivity of the Brauer map to the fraction field

Characterize integral domains R for which Br(R)→Br(Frac R) is injective.

Source: [AUS-F014](CORPUS.md#aus-f014), The Brauer group of a commutative ring, PDF p. 22, remark after Theorem 7.2.

[Status dossier](status/AUS-061.md): Open-ended; regular case proved in source.

## AUS-062: Removing the dimension restriction in Brauer purity

For every regular Noetherian domain R with fraction field K, is Br(R)=∩_{ht p=1} Br(R_p) inside Br(K), without the source restriction dim R≤2?

Source: [AUS-F014](CORPUS.md#aus-f014), The Brauer group of a commutative ring, PDF p. 23, question after Proposition 7.4.

[Status dossier](status/AUS-062.md): Resolved: proved/literature.

## AUS-063: Projective maximal orders over regular local rings

If R is a regular local ring of dimension at least three with fraction field K, does every central simple K-algebra contain a maximal R-order that is projective as an R-module?

Source: [AUS-F013](CORPUS.md#aus-f013), Maximal orders, PDF p. 20, paragraph before the appendix.

[Status dossier](status/AUS-063.md): Historical question; current local status not certified.

## AUS-064: The highest-Tor depth formula without extra hypotheses

Let R be commutative Noetherian local, M,N nonzero finite R-modules with pd M<∞, and q=max{i | Tor_i^R(M,N)≠0}. Must depth N=depth Tor_q^R(M,N)+pd M−q?

Source: [AUS-F084](CORPUS.md#aus-f084), Modules over unramified regular local rings IJM, PDF p. 4, remark after Corollary 1.3.

[Status dossier](status/AUS-064.md): Resolved: refuted/literature.

## AUS-065: Tor rigidity of torsion-free modules over ramified regular local rings

Over every regular local ring R, is each finite torsion-free module M Tor-rigid: for every finite N and i≥1, does Tor_i^R(M,N)=0 imply Tor_j^R(M,N)=0 for all j≥i?

Source: [AUS-F084](CORPUS.md#aus-f084), Modules over unramified regular local rings IJM, PDF p. 6, remark after Corollary 2.2.

[Status dossier](status/AUS-065.md): All finite modules by Lichtenbaum (proved/literature).

## AUS-066: Classifying Tor-rigid modules

For arbitrary commutative Noetherian local rings, or at least regular local rings, characterize finite modules M whose projective resolutions are rigid after tensoring with every finite module.

Source: [AUS-F084](CORPUS.md#aus-f084), Modules over unramified regular local rings IJM, PDF p. 6, same remark.

[Status dossier](status/AUS-066.md): First-extension criterion (proved/agent) and all regular-local modules (proved/literature).

## AUS-067: Finite semisimple quotient from finite algebra dimension

Let A be a semiprimary K-algebra and Γ=A/rad A. If gldim A=pd_{A⊗_K A^op} A<∞, must dim_K Γ be finite?

Source: [AUS-F087](CORPUS.md#aus-f087), On the dimension of modules and algebras VI, PDF p. 1, first question after Theorem I.

[Status dossier](status/AUS-067.md): Resolved: refuted/literature.

## AUS-068: Separability without a finite-dimensional algebra hypothesis

Let A be a semiprimary K-algebra with pd_{A⊗_K A^op} A<∞ and dim_K(A/rad A)<∞. Must A/rad A be separable over K without assuming dim_K A<∞?

Source: [AUS-F087](CORPUS.md#aus-f087), On the dimension of modules and algebras VI, PDF p. 1, second question after Theorem I.

[Status dossier](status/AUS-068.md): Historical question; current status not certified.

## AUS-069: Two middle summands without representation-finiteness

If an Artin algebra A satisfies α(A)≤2, must the radical of every nonuniserial indecomposable projective left A-module or left A^op-module be a direct sum of two uniserial modules? Here α counts all indecomposable summands, including projectives and multiplicities, in almost split middle terms.

Source: [AUS-F056](CORPUS.md#aus-f056), Uniserial functors, PDF pp. 31–32, Theorem 4.6 and its extension question.

[Status dossier](status/AUS-069.md): Resolved: refuted by agent corollary.

## AUS-070: Removing the projective-syzygy exception for uniserial functors

For an indecomposable nonprojective finite module C over an Artin algebra A, does uniseriality of underline Hom_A(−,C), with maps through projectives factored out, imply that the first minimal syzygy ΩC is uniserial even when ΩC is projective?

Source: [AUS-F056](CORPUS.md#aus-f056), Uniserial functors, PDF p. 8, question following Corollary 1.4.

[Status dossier](status/AUS-070.md): Resolved: proved/agent.

## AUS-071: Minimal extensions for indecomposable proper quotients

Let C be an indecomposable nonprojective finite module over an Artin algebra Λ and V an indecomposable proper quotient of C. Must Ext¹_Λ(V,τC) contain a nonzero class that restricts to zero on every proper submodule of V? Such a class is called minimal.

Source: [AUS-F042](CORPUS.md#aus-f042), Representation theory of Artin algebras IV. Invariants given by almost split sequences, §1, printed p. 452; retyped PDF p. 5, with the definition on p. 3.

[Status dossier](status/AUS-071.md): Refuted by agent proof over every field.

## AUS-072: Composition-factor inheritance of local module properties

Do the local module properties discussed in §4 of the source pass from an indecomposable M to every indecomposable N whose composition factors occur among those of M? The properties concern starting or being the middle of short chains, ordinary and stable Hom(M,τM) vanishing, uniqueness from composition factors or the minimal projective presentation, a division endomorphism ring, the Hom-length function, and absence of cycles of irreducible maps. The dossier lists the nine assertions separately.

Source: [AUS-F037](CORPUS.md#aus-f037), Modules determined by their composition factors, §4, printed p. 296, PDF p. 17; preceding properties on pp. 295–296.

[Status dossier](status/AUS-072.md): All nine assertions refuted by one proper Kronecker quotient (proved/agent).

## AUS-073: Realizing the valued end-loop diagram

Can the valued chain with ranks 1,2,…,2, first edge (2,1), all later edges (1,1), and a single terminal loop of valuation (1,1), occur as the AR graph of finite reflexive modules over a complete nonregular normal two-dimensional noetherian Gorenstein local domain of finite Cohen–Macaulay type, without an algebraically closed residue field?

Source: [AUS-F032](CORPUS.md#aus-f032), Almost split sequences for rational double points, printed pp. 89–90, PDF pp. 3–4, last diagram on p. 90.

[Status dossier](status/AUS-073.md): Every chain length realized by real cyclic quotients (proved/agent).

## AUS-074: Traces of radical endomorphisms without a domain hypothesis

Let (S,m) be a commutative noetherian local S₂-ring and M a finite S₂-module that is free at every prime of height at most one. For Γ=End_S(M), does its canonical trace t satisfy t(rad Γ)⊆m without assuming S is a domain? Does h(rad Γ)⊆m hold for every S-linear h:Γ→S?

Source: [AUS-F033](CORPUS.md#aus-f033), *Almost split sequences in dimension two*, printed p. 93, PDF p. 6, question before Proposition 1.5.

[Status dossier](status/AUS-074.md): Resolved affirmatively: proved/agent, including nonreduced rings.

## AUS-075: Uniqueness of the Auslander–Rim trace

For a commutative R-algebra S, put C=Ann_{S⊗_R S}(ker μ), where μ(a⊗b)=ab. If an R-linear f:S→R satisfies ∑f(a_i)b_i=∑a_i b_i for every ∑a_i⊗b_i∈C, must f be unique?

Source: [AUS-F059](CORPUS.md#aus-f059), *Ramification index and multiplicity*, Section 4, printed p. 580, PDF p. 15, remark after Proposition 4.1; definition on p. 579.

[Status dossier](status/AUS-075.md): Refuted in general. Uniqueness over a field is equivalent to the Frobenius condition for finite-dimensional algebras (proved/agent).

## AUS-076: Projective summands of ideals beyond semiperfect and hereditary rings

Does there exist a semilocal ring A such that every left ideal J not contained in rad A has a nonzero projective direct summand, although A is neither semiperfect (S.B.I. in the source) nor left hereditary?

Source: [AUS-F079](CORPUS.md#aus-f079), *Comments on the functor Ext*, §2, Note after Proposition 2.5, printed p. 157 (PDF p. 7); standing assumptions on p. 154.

[Status dossier](status/AUS-076.md): Affirmative with connected semilocal examples of left global dimension two (proved/agent).

## AUS-077: Continuing the Auslander–Carlson Green-ring resolution

Let G be a finite group with Sylow p-subgroup of order p and k a field of characteristic p. Let R be the split Grothendieck ring of kG, S its ordinary Grothendieck ring, P the ideal of projective classes, and u=[k]+[Ω²k]−[E] from the almost split sequence ending in k. Can the sequence 0→P→R→R→S→0 of Proposition 4.10 be explicitly continued to a full projective resolution of S over R?

Source: [AUS-F011](CORPUS.md#aus-f011), *Almost-Split Sequences and Group Rings*, printed p. 134 (PDF p. 13), remark after Proposition 4.10.

[Status dossier](status/AUS-077.md): Affirmative over algebraically closed fields: proved/agent; arbitrary fields not treated.

## AUS-078: Recognizing pairs admitting minimal extensions

For indecomposable finite modules A and V over an Artin algebra Λ, when does Ext¹_Λ(V,A) contain a nonzero class whose pullback to every proper submodule of V is zero?

Source: [AUS-F042](CORPUS.md#aus-f042), *Representation theory of Artin algebras IV*, printed p. 452, retyped PDF p. 5. This is the general question immediately preceding AUS-071.

[Status dossier](status/AUS-078.md): Artin duality criterion, with effective tests over finite rings and computable algebraically closed fields (proved/agent).
