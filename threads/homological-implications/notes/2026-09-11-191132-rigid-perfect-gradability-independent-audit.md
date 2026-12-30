# Rigid perfect objects lift to torus-equivariant perfect objects

Date: 2026-09-11T19:11:32+09:00
Agent: /root/last_layer_audit

Original audit: 2026-09-11T18:58:30+09:00; integration regression: 2026-09-11T19:05:16+09:00.
Canonical copy finalized by /root, preserving the auditor's proof and verdict.

Provenance: independent audit of /root's compact-retract argument, its subsequent direct rigidity simplification, and its positive graded stable-orbit application. The auditor wrote only scratch; /root integrated this canonical copy.

**Verdict: PASS for the direct all-field theorem and the enhanced orbit application.** Seidel's weak action is unnecessary for this proof. Neither bounded-below cohomology nor a scalar endomorphism ring is required. The orbit application requires the compatible dg enhancement described in Section 7 below; an ordinary fully faithful orbit functor alone would not justify the Morita step.

## 1. Exact general theorem

Let k be any field and A a dg k-algebra such that every H^i(A) is finite-dimensional. Suppose A has a rational G_m-action by dg algebra automorphisms. Equivalently, A has an additional integer weight grading respected by its differential and multiplication; this is distinct from its cohomological grading.

If M is perfect and

    Hom_D(A)(M,M[1]) = 0,

then M is isomorphic after forgetting weights to an equivariantly perfect rational G_m-equivariant dg A-module. Here equivariantly perfect means a derived retract of a finite cell module built from cohomological and character shifts of A. No upper or lower cohomological bound on A or M is imposed.

The statement includes decomposable rigid objects. The zero object has its trivial lift.

## 2. Orbit family, rational action, and the exact evaluation triangle

Use right modules and put R = k[z,z^(-1)]. Choose a strict dg module representative of M. For an A-element a_w of weight w, define the right action on

    Q = R tensor_k M

by

    (z^n tensor m) a_w = z^(n+w) tensor (m a_w).

The differential is R tensor d_M. This is the orbit-family twist, and it is an honest rationally equivariant dg module: give z^n tensor m weight n. The displayed action raises that weight by w, as required. In pointwise notation, q(g) a = q(g) g(a), and the corresponding group action is (h q)(g) = q(gh). Thus the right-translation convention is correct. The weight description works over every field, including fields whose rational points are not Zariski dense.

Evaluation at z = 1 is A-linear and gives a degreewise exact sequence of dg A-modules

    0 -> Q --(z-1)--> Q -> M -> 0.                     (1)

Injectivity follows from the fact that each underlying component is a free R-module, possibly of infinite rank. Hence (1) gives the claimed distinguished triangle.

## 3. Rigidity directly splits evaluation

Set V = Hom_D(A)(M,Q[1]), an R-module through the scalar action on Q. It is finitely generated over R. Indeed M perfect and A weakly proper imply every H^i(M) is finite-dimensional. Thus

    H^i(Q) = R tensor_k H^i(M)

is finite free over R. For a finite cell domain, its derived Hom into Q is obtained from finitely many shifts of these cohomology groups by finite exact sequences, and hence is finite over the Noetherian ring R. Retracts preserve finite generation, proving the assertion for perfect M.

Apply Hom_D(A)(M,-) to (1). The relevant terms are

    Hom(M,Q) -> End(M) -> V --(z-1)--> V -> Hom(M,M[1]).

Rigidity makes multiplication by z-1 surjective on V. Every surjective endomorphism of a Noetherian module is injective: the ascending chain of kernels of its powers stabilizes, and lifting an element of the first kernel far enough through a surjective power forces it to be zero. Therefore the kernel of z-1 on V is zero.

Exactness now makes Hom(M,Q) to End(M) surjective. Lifting identity_M supplies a derived section

    M -> Q -> M,

whose composite is identity_M. This produces the required retract directly, without Seidel, a weak action, a scalar endomorphism ring, or a lower cohomological bound.

## 4. Factoring the section through finitely many equivariant cells

Resolve Q by an equivariant semifree dg module P. Such resolutions are obtained in the category of weight-graded dg A-modules by adjoining generators of specified cohomological degree and weight. Weight-graded vector spaces over any field are direct sums of their weight spaces, so the usual semifree construction works equivariantly.

Every generator's differential involves finitely many earlier generators. The closure under differential dependencies of a finite set of generators is finite. One way to see this is to order a semibasis compatibly with its semifree filtration: an infinite finitely branching dependency tree would have an infinite path, contradicting strictly decreasing filtration indices. Consequently P is the filtered union of its finite equivariant cell submodules Y_j.

Filtered colimits of complexes of modules are exact, so this union also computes the filtered homotopy colimit in the derived category. Forgetting weights preserves it. Perfectness of M gives

    Hom_D(A)(M,P) = colim_j Hom_D(A)(M,Y_j).

This equality can be checked first for shifts of A, then for finite triangles and retracts. It uses the algebraic derived category, not an unsupported general assertion about arbitrary triangulated categories and filtered homotopy colimits.

The section M to Q therefore factors through one Y_j after identifying P with Q. Composing that factorization with Y_j to P to Q to M exhibits M as an underlying derived retract of a finite equivariant cell module Y.

Let B = End_D(A)(Y). It is finite-dimensional over k, since Y is a finite cell A-module and A is weakly proper. It is integer-weight graded. For a finite cell source, the ordinary derived Hom complex can be computed by a finite semifree representative; maps are determined by finitely many generator images and consequently form a rational weight representation. Cohomology retains the weight grading.

## 5. Degree-zero primitive idempotents over an arbitrary field

The needed finite-dimensional graded-algebra statement holds over every field:

    A finite-dimensional Z-graded algebra B has a complete family
    of pairwise orthogonal primitive idempotents in B_0.

Choose a complete family of primitive idempotents in the finite-dimensional algebra B_0. It suffices to prove that each remains primitive in B. Its corner is finite-dimensional and Z-graded, with local degree-zero part, so consider such a corner C and put J_0 = rad(C_0).

If x belongs to C_n and y to C_(-n), with n nonzero, then xy cannot be a unit in C_0. Otherwise x would have a right inverse in the finite-dimensional algebra C and hence would be invertible. All positive powers of that homogeneous element would be nonzero, contradicting finite weight support. Since C_0 is local, C_n C_(-n) is contained in J_0.

It follows that

    J' = J_0 direct_sum (direct_sum_(n != 0) C_n)

is a two-sided ideal, and C/J' = C_0/J_0 is a division algebra. The ideal J' is nilpotent. If J_0^s = 0 and C has N nonzero weight components, examine a product of sN homogeneous elements of J'. If no initial subproduct is zero, all partial weight sums lie in the finite support of C. Some sum occurs at least s+1 times. The intervening s nonempty blocks have weight zero and belong to J_0; their product is zero. Thus every such product is zero and (J')^(sN) = 0.

Therefore C is local, and its identity idempotent is primitive in B. This proves the statement for the chosen complete family in B_0. Algebraic closedness, connectedness of rational-point groups, and a lifting of projective representations are not needed.

For Y from Section 4, weight-zero derived endomorphisms are precisely endomorphisms in the equivariant derived category: its finite cell Hom complex is weight graded, and taking weight zero is exact. Thus the complete degree-zero primitive idempotents of B split equivariantly. The equivariant derived category admits coproducts and splits idempotents; their images are equivariantly perfect by construction.

After forgetting weights, these images give an indecomposable decomposition of Y in D(A), because the idempotents are primitive in the whole ordinary B. The full subcategory per A is Hom-finite and has split idempotents, hence is Krull–Schmidt. Every underlying retract M is isomorphic to a direct sum of the appropriate members of this equivariant decomposition. It therefore has an equivariantly perfect lift. This finishes the proof of the general theorem.

## 6. Relation to the initially proposed Seidel argument

The original argument through Seidel also passes in its complex-field rigid-simple scope. In arXiv:1202.1955v3, `source/homologysphere3.tex:1259–1266`, the weak-action lemma assumes weak properness, perfectness, H^1 End = 0, and H^0 End = C, without a bounded-below hypothesis. The family/forgetful adjunction at lines 889–895 converts its action family to the derived section used above; evaluation is identity by the weak-action definition at lines 1134–1138. The boundedness assumption appears in the later strictification corollary at lines 1439–1446, not in that weak-action lemma.

Those source passages were read directly. The direct evaluation-triangle proof in Sections 2–3 supersedes their use as a load-bearing input. In particular it establishes the stronger all-field, not-necessarily-simple statement independently.

## 7. A compatible dg model for the positive graded stable orbit

Let E now satisfy the earlier positive orbit theorem: finite-dimensional nonnegative graded Frobenius, E_0 = k, E_1 = 0, homogeneous one-dimensional socle, and zero differential. Let D enhance grstab E and let F = Omega(1).

A concrete compatible enhancement is the dg quotient of bounded complexes of finite graded E-modules by graded acyclic complexes and bounded graded-projective complexes. Its homotopy category is

    D^b(grmod E) / K^b(grproj E) = grstab E.

The Frobenius property identifies the stable syzygy with the inverse triangulated suspension. Thus F has the dg lift consisting of internal shift (1) followed by complex suspension [-1].

Totalization of bounded complexes gives the functor to the dg singular quotient of E. Graded acyclic complexes totalize to acyclic dg modules, and bounded graded-projective complexes totalize to perfect E-modules. Hence it descends through the dg quotients. The internal shift (1) totalizes to dg suspension [1] with the natural sign correction (-1)^p on complex column p. Combining it with the complex shift [-1] gives a coherent natural identification of the totalization of F with totalization itself. Iterating this identification supplies the group coherence for all integer powers.

The resulting enhanced orbit functor is therefore available; it is not being inferred merely from an abstract additive equivalence. This construction can equally be phrased using quasi-functors and the universal property of the dg quotient.

Form the dg endomorphism algebra Gamma of k in the dg orbit D/F, with orbit index as weight grading. Its underlying complex is the direct sum of the complexes Hom_D(k,F^n k), with convolution composition. The positive orbit theorem, applied also to all stable suspensions, identifies all its shifted cohomology groups with Hom_(S(E))(k,k[i]). In particular Gamma is weakly proper: each such space is a finite sum of finite-dimensional graded stable Hom spaces, by the proved support bounds.

The compatible dg functor identifies Gamma with the derived endomorphism algebra of k in S(E) up to quasi-isomorphism. The finite underlying model proof below gives thick(k) = S(E), so derived Morita equivalence yields

    per Gamma = Kar(S(E)).

Here Kar denotes idempotent completion. For a general graded Frobenius algebra no idempotent-completeness assertion about S(E) is needed: the final object and its finite graded representative both lie in S(E), and the fully faithful embedding in Kar(S(E)) reflects their isomorphism. Only the triangulated hull generated by the orbit of k is involved; no assertion that the ordinary orbit category is already the entire target is used. This Karoubi clarification was inserted in the regression below.

## 8. Keeping weights recovers the graded stable category

The weight-graded perfect Gamma category is generated by the character shifts of Gamma. Under the enhanced Yoneda construction, these correspond, up to the chosen harmless indexing sign, to F^n k in grstab E. On these generators the weight-preserving dg Hom complexes are exactly the original Hom_D(F^a k,F^b k), so the functor is quasi-fully faithful and extends over finite triangles and retracts.

These objects generate all of grstab E. Every finite graded module has a graded composition series with factors k(n), and

    k(n) = Sigma^n F^n k

in the stable category. Thus the character shifts, together with triangulated suspensions, generate every object. This gives the required equivalence between graded perfect Gamma modules and grstab E. Forgetting weights corresponds to the positive graded orbit functor into S(E).

If T is any rigid object of S(E), its corresponding perfect Gamma-module has Hom(M,M[1]) = 0. The general theorem gives an equivariantly perfect lift, which under the graded equivalence comes from an object of grstab E. Such an object has a finite graded E-module representative with zero differential. Its image in S(E) is T.

Consequently **every rigid object of S(E) has a finite graded zero-differential representative**, over every field, under these positive graded Frobenius hypotheses. A brick assumption is unnecessary. No density assertion for arbitrary nonrigid objects follows. The separate finite-underlying-dg-model theorem is valid but not required for this orbit argument.

No computations or data files were produced. These are agent proofs and do not by themselves resolve the full fixed-pool conjecture or certify publication novelty.

## 9. Semisimple degree-zero extension

Addendum date: 2026-09-11T19:05:16+09:00.

**Verdict: PASS.** Replace the connected hypotheses by

    E is finite-dimensional nonnegative graded, d_E = 0,
    E_0 = S = k^r, E_1 = 0, and DE = E[L], L >= 2,

where the last is a graded bimodule isomorphism, or the strictly graded-symmetric dg bimodule isomorphism with its usual signs. The same conclusion holds: every rigid object of S(E) is isomorphic there to a finite graded zero-differential E-module, over the original field. The proof only needs the graded Frobenius property with the indicated uniform top degree, not its symmetry; the displayed symmetric hypotheses are sufficient.

### 9.1 Support and the orbit formula

Write 1 = e_1 + ... + e_r for the degree-zero primitive idempotents. Every minimal graded projective cover is a sum of shifted e_i E. Its kernel is contained in the cover times rad E = E_(>0), whose first possible degree is two. Consequently

    min(Omega X) >= min X + 2.

The Frobenius isomorphism gives E_L = DS and E_(L-1) = D(E_1) = 0. Each indecomposable graded projective-injective has a simple socle in degree L above its generator and no component one degree below that socle. In an injective envelope of a projective-free X, essentiality puts every such socle inside X. Quotienting therefore gives

    max(Omega^(-1) X) <= max X - 2.

The injective/projective cancellation arguments are unchanged, so these inequalities iterate on projective-free modules. The translates F^n = Omega^n(n) have the same finite Hom support and free nonzero indecomposable orbits as in the connected case.

For the total-resolution argument, replace graded free summands by shifted e_i E. Their generators satisfy the same lower-degree bound, so local finiteness of the Hom diagonal is unchanged. The p = 0 transition still kills exactly all maps through graded projectives, since covers have the same lifting property and projectives remain injective. The cofinal localization proof uses only perfect generation by the finitely many e_i E. Hence the orbit formula, including all shifted Homs and its enhanced realization, extends verbatim with those replacements.

### 9.2 Finite models and the generator

The finite underlying model argument in the appendix of [2026-09-11-191132-rigid-perfect-gradability-and-positive-singularities.md](2026-09-11-191132-rigid-perfect-gradability-and-positive-singularities.md) extends to E_0 = k^r. At both endpoint truncations choose S-linear complements to the cycles, which exist because S is semisimple. For each cokernel or kernel in its finite induction choose bases separately in the e_i components; a degree-n generator in the i-th component now adds a shifted e_i E, with its prescribed cycle and image also in that component. The independence argument is componentwise over k. E_1 = 0 still ensures that these cells add no underlying vectors in degree n+1. Every intermediate object is finite-dimensional, and the final quotient is a finite model supported in [a,b+1].

A finite underlying dg E-module Q has a finite filtration by the dg E-submodules Q^(>=j). Positivity of E and the degree-one differential preserve these subspaces. The consecutive quotients are concentrated in one degree, have zero differential, and have trivial E_(>0)-action. They are finite sums of shifts of the simple S-modules. Therefore

    pvd E = thick(S), where S = direct_sum_i S_i = E/E_(>0).

This is an elementary generation proof, independent of any local-only formulation of positive Koszul duality. It also supplies the connected generation step used in Section 7. It does not identify all morphisms with a localization of finite dg modules, which is not required.

### 9.3 Morita equivalences with the sum of simples

In the compatible dg orbit take Gamma = End(S), with its orbit weight grading. All its cohomology groups are finite-dimensional by the extended orbit formula. Its triangulated Morita category is Kar(S(E)). Retaining the weights instead gives grstab E: the weight shifts correspond to F^n S, their direct summands include F^n S_i, and their suspensions generate all S_i(n), hence all finite graded modules by composition series. The graded stable category already has split idempotents.

Apply the all-field equivariant-perfect theorem to the perfect Gamma object of any rigid X in S(E). The graded lift corresponds to a finite graded E-module. The resulting isomorphism in Kar(S(E)) is an isomorphism in S(E), since both objects already belong to its fully faithful image. This proves the stated semisimple-base extension.

For reference, the previously used multiple-idempotent source scope is also explicit: Han--Liu--Wang arXiv:1810.05969v1, `source/arxiv-source.tex:149`, takes the base K = k^t; its smoothness theorem at 1426--1438 and the cobar comparison at 1316--1348 have that scope. Fushimi arXiv:2409.08842v2, `source/main.tex:856--860,904--929`, applies to locally finite positive dg algebras with H^1 = 0, without connectedness. These source passages are consistent with the extension, but the elementary generator proof above removes them as necessary inputs for this particular lifting argument.

## 10. Bounded obstruction to the suggested Cartan-degree count argument

The proposed extra conclusion is not yet justified. Gradability does not give an inherited weight grading that is nonnegative or whose degree-zero algebra is semisimple.

For a direct sum of graded representatives M_i, independently replace M_i by F^(a_i) M_i. This leaves every singular image unchanged. A component of an orbit morphism from M_i to M_j of weight n is then assigned weight

    n' = n + a_i - a_j

with the convention Hom(M_i,F^n M_j). Thus any nonzero cross component can be moved to negative weight, or to weight zero, merely by changing these representatives. For nonisomorphic summands a newly weight-zero cross component is a radical morphism. Consequently neither positivity nor degree-zero semisimplicity follows formally from the existence of graded representatives. Producing one suitably normalized positive grading, or controlling all weights of the new Koszul dual by another theorem, is a separate requirement. This observation does not prove that such a normalization is impossible.

An additional distinction is necessary: the Koszul dual of a general nonpositive dg endomorphism algebra is an A-infinity or dg algebra up to equivalence. Rigid-object gradability by itself does not produce a formal finite ordinary graded algebra with zero differential, nor establish a uniform Frobenius weight. No Cartan determinant degree calculation can yet be applied to the proposed E_M using only the present theorem.

## 11. Integration regression of the root draft

Regression date: 2026-09-11T19:05:16+09:00.

Read [2026-09-11-191132-rigid-perfect-gradability-and-positive-singularities.md](2026-09-11-191132-rigid-perfect-gradability-and-positive-singularities.md) in full. **Verdict: PASS.** Its evaluation triangle, finite generation argument, finite-cell factorization, all-field homogeneous-idempotent proof, dg orbit enhancement and finite-model-to-generator argument preserve the audited statements and hypotheses. The distinction between cohomological and weight grading and the right-module convention are maintained.

The draft correctly uses per Gamma equivalent to Kar(S(E)) in the general Frobenius case. The original Section 7 of this audit displayed the uncompleted equivalence unnecessarily; it is now replaced by the Karoubi formulation, with the fully faithful isomorphism-reflection explanation. This correction affects no gradability conclusion. The graded-symmetric cluster application may separately use its known Krull--Schmidt property.

The semisimple-base extension above is ready for integration. If integrated into the general theorem, the induced-brick count application must still retain its separate connected assumption E_0 = k: its single Hilbert-polynomial unit argument has not been replaced here by a matrix-valued argument for k^r. The broader gradability theorem alone does not extend that connected count corollary.

No canonical files, Git state, computations or data files were changed.
