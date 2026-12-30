# Separating visits to an auxiliary corner gives the entire coalgebra of base change

Date: 2026-12-14T01:54:43+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent. No independent audit or owner check.

The following replaces all interval lifts and sign recurrences in the [higher periodic construction](2026-12-14-002149-ordinary-periodic-quotients-for-hochschild-classes-of-every-degree-at-least-three.md) by one filtration of the ordinary relative bar. It strengthens the [cut calculation](2026-12-14-005915-cutting-tor-recognizes-the-cone-of-multiplication-and-bounded-dual-forces-repetition.md) for the case GF=0 by identifying **the whole chain coalgebra**, and hence all ordinary compositions between inflated modules. The [coefficient criterion](2026-12-14-011148-the-coefficient-in-each-degree-and-the-height-of-every-inflated-module.md) then identifies which input data also give the bounded regular dual used in ARC. We use homological degrees for chains, right modules and the ordinary bar, including units.

## The two kinds of marked pieces

Let L have two complementary idempotents e,q with blocks

    L = [ A  F ],        GF=0,          J=FG,          T=A/J.
        [ G  B ]

Then J²=JF=GJ=0. In particular A is a square-zero extension of T by J, and F and G use T at the e-end. Choose a k-linear section s of A→T preserving the unit. Write α(a,b)=s(a)s(b)−s(ab)∈J. Let D be the unnormalized bar resolution of T as a T-bimodule, with its usual coproduct by cutting words, and take the following complex W of T-bimodules, zero below homological degree one:

    W₁ = J,        Wᵢ₊₂ = F ⊗ B^{⊗i} ⊗ G     (i≥0).

The differential to J is minus multiplication. In greater degrees use minus the two-sided tensor bar differential over B, starting with the action on F. All tensors without a subscript are over k. Thus W is the e,e part of the cone of multiplication in positive homological degrees, shifted one step further and with its degree-zero target restricted to the image. It keeps actual words, not just their homology.

For any complex W in degrees ≥1 and closed T-bilinear map b:D→W of homological degree −1, form

    C(W,b) = ⊕_{r≥0} D ⊗_T (W ⊗_T D)^{⊗_T r}.

A tensor consists of ordinary T-words separated by r marks. The new differential is the tensor differential plus an extra operation ∂_b on each D segment. Cut the segment twice and apply 1⊗b⊗1. Use the tensor sign, namely (−1)^{length of the entire preceding part}. Keep marks indivisible and cut only inside D segments for the coalgebra structure, including both ends. Counit is the augmentation on the unmarked summand and zero elsewhere. Here and below the length of a mark means its homological degree. Since b is closed, ∂_b anticommutes with the tensor differential. Two disjoint replacements in opposite orders cancel by odd degree, so ∂_b²=0 even in characteristic two. A cut of the output lies on one or the other side of the replaced interval. This is precisely the coderivation identity. These facts also follow by coassociativity of cuts on D.

**Word decomposition.** The bar for C=T⊗ᴸ_L T relative to ke⊕kq is isomorphic as a dg T-coalgebra to C(W,b) for

    b([a|c]) = −α(a,c) in W₁,    zero on other lengths.             (1)

**Proof.** In a relative bar word starting and ending at e, split A=s(T)⊕J. Each letter from J is a mark. Each whole visit F|B|⋯|B|G is a single mark. The remaining letters are lifted T-letters. This is a direct decomposition of every vector space of chains, with exactly the outside T-factors and tensoring over T in the formula (an empty D segment is allowed). Adjacent marks multiply to zero at their common break by J²=JF=GJ=GF=0. Internal faces of a mark give its differential, starting at sign minus. An ordinary segment contributes the usual bar faces with endpoint actions on the adjacent marks or on T. For two adjacent lifted letters the remaining error is (1). This is closed by the Hochschild cocycle identity. A cut in the relative bar inserts a copy of T, so it vanishes during a visit to q. All other cuts are exactly the displayed coalgebra cuts. ∎

## Moving a mark and changing its representative

**Replacement theorem.** The filtered dg coalgebra depends up to filtered quasi-isomorphism only on W in the derived category of T-bimodules and the class of b in H₋₁Hom_{T-T}(D,W) (homological Hom indexing), transported with W. In particular if W has only HₜW=K, t≥2, then, fixing this identification, the data are precisely

    K, t,         [b] ∈ HH^{t+1}(T,K).

Here “depends only on” is in the forward direction. No assertion of classification up to arbitrary equivalence of underlying unfiltered categories is intended.

**Proof.** A quasi-isomorphism W→W′ induces a map with b replaced by its image. Filter by at least r marks. In each chain degree the filtration is finite. On each quotient replace one W at a time. Before the changed mark the prefix ends with D and after it the suffix begins with D. These are bounded-below complexes free on the appropriate side. Thus the change induces a quasi-isomorphism on the quotient. This proof does not require projectivity of K. Filtering degree by degree or using finite truncations proves the assertion.

For b−b′=d h−h d with h:D→W of degree zero, define U_h as follows. In each D segment replace any collection of disjoint nonempty consecutive intervals by their images under h, summing over all such collections including the empty one. Adjacent intervals are allowed. Precisely, for s intervals use the iterated cut into 2s+1 parts and apply h to the even-numbered parts, numbering from 1. Empty replaced parts vanish since W₀=0. Existing marks are untouched. This is a coalgebra map: cutting outside a chosen interval is exactly making independent choices to the left and right of a cut. Furthermore

    U_h U_g=U_{h+g},          ∂_b U_h=U_h ∂_b,
    d U_h−U_h d=U_h ∂_{d h−h d},

where d in the last line is the tensor differential. Indeed the first identity colors the chosen intervals by their operator, the second distinguishes one interval and the last differentiates exactly one h, since all cuts are chain maps. No interval needed in either order can cross an already replaced mark. The common tensor signs come only from the distinguished operator of degree −1. Hence U_h is a chain isomorphism C(W,b)→C(W,b′) with inverse U_{−h} and identity on consecutive quotients.

The bar D is bounded below and bimodule-projective. Thus Hom(D,−) takes quasi-isomorphisms to quasi-isomorphisms, so we can transport classes along any zigzag, using these two operations (truncate intermediate complexes to degrees ≥1 when necessary). When W has just one homology, good truncation to degrees ≥t maps by quasi-isomorphisms to W and K[t]. The resulting b acts only on a word of length t+1 and is a Hochschild cocycle. ∎

In the coefficient sequence of the higher construction this class agrees up to a common orientation sign with the successive connecting map on α. To see it, take a projective resolution of F over B of length m=t−2 by truncating the bar at its m-th syzygy. The two-sided tensor bar maps to the resulting complex tensored with G by a quasi-isomorphism. In (1) lift α successively through the exact sequence

    0 → K → Pₘ⊗_B G → ⋯ → P₀⊗_B G → J → 0.

Each time subtract the Hom boundary of that lift. The component at the bottom disappears and the next component is its Hochschild differential, up to sign. At the top one obtains the stated iterated boundary, with a single overall sign adjustable by the choice of HₜW≅K. This also proves realization of the first class without comparisons between two periodic projective resolutions.

## Consequences for cuts, Yoneda multiplication and characteristic p

In the one-homology case the quotient of the filtration containing r marks computes K^{⊗ᴸ_T r}[rt]. With K projective on at least one side this has just the ordinary tensor power in degree rt. All the homology survives since the extra differential increases the number of marks and lowers degree. The associated cuts with specified output lengths are the ordinary cuts of tensor powers, by augmentation of all D factors. The adjacent (t+1)-extensions then have exactly the sum-over-positions formula of the [cut lemma](2026-12-14-005915-cutting-tor-recognizes-the-cone-of-multiplication-and-bounded-dual-forces-repetition.md). In particular for K=T there is rη in odd Hochschild degree and (r mod 2)η in even Hochschild degree, η the first extension. To see the first extension directly, the two-piece quotient is D and D⊗W⊗D with differential linking them by ∂_b. Augmenting the two outside D's gives b, hence the class up to the common connecting sign. For a model with K[t] and chosen η this completely determines the filtered bar and its cuts, including when later extensions might matter on more general inputs.

For bounded modules X,Y inflated from T, use the convolution complexes

    Hom_T(X⊗_T C(W,b),Y)

with composition by cuts. For the relative bar they compute ordinary derived Hom over L, since the outside actions on X,Y factor through T. Composition is Yoneda composition: the cut before applying a cochain to the first segment lifts that cochain to the remaining module bar resolution, by the counit and the chain map property of the coproduct. All the models above are bounded-below complexes of free T-bimodules (two outside D's or the single D), so quasi-isomorphisms are homotopy equivalences of complexes before tensor and Hom. Pullback on cochains is a dg functor preserving composition. This proves the whole ordinary comparison on the inflated objects, including inflation from T by projection onto the zero-mark summand.

For K=T let t be even. In the model K[t] a mark is just a distinguished letter of even length t, through which elements of T move. Insert j indistinguishable marks into all gaps, including repeated gaps and both ends. The insertion commutes with the differential. The endpoint and adjacent terms cancel as in the [ordinary calculation](2026-12-13-230032-inserting-a-relation-in-an-ordinary-resolution-gives-the-path-fibration.md), or observe separately that collapsing a segment by b commutes with insertion, since an insertion inside that segment prevents the collapse. The tensor faces at the two sides of an inserted mark cancel by moving a T-letter through it. By precomposition on cochains write D_j for the resulting degree −jt operator. Counting colors and cutting outside marks gives

    D_i D_j = binom(i+j,i) D_{i+j},       D_j(fg)=∑_{a+b=j} D_a(f)D_b(g).

Let X be an ordinary framed (t+1)-sphere, with this nonzero characteristic value, in characteristic p>0. Put n=pt. The positive Ext groups over L are lines in degrees sn,sn+1 for positive s, by the adjacent-extension test. Choose x,y in degrees n,n+1. Normalize x by D_p x=1. Indeed the edge map Extⁿ→Hom_T(X,X) of the two-layer calculation is restriction to the p-mark generator in Tor, hence D_p, and is bijective since p=0 in k. All positive D_j of y vanish by degree (in particular Ext¹=0), and the only nonzero positive derivative of x is D_p x. Thus

    D_{sp}(x^s)=1,            D_{sp}(x^s y)=D_{sp}(y x^s)=y .

The dimensions force xy=yx, and y²=0 by degree since n≥4. Therefore the graded ring is k[x]⊗Λ(y), |x|=pt, |y|=pt+1. This recovers the [positive-characteristic computation](2026-12-06-113456-divided-powers-and-hochschild-transgression-in-positive-characteristic.md) by an ordinary coalgebra proof. No formality in positive characteristic is asserted.

The boundedness of regular duals and the comparison with finite-support maps require additional information about L. They do not follow from this word calculation alone.
