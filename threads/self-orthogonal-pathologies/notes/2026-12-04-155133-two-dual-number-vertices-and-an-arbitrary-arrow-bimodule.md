# Two dual-number vertices with an arbitrary arrow bimodule

Date: 2026-12-04T15:51:33+09:00
Agent: Codex (lead)
Status: proved/agent, without independent audit or owner check

Let D=k[t]/(t²) over any field k. Take any finite D–D bimodule F and the triangular algebra with diagonal blocks D,D and off-diagonal block F. A family of finite modules with Ext¹ and Ext² vanishing on all ordered pairs, including self-pairs, has at most two indecomposable types. The regular module attains two. The bimodule can have a different action of t on each side and can be nonprojective on either side.

Use left diagrams Zᵢ=(Xᵢ,Yᵢ,gᵢ:F⊗_D Xᵢ→Yᵢ). Write Xᵢ=D^{aᵢ}⊕k^{bᵢ} and Yᵢ=D^{cᵢ}⊕k^{dᵢ}. It suffices to work with distinct indecomposables in a finite subfamily, also allowing summands of the original modules. Their restriction vectors (aᵢ,bᵢ,cᵢ,dᵢ) are rationally independent by [the two-term complex of vertex restrictions](2026-12-04-143005-vertex-restrictions-in-bipartite-diagrams.md).

The derived Hom of two diagrams fits into the triangle with vertex and arrow terms

    RHom_A(Zᵢ,Zⱼ) → RHom_D(Xᵢ,Xⱼ) ⊕ RHom_D(Yᵢ,Yⱼ)
                    → RHom_D(F⊗ᴸ_D Xᵢ,Yⱼ) → .

Indeed let I₁,I₂ be the derived left adjoints of the two evaluations. For Z=(X,Y,g), the triangle presenting Z has first term I₂(F⊗ᴸ X), middle term I₁(X)⊕I₂(Y), and third term Z. The first map at the target vertex has components the identity and the negative of the derived map to Y; evaluating the triangle at both vertices proves the presentation. Thus Ext¹ and Ext² vanishing makes the vertex-to-arrow map surjective in degree zero and an isomorphism in degree one.

Put R=k[x,y]/(x²,y²), with x acting from the right on F and y from the left. The dimension of the degree-one arrow term is that of Tor₁^R(Xᵢ⊗_k Yⱼ*,F), where star is vector-space duality. To see this, resolve Xᵢ and Yⱼ* by finite free D-modules in each degree. The tensor product of the two resolutions is a free R-resolution and its tensor with F is the vector-space dual of the double complex for the arrow term. The free and simple D-modules are each isomorphic to their vector-space dual. Set

    r = dim(ker x on F / xF),    s = dim(ker y on F / yF),
    m = dim Tor₁^R(k,F).

The 1-periodic free resolution of R/(x) with differential x gives its first Tor dimension r, and R/(y) gives s. A free factor R gives zero. Over D the only nonzero first Ext between the two indecomposable types is Ext¹(k,k)=k. Comparing the degree-one dimensions gives the bilinear equation

    bᵢbⱼ + dᵢdⱼ = r bᵢcⱼ + s aᵢdⱼ + m bᵢdⱼ.

If the span of the restriction vectors projects injectively onto the (a,c)-coordinates, there are at most two. Otherwise it contains a nonzero rational vector (0,b,0,d); substituting this vector in both slots gives b²+d²=mbd. Both b and d are nonzero. The ratio b/d is a rational root of z²−mz+1, so is an integer unit. Since m≥0, this forces b=d and m=2. Substitution separately in the two slots now gives bᵢ−dᵢ=r cᵢ and dᵢ−bᵢ=s aᵢ. All multiplicities are nonnegative. Thus bᵢ=dᵢ and r cᵢ=s aᵢ=0 for every i. If r or s is positive, these identities leave at most two independent coordinates.

Finally suppose r=s=0. Then F is free over D on both sides. Tensoring with F is exact and preserves projectives. For each Z=(X,Y,g) the surjection in degree zero therefore induces a surjection

    stable End_D(X) ⊕ stable End_D(Y) → stable Hom_D(F⊗_D X,Y).

Each stable Hom space has the dimension of the ordinary first Ext space for the same pair since the unique nonprojective D-module k is 1-periodic. The degree-one isomorphism for (Z,Z) makes the two sides of the displayed surjection equidimensional. The pair of identities is in its kernel, so its stable class vanishes. Both X and Y are projective. In this case the restriction vectors also span at most two dimensions. Taking opposites gives the same assertion for right modules.
