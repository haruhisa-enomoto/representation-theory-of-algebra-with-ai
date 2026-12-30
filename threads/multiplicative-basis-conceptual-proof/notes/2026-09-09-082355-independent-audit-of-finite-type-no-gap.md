Date: 2026-09-09T08:23:55+09:00
Agent: /root/finite_no_gap_audit; report preserved by Codex
Status: independent correctness and dependency audit passed

The following is the independent auditor's report, preserving its original
report date and inspection boundaries. The lead checked the returned arguments
and incorporated the corrected boundary statement before finalizing the proof.

# Independent audit of the finite-type no-gap argument

Date: 2026-09-09T08:20:15+09:00
Agent: Codex, independent audit agent `/root/finite_no_gap_audit`

The finite-type argument in [the candidate](2026-09-09-082355-finite-type-no-gap-through-directed-grading-intervals.md), §§1–5, passes this independent correctness audit. I found no unresolved mathematical gap or circular use of no-gap, accessibility, simple-plus-indecomposable, multiplicative bases, or standardness in its stated dependency chain. The conclusion has precisely the stated scope: finite-dimensional representation-finite algebras over an algebraically closed field, in every characteristic. For a basic algebra, the argument gives an indecomposable of vector v−e_i whenever v is an indecomposable vector of total dimension greater than one. It does not produce a submodule or quotient of the given module.

One false assertion in the initial §6 was identified and corrected during the audit. It concerned the general forgetful functor for graded modules, and was not used in §§1–5. The revised §6, beginning “The directed grading-cover step requires normalized indecomposables with no negative Hom degrees and only scalar degree-zero endomorphisms,” is correct. Details appear below.

This is an agent proof audit, not owner checking. Its starting mathematical material was the candidate. I read the cited parts of `COMPLETE-PROOF.md` and the projective-evaluation note only to identify and check the actual mathematical argument, followed their needed primary-source dependencies, and did not use ledgers, claim catalogs, program records, prior audits, or inherited status assertions as mathematical evidence. No computation is offered as evidence.

This verdict concerns the correctness and dependence of the proposed proof. It makes no novelty claim about either the theorem or this proof route; a historical comparison or forward-citation search was outside the bounded task.

## 1. Associated grading, realization, and labelled dimension vectors

Let E be an indecomposable skeleton of mod A and let C be its categorical radical grading, with additive closure. The distinction between E and its additive closure causes no problem: Iyama's theorem is applied to the additive Krull–Schmidt category. Its finite additive generator has a finite-dimensional endomorphism algebra, so the categorical radical is nilpotent. Iyama's completed associated grading therefore agrees with the finite direct sum grading used in the candidate.

I checked Iyama, *τ-Categories I: Ladders*, §5.1 and Theorem 5.2, printed p. 309, in the existing derivative and against the existing page image. The theorem preserves the τ-category structure and the objects in the right τ-sequences, with their maps replaced by degree-one initial forms. Applying the opposite statement gives the left version and left strictness. In particular, the labels characterized by τ⁺X=0 and τ⁻X=0 are unchanged.

The original composition-length function supplies exactly the extra hypothesis of Iyama's realization Theorem 3.3(5): it is additive on both sides and its strictly positive left boundary is **all** τ-injectives. The source's `ind^-_1` denotes τ-injectives, not only simple injectives. Ordinary almost split sequences give zero defect away from the boundaries; the projective top and injective socle give positive defects at the boundaries. These are statements about the objects and their multiplicities, so they survive associated grading.

The source theorem is about C=pr Γ for an artin algebra Γ. Here Γ is the endomorphism algebra of the finite additive generator of add C, so this assumption is satisfied before invoking realization. The theorem gives an abelian finite module-category realization. Under an additive equivalence, radicals and minimal weak kernels and cokernels are preserved, hence τ-sequences and τ-projective labels are preserved. In a full module category, τ-projectives are exactly the ordinary projectives. Therefore the projective generator is the direct sum of the original labels P_i.

Projective-generator evaluation is consequently an equivalence onto the modules of the projective endomorphism algebra, with the side convention explained in the cited projective-evaluation note. It is a k-linear equivalence because it is constructed from the original k-linear Hom spaces. No assertion that A is isomorphic to its companion is needed.

The dimension calculation is valid coordinate by coordinate:

```text
dim C(P_i,X) = Σ_r dim J^r(P_i,X)/J^(r+1)(P_i,X)
             = dim Hom_A(P_i,X) = dim Xe_i.
```

The object correspondence is bijective on indecomposable isomorphism classes, so it preserves the number of indecomposables of each vector as well. The source of this fact is categorical evaluation, not an equivalence mod A ≃ mod A0.

Full faithfulness also gives the asserted equality of homogeneous Hom spaces. Evaluation sends a homogeneous morphism of degree r to a module homomorphism of degree r. Decomposing a preimage into its homogeneous components and using faithfulness proves surjectivity in each degree. Hence the negative Hom spaces vanish and the degree-zero Hom spaces are exactly the scalar identities on identical labels.

Checked source locators:

- Iyama I, `references/derived/text/iyama-tau-categories-i.txt`, lines 971–1059; source image `references/derived/pages/iyama-tau-categories-i/tau-categories-I_p13.png`.
- Iyama, *The relationship between homological properties and representation theoretic realization of artin algebras*, arXiv:math/0307392v1, `references/items/arxiv/math0307392v1/source/TAU4new.tex`, definitions and module example at lines 382–407; Theorem 3.3 and proof at lines 677–699; projective-label identification in §3.2, lines 645–675.
- `threads/multiplicative-basis-conceptual-proof/COMPLETE-PROOF.md`, Part A §7, through realization; `threads/multiplicative-basis-conceptual-proof/notes/2026-09-07-151801-projective-ray-comparison-without-zero-detection.md`, §§1 and 6, through projective evaluation. The ray and normalization conclusions of these files were not imported.

## 2. Graded indecomposables and finite grading intervals

The homogeneous splitting argument is sound. Any ungraded module map between finite graded modules is a finite sum of homogeneous module maps. For a graded indecomposable Z, the degree-zero endomorphism ring is local by Fitting decomposition in the graded category. In the finite sum expressing its identity, at least one summand is a unit. The corresponding two homogeneous maps become degree-zero maps through a shift of one normalized X0. They exhibit Z as a graded direct summand of that shift. Its underlying module is indecomposable, so the summand is the whole module.

This proves the stronger fact needed here: every finite graded module is a direct sum of shifts of the **specified finite list** of normalized indecomposables. The proof does not merely assume that graded indecomposability survives forgetting.

The interval algebra has the claimed module category. Nonnegative algebra degrees make the interval convex in the grading direction: a product whose initial and final grades lie in the interval cannot leave it at an intermediate grade and then return. Thus extension by zero and restriction identify its modules with graded A0-modules supported there, including all relations.

For each nonzero normalized X0 with extreme support degrees m_X and n_X, its permissible shifts satisfy

```text
p−m_X ≤ s ≤ q−n_X.
```

There are finitely many such shifts. This verifies representation-finiteness of every interval algebra without a covering theorem. The shift formula in the candidate has the correct sign. A degree-zero map from X0<s> to Y0<t> corresponds to an underlying homogeneous map of degree s−t. If it is nonzero and not an isomorphism, the normalized Hom conditions force s>t. A cycle is impossible. In particular, the interval algebra is representation-directed and its indecomposables forget to indecomposable A0-modules.

I also checked the added final paragraph of §2. One common finite interval contains all the finitely many normalized supports. Restriction/extension by zero followed by forgetting the grading gives an exact faithful functor mod B_[p,q]→mod A0. Every A0-module is a sum of the normalized indecomposables, so it has a grading supported in that interval; this proves density on objects. Indecomposability and total dimension are preserved as already proved. No fullness or equivalence is asserted or needed.

## 3. The sincere-module homological argument

The projective-dimension criterion is correct for the stated finite-dimensional right-module convention. With ν the Nakayama functor on projectives, its full faithfulness gives natural identifications

```text
Hom_B(DB,νP) = Hom_B(νB,νP) ≅ Hom_B(B,P) ≅ P.
```

Applying the left-exact functor Hom_B(DB,−) to the kernel description of DTr V therefore identifies Hom_B(DB,τV) with the kernel in a minimal projective presentation. This kernel vanishes exactly when pdim V≤1. The assertion concerns ordinary Hom, not stable Hom.

For sincerity, Hom(P_i,U)≠0 is evaluation at i, and Hom(U,νP_i) is its vector-space dual. Thus the asserted maps to every indecomposable injective and from every indecomposable projective exist. If pdim V>1, V is nonprojective and τV is nonzero and indecomposable. Decomposing DB supplies a nonzero map I→τV from an indecomposable injective. Each chosen indecomposable middle summand Z of the almost split sequence contributes two nonzero nonisomorphisms τV→Z→V.

The two displayed closed chains in the candidate are therefore valid. No nonvanishing assertion about their *composites* is needed: representation-directedness excludes a cycle of nonzero nonisomorphisms. Suppressing any intervening isomorphisms preserves nonzero adjacent maps, and the almost split arrows ensure that a nontrivial cycle remains.

The argument for indecomposable submodules of projectives applies to every indecomposable summand of a first syzygy. Hence every finite-dimensional module has projective dimension at most two, which is the global-dimension bound for this artin algebra. Radical endomorphisms and maps U→τU are likewise excluded by cycles. The ordinary Auslander–Reiten formula then gives Ext¹(U,U)=0; pdim U≤1 gives Ext²(U,U)=0. No tilted-algebra classification is used.

Passing to the quotient by the ideal generated by vertices outside supp U is also correct. U annihilates that ideal. Inflation gives a full exact embedding, preserving indecomposability, cycles, retained dimension coordinates, and composition length. The quotient inherits representation-finiteness and directedness. The homological bound is proved anew for this quotient; it is not inferred from any general preservation of global dimension by quotienting.

## 4. The quadratic-form argument

Directedness forces the ordinary quiver to be acyclic: an oriented cycle would give a cycle of nonzero nonisomorphisms among indecomposable projectives, in the appropriate reversed order. Choose an admissible bound-quiver presentation and a minimal system of relations. Arrow counts give Ext¹ between simples, and relation counts give Ext². With global dimension at most two, the Euler pairing is bilinear on the Grothendieck group and its diagonal is the displayed form q. Thus q(dim U)=1.

The orbit count works in every characteristic. For a nonzero vector v of nonnegative integers, the representation variety is nonempty, since setting all arrow maps to zero satisfies admissible relations. There are N=Σa_ij v_i v_j coordinates and at most R=Σr_ij v_i v_j scalar equations. The elementary dimension bound gives dimension at least N−R=g−q(v). Representation-finiteness gives finitely many orbits at fixed vector: there are only finitely many possible multiplicities in a direct-sum decomposition.

The stabilizer of a representation is its automorphism group, an open subset of its finite-dimensional endomorphism algebra. Its dimension is therefore dim End(V), in arbitrary characteristic. Orbit dimension is g−dim End(V)≤g−1. A finite union of locally closed orbits has dimension equal to the largest orbit dimension. Hence q(v)≥1. If q(v)=1, the lower and upper dimension bounds force an orbit of dimension g−1. Its endomorphism algebra is one-dimensional and hence k, so its module is indecomposable.

The root deletion uses integer arithmetic, not arithmetic in k. The identity Σ_i v_i b(v,e_i)=2 is an identity of integers even in characteristic two. For every index in the support of v, weak positivity applied to v−e_i gives b(v,e_i)≤1. Some such integer must be positive, so it equals one, and q(v−e_i)=1. Root realization then supplies the required module. There is no inference about a submodule or quotient of U.

I checked the actual orbit-count passage in Bongartz, *Algebras and quadratic forms*, J. London Math. Soc. (2) 28 (1983), 461–469, §2.1, printed pp. 463–464, in `references/derived/text/bongartz-algebras-and-quadratic-forms.txt`. Its preceding §§1.1–1.2 give the relation/Ext² identification. The source uses left modules; passing to the opposite algebra transposes endpoint conventions and leaves the displayed diagonal quadratic form unchanged. Root classification and later representation-theoretic consequences from that paper are unnecessary here.

## 5. Assembly and characteristic independence

The shortened interval module loses one graded primitive coordinate. Inflation from its support quotient preserves this vector. Forgetting its grading preserves indecomposability by §2 and sums coordinates along the grading fibres, so exactly one underlying coordinate is lost. The inverse indecomposable-object correspondence then gives the desired A-module vector. For a basic algebra over an algebraically closed field, total vector dimension equals composition length. General Morita equivalence preserves simple objects and composition series, which proves the nonbasic composition-length statement.

All hypotheses needed in this assembly have already been proved. In particular, neither scalar normalization nor an algebra isomorphism A≅A0 occurs. Algebraic closedness is used for scalar residue division algebras, basic dimension/length conventions, and the geometric orbit argument; characteristic zero is not used.

## 6. Actual dependency boundary and the corrected infinite-type discussion

I inspected the proof of Iyama I Theorem 5.2 and its radical-layer dependency, §§4.1–4.2: the argument is a ladder/minimal-projective-resolution calculation. I also inspected the realization theorem's proof through §§2.1–3.3 of the versioned TeX source, including the relevant invertible-ladder results in Iyama I §6 and the homological comparison in Iyama III §6.3. These paths use projective resolutions, transpose, torsionfree realization, additive functions, and injective-resolution conditions. They do not use a no-gap theorem or a multiplicative-basis/standardness theorem. Iyama I Theorem 9.2 is unnecessary for this candidate, even though it appears in the larger cited local exposition.

This audit retains ordinary Auslander–Reiten theory, elementary projective-generator Morita theory, the cited Iyama structural results, and the two explicitly stated algebraic-geometric dimension facts as mathematical inputs. It is not a reconstruction of every foundational theorem cited anywhere in those papers. The inspected proofs and actual application boundaries provide no circular route through the target conclusion.

The initial §6 said that positive grading alone gives neither preservation of indecomposability under forgetting nor the scalar degree-zero endomorphism condition. The first negative assertion was false. Gordon–Green, *Graded Artin Algebras*, J. Algebra 76 (1982), 111–137, Theorems 3.1–3.2, proves that a finitely generated graded module over a ℤ-graded artin algebra is indecomposable if and only if its underlying module is indecomposable. Its proof uses locality of a finite graded endomorphism algebra; it has no finite representation-type assumption. The already prepared derivative is `references/derived/text/gordon-green-graded-artin-algebras.txt`, lines 670–758. This fact was checked only to diagnose the boundary sentence and is not required by the proof of §§1–5.

The replacement sentence now in the candidate is correct. For the displayed Kronecker module, the identity arrow forces an endomorphism to have the same matrix at source and target, and the second arrow forces this matrix to commute with N. The centralizer is k[N], whose nonzero nilpotent element yields a degree-zero radical endomorphism. Thus the finite grading interval is not directed. This obstruction remains valid although forgetting grading preserves indecomposability.

There is no remaining correction required for the candidate's finite-type conclusion. The argument establishes neither the representation-infinite no-gap statement nor Brauer–Thrall II families, and the candidate's revised final scope restriction states that accurately.
