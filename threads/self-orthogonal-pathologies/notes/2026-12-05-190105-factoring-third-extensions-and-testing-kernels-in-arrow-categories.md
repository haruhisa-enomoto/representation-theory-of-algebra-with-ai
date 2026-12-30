# Factoring third extensions through a module of projective dimension two

Date: 2026-12-05T19:01:05+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

Let A be a finite-dimensional algebra over a field. Let M be a finite self-orthogonal module of projective dimension at most three. Suppose a module S of projective dimension at most two satisfies

    Extⁱ(S,S⊕M)=0 for i≥1,       Extⁱ(M,S)=0 for i≥2.

If for each simple N the Yoneda product

    Ext²(S,N) ⊗ₖ Ext¹(M,S) → Ext³(M,N)

is surjective, the classes of the distinct indecomposable summands of M generate a free direct summand with that basis in K₀(per A). In particular their number is at most the number of simple A-modules. These hypotheses involve only a common auxiliary module and finitely many extension spaces.

For each indecomposable summand Mᵢ of M choose an extension 0→Sᵢ→Fᵢ→Mᵢ→0 where Sᵢ is a sum of copies of S and the components of the extension give a basis of Ext¹(Mᵢ,S). Then Hom(Sᵢ,S) maps onto Ext¹(Mᵢ,S), so Extⁱ(Fᵢ,S)=0 for i≥1. The long exact sequences give Extⁱ(S,Fⱼ)=0 and Extⁱ(Fᵢ,Mⱼ)=0 in those degrees, and hence Extⁱ(Fᵢ,Fⱼ)=0. The sequence for Hom(−,N) identifies Ext³(Fᵢ,N) with the cokernel of Ext²(Sᵢ,N)→Ext³(Mᵢ,N). Its image is exactly the span of the products for Mᵢ. The product for M is diagonal in its source summands in the sense that restriction to each Mᵢ is the corresponding product; individual classes on one summand can be extended by zero. The stated surjectivity therefore kills Ext³(Fᵢ,N) at every simple N. Since pd Fᵢ≤3, the minimal projective resolution gives pd Fᵢ≤2.

Let T be a basic version of S⊕⊕ᵢ Fᵢ. It is self-orthogonal of projective dimension at most two. Bounded complexes of objects in add T embed fully faithfully in per A under totalization. Indeed the comparison of morphisms is an isomorphism for two stalks and their shifts by self-orthogonality and vanishing of negative extensions, then for bounded complexes by successive triangles. Under this embedding each Mᵢ is the image of the two-term complex Sᵢ→Fᵢ. These complexes are distinct indecomposable presilting summands in Kᵇ(add T), since full faithfulness preserves their Hom spaces and their local endomorphism rings. Identify add T with the finite projectives of its endomorphism algebra. The two-term independence theorem makes their classes primitive as a family in K₀(Kᵇ(add T)). The projective-dimension-two independence theorem makes the latter lattice a free direct summand of K₀(per A), on the basis of the indecomposable summands of T. Composing the two split injections proves the claim over every field. [Integral independence in three consecutive projective degrees](2026-12-04-050330-integral-euler-tests-over-arbitrary-fields.md)

## The top extension between two arrows

Let B have global dimension at most two and let A be the algebra of arrows of finite B-modules, the tensor product with the path algebra of one arrow. Use covariant diagrams or take the opposite algebra for right modules. For f:X→Y and g:X′→Y′ there is a natural isomorphism

    Ext³_A(f,g) ≅ Ext²_B(ker f, coker g).

In particular pd_A f≤2 exactly when pd_B ker f≤1, and id_A f≤2 exactly when id_B coker f≤1. These statements include the zero kernel and cokernel.

The standard vertex and arrow presentation writes the derived Hom as the fiber of RHom_B(X,X′)⊕RHom_B(Y,Y′)→RHom_B(X,Y′), with difference g·−−·f. One obtains this presentation by resolving f using the two exact inductions X↦(X→X), Y↦(0→Y), and the induced arrow term (0→X). This also gives gl.dim A≤3. Its top cohomology is the cokernel of the difference on Ext². Restriction to ker f makes Ext²_B(X,Y′) surject onto Ext²_B(ker f,Y′), with kernel the image of Ext²_B(Y,Y′). Indeed Ext² maps onto restriction to every submodule in the first argument, by vanishing of Ext³, so one can factor f through its image in the two short exact sequences. In the resulting quotient the image of postcomposition by g is exactly the image of Ext²_B(ker f,X′), again by that surjectivity. Passing from Y′ to coker g in the second argument now gives the displayed answer, using the same two exact sequences for g and right exactness of Ext² in its second argument. Testing on (0→N) and (N→0) for arbitrary B-modules N proves the two dimension criteria. Thus a family consisting of monomorphisms satisfies the sharp bound 2n(B), as does one consisting of epimorphisms. Each of these subfamilies has at most 2n(B) members even inside a mixed family. In an infinite family, all but finitely many f must simultaneously have pd_B ker f=id_B coker f=2.

## A test using injectives on the kernels

For a finite self-orthogonal family of arrows fᵢ:Xᵢ→Yᵢ, choose an injective B-module I satisfying Extⁱ_B(I,Yⱼ)=0 for i>0 and all j. For Kᵢ=ker fᵢ let Kᵢ⁰ be the intersection of the kernels of all maps Kᵢ→I, with intersection Kᵢ when there are no such maps. If pd_B Kᵢ⁰≤1 for every i then the family classes are primitively independent, so its size is at most 2n(B). Dually one can use projectives mapping into the cokernels. Neither monicity of fᵢ nor injectivity of Yᵢ is required.

Take S=(0→I), of projective dimension at most two and injective dimension at most one. The latter follows either from the Hom fiber or the injective coresolution with terms (I→I) and (I→0). Its derived Hom into fⱼ is RHom_B(I,Yⱼ). The same fiber and injectivity of I identify Ext¹_A(fᵢ,S) with Hom_B(Kᵢ,I). More explicitly, extend a basis of Hom_B(Kᵢ,I) along Kᵢ⊂Xᵢ to a map uᵢ:Xᵢ→I^{mᵢ}. The arrow (fᵢ,uᵢ):Xᵢ→Yᵢ⊕I^{mᵢ} is the universal extension Fᵢ used above, up to a common sign on the basis. Its kernel is Kᵢ⁰. The top-extension formula gives pd_A Fᵢ≤2, so the lattice argument applies. In particular it suffices that I cogenerate all the Kᵢ. For a possible oversized family, the sum of one copy of every indecomposable injective satisfying the displayed perpendicularity must leave a residual kernel of projective dimension two on some member. The dual construction gives the corresponding obstruction on the other side.

Here is a case in which the test handles arrows of both projective and injective dimension three. Write H=k(1→2→3→4→5), and let [a,b] denote the interval representation with identity arrows between a and b. Over H take h:[3,4]→[2,3], the identity at vertex 3 and zero elsewhere. Its kernel is the simple at 4 and its cokernel the simple at 2. The two intervals have scalar endomorphisms and zero first self-extensions. The map spans the Hom from its source to its target, and their first extension vanishes by the resolution P₅→P₃ of [3,4]. The arrow Hom fiber therefore shows h is self-orthogonal and its endomorphism ring is k.

Let J be the path algebra of a finite acyclic quiver, let B=H⊗J and take a finite self-orthogonal family of J-modules Z. Use the arrows h⊗Z in mod B, with tensor products over the ground field. The Künneth formula gives self-orthogonality. Use I=[1,4]⊗D(J) with the injective cogenerator in the J factor. It cogenerates the kernels since [1,4] contains the simple at 4. All derived Hom from I to the targets vanish since RHom_H([1,4],[2,3])=0 by the resolution P₅→P₁. Thus the injective test applies. If Z is a simple at an interior vertex of an equioriented line, it has projective and injective dimension one. Künneth then gives projective dimension two for the kernel and injective dimension two for the cokernel of h⊗Z. Such arrows have projective and injective dimension exactly three over the arrow algebra. Arbitrarily many can occur by taking nonadjacent interior vertices on a sufficiently long line.
