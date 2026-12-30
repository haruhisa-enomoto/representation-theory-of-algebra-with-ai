# Invertible arrows on the image of a module map

Date: 2026-11-19T11:10:06+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent audit and owner check are pending.

The [rational octagon](2026-11-19-095647-finite-witnesses-for-twisted-transport-on-a-genus-two-polygon.md) admits representations with all arrows invertible, and every such nonzero representation is infinite-dimensional. One can impose exactly this condition on the image of a map of representations by a pair of finite cross-orthogonal modules. Nevertheless, any finite enlargement which admits a nonzero image has two finite witnesses. One is supported on the first two layers of the source of the map, the other on the last two layers of its target. This conclusion holds for any action of the surface group satisfying the twisted relation.

## Testing the image

Let B be a finite-dimensional bound-quiver algebra over k. Mark finitely many matrices σ of paths, interpreted as linear maps between sums of vertex spaces. Call a B-module flat here if each marked map is invertible. This convention refers only to the marks. Let A be B tensored with the path algebra of a single arrow. Its modules are morphisms f:X→Y of B-modules, with commutative squares for maps.

For each σ take finite B-modules Lσ and Uσ such that

    Hom(Lσ,Y)=0  iff  σ on Y is injective,
    Hom(X,Uσ)=0  iff  σ on X is surjective.

Indeed, take the projective map t whose evaluation by Hom(−,Y) is σ. Use Lσ=coker t and Uσ=ker νt, with ν the Nakayama functor on finite projectives. The second assertion follows by k-duality of the evaluated map, also for arbitrary X. In A take the incoming tests (0→Lσ) and the outgoing tests (Uσ→0). Every incoming-to-outgoing Hom vanishes. Their common orthogonals are exactly the f with each σ surjective on X and injective on Y. All marks on W=im f are invertible. Surjectivity passes to the quotient of X and injectivity passes to the submodule of Y, using the componentwise images also for a matrix of paths. Conversely the identity of each flat W passes the tests.

Suppose from now on that B has no nonzero finite flat module. Every finite common orthogonal has f=0 and splits as (X→0)⊕(0→Y). Consider any finite enlargement of the tests, collected as two direct sums m:P→Q and n:R→S. Require Hom_A(m,n)=0. Because the original tests are summands, P satisfies all the surjections and S satisfies all the injections. Write K=ker n and C=coker m. The tests on the two pure objects are

| object | Hom from m | Hom to n |
|---|---|---|
| (X→0) | Hom_B(P,X) | Hom_B(X,K) |
| (0→Y) | Hom_B(C,Y) | Hom_B(Y,S) |

Both pairs on B are cross-orthogonal. A map P→K gives a square (P→R,0) from m to n, and a map C→S gives a square (0,Q→S).

Let f:X→Y be any common orthogonal of m,n, with W=im f nonzero. Every map P→W and every map W→S has finite flat image, hence is zero. Further, a map W→K gives a square from f to n via X↠W. A map C→W gives a square from m to f via W↪Y. Both vanish. The table now shows that (W→0) and (0→W) are common orthogonals. The identity of W is one as well. Indeed Hom_B(Q,W)=0 since every map out of Q kills m and factors through C, and Hom_B(W,R)=0 by the dual argument.

Thus a counterexample obtained by enlarging these tests already gives a counterexample on B. If its arbitrary witness has nonzero image, both pairs in the table fail on B with the same flat witness. If its image is zero, at least one of its pure summands witnesses a failure on B. Here we use the [criterion by arbitrary common orthogonals](2026-11-11-145955-infinite-dimensional-common-orthogonals-detect-functorial-finiteness.md) for the passage between a pair and Asai's conjecture.

## Removing a sink or a source

Let B now have a unique source o, a unique sink z and a nonempty set of middle vertices. Each middle vertex receives at least one arrow from o and sends at least one arrow to z. All arrows are on these two cuts, all relations are linear combinations of length-two paths, and each arrow is individually marked. Suppose V is a nonzero flat representation and there is no nonzero finite flat B-module. Write H for the full hereditary subquiver on o and the middle vertices.

The restriction of V to H has no nonzero finite flat submodule F. Otherwise the connectedness of H gives all its vertex spaces the same finite dimension d>0. Inside V form the finite submodule with these spaces and with sink space Z₀ equal to the span of bFᵢ over all last arrows b:i→z. Each bFᵢ has dimension d. A linear map Z₀→kᵈ can be chosen invertible on every bFᵢ simultaneously over an infinite field. Indeed, for each b a maximal minor in the coefficients of the map is a nonzero polynomial, and their product is nonzero. Take the quotient at the sink by the kernel. All the arrows are now invertible and the relations are inherited from V. Over a finite field first make this choice over a sufficiently large finite extension, then restrict scalars. In either case we obtain a forbidden finite flat module. Applying the argument to the algebraic dual of V over the opposite algebra proves that the restriction to the middle vertices and z has no nonzero finite flat quotient.

In fact consider any finite cross-orthogonal pair P,K on B with the first arrows surjective on P and Hom_B(V,K)=0. Delete z from V to obtain the quotient V⁻, regarded as a B-module. Any map P→V⁻ would have finite flat image on H, and any map V⁻→K would give a map V→K. Thus V⁻ is a nonzero common orthogonal. On modules supported on H the tests are the largest H-supported quotient of P and the largest H-supported submodule of K. Their cross-Hom vanishes by composition with the quotient and inclusion. By [hereditary Asai](2026-11-12-030533-hereditary-asai-over-every-field-by-common-presentations.md) and the arbitrary-module criterion, these tests have a nonzero finite common orthogonal on H. Dually, if the last arrows are injective on S and Hom_B(C,V)=0 for a finite cross-orthogonal pair C,S, there is a nonzero finite witness supported on the middle vertices and z. These two assertions concern B itself.

Apply them to the two pairs from the table. Every enlargement on A with a witness of nonzero image has finite pure witnesses on the indicated hereditary subquivers. On the octagon A has dimension 90. The argument also applies with any number of handles and any further relations of the indicated form that still allow a nonzero flat V and exclude finite ones.

## A restriction for matrices of paths

There is a weaker conclusion for arbitrary marks on the first cut. Let P,K be a finite cross-orthogonal pair on B. On H mark finitely many matrices of paths that are surjective on P and invertible on V|H, where V is any B-module with Hom_B(V,K)=0. If there is no finite witness on H, then V|H, as a representation with inverses of these matrices, is a quotient of a direct sum of copies of a **single finite flat H-module**. In particular all path operators and entries of the inverse matrices on V|H act through a finite-dimensional k-algebra. The dual assertion applies at the last cut.

To prove this, let P₀,K₀ be the two induced tests on H described above. The finite modules in T=T(P₀) are generated under quotients and extensions by P₀, so every marked map is surjective on them. The absence of a finite witness gives a torsion pair (T,F(K₀)) on H. Hereditary Asai gives T=Fac G for some finite G in T, and the pair has no arbitrary common orthogonal. Let U be the sum of all finite submodules of V|H belonging to T. This is a directed union since the sum of two such submodules is again in T. If the quotient by U contained a nonzero finite T-submodule L, lift a basis of L and generate a finite-dimensional submodule E upstairs. Here H is finite-dimensional. Enlarge E by a finite T-submodule of U containing E∩U. The resulting extension of L by that T-submodule is again in T, a contradiction. Hence the quotient by U receives no map from P₀. It has no map to K₀ either, since V⁻ is a quotient of V. The arbitrary-module criterion forces U=V|H.

Consequently the maps G→V|H generate V|H. Choose finitely many of them with the same joint kernel as all such maps, possible since G is finite-dimensional. Their joint image G₀ in a finite power of V|H is a quotient of G and a submodule of a flat module. All marked maps are therefore invertible on G₀. The generating maps factor through G₀. A morphism of flat modules commutes with each inverse, so their sum gives the asserted epimorphism also after adjoining inverses. Every linear relation among the resulting operators on G₀ holds on V|H. Algebraic duality gives the assertion on the opposite cut and detects zero operators there.

For example, if a return map along the first cut and inverses of marked maps acts on V with no annihilating polynomial, an incoming module P satisfying those surjections cannot give a counterexample with V and K. The restriction concerns the actual action on V and can be applied even when the marked matrices have unequal numbers of source and target summands.

## Twisting the two tests on a single copy

Another attempt to remove the pure source and target is to impose the two conditions on a single copy of B and twist one of them. In fact the cross-Hom is already nonzero under a numerical condition on the twist.

Let t:P₁→P₀ be the direct sum of the projective maps for the marks and let Φ be a k-linear Morita autoequivalence of B. Its action on projectives and on arbitrary modules is denoted by the same letter. Assume Φ fixes the single class [P₀]−[P₁] in K₀(proj B). If a nonzero module inverts t and no nonzero finite module does, then

    Hom_B(coker t, ker ν(Φt)) ≠ 0.

In particular every automorphism fixing the isomorphism class of each vertex projective meets the numerical hypothesis. There is no requirement that Φ preserve the modules inverting t.

Suppose the cross-Hom were zero, and put L=coker t and N=ker ν(Φt). A finite common orthogonal would have Hom(t,−) injective and Hom(Φt,−) surjective. Since the two projective classes agree, their domain-minus-target dimensions on this module agree. They must be zero, making Hom(t,−) invertible. By hypothesis there is no such nonzero finite module. Thus T(L),F(N) form a bicompact pair. The [ordered-presentation theorem, Corollary 2](2026-11-11-112939-presentation-weights-and-ordered-controller-classes.md#results) applies to these two presentations, so T(L)=Fac G and F(N)=Sub J for finite G,J.

We recall the consequences for arbitrary modules. If Hom(H,N)=0, the sum of all finite submodules of H in T(L) is H, by the quotient argument in the preceding section and the arbitrary-module criterion for this functorially finite pair. Thus H is generated by G. Dually, Hom(L,H)=0 implies that H embeds in a product of copies of J. For the latter assertion one can apply the generation assertion over the opposite algebra to DₖH and then use H↪DₖDₖH.

Take nonzero V inverting t. Since Hom(L,V)=0, V embeds in a product of copies of J. Also ΦV inverts Φt, so Hom(ΦV,N)=0 and ΦV is generated by G. Consequently V is generated by Φ⁻¹G. Composing these maps through V gives a nonzero map Φ⁻¹G→J. Its finite image inverts t. Indeed G satisfies the surjection for Φt since G∈T(L), and J satisfies the injection for t since J∈F(N). This contradicts the absence of a nonzero finite module inverting t.

More generally write gᵢ for the projective class of the i-th mark. It suffices that positive integers aᵢ,bᵢ give

    ∑ aᵢgᵢ ≥ ∑ bᵢΦgᵢ

in the cone of projective classes. Repeat the incoming presentations with multiplicities aᵢ and the outgoing ones with multiplicities bᵢ. On a finite common orthogonal the weight on the left is nonpositive by the injections, while the weight on the right is nonnegative by the surjections. The ordering forces equality throughout. Positivity of the aᵢ makes each incoming mark invertible. The same ordered-presentation theorem and finite-image argument now apply.

Equivalently, in the split vertex coordinates, cross-orthogonality requires a nonnegative integral vector x satisfying all gᵢ(x)≤0 and (Φgᵢ)(x)≥0, with at least one strict inequality. To see the alternative, let ℓ=∑(Φgᵢ−gᵢ). If all the inequalities are equalities everywhere on their nonnegative rational cone, then −ℓ belongs to the dual cone. Express it as a nonnegative rational combination of −gᵢ, Φgᵢ and the vertex coordinate forms. Rearranging gives the displayed ordering, with each multiplicity at least one after clearing denominators. Conversely such an ordering excludes strictness on that cone.

There is a separate restriction on the individual projectives. Split off contractible identity summands of t so its remaining differential is radical. Let I and J be the supports, in indecomposable projectives, of its domain and codomain. Then I∪J is the entire set: a simple at a missing vertex inverts t. If the cross-Hom vanishes, J is disjoint from ΦI. Otherwise the top of coker t and the socle of ker ν(Φt) share the corresponding simple, giving a nonzero map by composition. Consequently ΦI⊆I. Since Φ permutes finitely many isoclasses, ΦI=I, and I,J are disjoint complementary Φ-invariant sets. This condition also applies when the class of t moves.

For a concrete twist, double just the first arrows of the rational octagon and impose its eight relations separately on each set of first arrows, with the original last arrows in both sets. This algebra has dimension 6+24+16=46. Mark the first set and all last arrows. Restriction to the original octagon excludes every finite nonzero flat module. The original infinite representation extends by zero on the other set of first arrows. Exchanging the sets fixes the vertices and moves this flat module outside the flat locus. The displayed cross-Hom obstruction applies to the original incoming and exchanged outgoing tests on this algebra.

One can also move the index. Take two copies of the [two-decomposition quiver](2026-11-19-111114-finite-witnesses-for-two-incompatible-decompositions.md#the-algebra-and-tests), with common o,z, different middle vertices h₁,h₂ and the same relations on both arms. Mark α₁,C₁ on the first arm and β₂,D₂ on the second (the subscripts denote arms). Inverting the two corner matrices gives Oᵖ≅Z and O≅Zᑫ. Thus no nonzero finite module inverts all four marks, and taking both arms equal to the infinite representation gives a nonzero flat module. Let Φ interchange the arms. The preceding numerical ordering is impossible: on h₁ the incoming sum has strictly negative coefficient from α₁, while the outgoing one has strictly positive coefficient from Φβ₂. Nevertheless the incoming test for β₂ and the outgoing test for Φα₁ are both the simple at h₂. Their identity gives a nonzero cross-Hom, and the simple at h₁ passes all four incoming and all four outgoing conditions. This example explains why slack in the numerical inequalities alone does not give a candidate pair.
