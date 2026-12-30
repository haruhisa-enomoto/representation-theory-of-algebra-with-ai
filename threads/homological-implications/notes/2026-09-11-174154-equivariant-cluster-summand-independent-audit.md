# Independent audit of the equivariant cluster-summand construction

Date: 2026-09-11T17:41:54+09:00
Audit performed: 2026-09-11T17:39:50+09:00
Agent: /root/last_layer_audit

Audited proof: [2026-09-11-174154-equivariant-cluster-summand-counts.md](2026-09-11-174154-equivariant-cluster-summand-counts.md), Sections 1–6, including the final nonlinear-action and C3 additions. The independent audit was read-only; /root filed this report and the integrated proof.

**Verdict: PASS for all six sections after the checked Section 6 repair.** The earlier alternative assertion that B becomes silting in the opposite triangulated category was false and has been deleted. The Koszul-duality proof of the same projective-basis assertion is valid. A final delta-read confirmed that repair and the source and side clarifications requested for Section 3 are incorporated into the draft.

This is a proved/agent obstruction to a specified equivariant construction, together with further examples having equal summand counts. It neither resolves the constant-summand conjecture nor classifies all categorical actions or all cluster-tilting objects upstairs.

## 1. Cocycle, induction, and cyclic actions

The assumptions that C is Hom-finite and idempotent-complete, that the action is strict, and that the equivariant triangulation and exact induction/forgetful functors exist are sufficient. For an invariant cluster-tilting brick T, the chosen maps theta_g give the stated normalized scalar cocycle. Writing an equivariant structure on T tensor V as theta_g tensor rho_g yields exactly rho_g rho_h = alpha(g,h)^(-1) rho_gh. The inverse convention is correct.

The twisted group algebra is semisimple when |G| is invertible: averaging a linear projection by conjugation with rho_g works because the scalar cocycle cancels under conjugation. Averaging also splits each equivariant object off its induced underlying object. Both adjunctions therefore establish the two cluster-tilting orthogonality characterizations; rigidity follows from UI(T) being in add T, and Hom-finiteness supplies approximations. Thus the number of distinct indecomposable summand types is the number of simple twisted representations. Induction need not produce a basic object.

The clock-and-shift example gives a nondegenerate twist of C_l times C_l with one simple instead of l squared. It is correctly presented only as a representation-theoretic model, without a realized cluster-tilting obstruction class.

For a strict cyclic action, rescaling a generator's chosen isomorphism by an m-th root kills its m-fold scalar defect. The resulting coherent cyclic linearization pulls back to any group whose action factors through that cyclic image. This uses algebraic closedness. Also, rigidity of the induction of a cluster-tilting brick forces invariance: adjunction gives the required positive-degree vanishing from T to every gT, and maximal orthogonality puts the indecomposable gT in add T.

## 2. Graded Hopf algebra actions and the stronger exclusion

For the specified eight-dimensional E in characteristic two, the only square-zero lines in degree two are kx and ky, since (ax+by)^2 = ab(xy+yx) and xy+yx is nonzero. Every graded automorphism is diagonal or antidiagonal. An odd-order image has trivial permutation action on these two lines, so its diagonal entries are characters lambda and mu. The displayed actions on the three homogeneous basis vectors of M satisfy both module compatibility and the group law.

All these diagonal automorphisms preserve the primitive Hopf generators. The symmetrizing trace scales by (lambda mu)^2. Trace invariance forces lambda mu = 1 in characteristic two; hence the finite action image lies in a one-dimensional torus and is cyclic. The cyclic argument therefore applies to every invariant cluster-tilting brick, not only k and M. Combined with the preceding rigidity argument, all cluster-tilting objects obtained by inducing a downstairs cluster-tilting brick have the ordinary irreducible-representation count.

There is no inference that every upstairs cluster-tilting object is induced, nor that every categorical action is induced from this graded algebra.

## 3. Generalized cluster realization and tensor equivalence

For B = E smash kG, pairing opposite group components proves nondegeneracy of the displayed trace. Its symmetry follows from trace invariance and symmetry on E. Thus DB is B[8] as a graded bimodule. A full degree-zero basic idempotent gives F = eBe with F^0 = k^r and DF = F[8]. Restriction of the form is nondegenerate: the corner of the isomorphism B to DB identifies eBe with e(DB)e = D(eBe).

The required multiple-idempotent source scope is explicit in Han–Liu–Wang, arXiv:1810.05969v1, `source/arxiv-source.tex:149`, where the base is K = k^t. The cobar/bar-dual identification is at lines 1316–1348; smoothness is at 1426–1438; the CY result and strict-symmetry specialization are at 1650–1719. The finite augmentation ideal is nilpotent, so completeness holds. All positive degrees of F are even and at least two; reduced cobar generators therefore have degrees at most minus one, the resulting dg algebra is degreewise finite and connective, and H^0 is k^r. The lower-grading source convention translates DF = F[8] into the stated dimension-eight symmetry.

Fushimi, arXiv:2409.08842v2, `source/main.tex:856–860`, supplies pvd-finiteness from H^1(F) = 0. The Koszul duality at 904–929 and double duality at 1191–1201 then apply. These results interchange per and pvd. Combining the dualities with the symmetric bimodule duality, and graded Morita equivalence, gives the stated cluster/singular equivalence. Left/right conventions can be matched through the antipode of B, or by choosing the opposite cobar convention. F itself need not be a Hopf algebra.

Induction and restriction preserve both subcategories used in the singular quotient: B is finite free on either side over E, and restriction of a B-projective is E-projective. Their adjunctions and averaging splittings descend to the quotients. Le Meur, arXiv:1006.1082v3, `source/cyaction.tex:581–675`, provides these exact dg functor identities. The draft properly supplies its own all-degree cluster-tilting argument rather than importing the source's d = 2 application verbatim.

No global equivalence between a Verdier quotient of equivariant modules and an equivariant quotient is needed: the descended adjunction identifies the endomorphism algebra of I(T) with the crossed-product sum of Hom(T,gT), and averaging puts every relevant object into add I(T). Hom-finiteness and splitting idempotents follow from the generalized cluster realization. This proves the counting statement directly in S(B).

The trace-zero complement of the identity in End_k(M) is invariant under conjugation by G, and the identity has trace 3 = 1. Its restriction to E is the projective summand from the already certified tensor decomposition. An E-projective restriction makes a B-module projective by the averaging retraction from its induced restriction; the argument preserves grading. Consequently DM tensor M and M tensor DM each split as k plus a graded B-projective.

Tensoring a projective B-module with an arbitrary pvd dg module remains perfect. The Hopf antipode untwists B tensor X to a free B-module on the underlying k-complex of X. That complex has finite total cohomology, so over k it is quasi-isomorphic to a finite direct sum of shifts of k. This justifies the assertion on the whole dg singular category, without assuming bounded underlying vector spaces. The two tensor functors are inverse there. Thus T1 is the image of T0 under an autoequivalence and has exactly the same r distinct indecomposable summand types.

## 4. Grothendieck divisibility obstruction

For an invariant cluster-tilting brick T and twisted simple dimensions m_i, forgetting its equivariant indecomposable types gives m_i[T]. The cluster-tilting approximation construction expresses every object using finite extensions of add I(T) and its first d minus one shifts. Hence these summand classes generate the Grothendieck group; this conclusion does not rely on an unjustified passage from thick generation through arbitrary retracts.

The image under forgetting is contained in the subgroup generated by h[T], where h is the gcd of the m_i. A linearized object T0 whose class generates Z/N puts that generator in the image. Thus h[T] generates Z/N, proving both that [T] is a generator and gcd(h,N) = 1. In particular this alone does not exclude h = 3 when N = 8.

## 5. Nonlinear strict dg automorphisms

The displayed cobar generators have positive weights 1,1,3,3,5,5,7 when weight means negative cohomological degree. Every nonlinear term in a generator image has odd word length at least three. Its differential has word length at least four, because all nonzero generator differentials are quadratic. Therefore no such term affects the quadratic comparisons.

Write the linear images of a,b as pa+qb and ra+sb. Comparing the differential of c and e with the images of ab and ba forces pr = qs = 0. Invertibility then forces a diagonal or antidiagonal matrix. In the diagonal case, the independent word supports in the successive displayed differentials force linear factors lambda mu on c,e, lambda squared mu on u, lambda mu squared on v, and lambda squared mu squared on t. The antidiagonal case exchanges the corresponding pairs.

The kernel of the action on generators modulo decomposables acts faithfully on the finite span of words of weight at most seven: this space contains every generator. Subtracting the identity strictly increases word length. Its seventh power is zero, and in characteristic two the eighth power of the automorphism is therefore the identity. Every kernel element has 2-power order. An odd-order image consequently injects into its linear image.

If the linear class of t is fixed, lambda squared mu squared = 1, so lambda mu = 1. Odd order excludes the antidiagonal coset. The actual finite group of strict dg automorphisms is therefore cyclic, not merely its quotient on the two bottom generators. The induced category action factors through this cyclic group and has the same invariant-brick linearization consequence.

This argument requires the exact strict dg model and the top-linear-class condition. It proves neither that arbitrary categorical actions strictify nor that arbitrary actions preserve this top class.

## 6. C3 specialization and the one correction

For the stated C3 action the skew algebra has dimension 8 times 3 = 24. The three simple representations are one-dimensional, so T0 and T1 have total module dimensions three and nine. Restriction sends each old summand to k and each new summand to M. Their distinct classes 1 and 3 in K0(S(E)) = Z/8 preclude an old/new isomorphism upstairs.

The weight-zero basis elements of E are 1,xy,yx,s; the weight-one elements are x,xyx; the weight-two elements are y,yxy. Every cohomological degree is even. The projective-character matrix is therefore exactly the matrix with diagonal entries four and off-diagonal entries two. Its entry gcd, minor gcd, and determinant are 2,4,32, giving Smith factors 2,2,8.

Koszul duality proves the required group bases: per B is dual to pvd of the connective Koszul dual, whose bounded standard heart has r simples; the indecomposable projectives correspond to those simples. Conversely pvd B is dual to per of that connective dual, whose silting-generator summands give its free Grothendieck basis. Thus the Verdier quotient exact sequence gives precisely the stated cokernel, Z/2 plus Z/2 plus Z/8, with no unaccounted completion.

**Correction found and incorporated:** the earlier alternative phrase that B is silting in the opposite triangulated category was incorrect. Indeed

    Hom_(C^op)(B,B[i]_(op)) = Hom_C(B[-i],B) = H^i(B),

which is nonzero for some positive i. Reversing both arrows and suspension does not change the self-orthogonality sign. The corrected draft uses only the valid Koszul argument above; its optional common shift by eight does not change the Grothendieck classes.

No finite module computation was used in this audit; no data files were produced. The formal conjecture remains unresolved by this construction.
