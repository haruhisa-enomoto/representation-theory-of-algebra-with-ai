# Infinite color covers and the quantum-exterior cluster count

Date: 2026-09-11T19:33:35+09:00
Agent: /root/last_layer_audit
Status: proved/agent

Original audit: 2026-09-11T19:27:51+09:00; integrated regression: 2026-09-11T19:31:06+09:00.
Canonical copy finalized by /root, preserving the auditor's argument and verdict.

Provenance: bounded independent audit of /root's infinite-color Hom/cluster-subcategory step, followed by the optional characteristic-zero cocycle-twist classification. The finite multigrading step is independently proved in [2026-09-11-193335-rigid-object-multigrading-independent-audit.md](2026-09-11-193335-rigid-object-multigrading-independent-audit.md). No canonical files or Git state changed.

**Verdict: PASS after one homogeneous-basis clarification.** The count argument works over every field, without an infinite induction object or averaging. The optional classification works over an algebraically closed field of characteristic zero by a color-category twist and Talian; it assumes no equivalence between the uncolored module categories of different quantum exterior algebras.

## 1. Setting and the color category

Let E be the finite quantum exterior algebra on r>=1 generators, with x_i^2=0 and x_i x_j=c_ij x_j x_i, where c_ij are nonzero scalars and c_ij c_ji=1. Give x_i a positive even cohomological degree q_i and color e_i in G=Z^r. Put L=sum_i q_i and assume L>=3 and

    product_(j != i) c_ij = 1 for every i.                (1)

The top-coefficient trace has Nakayama scalar product_(j != i)c_ij on x_i. Thus (1), together with the even cohomological degrees, gives the strict dg bimodule symmetry DE=E[L]. The established smooth cobar and positive Koszul/cluster input therefore makes

    C = pvd E / per E,   d=L-1,

Hom-finite and Krull--Schmidt, with k a d-cluster-tilting object and End_C(k)=k. The proof uses full d-rigidity in degrees 1 through d-1.

Let chi be the bicharacter on G determined by chi(e_i,e_i)=-1 and chi(e_i,e_j)=c_ij. It is symmetric in the braided sense chi(g,h)chi(h,g)=1. In complexes of G-colored vector spaces use the braiding with scalar

    (-1)^(cohomological_degree_product) chi(g,h).

The generators of E are primitive for a cocommutative color Hopf structure. Indeed the two cross terms of a primitive square cancel, and the mixed primitive relation uses c_ij chi(e_j,e_i)=1. This also works in characteristic two with -1=1.

Let D be the idempotent completion of pvd^G E/per^G E, with finite total cohomology understood after forgetting colors, and let U:D -> C forget colors. Write k_g for the one-dimensional trivial module of color g and cohomological degree zero. For right modules,

    U(k_g tensor X) = U X

coherently: only the scalar term of the coproduct can act on k_g, so its position as the left tensor factor causes no color twist of the right E-action. Fix the basis of each k_g with the coherent identifications k_g tensor k_h=k_(g+h).

## 2. Finite colored models, duality and the tensor ideal

The finite underlying dg-model proof extends while preserving colors. At endpoint truncations choose complements separately in each color; E_0=k is color zero. In the finite cell induction choose colored representatives of the finite-dimensional kernels and cokernels and give each new cell that color. The degree-one gap E_1=0 prevents the same unwanted new cohomology as before. The construction terminates with a finite underlying, finitely colored dg module.

Its descending cohomological-degree filtration is a finite filtration by dg colored submodules. Consecutive quotients are finite sums of cohomological shifts of the simple characters k_g. Hence the shifts of these characters generate pvd^G E by finite triangles, and their images generate D after retracts.

Finite colored complexes have Hopf duals. The regular color E-module tensor a finite-cohomology colored object untwists to a regular module on its underlying colored k-complex. Since the latter is perfect over k and has finitely many colors in cohomology, this is a finite sum of cohomological and color shifts of E. Thus per^G E is a tensor ideal; duality preserves it, and the rigid symmetric tensor structure descends to D and its idempotent completion. The forgetful functor preserves perfect objects and extends to that completion because C has split idempotents.

## 3. The full Hom decomposition in the singular quotient

For finite cohomologically and color-graded zero-differential modules X,Y, repeat the positive stable-orbit calculation using color-homogeneous projective covers and injective envelopes. The estimates for cohomological support are unchanged: min Omega increases by at least two and max Omega^(-1) decreases by at least two. Colored projective shifts generate per^G E, so the same cofinal target maps work in the colored quotient.

Forgetting colors in each ordinary graded stable Hom gives a direct sum of its homogeneous color components. Maps through projectives split colorwise: decompose both factors through shifted free modules. Thus the ordinary positive orbit formula, then its color decomposition, gives naturally

    Hom_C(U X,U Y)
      = direct_sum_(g in G) Hom_D(k_g tensor X,Y).         (2)

For these zero-differential objects the decomposition is locally finite for two independent reasons: only finitely many stable orbit indices survive the cohomological support estimates, and each map between the finite underlying graded modules has only finitely many color components. There is no assumption that a finite-dimensional target by itself proves injectivity or local finiteness of the proposed map.

The natural transformation (2) extends to all objects of D. Both sides, including all their shifted versions, are cohomological functors in each variable; direct sums of exact sequences of vector spaces are exact. The characters and their shifts are among the zero-differential objects already treated. Fix one variable and extend the isomorphism over finite triangles and retracts, then do so in the other variable. Section 2 supplies all objects by these operations. This proves (2) everywhere, including after idempotent completion.

Compatibility with composition uses the coherent left-character identifications above. No character factors are braided when orbit maps are composed. In particular U is conservative: if U X=0, the g=0 summand injects End_D(X) into End_C(U X)=0, so identity_X=0. The Hom spaces of D and the total sum in (2) are finite-dimensional because those downstairs are.

## 4. The infinite set of characters is a cluster-tilting subcategory

Let

    P = add { k_g : g in G },

where add allows finite direct sums and retracts. Formula (2) at the unit shows Hom_D(k_g,k_h)=0 for g!=h and End_D(k_g)=k. Thus P is the semisimple monoidal category of finite-dimensional G-graded vector spaces, with its ordinary faithful strong monoidal fiber functor to vector spaces.

If Hom_D(k_g,X[i])=0 for all g and 1<=i<=d-1, equation (2) gives Hom_C(k,U X[i])=0, hence U X belongs to add(k). Choose a k-basis separately in each summand Hom_D(k_g,X) of the finite direct-sum decomposition of Hom_C(k,U X). Their union is a basis of that latter space. Evaluation gives a finite map

    direct_sum_g k_g^(m_g) -> X,

whose underlying map is an isomorphism k^m -> U X: it is the evaluation of a basis of Hom_C(k,U X), with End_C(k)=k and U X in add(k). Conservativity makes the colored map an isomorphism, so X belongs to P.

This is the necessary clarification to the initially proposed wording. Taking all homogeneous components of an arbitrary basis can produce a redundant family and only a split epimorphism. Choosing bases inside the direct-sum color summands gives the asserted isomorphism.

For the opposite orthogonality use Hom_D(X,k_g[i]) and reindex (2) by the inverse character. It gives Hom_C(U X,k[i])=0 and the same conclusion. The converse orthogonal inclusions follow from d-rigidity of k and the injection in (2).

Finally P is functorially finite despite having infinitely many character types. For any X the finite homogeneous basis of Hom_C(k,U X) gives a right P-approximation by the same evaluation construction. A finite homogeneous basis of Hom_C(U X,k), reindexed as maps X -> k_g, gives a left P-approximation. Every object of P is a finite sum of its character simples, so these are approximations for all of P. Consequently P is a d-cluster-tilting subcategory. No infinite direct sum or induction object is used.

## 5. The count follows from separable internal endomorphisms

The separate finite-cover audit supplies a finite cohomologically and color-graded zero-differential lift M of every rigid downstairs object. If U M is d-rigid, (2) and tensor-dual adjunction put A=M tensor M* and M* tensor M in P. Evaluation M* tensor M -> 1 is nonzero for nonzero M and splits in the semisimple P.

Inserting a section between the outer factors gives an A-bimodule section of its internal multiplication. Applying the ordinary fiber functor

    W(A) = direct_sum_g Hom_D(k_g,A)

therefore gives a finite-dimensional separable k-algebra. Its algebra structure is exactly End_C(U M): a component k_g -> M tensor M* acts by evaluation on k_g tensor M, whose underlying module is U M. Multiplication evaluates first the second map and then the first. No color factor is crossed, so ordinary composition agrees exactly; there is no bicharacter cocycle in this identification.

For a compatible sum of two nonisomorphic indecomposable downstairs objects, semisimplicity of this ordinary endomorphism algebra makes both cross Hom spaces zero. Their cross tensor upstairs belongs to P and has zero ordinary fiber by (2), hence is zero. A split evaluation for one summand then makes the other a retract of zero, a contradiction. Thus every nonzero d-rigid object downstairs is isotypic, over every field. Every basic d-cluster-tilting object has exactly one summand.

Over an algebraically closed field, an indecomposable has a local semisimple endomorphism algebra equal to k. Its internal endomorphism object has one-dimensional fiber and is therefore a character. The nonzero algebra unit from k_0 forces that character to be k_0. Its color lift M is tensor-invertible in D.

## 6. Optional characteristic-zero twist to the usual super exterior algebra

Assume now that k is algebraically closed of characteristic zero and r>=2. Put p(g)=sum_i g_i modulo two and beta(g,h)=(-1)^(p(g)p(h)). The bicharacter beta/chi is alternating: it is one on the diagonal and its two reversed values are inverse.

Choose a triangular bicharacter psi with

    psi(g,h)/psi(h,g) = beta(g,h)/chi(g,h).                (3)

For example set psi(e_i,e_i)=1, psi(e_i,e_j)=beta(e_i,e_j)/chi(e_i,e_j) for i<j, and psi(e_i,e_j)=1 for i>j, extending multiplicatively. It is a normalized 2-cocycle. The identity on colored vector spaces with tensor comparison scalar psi gives a braided monoidal equivalence from the chi category to the beta category: its coherence condition is beta = chi psi/psi^(op).

Under this equivalence the twisted multiplication is a*b=psi(g,h)ab for homogeneous elements. Therefore every off-diagonal exterior coefficient becomes -1, while squares remain zero. Primitive coproducts remain primitive because psi(g,0)=psi(0,g)=1. The resulting color Hopf algebra is the usual exterior algebra, with beta its super sign via p.

This induces an exact strong monoidal equivalence of COLOR module categories and their cohomologically graded versions. It preserves colored projectives, simple characters, duals, syzygies and stable isomorphisms. There is no claimed Morita or derived equivalence between the uncolored quantum and ordinary exterior algebras.

## 7. Actual endotriviality and the homogeneous classification step

For an indecomposable d-rigid downstairs object choose the finite colored lift M from Section 5. Its internal tensor A=M tensor M* has image k_0 in D. The colored positive stable-orbit formula implies that its projective-free bigraded part is F^n k_0, where F=Omega(1) shifts only the cohomological grading. This uses the same degree-zero-component/locality reflection as in the super-exterior audit.

Duality sends F^n k_0 to F^(-n) k_0 and fixes A, by symmetric double duality. The cohomological support estimates make the F-orbit free. Hence n=0 and A is actually k_0 plus a colored graded projective module. Thus M is an actual color endotrivial module, not merely invertible after the singular quotient.

Apply the twist from Section 6. It preserves this actual endotrivial decomposition. Forget the integer/color gradings while retaining the total parity p(g). The result is an endotrivial supermodule for the ordinary exterior algebra. Talian arXiv:1306.2582v3, `source/arxiv-source.tex:290--291,1095--1113,1872--1877,1947--1953`, applies and gives a syzygy of an even or odd trivial character, up to projectives. The source assumes algebraic closedness and characteristic zero and has rank at least two; these hypotheses are retained here.

Recover the full Z times Z^r grading up to one shift as follows. Choose a fully graded syzygy of a simple character of the required parity. The stable ungraded-super isomorphism and its inverse are finite sums of homogeneous components in that full grading group. Components of maps factoring through super projectives factor through fully graded shifts of the corresponding free modules. Thus their degree-zero composite is the graded stable identity. Locality of the graded stable endomorphism ring selects one invertible composite, and it gives a fully graded stable isomorphism to one shifted syzygy of a character.

Undoing the color twist preserves simple characters and syzygies. Consequently in the original colored graded stable category M is Omega_E^a(k_h)(s), up to the harmless convention for the color shift h. Forget colors and pass to C: the result is

    U M = k[s-a].

Thus in algebraically closed characteristic zero every indecomposable d-rigid object is a shift of k, and the basic d-cluster-tilting objects are exactly these shifts. The count proof did not use Talian or the twist.

When r=1, the algebra is k[x]/(x^2). A finite graded module admits a homogeneous Jordan-chain decomposition: choose homogeneous bases of im x, homogeneous preimages, and a homogeneous complement inside ker x. Its graded indecomposables are shifted projectives or shifted simples. Claim 162 therefore gives the same classification of indecomposable rigid singular objects directly, without applying Talian outside its rank scope.

## 8. Scope and unresolved target

This is a proved/agent count theorem for the strictly graded-symmetric quantum-exterior family in Section 1, with the additional characteristic-zero classification proved using a known module-classification input. It does not supply a Hopf structure after forgetting colors, or extend to arbitrary symmetric graded algebras, arbitrary Calabi--Yau dg algebras, or general nonformal positive models.

The infinite-color issue is handled by finite models, exact direct sums of Hom groups and finite homogeneous bases; no infinite induction or averaging hypothesis is hidden in the proof. The homogeneous-basis clarification in Section 4 is the only repair requested in this audit.

No canonical files, Git state, computations or data files were changed. No owner verification, exhaustive novelty claim or full fixed-pool resolution is asserted.

## 9. Integration regression and arbitrary prescribed weight refinement

Regression date: 2026-09-11T19:31:06+09:00.

Read [2026-09-11-193335-quantum-exterior-cluster-counts-and-classification.md](2026-09-11-193335-quantum-exterior-cluster-counts-and-classification.md) in full. **Verdict: PASS.** The final main theorem has r>=2, reciprocal nonzero parameters with row products one, arbitrary positive even generator degrees, zero differential, all-field count, and the separate algebraically closed characteristic-zero classification. These are within the audited hypotheses. Its explicit formula

    psi(g,h) = product_(i<j) (-c_ij^(-1))^(g_i h_j)

is exactly the triangular bicharacter in Section 6 and has the required ratio. The cohomological degrees do not enter this scalar twist; both gradings remain preserved. The draft neither identifies uncolored module categories under the twist nor applies Talian at rank one.

The quotient Hom extension, color-preserving finite models, character-left-tensor convention and internal-end multiplication match the audit. The character-subcategory proof now chooses bases separately in the homogeneous direct summands, so the previously requested evaluation-map repair is complete. The proof also explicitly uses the nonzero algebra unit to exclude a nontrivial character after the fiber is one-dimensional. There is no omitted finiteness or averaging hypothesis for the infinite group.

Section 1 of the final draft extends the finite multigrading lemma to any prescribed Z^s grading on an algebra within claim 162's positive Frobenius or split semisimple scope, with E_0 in extra weight zero. This extension is also valid with the draft's specified quotient-cover construction. It is slightly broader than the initially audited quantum colors, so its additional point was checked separately:

1. After each color lift, encode the finite support as vertices in the covering category and quotient by the ideal generated by all omitted vertices. Use the quotient, not merely the full corner, since a path of mixed-sign weight could leave and return to the chosen finite support.
2. Modules over that quotient are exactly the covered modules vanishing at all omitted vertices. This category is extension-closed degreewise. Thus the same Ext^1 calculation and the injection supplied by the weight-zero splitting argument apply.
3. Every radical morphism still increases the original cohomological vertex: the original E_0 is split semisimple and has all extra weights zero. Quotienting by omitted vertices creates no new morphisms. The finite quotient therefore stays directed and has finite global dimension.
4. The ideal being killed is homogeneous for every remaining weight coordinate, because its vertex idempotents have those weights zero. All remaining coordinates descend to the quotient algebra and can be lifted successively, while previous coordinates remain encoded in vertices.

These four facts remove any assumption that all additional weights be nonnegative. They justify the stated arbitrary finite-rank prescribed extra grading refinement of claim 162 over every field. The need for this quotient was the exact guard in the earlier finite-multigrading audit; the final draft now supplies it, so no gap remains.

No canonical file or Git state was edited in this integration regression. The complete general proof audit is frozen here together with the separate finite-multigrading input note.
