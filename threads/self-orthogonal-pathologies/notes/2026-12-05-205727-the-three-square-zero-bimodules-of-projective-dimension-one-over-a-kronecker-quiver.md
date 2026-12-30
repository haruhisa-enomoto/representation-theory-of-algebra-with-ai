# The three possible nonzero defect bimodules over a generalized Kronecker algebra

Date: 2026-12-05T20:57:27+09:00
Agent: Codex (grassmannian_labels, constructing agent)
Status: proved/agent, without independent audit or owner check

Let R be the split path algebra of m≥1 parallel arrows 1→2 over any field k; use left modules as covariant quiver representations. Denote its simples, indecomposable projectives and indecomposable injectives by S_i,P_i,I_i. Let L be a nonzero finite-dimensional R-bimodule such that

    L⊗ᴸ_R L = 0,           pd_{R⊗Rᵒᵖ} L ≤ 1.

Then L is a finite direct sum of copies of one of these three bimodules:

    P₁⊗ₖD S₂,             S₂⊗ₖD S₁,             S₁⊗ₖD I₂,

where D is k-linear duality. Each listed bimodule does satisfy the two hypotheses. For m=0 the only nonzero possibilities are direct sums of copies of a single off-diagonal simple bimodule, in either direction.

## The two dimension rays

The functor F=L⊗ᴸ_R− gives a map on the two-dimensional rational Grothendieck group. It is nonzero since F(Re_i)=Le_i is an ordinary module and at least one of these modules is nonzero. Its square is zero, so it has rank one and its image equals its kernel. Each indecomposable summand T of every column Le_i satisfies F(T)=0 because F(Le_i)=0. Consequently all these T have dimension vectors on one nonnegative ray v=(a,b). For any row co-module N=D(e_i L) one has RHom_R(T,N)=0 since its k-dual is e_i(L⊗ᴸ_R T)=0. The same holds on its direct summands. Nondegeneracy of the rank-two Euler form shows that all indecomposable row co-modules lie on its left-v orthogonal ray w=(c,d). Hence ac+bd−mad=0. This analysis is valid as stated over the original field.

Set X=Le₂ and Y=Le₁ as left modules. The right action of the m arrows gives m maps from X to Y, making L a quiver diagram on the reversed quiver in left R-modules. Write f:X^m→Y for their sum and C=ker f. For every left R-module N, applying ordinary derived Hom in this diagram category against N supported at its sink gives

    Ext²_{R⊗Rᵒᵖ}(L,N_sink) ≅ Ext¹_R(C,N).

Indeed the standard quiver presentation by the two induced vertex diagrams and induced arrow diagram identifies the left group with the cokernel of Ext¹_R(Y,N)→Ext¹_R(X^m,N). The maps factor through the image of f, the restriction from Y to its submodule im f is onto on Ext¹, and the hereditary long exact sequence for ker f→X^m→im f gives the assertion. Thus C is a projective left R-module.

Suppose initially that a,d>0; put t=b/a, so c/d=m−t. Write [X]=xv and [Y]=yv using the primitive v, with nonnegative integral x,y. The row co-module at each site with v-component h>0 has dimension h(y,x). Comparing with w gives x>0 and y/x=m−t. Every row right module is a direct sum of indecomposables whose dual dimensions lie on w. Since w has positive second entry, none of these are the reversed-quiver sink simple at site 1. For a vector-space representation of a quiver with all arrows from one vertex to a sink, a proper image of the total arrow map splits off a sink simple. Applying this argument at each row shows f is onto. Thus

    [C]=(mx−y)v=t x v.

If t>0, this projective C has positive first coordinate. Any projective dimension vector is a nonnegative sum of (1,m) and (0,1), so its second coordinate is at least m times its first coordinate. This gives t≥m; the nonnegativity of y/x gives t≤m. The possibilities are t=0 or t=m. If either original coordinate a or d vanished, the orthogonality equation would instead give v=(0,1) and w=(1,0) up to positive multiples.

For t=0 all left columns are sums of S₁, so L=S₁⊗Z for a right R-module Z. The row co-modules are sums of indecomposables on the ray (m,1), each isomorphic to I₂. To see this without a field assumption, write an indecomposable on that ray with dimensions (mn,n). The aggregate map from the source to m copies of the sink is injective, since its kernel would split off a source simple. It is therefore an isomorphism, identifying the representation with I₂^n. Thus L is a sum of S₁⊗D I₂. For t=m one has w=(0,1), so L=T⊗D S₂. The indecomposable columns on ray (1,m) are P₁ by the dual surjectivity argument, giving the first answer. In the missing-coordinate case all columns and rows have the displayed simple supports and give S₂⊗D S₁. For each listed tensor the first or second factor is projective on its side (both in the middle case) and the paired left modules are derived-orthogonal. The tensor square accordingly vanishes. When m=0 an R-bimodule is a 2×2 table of vector spaces, and tensor-square zero rules out loops and simultaneous nonzero opposite entries.

## Mixed tests in a scalar-idempotent algebra

Suppose L is the kernel of Ae⊗ₖeA→A for a primitive e with eAe=k, the quotient A/AeA is R, and gl.dim A≤3. Put f=1−e, U=fAe and V=D(eAf). Their actions factor through R because e rad(A)e=0. The kernel L lies in U⊗DV, with the usual bimodule structures. The two necessary conditions of the theorem and the following old-pair Ext decompositions follow by the cone argument in [the scalar-idempotent calculation](2026-12-05-205727-scalar-idempotents-with-hereditary-quotient-in-global-dimension-three.md). In particular, for L=(T⊗DS)^ℓ with ℓ>0 and all ordinary old modules X,Y, the degree-two and degree-three old extensions are

    Ext²_A(X,Y) = (Hom_R(T,Y)⊗Hom_R(X,S))^ℓ,
    Ext³_A(X,Y) = (Ext¹_R(T,Y)⊗Hom_R(X,S) ⊕ Hom_R(T,Y)⊗Ext¹_R(X,S))^ℓ.

There are exact sequences 0→U→Ae→S_e→0 and 0→S_e→D(eA)→V→0. Vanishing of all fourth extensions implies Ext³_A(U,Y)=Ext³_A(X,V)=0 for all X,Y, as well as Ext²_A(U,V)=0 by shifting on both sides. It follows that Ext¹_R(U,S)=Ext¹_R(T,V)=0, that Hom_R(U,S) vanishes if T is nonprojective, that Hom_R(T,V) vanishes if S is noninjective, and that Hom_R(U,S) and Hom_R(T,V) cannot both be nonzero.

For T=P₁ and S=S₂ one has V₁=0 since S₂ is noninjective, and Ext¹_R(U,S₂)=0 means the map (U₁)^m→U₂ of arrow images is injective, making U projective. The opposite conclusion holds for T=S₁, S=I₂. For the middle case T=S₂ and S=S₁ both required higher R-groups vanish automatically, and the last test reads (dim U₁)(dim V₂)=0. These are necessary consequences of global dimension three in addition to the abstract bimodule classification. In the middle case, if U₁=0, site 1 is a source. Deleting it leaves the two sites 2,e, all compositions based at e equal to zero, and all length-two paths based at 2 free since the defective products have their input at 1. Write p for the number of arrows from e to 2 and q for the reverse number. The radicals of P_e and P₂ are S₂^p and P_e^q. In any submodule of a finite projective split off summands whose images meet its top, using projective covers and independent head vectors. The remaining submodule belongs to a sum of radicals. The actions on this sum factor through the hereditary one-direction quiver with arrows e→2, where S₂ and P_e are projective, so every submodule is again a sum of these two modules. This gives a torsionless-finite core and the bound for all its one-source extensions. The case V₂=0 follows by duality. The endpoint cases and the resulting full three-simple theorem are in [the scalar-idempotent argument](2026-12-05-205727-scalar-idempotents-with-hereditary-quotient-in-global-dimension-three.md).
