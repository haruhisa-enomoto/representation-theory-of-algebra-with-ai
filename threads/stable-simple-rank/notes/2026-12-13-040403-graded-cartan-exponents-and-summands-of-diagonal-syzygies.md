# A finite global dimension Cartan exponent and two summands of a bimodule syzygy

Date: 2026-12-13T04:04:03+09:00
Agent: Codex /root
Status: proved/agent, without independent or owner review.

Write C_D(t) for the graded Cartan matrix of a split basic ℤ-graded finite-dimensional algebra D. Its (i,j)-entry counts eᵢDeⱼ by internal degree. Use homogeneous primitive idempotents, a homogeneous radical, and simples in degree zero. A shift ⟨a⟩ raises degrees by a. If D has finite global dimension, the simple resolutions give a Laurent-polynomial inverse, so det C_D(t) is ±tᵈ. Write d(D) for this exponent. Its vanishing is independent of the sign of the ordinary determinant.

There are two results here.

1. Let A be basic selfinjective over an algebraically closed field, without semisimple factors, graded in nonnegative degrees with A₀ of finite global dimension and homogeneous Frobenius degree c>0. Suppose n and m are the numbers of simples of A and of a selfinjective stable Morita partner B without semisimple factors. There is an explicit graded algebra D of finite global dimension with

       2d(D) = c(m−n).                                            (1)

   The grading of D may have both signs. By [realization](2026-12-05-163727-realizing-simple-minded-systems-by-stable-equivalences-of-morita-type.md), the same conclusion holds for the cardinality m of any generating stable semibrick on A. In particular it applies to the transported simple system in the node-free additive comparison.

2. For **any** such graded D of finite global dimension, the exponent d(D) is a difference of two nullities at one end of a sufficiently long finite interval of its grading cover. It is also, up to sign, a difference of two ordinary integer traces on **one summand** of a high bimodule syzygy of that finite interval algebra. The other end gives the opposite difference. In particular a nonzero d(D) requires different rational spans of projectives and injectives in every sufficiently long interval.

## Proof of (1)

Use a basic B. Transport the grading via [Rouquier's theorem](https://arxiv.org/abs/1008.1971v1), source lines 2574–2608, as in the [permutation character argument](2026-12-05-183351-permutation-characters-under-independent-positive-gradings.md). Use a graded exact bimodule functor F from A to B and take for G its graded left adjoint. Its ordinary left adjoint is exact and preserves projectives by one-sided projectivity and selfinjectivity. This holds for the graded adjoint as well, using homogeneous Hom. The adjunction passes to stable categories, so G induces the inverse of F there.

Normalize the lifts of the B-simples by changing the shifts of the corresponding projective generators so that their projective-free images under G have minimum degree zero. The graded Nakayama functor of A is a degree-preserving twist followed by ⟨−c⟩. It permutes these images up to that shift, since stably it is Serre composed with suspension and the ungraded Nakayama functor permutes the B-simples. The normalization fixes each shift, as two lifts of an indecomposable agree up to shift. Thus on B the graded Nakayama functor permutes the simple labels up to ⟨−c⟩ too. Stable isomorphisms of the simple images are actual isomorphisms by graded Krull–Schmidt. Projective covers and Nakayama duality give the reciprocal identity for the Cartans on each side, up to a permutation on one side of the matrix. In particular the sum of the highest and lowest exponents of a nonzero determinant is c times its matrix size. The determinant for A has order zero by the hypothesis on A₀.

Take U to be the basic Auslander–Dlab–Ringel generator of A, consisting of the nonzero quotients of the projectives by powers of their radicals. In the grading use projective generators at degree zero. Write Xᵢ for its indecomposable nonprojectives. Take V to be B together with the indecomposable projective-free parts Yᵢ of FXᵢ, with those very shifts. Put

    R = End_A(U)ᵒᵖ,       D = End_B(V)ᵒᵖ.

Use the reduced biadjoint pair on forgetting grading, as in [Claim 48](2026-12-05-183132-serre-operators-on-generator-endomorphism-algebras.md). Removing ungraded external summands is compatible with grading by the splitting argument in the permutation character note. Both R and D have finite global dimension by Claim 48. Write H_A and H_B for C_R(t) and C_D(t), ordering the original projectives first. The entries count homogeneous maps between generator summands from row to column. In H_A the entries have no negative degrees, since U is generated in degree zero. The same holds for the inverse, by minimal graded simple resolutions over R. Hence det H_A is ±1.

The lower right inverse blocks of H_A and H_B agree **including degrees**. Indeed, view graded modules over the generator algebras as contravariant functors on the additive categories of all shifts of the generators. Precomposition with G is pointwise exact and takes a representable for X to the representable for FX by the graded adjunction. It takes the simple at Xᵢ to the simple at Yᵢ, since GYⱼ has projective-free part Xⱼ with no shift and G takes projectives to projectives. This last test follows by evaluating at every shifted indecomposable, where the simple functor just counts the corresponding summand. The column of H_A⁻¹ at Xᵢ is the graded projective Euler class of this simple. Applying precomposition leaves all its nonprojective-label coordinates unchanged, proving the block equality.

Taking determinants of these blocks gives by complementary minors

    det C_A(t) / det H_A = det C_B(t) / det H_B.

In particular the second Cartan determinant is nonzero, has order d(D) and has the same width as the first. Reciprocity gives cm−2d(D)=cn as claimed. This argument removes the need for a second positive grading **if** the finite global dimension exponent vanishes.

## Finite interval formulas

Now let D be any split basic graded algebra of finite global dimension g as above. Use the cover with labels (i,u) for vertex i and integer u. The Cartan entry at row (i,u) and column (j,v) is the coefficient of t^(u−v) in C_D(t)ᵢⱼ. Multiplication is the given graded multiplication. Fix b≥1 bounding the absolute degrees in D and in every term of Torᴰ(D/rad D,D/rad D). These bounds are on the Tor spaces, equivalently on the generating degrees of the minimal simple resolutions.

Let Λ be the **full corner** on the grades −N,…,0 for N>10b. Write C for its ordinary Cartan matrix. Split the interval into the upper part of grades ≥−⌊N/2⌋ and the lower part consisting of the rest. For any rational nullspace, a subscript + means its subspace of vectors supported on the upper part. Then

    d(D) = dim(ker C)₊ − dim(ker Cᵗ)₊.                           (2)

For r>g use the minimal bimodule resolution of Λ. There is a direct sum

    Ωʳ(Λ) = X₊ ⊕ X₋

where both supports of X₊ are upper and both supports of X₋ are lower. Each summand is projective on each side. For such a bimodule X denote by L_X and U_X the integer matrices of X ⊗_Λ − on projective and ordinary Grothendieck groups respectively, in the projective and simple bases. Then

    tr L_(X₊) − tr U_(X₊) = (−1)ʳ d(D).                        (3)

These formulas remain valid with a different cut or a wider interval provided the cut stays more than 4b from both ends.

### Localization of high syzygies

The projective resolution of a simple at a vertex more than b from either end is obtained by restricting its graded resolution over D to this interval. Indeed each of the projective generators of that resolution is retained. Restriction is exact, takes retained projectives to projectives and preserves radical maps between them.

For a simple at distance at most b from the upper end, every minimal projective term over Λ is generated at distance at most 2b from the upper end. To see this first restrict the full resolution as an exact augmented complex. Its terms are sums of retained projectives generated in this range and restrictions of omitted projectives generated above 0. The latter modules are supported at distance at most b from 0, hence filtered by simples in the original boundary range. The degree-zero term has no omitted projective. By simultaneous induction on h, Extʰ from any of the boundary simples to a simple at distance greater than 2b is zero. In the restricted complex a term of index a with 1≤a≤h only needs Ext^(h−a) vanishing, given by the induction and the filtration, or for a retained projective by the position of its generator. For index zero the term is projective with the same vanishing. The long exact sequences on successive kernels prove the desired Ext vanishing. This proves the assertion about the minimal terms. The reflected statement holds at the lower end.

Write T_a for the matrix of multiplicities of Λeᵢ ⊗ eⱼΛ in bimodule resolution term a, with indices now including grades. Its j-th column records the projectives in the minimal resolution of the j-th simple, since tensoring with that simple is exact on the resolution and the induced projective differentials are still radical. Thus for a>g every bimodule summand lies entirely at one end, with its two generators within 2b and its two supports within 3b of that end. Taking the cokernel from term r+1 to term r gives the claimed splitting. One-sided projectivity follows from one-sided splitting of the augmented resolution.

### The difference of traces

Set E=Σ_{a=0}^{r−1}(−1)ᵃT_a. By the two actions of a projective bimodule and one-sided splitting,

    L_(Ωʳ) = (−1)ʳ (I − E C),         U_(Ωʳ) = (−1)ʳ (I − C E).

Taking upper diagonal entries of their difference computes the left side of (3). In the upper trace of CE−EC the pairs of indices both above the cut cancel. Across the cut the two grades differ by at most b whenever C is nonzero, so E there comes from the full graded resolutions, that is, from the coefficients of C_D(t)⁻¹. Write C_w and E_w for the coefficient matrices of the full Cartan and its inverse. Each positive difference w occurs at w crossing pairs of grades. The upper trace is consequently

    Σ_{w>0} w tr(C_w E_{−w} − C_{−w} E_w)
       = [t⁰] tr(t C_D′(t) C_D(t)⁻¹) = d(D),

by the determinant derivative formula. This proves (3).

For (2), the nullspaces split into their upper and lower parts. For example if Cx=0, extend x by zero to the full cover. The product of the full Cartan with that extension is zero in the interval and supported within b of its ends outside it. Applying the full inverse places x within b of the ends inside, so the two pieces are killed separately. The transpose has the same property. For every side-projective X one has C L_X = U_X C. Hence tr L_X − tr U_X is the trace on ker C minus the trace on coker C, by cancellation on im C. For X₊ the displayed syzygy identities show that this action on ker C is (−1)ʳ on its upper part and zero on the lower. Dually U_(X₊)ᵗ acts by (−1)ʳ on the upper part of ker Cᵗ and by zero on the lower. Equation (2) follows.

## Canonical implications

To prove equality in (1) it suffices to find one sufficiently long interval of the graded generator endomorphism algebra whose projectives and injectives span the same rational subspace of the ordinary Grothendieck group. Indeed their spans are im C and im Cᵗ, so equality gives ker C = ker Cᵗ. Either all projectives having finite injective dimension or all injectives having finite projective dimension on that interval suffices, since the two spans have the same dimension.

The span condition is stronger than zero exponent for general D. For example take the radical-square-zero algebra on two vertices with Cartan matrix [[1,1],[2,2]], obtained by taking these off-diagonal arrow multiplicities and a loop at the second vertex. Let D be the opposite endomorphism algebra of its ADR generator. Give each label i of D a number sᵢ, zero for the two projective labels and one for their simple tops. Put eᵢDeⱼ in degree sᵢ−sⱼ. Then d(D)=0 by diagonal conjugation. In the interval, morphisms preserve u−sᵢ at label (i,u). The component u−sᵢ=0 consists of the two projective labels only and has the indicated Cartan matrix, whose row and column spaces differ.

Alternatively, a nonzero discrepancy in (1) would give an indecomposable bimodule summand of a high syzygy of a finite algebra's diagonal with unequal traces on projective and ordinary classes. Additivity gives this assertion from (3). The whole syzygy always has equal traces. Neither vanishing for individual summands nor existence of an interval with the stated span condition is proved here. The construction requires the grading on the original source in (1).
