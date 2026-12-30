# Independent audit of the graded cluster-linearization theorem

Date: 2026-09-11T18:10:03+09:00
Agent: /root (canonical recording of /root/last_layer_audit)

The independent auditor checked the original positive-grading proof and
its additional finite approximation argument, then reviewed the integrated
[final proof](2026-09-11-181003-graded-cluster-bricks-and-linearization.md). The original audit was frozen at
2026-09-11T18:04:34+09:00; the repaired integration review passed at
2026-09-11T18:07:56+09:00. Part B preserves the separately checked
linearization argument, originally frozen at 17:52:43 the same day.
The constructing agent alone records this material in canonical state.

Claims O, I and U in the audit refer respectively to sections 1, 2 and 3
of the final proof. The original draft descriptions are audit provenance;
the exact current statement is in that final proof. Evidence remains
proved/agent, not owner-checked. This is not a conjecture resolution.

## A. Orbit, invariance, Hilbert-unit and application audit

**Verdict: PASS for Claims O, I, U and the stated combinations.** The positive-grading argument is independent of Brightbill's nonpositive-grading theorem. No essential surjectivity or classification of all cluster-tilting objects follows. The result excludes the twisted-cocycle count mechanism for induced cluster-tilting bricks represented by finite graded modules, under the stated hypotheses; it does not resolve the full constant-summand conjecture.

### A. 1. Conventions and scope

Let A be finite-dimensional, nonnegatively graded and Frobenius, with A_0 = k, A_1 = 0 and homogeneous socle A_L = k, L >= 2. All modules in the orbit argument are finite graded right modules. Write N(s)^i = N^(i+s). Regard them as dg modules with zero differential. For right dg modules this grading shift agrees with dg suspension on zero-differential objects, without an additional twist of the right action.

Let grstab A be the stable category of finite graded modules. Its suspension is Omega^(-1), and put F = Omega(1). The natural functor from grstab A to S(A) = pvd A / per A kills graded projectives. The syzygy short exact sequences give its natural identification of F with the identity. The orbit functor is therefore well-defined. This is a functor from the additive orbit category; no triangulated structure or essential-surjectivity assertion for that orbit category is needed.

### A. 2. Support bounds and free orbits

In a minimal graded projective cover P to X, the kernel lies in P rad A. Its generators have degrees at least min X, while rad A has degrees at least two. Thus

    min(Omega X) >= min X + 2.

For a projective-free module X, its graded injective envelope is a sum of graded shifts of A. Every socle component of that envelope lies inside X, by essentiality. The Frobenius pairing and A_1 = 0 imply A_(L-1) = 0. Thus every component of each shifted injective other than its socle is at least two degrees below its socle. Quotienting the envelope by X gives

    max(Omega^(-1) X) <= max X - 2.

Minimal syzygies and cosyzygies of a projective-free module remain projective-free: a projective summand of a syzygy would split inside its cover using injectivity and contradict minimality; a projective summand of a cosyzygy would lift into its injective envelope and contradict essentiality. The bounds can therefore be iterated. They give

    min(F^r X) >= min X + r,
    max(F^(-r) X) <= max X - r.

Consequently Hom_grstab(M,F^n N) vanishes for all sufficiently large positive or negative n. This proves the finite-support assertion. It also proves freeness of the F-orbit of every nonprojective graded indecomposable: a nonzero period would give nonzero maps to arbitrarily far translates, contradicting the support bounds. Projective summands can be removed throughout stable statements.

### A. 3. Cofinal localization on the target

Put N_r = Omega^r N(r), r >= 0. The exact sequences

    0 -> Omega^(r+1) N -> P_r -> Omega^r N -> 0

give connecting maps N_r to N_(r+1) with perfect cones. For a fixed perfect P and integer j, Hom_D(A)(P,N_r[j]) vanishes for large r. For shifts of A this is immediate from the increasing lower support; it then follows for finite extensions and direct summands, hence every perfect object.

The resulting map

    colim_r Hom_D(A)(M,N_r) -> Hom_S(A)(M,N)

is an isomorphism. A roof M <- X -> N whose left arrow has perfect cone P extends to M after passing to sufficiently late N_r, because the obstruction lies in Hom_D(A)(P[-1],N_r). Conversely, if a map M to N_r vanishes in the Verdier quotient, the denominator criterion provides an arrow X to M with perfect cone such that the composite is zero. The corresponding triangle factors the map through that perfect cone. Its composite with a sufficiently late target map then vanishes. This proves injectivity without an assumption that a particular preselected family of denominators is already known to be cofinal.

All these roofs and cones remain in pvd A: A itself is finite-dimensional, so perfect objects belong to pvd A.

### A. 4. Total resolution and the diagonal Hom decomposition

Take a minimal graded resolution P^(-p) of M, p >= 0. Since A_0 = k, the projectives are graded free. Induction with the support estimate shows that the free generators of P^(-p) have degrees at least min M + 2p. In the direct-sum total dg module

    P_tot = direct_sum_(p >= 0) P^(-p)(p),

their total degrees are at least min M + p. The differential takes the p-th resolution stage into earlier stages and has total degree one, so this is a semifree dg resolution.

Totalization is quasi-isomorphic to M. For each fixed internal degree, the original resolution has only finitely many nonzero stages, by the preceding bound, and is exact away from its augmentation. Totalization is the direct sum of these exact complexes with degree translations. In each total degree only finitely many summands occur, so there is no completion or convergence ambiguity.

For a finite zero-differential graded module Z, decomposing the Hom complex by internal degree gives

    Hom_D(A)(M,Z[r])
      = direct_sum_(p >= 0) Ext_gr-A^p(M,Z(r-p)).

Indeed a degree-l map from P^(-p)(p) to Z[r] has internal shift r+l-p. The Hom differential raises p and l together, preserving this internal shift. Taking total degree zero gives precisely the displayed diagonal. The decomposition is locally finite in each total Hom degree: the lower degrees of the free generators tend to infinity while Z has bounded support. Thus products, direct sums and cohomology are not being interchanged without justification.

### A. 5. Tate shifting and the p = 0 transition

Apply the formula with Z = Omega^r N. For p > 0 the graded Frobenius category identifies ordinary Ext with Tate Ext, and dimension shifting gives

    Ext_gr-A^p(M,Omega^r N(r-p))
      = TateExt_gr-A^(p-r)(M,N(r-p)).

The target connecting map sends the term indexed by (r,p) to (r+1,p+1). Its internal grading shift r-p is unchanged, and hence q = p-r is unchanged.

For p = 0, the connecting map has kernel exactly the maps factoring through graded projectives. The long exact sequence identifies its kernel with the maps factoring through the chosen cover P_r. Conversely, any map through an arbitrary graded projective lifts through that cover by projectivity. The same long exact sequence shows surjectivity onto Ext^1 because P_r is also injective. For p > 0, both adjacent positive Ext groups against P_r vanish, so the connecting map is an isomorphism.

Every integer q eventually occurs with p > 0. Taking the colimit therefore yields

    direct_sum_(q in Z) TateExt_gr-A^q(M,N(-q))
      = direct_sum_(n in Z) Hom_grstab-A(M,Omega^n N(n)),

where n = -q. Filtered colimits commute with these vector-space direct sums; the final sum is finite by the support argument. The maps are induced by the connecting isomorphisms identifying F with the identity in S(A), so this is the natural orbit map, compatible with composition. This proves Claim O in its precise positive-grading scope.

### A. 6. Isomorphism reflection and finite group invariance

For a nonprojective graded indecomposable M, End_grstab(M) is local: it is the quotient of the finite local graded endomorphism algebra by the proper ideal of maps factoring through projectives.

Suppose M and another graded indecomposable Y become isomorphic in the orbit category. Decompose an isomorphism and its inverse into their finitely many orbit components. Their composite has degree-zero component identity_M, expressed as a finite sum of maps factoring through individual F^n Y. In a local ring a finite sum of nonunits cannot be a unit. Thus one such composite is invertible. It splits M off F^n Y, and the latter also has local endomorphism ring, forcing an isomorphism in grstab. Freeness of the F-orbit makes n unique.

Let now finite G act by graded k-algebra automorphisms. Twisting commutes with syzygy and grading shift in the stable category. If every gM is isomorphic to M in S(A), Claim O and the preceding argument give a unique integer shift for each g. Applying two twists adds their shifts, so this defines a homomorphism G to Z, which is zero. Hence every gM is stably isomorphic to M with no F-shift. Both modules are projective-free, so graded Krull–Schmidt cancellation upgrades the stable isomorphism to an actual graded-module isomorphism.

This establishes Claim I over every field, with no assumption that |G| is invertible. The nonmodular assumption enters only later, in correcting the radical layers of the linearization defect.

### A. 7. Claim U: lifting a finite cluster-tilting approximation tower

Suppose a finite projective-free graded indecomposable M has image a d-cluster-tilting brick in S(A), d >= 2. The natural functor grstab A to S(A) is triangulated: a short exact sequence of graded modules gives a dg-derived triangle, and an injective-envelope sequence identifies the stable suspension Omega^(-1) with the dg suspension after projectives are killed.

Start with X_0 = k. Claim O decomposes Hom_S(A)(M,X_i) into a finite sum of graded stable Hom spaces from F^n M to X_i, after reindexing. A basis of all these spaces gives a single genuine graded stable map

    E_i -> X_i,

where E_i is a finite sum of F-translates of M. Its image is a right add(M)-approximation. Complete it in the graded stable category to

    X_(i+1) -> E_i -> X_i -> Omega^(-1) X_(i+1).

All objects can be represented by finite graded modules. After applying the triangle functor, the approximation property gives Hom(M,X_(i+1)[1]) = 0. For 2 <= j < d, rigidity of E_i gives

    Hom(M,X_(i+1)[j]) = Hom(M,X_i[j-1]).

Thus after d-1 steps the image of X_(d-1) belongs to add(M). This uses a finite approximation tower, not merely thick generation.

Let Y be a nonprojective graded indecomposable summand of X_(d-1). Its image splits off a finite sum of copies of M. Taking the degree-zero orbit component of a split inclusion followed by its retraction expresses identity_Y as a finite sum of factorizations through individual F^n M. Locality makes one composite invertible. Since F^n M is indecomposable, Y is isomorphic to F^n M in grstab. Claim O also ensures a nonprojective Y cannot have zero image. No general assertion about lifting arbitrary idempotents from an orbit category is needed.

The graded composition-series calculation gives

    K0(grstab A) = Z[t,t^(-1)] / (h_A(t)).

Here t denotes an upward shift of internal degree, so [N(s)] = t^(-s)[N]. Exact syzygy sequences give [Omega N] = -[N], hence [F^n M] = (-t^(-1))^n[M]. Every E_i and the final X_(d-1) therefore has class an integral Laurent multiple of [M]. Taking classes in the finite triangle tower gives

    1 = q(t) h_M(t) modulo h_A(t).

This proves Claim U. If a prime divided all coefficients of h_M, reduction modulo that prime would make h_A a Laurent unit, contradicting its constant and leading coefficients one in distinct degrees. Thus M has relatively prime graded dimensions.

### A. 8. Linearization and the two applications

For the general CT-brick application, End_grstab(M) injects as the zero orbit component into End_S(A)(M) = k. It contains the scalar identities and hence is k. Its kernel inside End_gr-A(M) is exactly the radical, so the actual graded endomorphism algebra has residue field k, over any base field. Claims I and U, followed by the separately audited determinant/Bézout and radical-averaging argument, therefore give an honest graded G-linearization whenever the finite grading-preserving action has invertible order and leaves M invariant in S(A).

The draft's algebraically closed formulation is consequently valid. The linearization part itself also works over any field with the literal brick hypothesis End_S(A)(M) = k. Over a nonsplitting field one must not replace that hypothesis by an unspecified division endomorphism algebra.

For a homogeneous endotrivial module over a connected even graded symmetric Hopf algebra E, removing projective summands leaves a unique nonprojective graded indecomposable. Its stable endomorphism ring is k because tensoring with its inverse identifies it with the stable endomorphism ring of k. The endotrivial identities remain valid with graded-free complements after this removal, by graded Krull–Schmidt cancellation. Thus the earlier Hilbert identity alone already supplies primitivity; Claims I and the determinant theorem give the same honest linearization.

For the cluster-tilting assertion in that application, tensoring by the module and its inverse is an autoequivalence of the entire dg singular category. As in the audited proof of HI159, a projective tensor an arbitrary pvd dg module is perfect: the Hopf antipode untwists the regular-module tensor product, and finite total cohomology over the field reduces it to a finite sum of free shifts. Thus the module is a cluster-tilting brick because k is one, not merely because its graded stable endomorphism algebra is k.

For algebraically closed k, a trace-preserving nonmodular graded action on a strictly graded-symmetric A as in the draft makes A smash kG strictly graded-symmetric with the same socle shift. Here symmetry means the dg bimodule isomorphism DA = A[L]; if odd degrees occur, the symmetrizing trace obeys the corresponding graded signs. Concentration in even degrees is unnecessary for this general CT-brick application. A full basic degree-zero corner has semisimple base k^r and no degree-one part. The smooth CY cobar and positive Koszul-duality hypotheses are exactly those already checked in HI159, with socle degree L replacing eight. For L >= 3 this yields the stated generalized cluster realization. Descended induction/restriction and averaging then apply the HI159 count theorem. An actual graded linearization makes its scalar cocycle trivial, so the number of distinct induced summand types is the number of ordinary irreducible G-representations. This general realization and induction argument requires no Hopf structure.

The algebra in this formulation is still viewed as a dg algebra with zero differential. The phrase "strictly symmetric dg algebra" must not silently admit a nonzero differential: the present graded stable category, its zero-differential module inclusion, and the resolution proof were established for an ordinary graded Frobenius algebra. No corresponding generalization to nonzero differential is proved here.

If induction of a downstairs CT brick is cluster-tilting, invariance in S(A) follows from its rigidity by the same biadjunction and maximal-orthogonality argument. Therefore the combination excludes the twisted-cocycle mechanism for every induced CT brick having the required finite graded-module representative. It does not show that all CT bricks have such representatives, that all upstairs CT objects are induced, or that arbitrary categorical actions are realized by the stated algebra actions.

### A. 9. Exact literature comparison

Brightbill, arXiv:1811.08992v2, `source/The_Dg_Stable_Category_of_a_Negatively_Graded_Self-Injective_Algebra_v8.tex:253`, explicitly assumes nonpositive grading in the section introducing the orbit formula. Its fully faithful orbit theorem is at lines 408–410 and its final proof at 610–615. These locators were read directly. That source does not establish Claim O's nonnegative-grading statement. The latter is supported here by the independent support, totalization, and cofinality proof, with A_1 = 0 essential to its estimates.

The current canonical HI159 was checked for the precise induction/cocycle hypotheses. The applications above use those hypotheses and preserve their scope. No new source-discovery or publication-novelty claim is made.

No computations or data files were produced. This audit leaves the full fixed-pool conjecture unresolved.

### A. 10. Final-body integration regression and checked repairs

Regression date: 2026-09-11T18:07:56+09:00

Compared `../graded-cluster-linearization-final-body.md` against this full audit and the separate determinant/linearization audit. The integrated formulas, arbitrary-field core, literal endomorphism-field hypothesis, zero-differential premise, graded shift convention, finite approximation argument and stated unresolved scope match the audited proofs.

The first regression found two precise integration errors:

1. The opening count corollary wrote induction as B tensor_A M despite declaring right modules throughout. Its corrected form is I(M) = M tensor_A B.
2. The count/realization corollary did not explicitly carry forward invertibility of |G|. The earlier conditional linearization statement did not by itself impose that hypothesis on the later corollary. The degree-zero semisimplicity, averaging and Maschke steps require it.

A direct reread of the corrected opening and Section 5 confirms both repairs: the opening now defines right-module induction as M tensor_A B and explicitly assumes |G| invertible in k; Section 5 explicitly invokes the nonmodular hypotheses. No new mathematical mismatch was found.

**Repaired regression verdict: PASS.** The two repairs are complete, and no canonical files or Git state were edited in this regression. The adjacent literature-scope prose is not being upgraded to an independent novelty audit.


## B. General determinant and radical-correction audit

**Verdict: PASS.** Both the Hilbert-series argument and the proposed linearization conclusion are valid with the stated actual graded-module invariance, algebraically closed field, and invertibility of the group order. The proof below resolves the scalar-determinant and nonabelian-extension steps explicitly. This is a general linearization result, not a resolution of the active cluster-summand conjecture.

### B. Exact statement and a useful stronger formulation

Let k be algebraically closed. Let A be a finite-dimensional nonnegatively graded algebra with A_0 = k, highest nonzero degree L > 0, and dim_k A_L = 1. The stated connected local Frobenius hypotheses imply these conditions; the Frobenius property is not otherwise needed below.

Let M be a nonzero finite-dimensional indecomposable graded A-module, and suppose

    h_M(t) h_M(t^(-1)) = 1 + h_A(t) p(t)

in Z[t,t^(-1)], where p is an integral Laurent polynomial. Let a finite group G act by grading-preserving k-algebra automorphisms of A, with |G| invertible in k. If every twist of M is isomorphic to M as an actual graded A-module, then M has a genuine grading-preserving G-linearization.

More generally, the linearization proof only requires:

1. E = End_gr-A(M) is finite-dimensional and local, with E/rad E = k;
2. gcd_j dim_k M_j = 1;
3. the specified actual graded-module invariance and nonmodular action.

This formulation works over any field when the residue-algebra condition is imposed explicitly. Algebraic closedness in the first formulation guarantees that condition. Indecomposability is meant in the category of graded modules with degree-zero morphisms.

### B. 1. The Hilbert coefficients are relatively prime

Suppose a prime ell divided every coefficient of h_M. Reduction of the displayed identity modulo ell would give

    0 = 1 + h_A(t) p(t)

in F_ell[t,t^(-1)]. Thus h_A would be a unit in that Laurent polynomial ring. Its units are precisely nonzero monomials. But the coefficients of t^0 and t^L in h_A are both one, and L > 0, so both survive reduction and h_A is not a monomial. This is a contradiction.

Therefore gcd_j dim_k M_j = 1. The argument permits negative exponents and arbitrary integer coefficients in p; positivity of p is unnecessary. The prime ell is an auxiliary integer prime and need not equal the characteristic of k.

### B. 2. Endomorphisms, semilinear lifts, and the scalar defect

Because M is finite-dimensional and graded indecomposable, graded Fitting decomposition makes E local. Its radical R is nilpotent, and its residue division algebra is k because k is algebraically closed. Scalar multiplication identifies k with that residue algebra.

Use left-module notation. Actual graded invariance supplies degree-preserving k-linear bijections u_g:M to M such that

    u_g(a m) = g(a) u_g(m).

Choose u_1 = identity. Conjugation by u_g preserves E and R, since it preserves A-linearity of endomorphisms, grading, and multiplication. The defect

    c(g,h) = u_g u_h u_(gh)^(-1)

belongs to E^times. Write alpha(g,h) for its image in (E/R)^times = k^times. Conjugation by every u_g acts trivially on this scalar quotient. Associativity therefore makes alpha a normalized multiplicative two-cocycle for the trivial G-action on k^times.

### B. 3. Determinants remove the scalar obstruction

Set m_j = dim_k M_j and d_j(g) = det_k(u_g restricted to M_j), using determinant one for a zero-dimensional piece. Since c(g,h) differs from alpha(g,h) times the identity by an element of R, and every element of R is nilpotent, its restriction to M_j has determinant alpha(g,h)^(m_j). Hence

    d_j(g) d_j(h) d_j(gh)^(-1) = alpha(g,h)^(m_j).

This calculation uses determinants of the actual degree-preserving vector-space maps. No assertion about determinants in a stable or singular quotient is involved.

Choose integers z_j with finite support satisfying sum_j z_j m_j = 1, and put

    b(g) = product_j d_j(g)^(z_j).

Negative exponents are harmless because the determinants are nonzero. The preceding identities give

    b(g) b(h) b(gh)^(-1) = alpha(g,h).

Replacing u_g by b(g)^(-1) u_g removes the scalar defect. The new maps still have the required grading and semilinearity, still have u_1 = identity, and all defects now lie in 1 + R.

### B. 4. Explicit successive correction of the unipotent defects

Assume at a stage r >= 1 that every defect lies in 1 + R^r. Put

    V_r = R^r / R^(r+1).

Conjugation by u_g defines a k-linear G-action on V_r. Indeed the failure of the conjugations to compose is inner conjugation by c(g,h), and inner conjugation by any element of 1 + R acts trivially on V_r: its commutators with R^r lie in R^(r+1). Thus this is an honest action even though the u_g do not yet compose honestly.

Let a(g,h) be the class of c(g,h) minus identity in V_r. In this quotient, multiplication of elements of 1 + R^r becomes addition because R^(2r) is contained in R^(r+1). Associativity gives

    a(g,h) + a(gh,l) = g a(h,l) + a(g,hl).

The additive cocycle can be removed without invoking an abstract nonabelian splitting theorem. Define

    v(g) = |G|^(-1) sum_(l in G) a(g,l).

Summing the cocycle identity over l and using that l to hl permutes G gives

    a(g,h) = v(g) + g v(h) - v(gh).

Choose lifts v_tilde(g) in R^r, taking v_tilde(1) = 0, and replace

    u_g by (1 - v_tilde(g)) u_g.

These corrections are units because R is nilpotent. Their new defect modulo R^(r+1) is

    a(g,h) - v(g) - g v(h) + v(gh) = 0.

Thus the new defects lie in 1 + R^(r+1). Repeating the process terminates when R^N = 0. The final maps satisfy u_g u_h = u_gh exactly, and they give the claimed genuine graded G-linearization.

The argument works in every characteristic for which |G| is invertible. No exponential map, characteristic-zero unipotent-group theorem, or assertion that the initial conjugations act honestly on all of E is used.

### B. 5. Exact scope guards

The invariance hypothesis concerns isomorphisms in the category of graded A-modules, not isomorphisms only in the dg singular category. Singular invariance alone supplies neither invertible graded linear maps on the individual M_j nor the finite local endomorphism algebra used in the correction procedure. The present proof does not bridge that gap.

The group action must be by k-algebra automorphisms and preserve the grading. A field-semilinear action would change the scalar cocycle and determinant formulas. A modular group action is also outside the theorem: the radical-layer averaging step then fails in general.

For a homogeneous endotrivial Hopf module, an actual decomposition DM tensor M = k plus a finite direct sum of graded shifts of A yields exactly the required integral Hilbert identity. If such a module is graded indecomposable and actually invariant, the theorem applies. No claim is made that every cluster-tilting brick in the associated dg singular category has such a representative.

No external theorem beyond the elementary finite-dimensional-algebra facts proved or explained above is load-bearing. No computations or data files were produced, and no publication-novelty claim is made.
