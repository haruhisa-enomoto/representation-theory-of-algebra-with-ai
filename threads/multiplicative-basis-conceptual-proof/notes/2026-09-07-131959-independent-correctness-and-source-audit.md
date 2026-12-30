Date: 2026-09-07T13:19:59+09:00
Agent: /root/independent_proof_audit
Recorded by: Codex (/root)

The report below is the independent auditor's unchanged text. The agent was
launched with no conversation history and received only a frozen argument,
cited primary sources, and the correctness/recursive-dependency brief.
The source argument was COMPLETE-PROOF.md as committed in `2f60de08`;
its SHA-256 was `0a3fc104211abc770b4d07f28cadd86fa6227c68ea7770b52d7b31630d767574`.
The review copy blanked only the original date, author and status lines,
preserving all mathematical text and line numbers. The auditor's primary
source additions and source-inspection limits are stated in the report.
The lead has read the findings. The verdict is an independent agent
assessment, not owner verification or formal verification.

# Independent correctness and dependency audit

Audit input: `ARGUMENT.md`, `SOURCES.md`, and the packet's primary sources. No repository mathematical state, previous audit, other manuscript, or conversation history was read. No algebra computation or subagent was used. All calculations reported below were checked by hand.

## Overall verdict

The internal argument in Parts A–E, including the nonbasic enlargement, survives my whole-proof correctness pass. I have not found a false assertion or a substantive missing argument that invalidates the stated theorem over an algebraically closed field of characteristic different from two. This is an independent mathematical assessment, not an owner-checked proof.

The required recursive source audit also found **no circular dependency**. In particular, the realization branch closes through Iyama II's Nakayama-pair/ladders argument, Iyama III's homological proof in §6, and the homological left–right symmetry proof in Fossum–Griffith–Reiten §3. These proofs do not use multiplicative bases, ray/mesh standardness, or an equivalent normalization theorem. The dependency trace stops at ordinary projective-resolution, transpose, Hom–tensor, and finite-length module facts in the permitted baseline; limitations of the source inspection are stated below. This is a positive audit verdict at that baseline, not a claim that every theorem in every cited paper has been independently reproved.

The checked theorem scope is finite-dimensional, basic, representation-finite algebras over algebraically closed k with char k ≠ 2. The nonbasic corollary retains this assumption on k. I do not read its abbreviated statement as an extension to arbitrary non-algebraically-closed fields. The structural theorem in A.1–5 and localization in B have their separate stated field scopes. Part E is conditional on its stated normalization and periodic-quiver hypotheses and does not separately need char k ≠ 2.

## Findings ranked by consequence

### 1. The realization input has a larger dependency tree than A.8 displays (documentation issue; checked independent)

**Argument locator:** A.7, lines 412–430; A.8, lines 457–468.

**Assertion checked:** Iyama realization Theorem 3.3, (5) ⇒ (3),(6), makes the associated graded additive category abelian/module-realizable, yielding the brick property in every deletion quotient.

**Statement matching:** The cited theorem really has the condition `l^- = ind^-_1 C` (the source macro denotes all tau-injectives). Original module length has zero interior defects and strictly positive injective and projective boundary defects. Iyama I 5.2 preserves the relevant tau-sequence objects. The use of an additive generator produces an artin algebra to which the theorem applies. The resulting finite k-linear abelian category can be realized over a finite-dimensional k-algebra. Thus the application matches the theorem.

**Actual proof dependency:** The proof is not exhausted by the theorem statement. Realization 3.3 invokes 3.1 and 3.2; these invoke 2.1, Iyama I ladder results, and Iyama II 2.2. Realization 2.1 invokes Iyama III 6.3 for its homological characterization of strict tau-categories. These are actual proof dependencies and must be checked at the cited implications. The additional texts were obtained and the relevant proof branches read. They reduce to ladders and homological algebra; the detailed closure is recorded below. No path to multiplicative bases or standardness was found.

**Consequence:** The source statements and their independence support the application. The phrase “accepted tau-category baseline” is not itself independence evidence; the actual proof trace should accompany that claim when independence matters. This is a documentation finding, not an invalidating gap.

### 2. Two small scope/definition clarifications (exposition; no substantive gap under the stated conventions)

**Argument locator:** E.1, lines 1457–1465; corollary, lines 1738–1750.

The zero case of ray multiplication would be easier to verify if its conventional definition were stated explicitly: products lying in the middle-radical ambiguity space give zero ray product. The text proves the essential criterion with `D`, including that a homogeneous product lies in D exactly when it is zero, and defines associative multiplication through the homogeneous proportional basis. It does not assert that every product of arbitrary representatives of two zero-multiplying rays is literally zero; indeed its wording allows such products to lie in D. I found no mathematical error here.

The nonbasic statement should retain “over the same algebraically closed field k” if quoted independently. Its proof invokes the basic result and the split block enlargement, so it does not establish the corresponding claim over arbitrary fields. Within this document the initial assumption on k remains in force.

No false assertion or substantial internal proof gap was identified. These clarifications do not justify rejecting the proof.

## Actual dependency audit

Locators in this table refer to the supplied source files, not to repository copies. “Independent” means that the proof branch used here has been examined and does not import a multiplicative-basis/standardness theorem; it does not mean that every result in the cited paper has that status.

| Input/use | Actual proof locators and path | Status |
|---|---|---|
| Iyama I 5.2: associated graded tau-category and strictness | `iyama-tau-categories-i.txt` 1017–1052. The proof uses its 4.2 and 5.1(3). 4.2, 849–914, proves radical-layer exactness by induction from 4.1 and the constructed ladders; 3.3 is proved in 3.6.1–2, 665–777, using 3.1/3.2 and elementary operations on tau-sequences. 3.1/3.2 are proved in 3.5, 569–664. | Independent within the ordinary Krull–Schmidt/module/AR baseline. Igusa–Todorov is identified as antecedent work, not invoked in place of the displayed general proof. |
| Iyama I 9.2(1): mesh presentation of associated grading | 1781–1803: canonical tensor-category functor, 9.2.1 to kill the meshes, 8.4.2 for degree 0/1, 5.3 for full faithfulness. 5.3, 1058–1103, is an induction on radical layers using 4.2. | Independent via the previous branch and the elementary mesh branch below. This theorem does not assert or use `C ≅ gr C` for arbitrary C. |
| Iyama I 9.2.1: pairing is the sum of initial tau-sequence products | 1756–1775 computes the pairing from 9.1, 1723–1749, using the dual-basis identification. | Independent linear algebra. Over k and square-free arrow spaces, its coefficients are nonzero scalars. |
| Iyama I 8.4/8.4.2: mesh category is a tau-category | 1597–1720. The proof expands tensor paths, separates the last mesh from meshes inside the preceding context, and obtains the required kernels and radical generation. 8.2 uses the same complete local-ring argument as 5.1. | Independent, proved in the source. No mesh-standardness equivalence is imported. |
| Iyama I foundational tau/ladders results | 2.3 and 2.3.1–2, source 319–428, prove the translate identification by projective resolutions and transpose duality; 3.5–3.6 then construct ladders. | No normalization input in the examined proofs. The remaining endpoint is ordinary projective-resolution/transpose/Krull–Schmidt theory. |
| Iyama realization 3.3(5) ⇒ module category/abelian | `iyama-realization-TAU4new.tex` 679–699; exact boundary definition 403–407 and macro/definition 183,399. Proof passes through 3.1 and 3.2, at 575–637 and 641–675, including opposite statements. | Statement/application matched; independent through the additional II/III/FGR branches detailed below. |
| Realization 3.1(4) ⇒ (3) ⇒ (1) | 633–635 uses I 6.4, 6.3.1, 6.2.1; 624–627 uses the Nakayama-pair homological characterization recorded at 438–445 and attributed to II 2.2. | Independent: II 2.2, proof at its source lines 578–581, reduces to I 6.2; that proof and its 6.2.1 ladder criterion are at I 1170–1237. |
| Realization 2.1 strict-category characterization | 454–467 states it; 546–549 invokes III 6.3 for (1) ⇔ (3), then gives the faithful torsionfree realization. Minimal realization is constructed in 2.2, 474–500; extension closure in 2.3, 508–541. | Independent: III 6.3 is proved at its source 999–1054 via 6.1–6.2 and elementary Tor/Ext facts; the displayed realization construction uses homological module operations, not a standard-form construction. |
| ASS IV.4.9, square-freeness | Supplied excerpt 452–478. The argument repeats its dimension-growth proof in A.7, 390–400. | Independently reproduced from irreducible mono/epi and almost split sequences. |
| Amiot / Riedtmann / Happel–Preiser–Ringel structural provenance | A.2–5 provides the sectional-path tree, star bijections, lifting of contextual relations, preprojective dimension inequality, finite-tree classification, regularity, and deck-action list. | Provenance only for this argument: no cited structural theorem is required to fill a missing step. |
| Schedler exceptional trace provenance | D.1–3 gives its own cyclic-word induction, including arbitrarily long words; D.4–5 gives the return bound through a presentation inequality and explicitly displayed matrices. | Provenance only; no table, exact Hilbert series, degree cutoff, or Hochschild comparison is imported. |
| Bretscher–Gabriel standard form / Bongartz–Gabriel covering provenance | E.2 constructs and contracts the mesh walk complex; E.3 proves evaluation and density from fibre-sum identities; E.4–5 establishes integral acyclicity; E.6 constructs invariant scalar removal through free resolutions. | The submitted arguments supply the needed steps. Their use of these works as ideas does not create a logical dependency on the cited standard-form or covering theorems. |

## Whole-proof coverage and checks

### A. General normalization

- **A.1–2 (lines 42–165):** A literal sectional path cannot appear in any contextual mesh generator. Its nonzero coefficient functional forces bounded sectional paths under finite dimensionality. The finite rooted extension tree maps to Q with both outgoing and incoming star bijections; the parent edge supplies exactly the omitted mate at a nonroot vertex. Contextual meshes lift with common endpoints, so the uniform path bound transfers upstairs.
- **A.3 (167–235):** The scalar normalization upstairs has no periodic consistency obstruction. The arrow-prefix presentation gives the asserted middle kernel, without needing injectivity of the left map. Its dimension identity has the stated sign. The weighted quadratic-form identity proves positive definiteness, and the forbidden subtrees/Schur complement give precisely A, D, E.
- **A.4–5 (237–298):** The tree-recursive maps over Q are locally bijective and hence surjective; uniqueness from one vertex gives inverses and a regular deck action. Root-fixed tree automorphisms give an injective deck projection into Z; even A has the separate infinite-cyclic eta action, including odd folds. Arrowless components cause no derivative values. I found no unproved invocation of universal-cover regularity or stable-quiver classification.
- **A.6 (300–368):** Periodic deletion preserves the deletion-brick hypothesis. The uses of C and D cover the diagram automorphisms and exceptional characteristics. This is conditional on the brick input from A.7.
- **A.7–8 (372–484):** Nilpotence makes completion harmless. The square-freeness proof is valid in the full algebraically closed scope. The least-length surviving indecomposable argument for bricks is valid *after* realization: every noninvertible endomorphism factors through its strictly smaller image, whose summands have been deleted, while Krull–Schmidt prevents deleting the identity. The realization source dependency was recursively checked as detailed below.

### B. Localization and finite corrections

- **B.1–3 (490–614):** A literal defect row has exactly two incidences with multiplicity. Coincident incidences and cancellation in characteristic two do not become nonexistent boundary incidences. Finite chains die using their one-entry columns. Repeating d rotations translates every vertex of a length-d row path; hence closed rotation components are precisely supported on the periodic part. Projection of contextual mesh relations is the entire inherited mesh ideal, so this is a cokernel statement for actual quotient spaces rather than just a free-path graph assertion. The characteristic-free scope is justified.
- **B.4 (616–644):** At order d≥3, corrections of order d−1 cancel the degree-d mesh defects. Products of two corrections have order 2d−2≥d+1. Finite nilpotence terminates, and the resulting map is an isomorphism by the associated graded comparison. No ordinary radical splitting of A is assumed.

### C. Finite models and twists

- **C.2 (702–746):** Vertex-orbit periods satisfy the divisibility used. The product conditions can be assigned down the orbit tree; no averaging or division by a diagram/translation period is needed. Odd-fold normalization uses that addition by two cycles through an odd period.
- **C.3–4 (748–834):** Height gives even d and s dividing d/2−1. Signed rotation yields the stated twisted cyclic cut and identifies sheets. The construction needs only a surjection from the twisted trace, so characteristic-three triality does not require exactness of invariants. Contextual relations lift with common endpoints. Return-word spanning and vanishing of fixed-arm power traces use path reductions without division by exponents.
- **C.5 (836–876):** Checked A reflection and all D cases. In D4 triality the potentially surviving length-two classes are below the correction range; they are not incorrectly claimed to vanish.
- **C.6 (878–966):** Checked the relations in x,v, the spanning-list right products, and both ordinary and reflection-twisted traces. In particular `Bx=-D`, `Dx=Dv=0`, and the degree-three twisted coefficient is 1, not 3. Ordinary degree six in characteristic three is the only permitted exception. The D4 deletion arguments eliminate exactly the remaining periods and twists.
- **C.7–8 (968–1030):** Odd-fold rows reduce to loop words, and the same-sign relation around an odd period kills them when 2 is invertible. The explicit D4 degree-four quotient at the center and leaves is nonzero over every field, and its height-two returns become endomorphisms in periods 1 and 2, including the stated swapped quotient.

### D. Exceptional words and integer matrices

- **D.1–3 (1036–1218):** Checked identities (2)–(5) and the all-word reduction: gaps ≤2 lower y-count; remaining gaps are 3 or 4. Checked (6)–(11), including the separate empty-word cases and the use of the gap-two lemma only with distinct neighboring gaps. The long-word induction eliminates all words outside the displayed spanning degrees; no unsupported finite cutoff occurs. The one-y relations are `2t1=0`, `3t2=0`, `2t3=0`, `5t4=0`. Passing from m=5 to m=4 kills the representatives containing x^4.
- **D.4–5 (1220–1347):** The presentation identity is `(I-tM+t²I)H=I+K`, with nonnegative integer coefficients of K. The use of nonnegative U coefficients to obtain a lower bound is valid. Checked the displayed S,T, F2,F3,F4 and odd-block matrices by hand, the characteristic polynomial reduction, and `U9=U7`; reversibility gives `U16=I`. These are integer dimension calculations, so no illicit division by three in k occurs in using `wᵀw=3` over the reals.
- **D.6 (1349–1382):** Exceptional degree congruences leave divisors of 2,4,8 as stated. The E7 degree-sixteen returns exclude the periods 4 and 8 in an E7 deletion of E8. No claim about a socle basis or exact Hilbert series is necessary.

### E. Rays, infinite covers, and descent

- **E.1 (1409–1465):** Finitely many bounded-dimensional modules give finitely many two-sided ideals. Corner induction is fully faithful. Primitive corners are truncated polynomial algebras; finitely many subbimodules over their commutative tensor product force a chain. A cyclic uniserial quotient is generated by one endpoint parameter, so endpoint-unit orbits are its successive one-dimensional layers. Grading automorphisms preserve every member of the chain; since k is infinite, invariance gives homogeneity. Thus each homogeneous endpoint space has dimension at most one. The product criterion with D correctly distinguishes zero ray product from a possible higher-order product of arbitrary representatives.
- **E.2 (1469–1522):** A finite sigma-chain has one fewer triangle than ordinary edges, and its eliminations retain the t-edges. The remaining periodic strips are the mapping torus of a finite tree automorphism and retract to circles, including the even-A odd fold. Connecting edges give a free walk group. The universal walk cover lifts meshes even when a mesh monomial represents zero. The height cocycle gives directedness.
- **E.3 (1524–1575):** Checked both projective-value block arguments and both fibre-sum decompositions. Pushdown is faithful on nonzero finite modules; local finiteness makes the infinite sums legitimate. Factoring the identity through a finite subsum and using the local endomorphism ring proves density without assuming a covering-density theorem. This gives the uniform bound D, local representation finiteness, connectedness, and representation finiteness of finite full subcategories. The projective opposite convention is consistent with right modules.
- **E.4 (1577–1635):** Poset induction yields higher acyclicity and free H1; characters of a positive-rank H1 would give infinitely many fixed-dimensional modules. For a general directed thin category, the faithful action quotient of rad P_s really is an incidence algebra, and the cone attachment gives the asserted split inclusions on H1. Finite convex hulls are finite by the height bound and finite valency. The extremal-vertex refinement makes the infinite limit a union of split injections, so freeness of H1 in the infinite case is justified, rather than inferred incorrectly from arbitrary direct limits of free groups.
- **E.5 (1637–1702):** Checked extension of the integral cocycle, the finite permutation action of the divisible group k*, the polynomial normalization of T, and the prime p>D construction. The p shifts cannot be isomorphic because their dimension vectors would be p-periodic. Fibre-sum density and homogeneous Hom blocks then give the radical and radical-square decomposition. The quadratic relation kernel is one-dimensional at each mesh pair, so all its nonzero terms have one cyclic degree even if new representatives do not preserve literal meshes. This gives the augmented-complex cover required for the contradiction. Connectedness follows from the epimorphism on H1 and the inherited nilpotent categorical radical; no unproved infinite covering-density result is used.
- **E.6 and corollary (1704–1750):** Once acyclicity is established, C_*(B) is a free ZG-resolution because deck actions are free on vertices. Comparison with the Cayley-tree resolution kills invariant H² for any coefficient abelian group, including multiplicative k*. Hence invariant rescaling descends. The identities and radical-adaptation properties come from E.1. Matrix-unit decoration proves the nonbasic result, and inserting compatible copy indices proves the asserted equality of radical powers.

## Unchecked material / audit limits

The full manuscript was inspected; no part was abandoned after an upstream concern. Provenance-only papers were not recursively audited as theorem inputs, because the submitted proof supplies the relevant arguments and I found no point needing an imported theorem from them. The initially missing Iyama II/III primary texts were found by a targeted filename-only search of existing primary-source derivatives and copied into this packet's output directory; the relevant parts were then read. No repository mathematical state or previous audit was consulted. The additional source closure and its inspection limits follow.


## Recursive realization-source closure

Additional primary material used (copies in `output/`):

- Iyama, *τ-Categories II: Nakayama Pairs and Rejective Subcategories*, Algebras and Representation Theory 8 (2005), 449–477, [DOI 10.1007/s10468-005-0969-4](https://doi.org/10.1007/s10468-005-0969-4): `iyama-tau-categories-II.txt`.
- Iyama, *τ-Categories III: Auslander Orders and Auslander–Reiten Quivers*, Algebras and Representation Theory 8 (2005), 601–619, [DOI 10.1007/s10468-005-0970-y](https://doi.org/10.1007/s10468-005-0970-y): `iyama-tau-categories-iii.txt`.
- Fossum, Griffith, Reiten, *Trivial Extensions of Abelian Categories: Homological Algebra of Trivial Extensions of Abelian Categories with Applications to Ring Theory*, Lecture Notes in Mathematics 456, Springer, 1975: `fossum-griffith-reiten-trivial-extensions-abelian-categories.txt`.

The targeted lookup also located and copied an Auslander–Reiten 1994 primary derivative, but I did not use any result from it to close the proof. The artin-algebra simple-module tests needed in the chosen branch are elementary at the baseline; the broader source references to that paper need not be imported.

### Implication-sensitive graph

```text
A.7: gr(ind mod A) has a module-category realization
  → realization 3.3, used implication (5) → (3) → (6)
    → realization 3.1 and 3.2 (and opposite versions)
      → realization 2.1: strict tau-category ↔ gl.dim ≤ 2 + two-sided (2,2)
        → Iyama III 6.3, n = 2
          → III 6.1: injective-resolution / strong-grade equivalence
          → III 6.2: double-Ext duality, Serre closure
          → projective duality, long exact sequences, Hom–tensor and Tor tests
      → Nakayama-pair characterization in realization 1.4.1(3)
        → Iyama II 2.2
          → Iyama I 6.2 and 6.2.1
            → I 4.1 and the I 3.1–3.3 constructed ladders
      → injective/projective boundary description in realization 3.2
        → I 6.4.1, proved from I 6.3.1 and the same ladder machinery
      → left–right Auslander-condition symmetry used in homological transport
        → Fossum–Griffith–Reiten 3.7
          → its 3.8 and 3.9 (proved there), transpose evaluation sequence 3.3
          → finite projective duality and long exact sequences
```

**Iyama II 2.2 (printed pp. 455–456, text 539–581).** The statement characterizes a Nakayama pair by the last radical layer of a transpose and the projective dimensions of the earlier composition factors. The proof explicitly invokes I 6.2, not any covering or standardness theorem. Its extra socle argument observes that a simple submodule first visible in a radical layer splits off that radical power; I 6.2 says that power is indecomposable. I 6.2 itself is proved through 6.2.1, radical layers 4.1, and the constructed ladders; I inspected those proofs, including the gluing of the complexes for 6.2(1)(iii). In the strict case the pd-two simple factors have grade two by the tau-category projective-resolution description, so the version used in the realization paper is compatible with the published II formulation. This branch is independent.

**Iyama II 8.1(1) (printed pp. 474–475, text 2129–2161).** I checked this as well because the realization paper records it among its Nakayama-pair preliminaries. It is the numerical criterion for a Nakayama pair. Its actual proof uses I 7.1 and I 6.2.1, namely the recursive objects of the constructed ladder and its invertibility criterion. It is not the main load-bearing implication in the realization route above and it contains no standardness input. The orderlike/rejection and classification statements elsewhere in II are not substituted for this proof.

**Iyama III 6.3 (printed pp. 614–615, text 999–1054).** This is precisely the link between the n-simple condition and the two-sided (n,n)-condition, under gl.dim ≤ n. It is proved within §6. The forward implication tests a nonzero top Tor against a simple module, uses `Tor_n(-,I) = Hom(Ext^n(-,Λ),I)` for injective I, and contradicts double-Ext duality. The reverse implication puts a simple module in the Serre category of grade-n modules and uses the Ext duality to prove that its dual Ext is simple. III 6.2, text 873–997, proves the required duality by dualizing finite projective resolutions twice and proves closure by long exact sequences. III 6.1, text 832–872, proves the grade/injective-resolution equivalence using the same Hom–tensor identity and essential injective envelopes.

The displayed references to Cartan–Eilenberg and McConnell–Robson in this proof are for the Hom–tensor identity and detection of flat dimension by Tor. At the finite-dimensional artin-algebra scope used here, those are baseline module facts: the first follows termwise on finitely generated projective resolutions and exactness of Hom into an injective; the simple-module Tor test follows from finite length and the standard flatness criterion. Their role is not a normalization result. I did not need III's order-realization or finite-AR-quiver characterization sections, and I have not inferred anything from whether their bibliographies contain other structural results.

**Fossum–Griffith–Reiten 3.7 (printed pp. 40–47; text 4560–5213).** The left–right symmetry mentioned in the realization preliminaries is indeed proved as the equivalence of conditions (a) and (b), following the equivalence with the injective flat-dimension conditions (c),(d). The symmetry proof is at text 5035–5213. It uses a transpose evaluation exact sequence, the approximation construction 3.8 (proof 4775–4962), and 3.9 (proof 4981–5034), all by homological diagrams and induction. The approximation result is attributed to Auslander–Bridger but is proved in this source, so an uninspected external approximation theorem is not doing its work here. The transpose evaluation exact sequence in 3.3 (printed p. 38) has only a brief attribution; at the ring scope needed here it is the standard sequence obtained by dualizing a finite projective presentation. This is the ordinary transpose/projective-resolution endpoint of the dependency trace, not a ray or mesh normalization assertion.

The FGR derivative is OCR text and has damaged Greek letters and inequality signs. I used it to trace the actual proof construction and dependencies, not as sole evidence for a delicate new numerical formula or a broadened theorem statement. The exact symmetry statement is also explicitly given by the realization source and III 6.1(2). No uncertain OCR word was used to assert the absence of an unnamed normalization theorem: the proof's homological operations, cited lemmas, and their proofs were inspected. I did not request fresh page images or run extraction/OCR commands.

### Final dependency conclusion

The branches actually used close at the announced ordinary module/AR baseline. I found no unresolved path to multiplicative-basis existence, ray standardness, mesh standardness of an ungraded module category, or an equivalent scalar-removal theorem. In particular, the categorical equivalence established by Iyama I 9.2 is **associated graded to mesh**; the distinct equivalence **original category to its associated graded** is supplied later by B.4 after the submitted vanishing proof. Confusing these two would create a circular argument, but this manuscript does not make that confusion.

No repairs to `ARGUMENT.md` were made. The only findings are the small explanatory/scope points recorded above and the recommendation to document the larger, now checked dependency tree.
