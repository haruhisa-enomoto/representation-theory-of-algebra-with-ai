# Three even-degree exterior generators: super tensor count audit

Date: 2026-09-11T19:21:43+09:00
Agent: /root/last_layer_audit
Status: proved/agent

Original count audit: 2026-09-11T19:12:03+09:00; extensions and integrated regression are dated below.
Canonical copy finalized by /root, preserving the auditor's argument and verdict.

Provenance: bounded independent audit of /root's proposed super tensor argument. The auditor wrote only scratch; /root integrated this canonical copy.

**Verdict: PASS for the three-generator algebra over C.** The ordinary fiber algebra of the internal endomorphism object is the ordinary endomorphism algebra downstairs. This uses right E-modules and the left tensor parity shift f tensor M; it is important not to replace that identification by an unchecked right tensor convention. No untwisted Calabi--Yau claim about the super category is needed. The argument establishes the full summand count for this algebra, not the full fixed-pool conjecture.

## 1. Precise algebra and categories

Let k = C and let

    E = exterior_k(x_1,x_2,x_3), |x_i|_cohom = 2, d_E = 0.

Thus E has dimension eight and Hilbert series 1+3t^2+3t^4+t^6. Its top-coefficient trace is symmetric as an ordinary cohomologically graded trace: exterior length three has trivial Nakayama automorphism, and all cohomological degrees are even. Hence DE = E[6] as dg bimodules. The previously checked strict-symmetry cobar and positive Koszul duality give

    C = pvd E / per E

as a Hom-finite, Krull--Schmidt 5-cluster-tilting setting in which k is 5-cluster-tilting and End_C(k) = k. Here 5-cluster-tilting and 5-rigid use the vanishing degrees 1,2,3,4.

For this input the checked general source scope is Han--Liu--Wang arXiv:1810.05969v1, `source/arxiv-source.tex:1426--1438,1650--1719`, and Fushimi arXiv:2409.08842v2, `source/main.tex:856--860,904--929,1191--1201`, as already recorded in the tensor-unit note. No new theorem from those papers is asserted here.

Give x_i the additional super parity one. E is a cocommutative Hopf algebra object in the symmetric category of super complexes, with primitive generators. The symmetry on homogeneous vectors uses

    (-1)^(cohomological_degree_product + super_parity_product).

Its coproduct is an algebra map because the super tensor signs cancel the cross terms in the squares of the primitive odd generators and respect their exterior anticommutation. Forgetting the extra parity does not make this an ordinary cocommutative dg Hopf algebra over C.

Write D for the idempotent completion, if needed, of the singular category of super dg right E-modules with even morphisms. Let 1 be the even trivial module and f the odd trivial module. In particular f tensor f = 1, and the symmetry of f with itself is minus the identity. Let U:D -> C forget super parity.

The trace of E has odd super parity. Nothing below requires that D itself have an untwisted 5-Calabi--Yau structure.

## 2. Tensor, duality and the forgetful adjunction in the quotient

Tensor over k with the diagonal Hopf action is exact and symmetric on the derived category of super modules. All pvd objects are dualizable. One verification is to identify super modules with modules over the finite skew algebra E smash kC_2; its degree-zero algebra is k^2 and its degree-one part is zero. The audited finite dg-model theorem over semisimple degree zero supplies a finite underlying dg representative. Ordinary finite complex duality, with the super Hopf antipode, then gives the dual, evaluation and coevaluation. Alternatively the same conclusion follows from the usual internal-Hom comparison for a complex perfect over k.

Perfect objects form a tensor ideal. A free super E-module tensor a pvd object untwists, using the Hopf antipode, to a free E-module on its underlying super k-complex. That complex has finite total cohomology, so the result is a finite sum of cohomological and parity shifts of E in the derived category. Extend over finite triangles and retracts. Duality preserves this ideal as well; it follows either from the finite graded Frobenius dual of E or the dual-retract argument for a tensor ideal. Tensor and duality therefore descend to the singular quotient and to its idempotent completion.

For the parity cover, let I be induction, so that I is both left and right adjoint to U. This can be obtained from the Frobenius extension E subset E smash kC_2. Both functors preserve pvd and perfect objects: the extension is finite free on either side. The adjunctions therefore descend to the singular quotients. Since 2 is invertible, the counit I U X -> X is split by the usual averaging section. These statements also extend to idempotent completions. The functor U is conservative there.

With right modules, the parity shift convenient for the orbit is

    F(X) = f tensor X.

Its underlying right E-action and differential are unchanged. In fact for a primitive odd generator x,

    (f tensor m)x = f tensor (mx),

since the term involving the trivial f-action is zero. Thus U F = U with a coherent identification, and F^2 = identity. In contrast, right tensoring X tensor f twists the E-action by its sign automorphism; symmetry identifies the two shifts, but that extra identification is unnecessary here.

The split parity-cover adjunction gives the natural decomposition, for all shifts i,

    Hom_C(U X,U Y[i])
      = Hom_D(X,Y[i]) direct_sum Hom_D(f tensor X,Y[i]).   (1)

One can also obtain (1) directly from parity-homogeneous maps on equivariant resolutions. Its compatibility with composition follows from U F = U and the coherent F^2 = identity. Thus there is no extra parity cocycle in the ordinary orbit composition.

## 3. The two trivial characters form a cluster-tilting object upstairs

Put T_0 = 1 direct_sum f = I(k). Adjunction and the downstairs 5-cluster-tilting property give

    Hom_D(T_0,X[i]) = Hom_C(k,U X[i]),
    Hom_D(X,T_0[i]) = Hom_C(U X,k[i]).

Vanishing in degrees 1 through 4 implies U X belongs to add(k). The split counit then makes X a retract of I U X, hence a member of add(T_0). The converse vanishing follows by the same formulas, and Hom-finiteness provides both approximation properties. Therefore T_0 is 5-cluster-tilting in D.

By (1) and End_C(k)=k, all the mixed Hom_D(1,f) and Hom_D(f,1) vanish, while both character endomorphism rings are k. Consequently

    add(1,f) = finite-dimensional super vector spaces

as a k-linear monoidal category. The ordinary forgetful functor from this category to vector spaces is strong monoidal, although it is not symmetric. Separability of an algebra only needs the strong monoidal structure.

## 4. Every downstairs 5-rigid object has a super representative

The audited rigid-perfect gradability theorem and its positive singularity application give a finite cohomologically graded zero-differential E-module representing every X in C with Hom_C(X,X[1])=0. It applies here to every 5-rigid X.

Let N be such a finite graded representative. Split it according to the parity epsilon of its cohomological degree, epsilon = 0 or 1. On its degree-j part with j congruent to epsilon modulo two, define additional super parity

    (j-epsilon)/2 modulo two.

Multiplication by any x_i raises cohomological degree by two and therefore changes this additional parity by one. More generally an exterior monomial of length a changes it by a. This equips N with an actual super E-module structure, with zero differential. Its image M in D satisfies U M = X in C.

The super structure is used only after the finite graded representative is available. The procedure is not being asserted for an arbitrary nonformal dg module.

For a 5-rigid X and any such lift M, formula (1) implies

    Hom_D(f^a tensor M,M[i]) = 0

for a = 0,1 and 1 <= i <= 4. The word rigid in the remaining tensor argument means this full 5-rigidity, not merely vanishing in degree one.

## 5. The internal endomorphism fiber is the ordinary downstairs endomorphism algebra

Choose a dual M* with evaluation ev:M* tensor M -> 1 and coevaluation 1 -> M tensor M*. Put

    A = M tensor M*.

Dual adjunction and the preceding vanishings give

    Hom_D(f^a,A[i]) = Hom_D(f^a tensor M,M[i]) = 0

for a = 0,1 and 1 <= i <= 4. Thus A belongs to add(T_0). Symmetry gives the same conclusion for B=M* tensor M.

Assume X is nonzero. Then M is nonzero, and evaluation B -> 1 is nonzero by the triangle identity. Since add(T_0) is semisimple, it splits: there is e:1 -> B with ev e = identity. The internal algebra A has multiplication

    mu = id_M tensor ev tensor id_(M*),

and the map

    s = id_M tensor e tensor id_(M*): A -> A tensor A

is an A-bimodule section of mu. The verification is the same adjacent contraction/insertion identity used in the earlier tensor-unit theorem. All these maps are even, and no interchange of odd morphisms or braiding of the inserted f factors is used.

For an object V in add(T_0), its ordinary fiber is

    W(V) = Hom_D(1,V) direct_sum Hom_D(f,V).

The tensor comparison is given by tensoring maps f^a -> V and f^b -> V', with the coherent identification f^(a+b)=f^a tensor f^b. It is an isomorphism on the two simple characters and thus on their finite sums. Apply this strong monoidal functor to s: W(A) is a separable finite-dimensional ordinary k-algebra, hence semisimple.

There is an algebra isomorphism, not only a vector-space identification,

    W(A) = End_C(U M).                                  (2)

For u:f^a -> M tensor M*, its corresponding map is

    f^a tensor M --(u tensor id)--> M tensor M* tensor M
                --(id tensor ev)--> M.

After U, its domain is canonically U M. These are exactly both parity pieces in (1). To check multiplication, take u and v of parities a and b. The internal product mu(u tensor v) corresponds to first evaluating v on the final M factor and then evaluating u on its result. Under U this is ordinary composition u after v. No f factor is braided past another f factor in this operation, and U(f tensor -)=U is the coherent left-tensor identification. Thus neither a sign twist nor a scalar 2-cocycle occurs in (2).

This is the load-bearing distinction from the superficially similar left-module convention or an unchecked right-tensor parity shift.

## 6. Invertibility of lifts and the downstairs summand count

If X=U M is indecomposable in C, its finite-dimensional endomorphism algebra is local. By (2) it is also semisimple, hence is k because k=C is algebraically closed. Therefore W(A) has dimension one. The object A is either 1 or f, and its nonzero algebra unit 1 -> A excludes f. Hence

    M tensor M* = 1.

Symmetry gives M* tensor M = 1 as well: M is tensor-invertible in D.

Now let X and Y be compatible nonzero indecomposable downstairs objects, so X direct_sum Y is 5-rigid. Lift them to M and N. The two instances of (1), dual adjunction and the cluster-tilting property of T_0 put

    M* tensor N in add(1,f).

It is invertible because M and N are. An invertible super vector space is one-dimensional, so M* tensor N is either 1 or f. Consequently N is isomorphic to M or to f tensor M, using symmetry if necessary. Forgetting parity gives Y isomorphic to X.

Every basic 5-cluster-tilting object of C has pairwise compatible indecomposable summands. The preceding argument makes all their isomorphism types equal. Since such an object is nonzero and basic, it has exactly one summand. The canonical k shows existence.

The same proof shows every nonzero 5-rigid object is isotypic. No claim that every object merely rigid in degree one is invertible or cluster-tilting is made.

## 7. Scope and status

This closes the constant-summand count for E = exterior_C(x_1,x_2,x_3) with generators in cohomological degree two: every basic 5-cluster-tilting object in its dg singular category has one indecomposable summand. The proof uses all objects, through the independently audited gradability theorem, rather than a preselected collection of finite graded modules.

The result neither equips C itself with the forgotten super tensor product nor asserts that U is monoidal. The only ordinary fiber functor used is on add(1,f), and the algebra identification (2) is proved separately. No classification of general color-Hopf hosts, arbitrary Calabi--Yau dg algebras, or different fields is claimed in this audit.

No computation or data file was produced. The conclusion is proved/agent and is neither owner-checked nor certified publication-novel.

## 8. Checked odd-generator and arbitrary-field extensions

Addendum date: 2026-09-11T19:14:17+09:00.

**Verdict: PASS.** The same argument proves the following extension, requested after the three-generator freeze:

    Let k be any field, r >= 3 be odd, and q >= 2 be even.
    Let E be the exterior algebra on r generators, all of
    cohomological degree q, with zero differential.
    Put L = qr and d = L-1.

    Every basic d-cluster-tilting object of S(E) has exactly
    one indecomposable summand. More strongly, every nonzero
    d-rigid object of S(E) is isotypic.

For characteristic different from two, the proof still takes place in super modules. Over an algebraically closed field, every indecomposable d-rigid downstairs object has a tensor-invertible lift upstairs. No such invertibility conclusion over an arbitrary field is required for the count.

### 8.1 The same algebra and grading input

The ordinary Nakayama automorphism of an exterior algebra on r generators multiplies each generator by (-1)^(r-1), which is one for odd r. Since q is even, all cohomological Koszul signs in the trace symmetry are trivial. Thus the top-coefficient trace gives DE = E[L] as dg bimodules. The general strict-symmetry/cluster input used above makes k a d-cluster-tilting object with End(k)=k over the original field.

Each exterior generator is again primitive and odd in extra super parity. To lift a finite graded module, split by cohomological degree modulo q. On the piece in degree j = epsilon + qh, with 0 <= epsilon < q, give it super parity h modulo two. Multiplication by each generator changes h by one, so this is a super module. The gradability theorem supplying the finite graded representative already works over every field. All support and quotient arguments above remain unchanged.

For characteristic different from two the parity-cover algebra has semisimple degree-zero part kC_2 = k^2, and its averaging denominator is invertible. Hence the biadjunction, split counit, tensor ideal and fiber-algebra arguments all retain their scope. In particular T_0=1 direct_sum f is d-cluster-tilting without an upstairs untwisted CY assertion.

### 8.2 Counting without an algebraically closed field

For any d-rigid downstairs X and a super lift W, the preceding construction makes

    End_C(X) = ordinary fiber of W tensor W*

a finite-dimensional separable k-algebra. It is therefore semisimple even when k is not algebraically closed.

Suppose X has nonisomorphic nonzero indecomposable summands Y and Z. The associated primitive idempotents of its semisimple endomorphism algebra belong to different simple blocks: primitive idempotents in the same matrix block give isomorphic retracts. Consequently

    Hom_C(Y,Z) = 0.

Lift Y and Z separately to super modules M and N. Compatibility and dual adjunction put M* tensor N in add(1,f), while its entire ordinary fiber is Hom_C(Y,Z)=0 by the cross-object version of (2). Faithfulness of the fiber on this semisimple subcategory gives

    M* tensor N = 0.

Evaluation M* tensor M -> 1 is nonzero and splits as before. Tensoring that retraction with N makes N a retract of

    M* tensor M tensor N = M tensor (M* tensor N) = 0,

where symmetry supplies the middle isomorphism. This contradicts nonzero Z=U N. Thus all indecomposable summands of X are isomorphic. In particular every basic d-cluster-tilting object has one summand. This proof uses neither a division endomorphism ring equal to k nor tensor-invertibility of its indecomposable lift.

If k is algebraically closed, a local semisimple endomorphism algebra is k and Section 6 gives tensor-invertibility as before. Over another field it can be a nontrivial separable division algebra, so that stronger conclusion is deliberately omitted.

### 8.3 Characteristic two

In characteristic two the same exterior presentation has commuting square-zero generators. Its primitive coproduct is then an ordinary cocommutative dg Hopf coproduct: the cross term in a primitive square vanishes because 2=0. All generators have even cohomological degree. The algebra remains connected positive strictly graded-symmetric with DE=E[L] and E_1=0.

The already proved tensor-unit theorem 161 therefore applies directly to S(E), giving the same all-field isotypy and one-summand count. No modular parity-cover argument is used in characteristic two.

These are straightforward extensions of the same bounded proof. They do not address even r in characteristic different from two, unequal generator degrees, general color gradings, or the full fixed-pool conjecture. No new computation or literature-discovery claim is involved.

## 9. Optional characteristic-zero classification: all basic objects are shifts of k

Addendum date: 2026-09-11T19:16:36+09:00.

**Verdict: PASS over an algebraically closed field of characteristic zero.** Under the exterior hypotheses of Section 8, every indecomposable d-rigid object of C is a shift of k. Consequently its basic d-cluster-tilting objects are exactly shifts of k. This uses Talian's endotrivial-supermodule classification; the summand count in Sections 1--8 does not depend on it.

### 9.1 Returning from singular invertibility to actual endotriviality

Let X be an indecomposable d-rigid object downstairs and M its finite graded super lift, with projective summands removed. Section 6 gives

    image(M tensor M*) = 1 in D.

The positive stable-orbit formula also applies to cohomologically graded super modules. Equivalently use the parity-cover algebra E smash kC_2. It is uniformly graded Frobenius, with simple projective socles all in top degree L, and has no degree-one part. It need not be graded symmetric: the odd super trace can permute the two simple socles. Symmetry was not used in either support inequality or in the total-resolution and cofinality proof. The same finite-support formula therefore holds, with F = Omega(1).

Write A=M tensor M* as a graded super module. Its projective-free part has only one indecomposable summand: each nonprojective graded indecomposable has a nonzero singular image by orbit full faithfulness, while the image of A is the indecomposable 1. The degree-zero component/local-endomorphism argument for an orbit isomorphism now gives

    A = F^n k in the graded stable super category            (3)

for some integer n. A possible parity character is already controlled here: the target is the even unit k, and orbit-isomorphism reflection gives a translate of that particular object, not an unspecified trivial character.

Super Hopf duality is exact and contravariant on finite graded modules. It preserves graded projectives, hence interchanges syzygy and cosyzygy, and it reverses the internal grading shift. Thus

    (F^n k)* = F^(-n) k.

The symmetric rigid double-dual identification gives

    (M tensor M*)* = M** tensor M* = M tensor M*.

These identifications preserve the cohomological grading and the extra parity. Applying the duality to (3) yields F^n k = F^(-n) k. The free F-orbit, proved by the support estimates, forces n=0. Therefore A is stably isomorphic to the even k with no internal shift.

Graded Krull--Schmidt cancellation then gives an actual module isomorphism

    M tensor M* = k direct_sum P

with P graded projective. After forgetting the cohomological grading and retaining super parity, P remains projective. Hence M is an actual endotrivial finite supermodule in the sense required by Talian, rather than only a tensor-invertible object in the dg singular quotient.

### 9.2 Exact classification input

The parent fetched Talian arXiv:1306.2582v3. Direct reading of `source/arxiv-source.tex` confirms:

- Lines 290--291 assume an algebraically closed field of characteristic zero.
- Lines 1095--1113 identify the relevant principal-block algebra V(a_r) with the exterior algebra on the odd abelian part, reducing its representations to finite supermodules for that exterior algebra.
- Lines 1872--1877 classify each endotrivial supermodule as a syzygy of one of the two trivial parity characters, plus a projective module.
- Lines 1947--1953 give the group Z times Z_2 for rank at least two.

The Hopf antipode converts right modules to the source's left-module convention and preserves the stable endotrivial condition. Our r>=3 satisfies its rank requirement. Applying the result gives a stable ungraded-super isomorphism

    M = Omega^a(k_epsilon), epsilon in {even,odd}.           (4)

The positive cohomological generator degree q is not an additional premise of Talian's theorem; it is forgotten for this application and restored in the next step.

### 9.3 Recovering one internal grading shift

Let N be the usual finite graded representative of Omega^a(k_epsilon), using minimal graded syzygies or cosyzygies. Maps of finite supermodules, after forgetting their cohomological grading, are finite sums of homogeneous cohomological components. Each component is again an even super E-module map with its appropriate internal target shift.

This decomposition passes to stable Hom. In fact, if an ungraded map factors through a projective, use finite sums of the two parity copies of E for the factorization and decompose both factors into their finitely many homogeneous components. A component of the composite then factors through graded shifts of these projectives. Conversely every graded-projective factorization is ungraded-projective. Thus the internal-degree-zero part of an ungraded stable identity is its graded stable identity.

Choose inverse stable maps in (4) and decompose both into homogeneous pieces. Their composite has degree-zero component identity_M, expressed as a finite sum of composites through shifted N. The graded stable endomorphism ring of the nonprojective indecomposable M is local. One such composite is therefore a unit. It splits M off one N(s). The latter has a local graded stable endomorphism ring: it is a stable syzygy of the simple parity character, shifted internally. Hence that split inclusion is an isomorphism, giving

    M = Omega^a(k_epsilon)(s)

in the graded stable super category for an integer s. This argument needs only stable isomorphisms and does not assume an arbitrary ungraded isomorphism is itself homogeneous.

Forget super parity and pass to C. Internal shift (s) becomes dg suspension [s], and syzygy Omega^a becomes [-a] after projectives are killed. Therefore

    X = k[s-a].

Conversely every shift of k is d-cluster-tilting, since k is. Combining this with the all-field isotypy statement proves the asserted characteristic-zero classification.

The duality argument fixes the internal shift before applying Talian; skipping it would leave only singular invertibility and would not justify the endotrivial classification input. The homogeneous-component argument then recovers the remaining shift after the ungraded classification. Both steps are checked here independently of the parent.

No claim is made that Talian proves the dg-singular classification directly, or that this source alone resolves the full fixed-pool conjecture. No canonical edits, computations or data files accompany this addendum.

## 10. Integration regression of the full exterior-family draft

Regression date: 2026-09-11T19:19:09+09:00.

Read [2026-09-11-192143-exterior-dg-cluster-counts-and-classification.md](2026-09-11-192143-exterior-dg-cluster-counts-and-classification.md) in full. Its hypotheses and conclusions match Sections 1--9 of this audit: r is odd and at least three, q is common, even and at least two, the differential is zero, the count is all-field, and the classification separately assumes algebraic closedness and characteristic zero. The statement uses full d-rigidity throughout the count argument. It retains the right-module/left-tensor parity convention, the coherent orbit decomposition, the super tensor ideal, the idempotent-completion guard, and the absence of an upstairs untwisted CY assertion.

The internal-end fiber multiplication, the semisimple cross-block argument and the characteristic-two alternative agree with the audited proofs. Section 6 correctly keeps the uniformly graded Frobenius cover separate from the stronger symmetric hypothesis and uses the duality/free-orbit argument before Talian. Its final homogeneous-component argument remains valid after forgetting parity: projective factorizations decompose into graded ones, and the projective-free graded stable representative is indecomposable because its singular image is indecomposable and the orbit functor detects nonzero summands. No new classification assumption was introduced.

**Mathematical verdict: PASS, with one requested explicit inference.** The last paragraph of Section 5 originally said that faithfulness of the fiber gives X tensor X* = 1 once its dimension is one. A one-dimensional super fiber by itself allows either 1 or f. The internal algebra has a nonzero coevaluation/unit from 1, which excludes f because Hom_D(1,f)=0. The proof already supplies this unit, so no theorem or hypothesis changes, but that one sentence should state the reason. This precise clarification was sent to the parent; its application will be checked below.

No canonical files or Git state were edited.

Integration check by /root at 2026-09-11T19:22:26+09:00: the requested unit argument is now explicit in Section 5 of the canonical proof. Its one-dimensional object is 1 or f, and the nonzero unit excludes f. The audited clarification is applied.
