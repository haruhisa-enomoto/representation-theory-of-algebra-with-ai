# Statement-generality audit of the conceptual multiplicative-basis proof

Date: 2026-10-03T20:48:40+09:00
Agent: Codex (GPT-6)
Status: proved/agent for the explicit deductions below; literature attributions are qualified in the companion citation audit. No claim is promoted to proved/owner-checked.

## Scope and principal recommendations

The present proof contains useful theory that is obscured by hypotheses specialized to its final application. The strongest immediate improvement is to restore the bound

```text
Extⁿ(M_i,M_j)_d = 0 for d > −2n,  n ≥ 1,
```

already established in a supporting note. Other worthwhile improvements are an abstract projective-evaluation criterion, a finite selected-module lifting theorem, and a general integral construction of associative families from two compatible multiplication tables. These require short arguments, not a broader classification project.

This audit concerns the same 17-file, 79-page manuscript snapshot and 76 numbered statement occurrences as the [citation audit](2026-10-03-204840-conceptual-paper-citation-and-credit-audit.md). It includes the assumptions inherited from section-wide settings, not just the hypotheses printed inside each theorem. The inventory below records both useful extensions and places where the existing statement should remain unchanged.

The reader is assumed to know finite-dimensional algebras, graded modules, almost split sequences, and Ext. All modules in the reconstruction statements are finite-dimensional right modules. The categorical radical J of `ind(mod A)` defines C=`gr_J ind(mod A)`. Its projective corner is A₀. This categorical grading can give degree two to an ordinary algebra-radical generator. No conclusion below silently replaces it by the ordinary radical grading.

For graded modules use `(M⟨a⟩)_q=M_(q−a)`. A degree-zero map `M⟨a⟩→N⟨b⟩` has underlying degree `a−b`. An Ext class of internal degree d is represented, in degree one, by a graded sequence `0→N⟨−d⟩→X→M→0`.

## G1. Restore the stronger Ext bound

**Location:** `lem:positive-ext-vanishing`, positive-deformations.tex. **Recommendation:** strengthen the displayed conclusion and add the minimal-cover argument below. **Cost:** about two paragraphs beyond the current proof. **Status:** proved/agent, already in [the direct arrow-normalization and almost-split note, §4](2026-09-20-084339-direct-arrow-normalization-and-almost-split-vanishing.md).

For the normalized indecomposables M_i of A₀, the current assumptions give

```text
Hom(M_i,M_j)_d = 0 for d < 0,
Hom(M_i,M_j)_0 = δ_ij k,
Extⁿ(M_i,M_j)_d = 0 for d > −2n, n ≥ 1.
```

Here the last line is the stronger conclusion, while the first two are the existing normalization. The paper currently states only d≥0.

**Proof.** For nonprojective M_i, the almost split sequence has the degree-zero form

```text
0 → M_(τi)⟨2⟩ → ⊕_(Y→i) M_Y⟨1⟩ → M_i → 0.
```

A nonsplit extension of internal degree d factors through its right almost split map. The induced map on kernels has underlying degree `−d−2`. If d>−2 this map is zero, so the factorization descends to a section of the right almost split map, a contradiction. The sequence remains nonsplit after forgetting grading, since the degree-zero part of any section would be a graded section. This proves the n=1 assertion, including d=−1.

Every graded module is a sum of shifts of the normalized indecomposables, as already proved in the manuscript. In a minimal graded projective cover of a nonprojective M_i, every summand `P⟨a⟩` has a≥1: its component to M_i is nonzero and radical. If `M_l⟨b⟩` is a kernel summand, every nonzero component of its inclusion into `P⟨a⟩` is also radical. A degree-zero nonradical component would be an isomorphism splitting a projective summand into the kernel, contrary to minimality. Thus b−a≥1 and b≥2. Iteration gives syzygy shifts b≥2r in ΩʳM_i; projective summands have zero next syzygy. Dimension shifting reduces the desired group to `Ext¹(M_l,M_j)_(d+b)`, where b≥2(n−1), and d+b>−2. ∎

The boundary is meaningful: the displayed almost split sequence gives a nonzero class in `Ext¹(M_i,M_(τi))_(−2)`. The n=1 inequality cannot be replaced by d≥−2. No claim of sharpness for every higher n is needed.

**Value.** This is additional information about the grading of extensions, not merely a restatement of the vanishing required for module lifting. It is the clearest case where shortening the proof has hidden an already-supported result.

## G2. Separate selected-module lifting from finite representation type

**Location:** `prop:positive-module-lifting` and the action/morphism correction proof. **Recommendation:** state the following lemma before specializing to all normalized indecomposables. **Cost:** little additional proof; mostly an accurate statement of the inputs.

Let k be any field. Let A be a finite-dimensional nonnegatively graded k-algebra with split semisimple A₀, and let M₁,…,M_s be a finite collection of finite-dimensional graded right A-modules. Assume, for all i,j and all q>0,

```text
Ext²_A(M_i,M_i)_q = 0,
Ext¹_A(M_i,M_j)_q = 0.
```

Let B be a finite positive filtered deformation of A: its associated graded algebra is identified with A, and after splitting the filtration the product differs from A's product only by terms of strictly positive degree. Then:

1. Each M_i has a filtered B-module lift, unique up to an isomorphism inducing the identity on its associated graded module.
2. Every homogeneous A-map `M_i→M_j` of degree r≥0 lifts with that leading term.
3. For the filtration by map degree, the associated graded Hom spaces in nonnegative degrees identify with those of the selected A-modules.

If in addition all negative Hom degrees vanish and the degree-zero Hom spaces are δ_ij k, the full selected Hom category has the prescribed associated graded category. If this graded category is generated in degree one, its degree filtration is its categorical radical filtration. These last assumptions are needed for this additional identification, not for existence of the module lifts.

**Proof.** In degree q>0 the defect in an already constructed action is an Ext² cocycle. A correction exists by the first vanishing. Associativity of B gives the cocycle identity. The difference between two actions at their first differing degree is an Ext¹ cocycle and is removed by a change of module coordinates. To lift a degree-r map, its defect at correction order q lies in `Ext¹(M_i,M_j)_(r+q)`, which vanishes. Each process ends because the graded spaces are finite. A filtered map with zero leading symbol lies in the next filtration step; consequently existence of all symbol lifts gives the asserted associated graded Hom identification. Under the extra Hom normalization, positive-degree maps form the radical and the semisimple quotient is the product of the identity fields. Generation in degree one identifies all radical powers. ∎

“Unique up to an isomorphism inducing the identity” does not mean a unique such isomorphism. Neither finite representation type nor exhaustiveness of the collection is used here. Conversely, a finite selected collection alone does **not** prove that B is representation-finite or that every B-module appears in it. Keep that distinction visible.

This packages standard module-obstruction theory in the exact finite form used by the proof; credit Gerstenhaber/Lowen as discussed in C8 of the citation audit. The special contribution in the application is the vanishing input, including G1.

**Recoverable stronger corollary for the full collection.** In the manuscript's original A₀ setting, every positive filtered deformation B is representation-finite, and the lifted normalized modules exhaust its indecomposables. Their categorical associated graded category is C. This is already catalogued in claim 15 and has an elementary density proof in [the grading-descent and deformation-density note, §3](2026-09-19-171534-direct-grading-descent-and-deformation-density.md). It is useful theory omitted from the selected-module formulation and is worth restoring as a corollary.

Here is the additional argument. Let G be the sum of the lifts. At projective labels choose the actual B-projectives. At injective labels choose shifted filtered duals of the left regular projectives. Their associated gradings are shifts of the corresponding indecomposable graded injectives; normalize these shifts to M_i. Uniqueness of lifting identifies them with the selected lifts. Thus G is a generator-cogenerator. By the lifted Hom calculation, Γ=End_B(G) has associated graded algebra the Auslander algebra of A₀, of global dimension at most two. This bound passes through the finite filtration: lift a graded projective cover, equip its kernel with the induced filtration, and repeat; a projective second graded syzygy lifts to a projective second syzygy by lifting its homogeneous generators and checking the resulting map on associated gradeds. Hence gl.dim Γ≤2.

For any B-module X, an injective copresentation `0→X→I⁰→I¹` shows that Hom_B(G,X) is a second syzygy over Γ and hence projective. Because G contains the regular module, Hom_B(G,−) is fully faithful. Therefore X belongs to add G. The normalized associated graded Hom spaces make the lifts indecomposable and pairwise distinct; generation in degree one identifies the categorical radical filtration. This completes the extra density step. Its status remains proved/agent. The corollary is an application of the general lifting lemma plus generator-cogenerator density, not a conclusion of the selected-collection lemma without these inputs.


## G3. Expose the projective-evaluation criterion

**Location:** `prop:projective-evaluation`. **Recommendation:** a reusable lemma followed by the present socle-and-dimension verification. **Status:** proved/agent; an elementary form of Auslander realization, not a priority claim.

Let Γ be a finite-dimensional algebra over any field, e an idempotent, and B=eΓe. Suppose:

- `gl.dim Γ ≤ 2`;
- `Hom_Γ(T,Γ)=Ext¹_Γ(T,Γ)=0` for every finite Γ-module T with Te=0;
- every finite injective B-module is isomorphic to Qe for some finite projective Γ-module Q.

Then evaluation `proj Γ→mod B`, `P↦Pe`, is an equivalence. In particular, B is representation-finite. In the second hypothesis it is enough to check the simple modules killed by e.

**Proof.** The multiplication map `(Me)⊗_B eΓ→M` has kernel and cokernel killed by e. Applying `Hom_Γ(−,Q)` for projective Q and using the two vanishings identifies `Hom_Γ(M,Q)` with `Hom_B(Me,Qe)`. Hence evaluation is fully faithful on projectives. Given `0→N→I⁰→I¹`, lift the injectives and their map to `Q⁰→Q¹`. Its kernel is a second syzygy and is projective because Γ has global dimension at most two. Exactness of `M↦Me` gives N as its evaluation. The finitely many indecomposable projective Γ-modules therefore exhaust the indecomposable B-modules. Vanishing for all killed modules follows from composition series and the long exact sequences. ∎

No algebraic closure, mesh presentation, square-free quiver, or pre-existing finite representation type of B appears in this criterion. In the manuscript those structures establish its hypotheses. The identification of the injective B-modules must still be proved there; omitting it would leave density unsupported.

## G4. Broaden the elementary strictness and deletion lemmas

**Strictness.** `lem:strict-radical-layers` holds for finite-length modules over any Artin algebra, with the same perturbation hypothesis:

```text
a:U→Y radical and monic; a+h monic for every h∈J²(U,Y)
⇒  a z∈Jⁿ(W,Y) iff z∈Jⁿ⁻¹(W,U), for n≥1.
```

The proof needs minimal right almost split maps, their kernels, finite Krull–Schmidt decomposition, and invertibility of `1+q` for a radical endomorphism q of a fixed object. All exist in this setting. Induction is on n; it does not require the radical of the entire module category to be nilpotent. The direct-sum assertion for left almost split inclusions also persists. State this broader lemma, then specialize to finite representation type to obtain a finite scalar mesh presentation. The species/valued version belongs to Iyama's theory; dropping the field assumption does not preserve a scalar square-free quiver automatically.

**Deletion.** Let D be a full additive subcategory of a finite-length abelian category, closed under images and direct summands, with finite-dimensional Hom spaces over k and Krull–Schmidt decomposition. Choose one representative of each indecomposable. For any subset S of these representatives, every nonempty quotient `ind D/[S]` has an object whose endomorphism ring is a division algebra. If all residue division algebras of indecomposables are k, it has a k-brick.

**Proof.** Choose a surviving indecomposable X of least composition length. Every radical endomorphism factors through its proper image. Image-closure and summand-closure put every indecomposable summand of that image in D; minimality puts it in S. The radical is therefore killed. The identity cannot factor through a finite sum from S, by Krull–Schmidt. The quotient endomorphism ring is the residue division algebra. ∎

Neither finite representation type nor a grading is needed for this lemma. The manuscript applies it to `mod A₀` after realizing C. For an arbitrary additive category without the image-closure condition, this proof does not apply. Recommend one general lemma and one sentence explaining the application.

## G5. State the distributive-algebra layer at its natural scope

**Locations:** `lem:endpoint-chains`, `cor:ray-transversal`, ray definitions, and span-product associativity. **Recommendation:** separate known distributive-algebra facts from the finite-type facts that imply them.

For a finite-dimensional split basic algebra over an infinite field with finitely many two-sided ideals, the endpoint rings are truncated polynomial rings, and each endpoint Hom bimodule is a chain with one-dimensional factors and is cyclic over at least one endpoint. A representative of each nonzero ray gives a basis compatible with every two-sided ideal. The stem product is the product of the generated endpoint subbimodules and is associative.

These conclusions use the finite ideal lattice and split endpoints, not representation finiteness itself. In the algebraically closed setting they are exactly the classical distributive-algebra layer discussed by Jans and Kupisch. Finite representation type is one sufficient input for this layer. It is also used separately in the paper to control idempotent corners and to exclude configurations; those conclusions must not be merged into the weaker statement.

This is a strict broadening. The incidence algebra of the four-element poset with two minimal and two maximal elements, every minimal element below every maximal one, has one-dimensional endpoint spaces and finitely many ideals. It is representation-infinite over an infinite field: representations with all vertex spaces k and all four arrow maps nonzero are indecomposable, and the ratio of products around the square is invariant under changes of vertex bases and can vary through k*. Thus distributivity retains meaningful examples outside finite representation type.

The general stem construction does not imply the paper's **one-middle-insertion formula** or its restrictive active-zero-pair geometry. Keep those in their original finite-type setting. Credit the broader statement to the classical theory; this is a presentation improvement, not a new theorem.

## G6. Isolate the representation-transfer mechanism

**Locations:** `lem:homogeneous-projection`, `lem:representation-transfer`, and the centralizer quotient argument. **Recommendation:** one general split induction lemma, used in all three places.

Let C⊂B be a unital subalgebra of a finite-dimensional algebra over any field, let q:C→D be a quotient, and suppose there is a C-bimodule map π:B→D restricting to q on C. Then representation-finiteness of B implies representation-finiteness of D.

**Proof.** For a right D-module M, viewed as a C-module, the map `m↦m⊗1` into `(M⊗_C B)|_C` has retraction `m⊗b↦mπ(b)`. Hence M is a direct summand of a restriction of a B-module. Decompose the induced module over the finite list of indecomposable B-modules. Every indecomposable D-module, also indecomposable as a C-module, is one of the finitely many summands of their fixed restrictions. ∎

The statement for finitely many labelled objects is obtained by category algebras; repeated labels give matrix enlargements. No algebraic closure is needed. A projection onto an arbitrary vector subspace is insufficient: the bimodule condition is essential. The split-inclusion case is classical cleaving theory and should be credited accordingly.

The manuscript's group-graded covering lemma already allows a general grading group. Do not replace it by a cyclic or finite-group formulation merely because a particular use only needs that case.

## G7. Separate filtered normalization from the mesh calculation

**Locations:** `prop:filtered-normal-form` and `prop:characteristic-two-normal-form`. **Recommendation:** state the formal normalization lemma with derivative hypotheses, then give the mesh and characteristic assumptions only in its application.

Let `C=kQ/(r₁,…,r_t)` be a finite-dimensional graded algebra over any field, with Q finite and the r_i homogeneous quadratic relations. For each d≥3, let D_d send arrow corrections of degree d−1 to the degree-d changes in the relation rows, calculated in C. If every D_d is surjective, every finite filtered algebra E with a specified identification `gr E=C` is isomorphic to C by a map inducing that identification.

**Proof.** Lift the vertices and arrows to E. If the first remaining relation errors have degree d, surjectivity supplies arrow corrections cancelling them. Such a correction changes no smaller degree. The filtration is finite, so the iteration ends. The resulting arrows define `C→E`, surjective with associated graded the specified isomorphism, hence an isomorphism. ∎

More generally choose a linear complement to `im D_d` in each row space. The same procedure puts the first remaining errors in those complements degree by degree, yielding a residual normal form. This asserts existence, not uniqueness of parameters under all isomorphisms. It also does not say arbitrary residual coefficients define a flat algebra.

The proof is characteristic-independent. The brick hypothesis and characteristic restriction belong to the separate computation that gives derivative surjectivity or the one-dimensional residual spaces. This separation makes the actual general theory visible and gives an honest account of where characteristic two enters.

The existing `lem:flat-mesh-perturbations` already has the right broader scope: any field, homogeneous relations of degree at least two, and specified first-arrow resolutions of length at most two. Preserve it, together with the polynomial base-change statement. Merely having `gl.dim C≤2` without checking the displayed relation resolutions is not the printed hypothesis, and arbitrary higher relation perturbations outside that setting have not been justified here.

## G8. Primitive characters are stronger than the polynomial argument needs

**Locations:** `prop:primitive-parameter-characters` and `prop:family-criterion`. **Recommendation:** retain the stronger integral character theorem, but extract the weaker polynomial lemma used to finish the proof.

Let L be an abelian group and give `k[t₁,…,t_s]` an L-grading with weights χ_i on t_i. Assume the χ_i are pairwise distinct and no χ_j is of the form `Σ_i n_iχ_i` with n_i≥0 and `Σ_i n_i≥2`. If a polynomial F_j is homogeneous of weight χ_j and has zero constant term, then `F_j=a_j t_j`. If its tangent coefficient is nonzero, a_j≠0.

**Proof.** Homogeneity permits only monomials of weight χ_j. The assumptions exclude nonlinear monomials and degree-one variables other than t_j. ∎

Rational linear independence in a lattice implies this nonresonance, even when the characters are nonprimitive. For instance weight 2e in the rank-one lattice suffices for one parameter. Thus extension of the χ_i to an **integral basis** is not necessary for this last argument. It remains a stronger useful theorem and may serve other integral steps; do not delete it just because this application uses less.

This is a statement about a grading, or equivalently a diagonalizable-group action, not a test of equivariance merely on rational points of a finite field. It has no characteristic-two restriction.

For `lem:same-support-forms`, the existing scaling proof works over any field where the required ratios have roots: it suffices that `λ'_i/λ_i` be a `(d_i−2)`-th power for each nonzero parameter. Record that precise sufficient condition before using algebraic closure. It is not asserted to classify all isomorphisms over a nonsplit field.

## G9. General associative families from two tables

**Locations:** `prop:indicator-cocycles` and the associativity part of `prop:zero-product-family`. **Recommendation:** state the following general integral lemma; put the finite-type geometry in the verification of its hypotheses.

Let S be a finite set with zero, with two associative products m and m* taking values in S, absorbing zero, and having the same specified orthogonal local identities, whose sum is a unit in both linearizations. Assume m*=m wherever m is nonzero. On the free abelian group on `S\{0}`, extend both products bilinearly. Let Z be the pairs on which m is zero and m* is nonzero. For z=(a,b), let ε_z be the bilinear map supported on that pair with value m*(a,b). Assume that for all z,w and a,b,c,

```text
ε_z(ε_w(a,b),c)=0=ε_z(a,ε_w(b,c)).
```

Then there is an equivalence relation on Z such that, over every commutative ring R:

1. the supported Hochschild 2-cocycles are exactly `Σ_z a_z ε_z` with a_z constant on equivalence classes;
2. the class indicators μ_E form an R-basis of these cocycles;
3. `m+Σ_E T_E μ_E` is an associative product over `R[T_E]`;
4. at every binary specialization `T_E∈{0,1}`, the displayed vectors form a multiplicative basis.

**Proof.** Put ε=`Σ_z ε_z`. Since m and m+ε=m* are associative and all nested insertions vanish, the integral Hochschild differential dε is zero. For an arbitrary supported μ, evaluate

```text
(dμ)(a,b,c)=aμ(b,c)−μ(ab,c)+μ(a,bc)−μ(a,b)c.
```

If abc≠0, every term is zero. Otherwise, according as ab and bc are zero or nonzero, at most one positive and one negative term remain. Each is either zero or one coefficient times one basis vector. The equality dε=0 over Z forces the two surviving terms to be the same basis vector. Thus every equation is an equality of two coefficients. These equalities generate the equivalence relation and give the indicator basis over any R. The associator of `m+Σ T_E μ_E` has zero linear terms because the μ_E are cocycles and zero quadratic terms by the insertion hypothesis. The binary-basis assertion follows directly from its table. ∎

Finite representation type, characteristic two, and Hochschild-class coverage are unnecessary for this lemma. The paper proves its insertion hypothesis by restrictive endpoint geometry, then uses modulo-four coverage to obtain the desired deformation classes. Separate those substantive inputs from this general construction.

The general lemma does not by itself imply that the multiplicative basis is **normed**, that the ray category is unchanged, or that every fibre has a specified associated grading. Those conclusions require the additional endpoint-chain and positive-weight arguments supplied in the manuscript. Keep them as application-specific conclusions.

## G10. Isolate the general coefficient-lifting criterion

**Locations:** `prop:integral-bockstein`, `cor:zero-supported-coverage`, and `thm:integral-partial-lifting`. **Recommendation:** state the formal support argument independently of the prime two, then identify the two specialized inputs.

Let p be a prime, let A₂ be a finite free algebra over Z/p², and let A₁ be its reduction. Work in a compatible normalized Hochschild complex whose coefficient sequence is exact. Fix a degree or weight preserved by the differential. Suppose:

1. the coefficient-inclusion map `HH²(A₁)→HH²(A₂)` is zero in that component;
2. for each derivation δ̄ of A₁ in the component, there is a one-cochain lift δ over Z/p² whose differential vanishes on every coordinate outside a specified set of allowed two-cochain coordinates.

Then every class in that component of `HH²(A₁)` has a cocycle representative supported on the allowed coordinates.

**Proof.** The coefficient long exact sequence makes the Bockstein `HH¹(A₁)→HH²(A₁)` surjective by (1). For δ supplied by (2), divide dδ by p and reduce modulo p. This is the Bockstein representative, a cocycle, and has the required support. ∎

In the manuscript, (1) is established by an injective comparison into a mesh cokernel annihilated by two, with a compatible coefficient map represented by twice a lift. Hypothesis (2) is the lifting of the partial Leibniz equations. Those are the substantive results. Freeness over Z of their coefficient group proves a stronger property than needed here: the support argument only requires the particular reduction map from partial solutions modulo p² to solutions modulo p to be surjective. Record the weaker input without discarding the stronger integral theorem.

The formal criterion is valid for every p. The manuscript establishes its relevant inputs for p=2; the odd-prime trace torsion in the periodic calculations prevents an automatic all-prime generalization of the application. Credit Gerstenhaber–Schack for the Bockstein framework, not for the specialized surjectivity theorem.

## G11. Small generalizations best recorded as remarks

**Matrix enlargement.** `lem:nonbasic-basis` needs no algebraic closure. Given a finite-dimensional basic algebra with a normed multiplicative basis, the block-matrix construction for any Morita-equivalent finite-dimensional algebra works over the same field. The proof uses the given basis and repeated indecomposable projectives. State this in the lemma or a sentence; it need not become a separate section.

**Deck-group algebra.** For a group G acting freely on a nonempty set X with n finite orbits, let I_X be the augmentation subgroup of the free abelian group on X. Then

```text
(I_X)_G ≅ Z^(n−1) ⊕ G_ab.
```

Choose orbit representatives x_v and a base x₀. The classes `e_(x_v)−e_(x₀)` supply n−1 generators; `e_(g x₀)−e_(x₀)` supply generators t_g with precisely `t_(gh)=t_g+t_h`. Freeness of the action leaves no stabilizer relations. This gives the displayed presentation. G itself need not be free; freeness is used only to conclude that its abelianization, and hence the weight group in the application, is free. The manuscript already proves the stronger object-potential assertion for weights in every abelian coefficient group; preserve that scope.

**Gradability from finite twist orbit.** The integer-weight lifting argument only needs the following module-specific condition. Let a locally bounded category B have commuting integer gradings g and h, and let M be a finite indecomposable g-graded module with `End_B(M)_0=k` for the g-grading. If twisting M by `a↦t^(h(a))a`, for t∈k*, yields only finitely many ungraded isomorphism classes, then M has a commuting h-grading, unique up to shift. Here k is algebraically closed, of arbitrary characteristic. Finite representation type is sufficient for the orbit condition but is not necessary. The complete elementary proof is [the grading-descent note, §1](2026-09-19-171534-direct-grading-descent-and-deformation-density.md): choose a prime exceeding the finite orbit bound and the action-graph cycle bound, diagonalize the resulting finite-order twisting operator, and lift its cyclic grading to an integer grading because every bounded cycle has weight zero. This broader existing lemma can serve both scalar normalization and integer-weight lifting. It should be stated once, with finite-type applications afterward.

**Polynomial parameters.** The finite-flatness lemma and indicator-family calculation already support polynomial coefficient rings and base change. Keep those results explicit. Replacing them with statements only about k-valued points would lose useful scheme-level information already established by the proofs.

## G12. Boundaries and retained theory

Several tempting expansions would require new research or would be false.

- The main theorem cannot hold over every field without additional restrictions. Gustafson's 1985 opening observation gives the obstruction: a nontrivial finite extension F/k is representation-finite, while a multiplicative k-basis of the field would be a finite cancellative semigroup, hence a group. Its group algebra has a nontrivial augmentation ideal and cannot be a field. Thus universal basis existence characterizes algebraically closed fields. Local lemmas can be field-independent while the final theorem remains field-sensitive.
- The categorical grading cannot be replaced by ordinary radical degree. The paper's dual-number example has an ordinary radical generator in categorical degree two, and the Ext shifts in G1 use exactly that degree.
- The one-insertion formula, crown exclusions, controlled contours, and centralizer coefficient argument use finite representation type substantially. This audit supplies no extension to all distributive or tame algebras.
- A twisted trace is not an ordinary HH₀ group. An ordinary integral ADE table cannot replace the reflection, sheet-congruence, or brick arguments.
- The selected-collection theorem alone does not yield exhaustiveness. The full-collection corollary in G2 requires the additional generator-cogenerator and global-dimension argument given there; those hypotheses cannot be dropped when applying the abstract lemma elsewhere.
- The separate [loop-free-standardness supplement](2026-09-20-180522-opposite-returns-exclude-pure-contours-and-detect-loops.md) retains stronger localization theory about full derivation groups and ordinary loops. It is proved/agent and uses additional contour exclusions. It is a possible separate application or supplement, not a cost-free corollary of the shorter modulo-four coverage argument. Keeping it outside the main proof need not mean losing the theorem; give it an explicit place in the research account if a later exposition includes it.

## Coverage of the manuscript

This table covers every file and all 76 numbered occurrences in the citation inventory. The G-references specify the actual stronger statements, proofs, and guards above.

| File | Disposition |
|---|---|
| main.tex | Theorems A/B: keep the field and finite-type hypotheses; G12. |
| graded-category.tex | Nonbasic enlargement: G11. Strictness: G4. Evaluation: G3. Square-free and scalar graded realization: retain application scope; their broader species context is classical. |
| projective-rays.tex | Endpoint chains and transversal: G5, separating corner finite type. Ray-product independence is distributive theory. Categorical ray-degree and projective ray-product statements retain their grading hypotheses. |
| scalar-normalization.tex | Projection/transfer: G6. Weight coefficients already have useful scope. Source extension, selected lift evaluation, scalar descent and standard form retain finite-type/support hypotheses. Cover topology has the classical tree-finite scope identified in C4. |
| mesh-deformations.tex | Periodic localization already applies to finite scalar mesh categories. Deletion: G4. Formal normal form: G7. Surjectivity and the final away-from-two corollary retain brick/characteristic assumptions. |
| positive-deformations.tex | Ext: G1. Module lifts: G2. Flatness and polynomial flatness already general: G7/G11. Residual calculation retains scope; formal residual normalization is G7. |
| weights-and-parameters.tex | Same-support scaling and polynomial weights: G8. Integral weights: G11. Integer lifting and primitive characters remain stronger useful results. Hochschild/mesh comparison still needs the special selected-module and mesh inputs. |
| characteristic-two-construction.tex | Family criterion: isolate G8; binary realization and coverage retain application hypotheses. |
| local-ray-geometry.tex | Transfer: G6. Classical span associativity: G5. Dimension criterion and path/crown/action bounds retain their stated settings; no justified wider local classification here. |
| primitive-ray-equations.tex | Successors, primitive corners, external Hom chain, controlled contours and proper products retain finite-type geometric hypotheses. Broader weight notation alone does not relax them. |
| integral-partial-lifts.tex | The theorem already proves more than its support application requires; G10. Retain the centralizer and crown lemmas in their actual geometric scope. |
| integral-deformations.tex | Abstract support criterion: G10. Fixed modulo-four companion and injective mesh comparison retain their specialized hypotheses. |
| binary-families.tex | General associative construction: G9. Positive filtration, preserved rays and normedness remain separate application conclusions. |
| main-theorems.tex | Retain the hypotheses, with G12's field obstruction. Do not weaken the integral freeness/standardness conclusions merely to shorten their applications. |
| periodic-mesh-calculations.tex | Preserve arbitrary coefficient ring where stated and distinguish ordinary/twisted traces. Tree models, scalar gauges, periodic restrictions, and brick-detecting returns keep their exact scopes. |
| characteristic-two-mesh-calculations.tex | D top paths already hold over every field. Modulo-four cokernels are specific integral input; G10 does not generalize their calculation to odd primes. |
| local-ray-restrictions.tex | Tree-quotient lemma already exposes its needed factorization condition. Two-object return restrictions retain finite-type and character hypotheses. |

## Recommended presentation

Prioritize G1, G2, G3, and G9: each exposes useful information or a reusable theorem at modest cost. Separate the formal statements G7 and G10 from their mesh-specific hypotheses. G4–G6 clarify where finite representation type is actually used. G8 and G11 usually need only short lemmas or remarks. Retain the existing general flatness and integral weight statements even when the final proof uses only special cases.

The result should be a proof with a visible general layer and explicit specialization steps. The original application remains easy to follow, while readers can use the stronger statements without reconstructing hidden assumptions from the argument. Every classical generalization must carry the credit identified in the citation audit.

## Canonical implications

The audit identifies a concrete loss of mathematical content in the manuscript's Ext statement and supplies exact broader formulations for its reconstruction, selected-module lifting, coefficient-support, and associative-family arguments. These deductions are proved/agent and are recorded here as a coherent audit package. They do not change the main theorem's status or authorize a manuscript edit. The stronger Ext bound already has a durable proof source; it should remain visible in future presentations.
