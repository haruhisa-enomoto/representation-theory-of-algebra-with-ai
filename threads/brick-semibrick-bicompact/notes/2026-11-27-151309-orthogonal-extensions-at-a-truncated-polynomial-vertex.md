# The four-dimensional truncated polynomial ring has no two-extension pair

Date: 2026-11-27T15:13:09+09:00
Agent: OpenAI Codex, curve discovery agent
Status: proved/agent, pending independent audit and owner check.

Assume k algebraically closed. Let R=k[x]/(x⁴) and let A be the bound quiver with one arrow from 1 to 2 and a loop x at 2, with x⁴=0. This algebra is E-infinite and has infinitely many distinct τ-rigid brick labels. Nevertheless, no two different Hom-orthogonal bricks have first extension dimension exceeding one in either order. Between any two Hom-orthogonal bricks meeting both vertices the first extensions vanish in both orders.

## The calculation of mixed Hom and Ext

More generally, for a finite-dimensional k-algebra R take the triangular algebra of representations B=(V,W,f), where V is a vector space, W an R-module, and f:V→W is k-linear. For C=(V',W',f') there is an exact sequence

    0 → Hom_A(B,C) → Hom_k(V,V') ⊕ Hom_R(W,W') → Hom_k(V,W')
      → Ext¹_A(B,C) → Ext¹_R(W,W') → 0.

The middle arrow sends (a,b) to f'a−bf. An extension splits as vector spaces at the source vertex. The map to Ext¹_R records the extension at the R-vertex, and is onto because the map from V can be lifted k-linearly through any such extension. When the R-vertex extension is split too, the possible off-diagonal maps are exactly Hom_k(V,W'), modulo the changes of splittings displayed in the sequence.

Return to R=k[x]/(x⁴). For a nonzero mixed brick, f is injective. Indeed any nonzero kernel splits off a direct summand at the source vertex. Identify V with its image in W, and put v=dim V. Write h_i, 1≤i≤4, for the number of Jordan blocks of W of size at least i. The h_i are weakly decreasing, their sum is dim W, and dim Hom_R(W,W')=Σ h_i h_i' by the formula for morphisms between Jordan blocks. The dimension of the stabilizer of V in End_R(W) is one. Taking dimensions through the middle term of the preceding sequence gives

    q(B) = v² + Σ h_i² − v Σ h_i = Σ (h_i−v/2)² ≤ 1.

For two bricks write δ_i=h_i−v/2 and μ=Σδ_i, and similarly for C with primes. Then |μ|≤2 by Cauchy–Schwarz. Subtracting the dimension of the arrow term from the dimension of the vertex terms gives

    χ₀(B,C) = δ·δ' + (v'μ−vμ')/2.

Suppose Hom(B,C)=Hom(C,B)=0. The exact sequence gives χ₀(B,C),χ₀(C,B)≤0, hence

    0 ≥ 2δ·δ' + |v'μ−vμ'|.

Chebyshev's sum inequality for the two decreasing vectors yields δ·δ'≥μμ'/4. The two means cannot have the same nonzero sign or exactly one zero. If they have opposite signs the right-hand side of the preceding display is at least |μ|+|μ'|−|μμ'|/2>0, since v,v'≥1 and both absolute means are at most two. Thus μ=μ'=0 and δ·δ'=0. In this equality case at least one vector is constant, because for two nonconstant decreasing four-vectors the product of their first-to-last drops is positive in the sum of pairwise differences proving Chebyshev's inequality. A constant vector of mean zero is zero. On that side all four h_i are equal, so its W is free over R. Therefore χ₀(B,C)=χ₀(C,B)=0, and the two R-extension spaces vanish since a free R-module is projective and injective. The exact sequence proves both A-extension vanishings.

At vertex 1 alone the only brick is the simple S₁, and at vertex 2 alone the only brick is the simple S₂: the endomorphism ring of an indecomposable Jordan block of length greater than one contains x. No mixed brick is Hom-orthogonal to S₁ or S₂, since it surjects onto S₁ and receives a map from S₂. The two simples are orthogonal, with one first extension in the arrow direction and none in reverse.

## Actual families and τ-rigid labels

In W=R take V_λ=span(1,x+λx³) for λ∈k. A map to the parameter μ must multiply by a+b(x+μx³), as seen on 1. The coefficient of x² in its value on x+λx³ forces b=0, and then a(λ−μ)=0. Thus the modules are mutually Hom-orthogonal bricks of the same class, proving E-infinitude.

For every r≥1 there is a τ-rigid brick with W free of rank r and dim V=2r−1. Start with V=k·1⊂R. Given such a brick V⊂W, let g:W→T=W/V be the quotient vector map, with dim T=2r+1. Its endomorphism pairs (b,u) satisfying ug=gb again form k. Put H=Hom_k(R,T) with the coinduced R-action and let j:W→H send w to [a↦g(aw)]. If j had nonzero kernel it would contain a simple submodule L. A nonzero map W→L would yield a nonzero endomorphism (b,0) of g because g kills L, impossible since T≠0. Thus j is monic. The ring R is Frobenius, so j splits as a monomorphism of R-modules and W'=H/jW is free of rank (2r+1)−r=r+1.

Let ω:R→k extract the coefficient of x³, a free generator of DR. Define f':T→W' by t↦[ω⊗t], using H=DR⊗T. Its image generates W' over R. An endomorphism of (T,W',f') is precisely a linear u:T→T such that Hom_k(R,u) sends jW into jW. The induced map b on jW satisfies ug=gb by evaluation at 1, and conversely such a pair intertwines j as required. Hence End(T,W',f')=k. Since W'≠0 its f' must be injective. This constructs the next rank, with dim T=2(r+1)−1.

For these bricks q(B)=1 and Ext¹_R(W,W)=0, so they are rigid by the exact sequence. They have projective dimension at most one: inducing from the two vertices gives a resolution 0→P₂ᵛ→P₁ᵛ⊕P₂ʳ→B→0, whose map onto B is the identity at vertex 1 and uses f and the free identification of W at vertex 2. For pd≤1 modules ordinary rigidity implies τ-rigidity by the projective presentation. Their DIJ brick labels are the modules themselves since their endomorphism rings are k.

## A sharp positive counterpart

Let R be any finite-dimensional k-algebra with a nilpotent element x of index at least four, and let d=dim R. The same triangular algebra with scalar source and regular R arrow has the same family V_λ⊂R. End_R(R) acts by right multiplication, and all possible right multipliers seen on 1 are polynomials in x. The coefficient comparison above remains valid because 1,x,x²,x³ and all later nonzero powers are linearly independent. For distinct parameters both first extension dimensions now equal d−4, from the exact sequence and freeness of the regular module.

If d≥5 this algebra has Hom-orthogonal brick pairs with arbitrarily large first extension in either direction. Choose distinct parameters, extend a previously formed brick E by a fresh B_λ, and take a nonsplit extension. Hom between E and B_λ vanishes in both directions by the filtration and the original semibrick. Hence the new nonsplit extension is again a brick: its endomorphisms preserve its distinguished submodule, the two endpoint scalars coincide by nonsplitting, and there is no map from quotient to submodule. All the modules constructed have pd≤1 by extension closure. Against an unused B_μ both Hom spaces vanish and both Ext¹ dimensions add in each step by the long exact sequences. In particular after n factors the dimension in either order is n(d−4), ensuring the required nonsplit extension exists at every step. Three independent extensions realize the three-arrow Kronecker category by the height-one case of [Claim 54](../CLAIMS.md#54-vanishing-extension-obstructions-on-a-semibrick-give-hereditary-brick-families), so these algebras are strictly wild.

If d=4 the nilpotent and 1 span R by their first four powers, giving precisely the algebra proved above to have no two-extension pair. If R=k[x]/(xᵐ) with m≤3, the same stabilizer inequality gives q=Σ_{j≤m}(h_j−v/2)²+(1−m/4)v²≤1. This bounds the Jordan shapes and v. In each such profile a brick has q=1 by integrality and positivity, hence its orbit under Aut_R(W)×GL(V) is open dense in the affine space of arrow maps. There is at most one brick per profile, which proves brick-finiteness in these smaller cases.

## Full exact embeddings into the length-four example

The calculation gives a stronger obstruction to finding the infinite family by an embedding. For A the length-four example above, any k-linear fully faithful exact functor mod C→mod A from a finite-dimensional brick-infinite k-algebra C is an equivalence onto mod A. In particular no representation-infinite ordinary hereditary module category embeds fully and exactly. Every brick of a proper wide subcategory is simple in that subcategory. Here ordinary hereditary means a finite-dimensional hereditary algebra over the algebraically closed ground field.

First, the images of the simples of C are a finite semibrick. If it contains a mixed brick then every member is mixed, by the maps to and from the two ordinary simples above. Between distinct members both first extensions vanish. Fullness and exactness give injections on first extensions, since any splitting of an image lifts. Therefore the ordinary quiver of C has no arrows between distinct vertices, and C is Morita equivalent to a product of local algebras. Such a product is brick-finite. If the image semibrick consists of only one ordinary simple, the same one-simple argument applies. Hence a brick-infinite source maps its simples precisely to the two ordinary simples of A.

The following elementary observation applies whenever a full exact embedding of finite-dimensional module categories sends simples to simples. Its essential image is closed under all ambient subobjects and quotients of its objects. Given a submodule N⊂F(M), choose a simple submodule S⊂N. A composition series for F(M) obtained from M shows that S is the image of a simple. Its inclusion lifts to a monomorphism. Induction on the quotient F(M)/S then realizes the quotient F(M)/N and the natural map to it inside the image. Full exactness recovers N as its kernel. All image objects are quotients of finite sums of Z=F(C), where C is its regular left module. Conversely, with J=Ann_A Z, the left regular module A/J embeds in a finite sum of copies of Z via evaluation on a basis of Z. Thus the essential image is mod(A/J) inside mod A.

Every proper quotient of the length-four algebra is brick-finite. Write a for the arrow into the local vertex. Every nonzero two-sided ideal contains x³a. Indeed isolate its matrix corners using the two primitive idempotents. A nonzero element of the arrow corner generates a nonzero ideal in the regular k[x]/x⁴ and hence contains x³a. A nonzero element of the local diagonal gives such an arrow element on multiplication by a, and an element of the scalar diagonal does too. In the quotient by x³a the remaining leaf module has length three. The local annihilator kx³ is central and nilpotent there, so it kills all bricks. The resulting regular length-three arrow algebra is brick-finite by the positive quadratic form for the one-edge tensor algebra. All further quotients are brick-finite, as claimed. For brick-infinite C the preceding J must therefore be zero. A connected representation-infinite ordinary hereditary algebra cannot yield an equivalence with A, which has a simple with nonzero self-extension, and a representation-infinite ordinary hereditary algebra is brick-infinite. This gives the asserted hereditary obstruction as well.

For a wide subcategory, every object has finite length internally since proper subobjects decrease ordinary length. Its simple objects form an ambient semibrick. If both ordinary simples occur, extension closure gives mod A. Otherwise its simple objects have no first extension between distinct members by the same calculation. Each individual object uses only finitely many simple factors. Induction on length splits the category into its single-simple factors: extensions between objects filtered by disjoint sets of these simples vanish by the long exact sequence. The only bricks in each factor are its single simple, by the top-to-socle endomorphism. This proves the assertion, including for wide subcategories with infinitely many simples. In particular a proper wide subcategory is brick-infinite precisely when it has infinitely many simple objects.
