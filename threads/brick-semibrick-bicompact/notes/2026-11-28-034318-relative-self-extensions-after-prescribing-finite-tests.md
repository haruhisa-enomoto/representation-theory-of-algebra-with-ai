# Detecting E-infinitude after prescribing summands of a generator-cogenerator

Date: 2026-11-28T03:43:18+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional algebra over an algebraically closed field of arbitrary characteristic. For a finite generator G containing a copy of A write Γ=End_A(G) and H_B=Hom_A(G,B) as a right Γ-module. Define the integer

    z(G,B) = dim Ext¹_Γ(H_B,H_B) − dim Ext²_Γ(H_B,H_B).

**Theorem.** Prescribe any finite A-module T. Take the supremum of z(G,B) over finite G containing A⊕DA⊕T as a summand and finite bricks B. The answer is unchanged if one requires pd_Γ H_B≤1, and equals

- zero if A is E-finite,
- one if A is E-infinite and not strictly wild,
- infinity if A is strictly wild.

In the middle case a single G works for infinitely many nonisomorphic bricks of one vector. In the strictly wild case a single G works for bricks with first self-extension dimensions 1+m² for every m≥1 and projective dimension one. In both cases G can be taken to be A⊕DA⊕T with just two additional indecomposable brick summands. The generator-cogenerator in this theorem need not realize the representation dimension of A.

Thus to detect E-infinitude it suffices, after any prescribed finite test collection, to find a generator as above and a brick with a one-step right approximation and a nonsplit self-extension invisible to those tests. Here invisibility to G means that every map G→B lifts to the middle term, or equivalently every pullback along such a map splits. The occurring self-extension must be invisible also to the added summands if it is to give a nonzero Γ-extension.

## Localizing at the idempotent for the regular module

Let e∈Γ project to A. Restriction F(N)=Ne from right Γ-modules to A-modules is exact, is left adjoint to H, and FH is the identity up to natural isomorphism. In these formulas eΓe=End_A(A) is the opposite algebra of A. The adjunction is the usual idempotent restriction and coinduction, since Γe identifies with Hom_A(A,G).

The image of H consists precisely of N with Hom_Γ(S,N)=Ext¹_Γ(S,N)=0 for each simple S annihilated by e. Indeed if Ne=0 then Hom(N,HB)=0 by adjunction. An extension of such an N by HB splits since its middle term maps by the unit to H of its restriction, retracting the inclusion of HB. Conversely the indicated vanishings pass from simples to all objects annihilated by e by induction on length. The kernel and cokernel of N→HFN are annihilated by e. The Hom test makes the unit monic, and the Ext test splits it. Its cokernel would then embed in HFN and is zero by the Hom test for HFN.

These tests cut out an open locus in each representation variety, by upper semicontinuity of Hom and Ext¹. For the latter one can use the first three terms of any projective resolution of the fixed S. The same tests show that the image is extension closed. Restriction is fully faithful there and injects first extension spaces between its objects: a splitting after restriction lifts under H to a splitting in Γ-modules. Equivalently its exact sequences correspond to A-sequences that stay exact under Hom(G,−).

Use the [local self-extension estimate for a brick](2026-11-27-151309-strict-wildness-from-the-self-extensions-of-a-brick.md) at H_B. If z(G,B)≥1, in any neighborhood of H_B in a component through it one finds distinct mutually Hom-orthogonal bricks of the same vector. If z(G,B)≥2, one can find six such bricks with positive first extension between each ordered pair of different members. More precisely these are dense open conditions on pairs in that component in the proof of the estimate. Intersect with the open image of H. Restriction takes the first pair to a nonzero equal-class orthogonal pair, giving E-infinitude. It takes the six bricks to mutually orthogonal bricks and preserves their nonsplit cross extensions, giving strict wildness by the five-subspace construction. These upper thresholds apply to every generator without a condition on the projective dimension. Zero is attained for any prescribed T by adding a simple B as a summand of G, making H_B projective.

## Absorbing the prescribed maps

Write D=A⊕DA⊕T. A k-linear exact functor J from modules over the finite-dimensional Kronecker path algebra K to mod A has a finite-dimensional left adjoint L on finite modules. In fact J is tensor by the bimodule J(K), which is finite projective as a right K-module by exactness. Tensoring with its right-K dual gives the desired left adjoint. Thus lifting maps from D into a Kronecker image can be tested on the single finite source module LD.

Assume A is E-infinite. Use the [exact Kronecker functor](2026-11-28-022408-a-kronecker-functor-full-on-both-transjective-components.md) which is fully faithful on the preprojectives P_i and the regular simples R_λ on a nonempty open of the parameter line. For any n there are short exact sequences

    0 → P_n → P_(n+1) → R_λ → 0.

For general λ all maps LD→R_λ come from its preprojective summands. The preinjectives have zero Hom into a regular module, and the regular part of LD meets only finitely many of the homogeneous tubes. Take n larger than the indices of those finitely many preprojective summands. Then Ext¹(P_i,P_n)=0 for each of them, so their maps lift to P_(n+1). The same lifting holds with P_n or P_(n+1) as source; for the latter one may directly use that Hom(P_(n+1),R_λ)=k, generated by the quotient. Adjunction gives the lifting for D after applying J, and fullness on the indicated objects gives it for X=JP_n and Y=JP_(n+1).

Take G=D⊕X⊕Y. For B=JR_λ the image of the displayed sequence is a one-step right add G-approximation. Thus H_B has projective dimension at most one. The [relative Euler calculation](2026-11-28-033354-brick-cokernels-and-representation-dimension-three.md) gives self-extension dimension one since End X=End Y=k, Hom(Y,X)=0 and dim Hom(X,Y)=2. Distinct retained λ give distinct bricks. This works also in strictly wild type if only a witness of value one is desired.

## One generator with unbounded first self-extensions

Assume A is strictly wild and use a fully faithful exact J from the three-arrow Kronecker category. We describe how to choose a single pair of its preprojectives for the given D. Write λ₊=(3+√5)/2. For a representation of dimension (x,y) use the slope y/x, with slope infinity if x=0.

On representations whose common arrow kernel is zero, source reflection followed by relabeling sends (V,W; α_j) to (W,W³/α(V); inclusions), with α:V→W³ the tuple. Its inverse on objects with jointly surjective arrows is obtained from the kernel of the joint surjection. These inverse constructions preserve the relevant Hom spaces, and reflection preserves short exact sequences on which the three common kernels vanish, by the snake lemma. Starting with the sink simple P₀ gives the preprojectives P_i, and reflection sends (x,y) to (y,3y−x). In particular End P_i=k, Hom(P_(i+1),P_i)=0 and dim Hom(P_i,P_(i+1))=3. For n≥i, Ext¹(P_i,P_n)=0: simultaneous inverse reflection reduces the Hom calculation to P₀, and the hereditary Euler form x x′ + y y′ − 3x y′ is invariant under the dimension transformation. We also have Ext¹(P_(n+1),P_n)=0, by the same reduction to the two original projectives.

Every indecomposable of slope greater than λ₊ is preprojective. Unless the indecomposable is the sink simple its joint arrow map is onto since a complementary sink space would split off. Inverse reflection then preserves indecomposability, reduces the dimension sum and retains slope greater than λ₊ (or produces the sink simple). Conversely no indecomposable outside the preprojectives maps nontrivially to a preprojective. Apply successive inverse reflections to the target until it is P₀; the source still has jointly surjective arrows and hence zero Hom to P₀. Therefore every nonzero quotient of a finite module with no preprojective summands has slope strictly below λ₊. A quotient cannot have a preprojective summand, and the irrational value λ₊ is not the slope of an indecomposable. All slopes of nonzero quotients of the nonpreprojective part of LD are bounded above by a single number below λ₊, since there are only finitely many quotient dimension vectors.

For each m≥1 start with the quotient

    0 → P₀ᵐ → P₁ᵐ → W_m → 0.

At the sink the first map is the graph z↦(z,T_m z,S_m z), where T_m is diagonal with distinct entries and S_m is the cyclic permutation. An endomorphism of W_m is a map on its source kᵐ whose diagonal action on three copies preserves this graph. It must commute with both operators so it is scalar. The quotient has slope 2 and all nonzero subrepresentations have slope at least 2. In fact the images generated by a source subspace U span a sink of dimension 3 dim U−dim{z∈U : T_m z,S_m z∈U}, at least 2 dim U.

A representation of positive slope s with all nonzero subrepresentations of slope ≥s has injective source tuple. After reflection it has the same property at slope 3−1/s whenever the latter is positive. Indeed for U⊆W the dimension of the new sink generated by U is 3 dim U−dim{v:α_j v∈U for all j}. The subrepresentation condition on the original representation bounds the last dimension by dim U/s. This proves the claim, including subrepresentations having larger sink. On iterating reflection n times the resulting bricks W_(n,m) all have the same slope s_n, independent of m, and s_n increases to λ₊. Reflection gives exact sequences

    0 → P_nᵐ → P_(n+1)ᵐ → W_(n,m) → 0.

Choose n greater than the indices of the preprojective summands of LD and large enough that s_n exceeds the quotient slope bound for its nonpreprojective part. In the absence of one of these parts omit its condition. Every nonzero image of a map from the nonpreprojective part would be both a quotient below s_n and a submodule of slope at least s_n. Thus all maps LD→W_(n,m) lift to P_(n+1)ᵐ by the first-extension vanishing for the preprojective part. This holds for all m simultaneously. The two fixed modules P_n,P_(n+1) also lift by their first-extension vanishing against P_n.

Set X=JP_n, Y=JP_(n+1) and G=D⊕X⊕Y. Adjunction and fullness now make the sequence for B_m=JW_(n,m) a one-step right add G-approximation for every m. In the split Hom form q([Y]−[X])=2−3=−1. Hence the projective dimension of H_(B_m) is one and its first self-extension dimension is 1+m². This proves the claimed uniform choice of generator.

## Exact embeddings after tests in both variables

More generally let T₁,T₂ be any fixed finite A-modules. Retain only those short exact sequences on which both Hom(T₁,−) and Hom(−,T₂) are exact. In E-infinite type this exact structure still contains a fully faithful exact copy of the classical Kronecker preprojectives and one of the finite-dimensional k[t]-modules. In strictly wild type it still admits a fully faithful exact functor from the finite-dimensional modules over the free algebra on two generators. Conversely each of these embeddings, even after forgetting the two tests, implies the corresponding ordinary infinitude or wildness.

For the two-arrow source, in addition to LT₁ take the finite right adjoint value RT₂=Hom_A(J(K),T₂). Retain the preprojectives P_i sufficiently far beyond the indices in either adjoint value, and the regular tubes on the open of fullness away from the finitely many tube supports in both. For Hom(LT₁,−), its preprojective summands have zero Ext¹ into all retained objects, while the other summands have zero Hom into them. For Hom(−,RT₂), the preprojective targets receive zero Hom. The other targets have zero Ext¹ from the retained preprojectives and tubes. These are the ordinary two-arrow preprojective, tube and preinjective Hom–Ext relations. Thus both Hom tests are exact on all sequences of retained objects, by adjunction. Iterated source reflection identifies the preprojective category fully and exactly with this tail. For the regular category one may identify the retained simple parameters with k by a bijection and use primary decomposition on finite k[t]-modules, as in the [full regular category criterion](2026-11-28-022747-the-full-regular-category-and-the-projective-kronecker-pencil.md).

In the wild construction replace T_m,S_m on kᵐ by any two operators on a finite vector space V. The graph construction gives a fully faithful exact functor from free-algebra modules. A map of quotient representations is determined on the source and has to intertwine the two operators by preservation of their graphs. Exactness follows from the two exact rows of graph inclusions on a short exact sequence of operator modules. The lower submodule slope bound, all the reflections, and the uniform lifting from LT₁ proved above apply to every V. Writing W_n(V) for the reflected quotient, its presentation by copies of P_n and P_(n+1) is functorial in V. A surjection V→V″ gives a split surjection on the P_(n+1)-terms. Since every map LT₁→W_n(V″) lifts through that term, Hom(T₁,−) is exact after applying J.

For the second test enlarge n until s_(n−2) is above the finite quotient slope bound for the nonpreprojective part U of RT₂. Every indecomposable summand of W_n(V) has slope s_n<λ₊: both it and its complement have slope at least the common slope. No summand is preprojective, so Hom from W_n(V) to the preprojective part of RT₂ vanishes. For U one has

    D Ext¹_K(W_n(V),U) ≅ Hom_K(U,W_(n−2)(V)) = 0.

Here D in the formula denotes k-linear dual. The isomorphism is the two-vertex Coxeter functor formula and can be read directly from the quiver resolution. For a source M=(M₁,M₂;α_j), dualizing the quiver Hom–Ext differential gives tuples s_j:U₂→M₁ with Σ α_j s_j=0 and Σ s_j u_j=0, where u_j are the arrows of U. The first identity gives a map U₂→L=ker(M₁³→M₂), with coordinates s_j. The second says its three composites with u_j define a map from U₁ into the kernel of the joint map L³→M₁ formed by coordinate projections. These two maps are precisely a morphism from U to the twice inverse-reflected M. For M=W_n(V) this gives W_(n−2)(V). The slope bound proves the vanishing. Applying the long exact sequence with target U and then adjunction proves Hom(−,T₂)-exactness on the entire free-algebra image.

In particular a finite collection of prescribed Hom tests cannot destroy the wild embedding, even when one simultaneously requires lifting in both arguments. The proof changes the embedding to accommodate the given test objects.

## Finitely presented functors and idempotent corners

One can prescribe any finite list of finitely presented k-linear functors on mod A, covariant or contravariant, and make all of them exact on the chosen embeddings. For a covariant functor E with a presentation by representables, write its defining arrow as a:T₀→T₁. There is an objectwise exact sequence of functors

    0 → Hom(coker a,−) → Hom(T₁,−) → Hom(T₀,−) → E → 0.

It suffices to include the three indicated modules among the covariant tests. On any retained short exact sequence, the three columns of representable values are exact; taking cokernels twice shows that the column for E is exact. Dually the kernel of the defining arrow supplies the third test for a contravariant functor. Finite direct sums accommodate all prescribed tests simultaneously.

On the free-algebra copy the dimension of each prescribed functor is a fixed integer multiple of dim V, independent of the two operators. For a covariant representable this follows from the functorial presentation by copies of P_n,P_(n+1) and the vanishing from the nonpreprojective part of the left adjoint. For a contravariant representable use the zero Hom into the preprojective part of the right adjoint, followed by the hereditary Euler formula for the other part where Ext¹ vanishes. On the regular copy the same conclusion holds with total quasi-length in place of dim V. Only preprojective sources and preinjective targets contribute to the corresponding Hom spaces there; their dimensions are given by the hereditary Euler pairing. The assertion for a presented functor follows by the alternating sum in its resolution. In particular the same finite family of functors has identical dimensions on all operator pairs of any given size inside the one wild embedding.

Consequently strict wildness passes along a k-linear fully faithful additive functor between finite module categories if its underlying vector-space functor is finitely presented: the composite with the chosen free-algebra embedding is exact. For instance a strictly wild idempotent corner eΛe forces Λ strictly wild. From right eΛe-modules use coinduction Hom_(eΛe)(Λe,−), which is fully faithful because restriction by e recovers the original module. Its underlying vector-space functor is representable by a finite module. In the finite-bimodule definition of strict wildness the composite also has a finite right-free model. For this detail take the fully faithful exact copy of the three-arrow Kronecker module category in the free-algebra category and compose. The functor on this finite-dimensional path algebra is tensor by its value on the regular module, projective on the right by exactness. Following it by the standard three-arrow construction (identity and two arbitrary operators) gives a finite right-free bimodule over the free algebra, by decomposing the intermediate right projective into vertex projectives.

## Canonical implications

The thresholds give a functor-category formulation of the remaining implication of Démonet. It is enough to force a positive z(G,B) from brick-infinitude for some finite generator and brick. Conversely, if such positivity follows, a witness of projective dimension one can be chosen after any prescribed finite set of tests has been included in the generator. Infinitely many isolated bricks alone do not yet supply that witness.
