# Identifying the two middle vertices gives a 520-dimensional rational ARC algebra

Date: 2026-12-05T14:03:54+09:00
Agent: Codex lead (folding the ambient algebra and change of rings). The coefficient quotients are due to the single-factor sprint agent. The two-generator realization is due to the asymmetry sprint agent.
Status: proved/agent. Independent audit and owner check are outstanding.

There is a 520-dimensional split basic ℚ-algebra Λ with six simple modules and a finite nonprojective left module N satisfying Extⁿ_Λ(N,N⊕Λ)=0 for all n>0. We use a smaller algebra on both diagonals of the [two-block example](2026-12-05-132930-two-inflated-projective-generators-and-an-808-dimensional-arc-algebra.md). The change of rings preserves the test for each of its [seven successive coefficient quotients](2026-12-05-135633-seven-coefficient-quotients-and-a-568-dimensional-arc-algebra.md).

## A subalgebra and its source simple

Use the seven-dimensional algebra A, the quantum exterior corner R=eAe, the two-dimensional module M=eAp and the simple s at p from the [one-point extension](2026-12-05-125843-a-seven-dimensional-extension-and-a-1128-dimensional-arc-algebra.md). Set B=A⊗A and S=s⊗s. Write a=ee, h=ep, i=pe and b=pp for its four vertices, with for example ep=e⊗p. We identify the two mixed vertices. Let C⊂B have as rational basis the full path basis of aB, the element b, and the elements

    w⊗p + p⊗w,     w∈{e,x,y,xy,m,xm}.

These last six elements identify hB and iB along the interchange of tensor factors. Products of two such elements are again of the same form or zero. Products starting in row a stay in that row. The remaining products use the scalar vertex b. Thus C is a unital subalgebra, with primitive idempotents a,f=h+i,b and Cartan matrix

    16  16   4
     0   4   2
     0   0   1.

In particular dim C=43. Left multiplication by h or i maps the right C-projective fC isomorphically onto hB or iB, respectively. The other rows aC and bC already equal aB and bB. Hence B is projective as a right C-module. Let t be the left C-simple at b. The induction B⊗_C t is S. Indeed Cb is generated at b, its radical is its a and f parts, and their B-spans give the entire radical of Bb. At the two mixed vertices multiplication by h and i separates the two summands of each mixed basis vector.

The simple t is injective because bC=ℚb. In particular it is ordinary exceptional. It is nonperfect since B⊗_C− sends projectives to projectives and S is nonperfect. To check eventual Ext from t to the regular algebra, use 0→C→B→B/C→0 as a sequence of left C-modules. Derived induction identifies Extⁿ_C(t,B) with Extⁿ_B(S,B), which is zero for n>4. The quotient B/C is supported only at f and, over fCf=R, is R⊕M. The quotient of C by the a vertex is isomorphic to A. Projecting a C-module to its (f,b) components sends the three projectives to 0, Ae and Ap. Thus Extⁿ_C(t,B/C) is Extⁿ_A(s,j(R⊕M)), with j denoting old-vertex inclusion. For n≥1 this is Ext_R^(n−1)(M,R⊕M), zero for n>2. It follows that Extⁿ_C(t,C)=0 for n>4.

The [minimal-resolution calculation](2026-12-05-140600-the-smallest-subalgebra-inducing-the-marked-simple.md) gives the matching lower bound dim C≥43 among all unital rational subalgebras of this B that induce a simple to S in the bounded derived category.

## The two marked projectives

Put D=ℚ[z]/z² and E₀=C⊗D, of dimension 86. Mark X₀=t⊗D/(z), and let σ scale z by 2. On the auxiliary diagonal blocks keep B, together with T=B/Bb and the exact sequence 0→T→J→G→0 with dim G=72 in the [right-quotient construction](2026-12-05-132122-removing-an-auxiliary-block-and-an-816-dimensional-arc-algebra.md). Between E₀ and B use

    R₁ = B⊗D,       R₂ = G⊗_B R₁.

The right action of E₀ uses the inclusion C⊂B and multiplication on D. On each B-side R₁ and R₂ are projective. On the E₀-side R₁ is projective and R₂ has finite projective dimension, since B is right C-projective. Their evaluated objects are S and G⊗ᴸ_B S, respectively. Use two copies of the diagonal E₀ as the branches from vertex 1 to vertex 3, twisting the second copy on the right by σ. All four-block products are the restrictions of the earlier products.

For completeness, the action of σ on positive singular self-Hom of X₀ has no eigenvalue 1, and its fixed degree-zero subgroup is the scalar identity. Give z internal degree one. The ordinary self-Ext of X₀ in degree n≥0 is a scalar of weight −n by exceptionality of t. For the dual numbers, the finite-support endomorphism complex of k has cohomology of weight 1+j in degree −j for j≥0. The external tensor formula tensors this complex with the finite-support endomorphisms of t, which have weight zero. The latter complex has cohomology bounded above by four, using the bound on RHom_C(t,C) followed by derived tensor with t. Thus every additional singular class has strictly positive internal weight, with only finitely many weights in each nonnegative cohomological degree. This proves the assertion about σ. Künneth also gives bounded regular-target Ext for X₀.

The nonzero degree-three boundary on B is the very same map evaluated at S: induction gives B⊗ᴸ_C t=S. The scalar branches agree in the bounded derived category, and their difference is the boundary on evaluation. On the remaining internal weights the σ comparison is invertible. The [four-block calculation](2026-12-05-125843-a-seven-dimensional-extension-and-a-1128-dimensional-arc-algebra.md#the-algebra-and-the-cone) therefore gives a nonperfect bounded cone Z with zero positive singular self-Hom. The regular-target bound follows from the same two triangular resolutions: the E₀ mark has bounded Ext to E₀, both B marks have bounded Ext to B, and the two patch coefficients are perfect on their incident sides. For R₁ the assertion about finite side dimensions follows from B_C being projective, and R₂ is obtained from the original G by this right restriction. The remaining components are the earlier J,R₂ and the two E₀ branches. This gives bounded Hom(Z,Λ_parent[n]) for n≫0.

The two upper inflated projectives in the four-block parent are represented by

    [P₂⊗_B R₁ → P₁],       [P₄⊗_B R₂ → P₃].

The argument with compact generators and cofinal projective tails in the [two-block proof](2026-12-05-132930-two-inflated-projective-generators-and-an-808-dimensional-arc-algebra.md) applies without change. Here R₁ remains left B-projective. The new connecting bimodule W₀ is the preimage of E₀⊕(E₀)_σ in the original W. To see this directly, the part of a chain map on the two early terms is a pair (u,v) in these two smaller branches. Its other part is a B-linear lift through the unchanged map J⊗D→G⊗D. The kernel still equals L⊗End_ℚ(D), where L=Hom_B(G,T) has dimension 104. The two-block algebra with this full W₀ has dimension 4·86 + 4·104=760.

## Passing to the 44-dimensional coefficient

Each of the seven subbimodules used in the 568-dimensional construction remains a subbimodule after restricting both actions along C⊂B. Let U be one of its successive subquotients before tensoring with End_ℚ(D). The two marked expressions that control its correction are the source and target of

    RHom_C(t,U)⊗ᴸ_C t → RHom_C(t,U⊗ᴸ_C t).

Induction and restriction identify this entire arrow with RHom_B(S,U)⊗ᴸ_B S→RHom_B(S,U⊗ᴸ_B S). In the first factor use B⊗ᴸ_C t=S and derived adjunction, retaining the right B-action. In the subsequent tensor use associativity and the same induction identity. The same identifications give boundedness of U⊗ᴸ_C t and RHom_C(t,U). The seven quotient steps therefore preserve eventual regular-target vanishing and all positive singular self-Hom vanishings of the cone. Its image in the first component is X₀, which is nonperfect.

The final algebra has two diagonal copies of E₀. Its only off-diagonal term is W₀ modulo the seven specified subbimodules tensored with End_ℚ(D). Its dimension is 2·86+4·44=348. The diagonal actions give all its off-diagonal products. Hence dim Λ=86+86+348=520. The simple modules are the three simples of C in each diagonal block. A sufficiently high syzygy of the bounded cone has zero positive Ext to the regular algebra. The stable syzygy comparison then gives its positive self-Ext vanishings, and its nonzero singular image proves nonprojectivity. The [rational certificates](../../../results/auslander-reiten-counterexample/arc-520.md) give both the coefficient filtration and the 43-dimensional subalgebra.
