# Coupled coefficients kill old injectives on the quartic product

Date: 2026-12-01T17:58:20+09:00
Agent: Codex
Status: proved/agent. The six specified rational matrices and six integral orbit orders are verified-computationally. Independent audit and owner check are pending.

The [332-dimensional construction](2026-12-01-153205-a-quartic-base-and-a-growing-regular-resolution.md) has a split coefficient at its added source l. Coupling two new quotients by an arrow kills a full injective in its regular adjoint, even though the quotients have a nonzero map between them. Truncating the injective at l keeps this vanishing and removes the immediate return of the simple L at l. We give rational examples with both split and nonsplit coefficient sequences. An integral obstruction excludes every single pair of the six indicated quotient types, irrespective of the new sources.

## The coefficient at a simple injective

Use the [triangular retraction with a section](2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md), and write D for field duality. Retain its original coefficients as separate blocks. A further coefficient algebra C′ of finite global dimension gives a C′–B-bimodule N and an exact sequence of B–C′-bimodules with epimorphism q:Z→DN and kernel Res_ρ DC′. Its contribution to the target of the adjoint map out of ν⁻¹Y is

    F(Y) = RHom_C′(N,RHom_B(Z,Y)).

This is derived tensor–Hom adjunction applied to the transfer triangle. At Y=Iᵥ, the indecomposable injective of a vertex v, the map Pᵥ→F(Iᵥ) is represented at v by the inclusion

    N eᵥ → D(eᵥZ).

Indeed the transfer comparison on Pᵥ is the pairing of Z with Neᵥ through q. Evaluating at v and dualizing q gives the displayed map in Hom_C′(Neᵥ,D(eᵥZ)).

Suppose L=Iₗ is simple, and a separate original row L⊕H→L satisfies RHom(H,L)=0. If any other coefficient block has Neₗ≠0, the inclusion at l is nonzero. Since Hom in the derived category from any complex V to L equals the dual of H⁰(V)ₗ, a map F(L)→L can detect this inclusion. Its composite with Pₗ→F(L) is a nonzero multiple of the projective cover Pₗ→L. Subtract the composite from the original component to L. A copy of L[−1] then splits off GL and recurs indefinitely. If all other blocks have Neₗ=0, their maps from Pₗ vanish since F(L)ₗ=0. In that case GL has rad Pₗ as a direct summand and its other summands are the F(L)[−1]. This extends the [ordinary-row test](2026-12-01-134628-a-source-terminal-sends-its-first-adjoint-to-an-ordinary-radical.md) to arbitrary finite-global-dimension coefficient algebras and sections.

## The relative coevaluation for one arrow

Let C′ be Morita equivalent to the path algebra of 1→2. Give DN by a right arrow h:P→U of left B-modules, from vertex 2 to vertex 1. Write g:Z₂→Z₁ for the corresponding source arrow, with epimorphisms q₂:Z₂→P and q₁:Z₁→U satisfying q₁g=hq₂. Put Vᵢ=RHom_B(Zᵢ,Y). The two-term resolution for representations of one arrow gives

    F(Y) = fib(U⊗V₁ ⊕ P⊗V₂ → U⊗V₂),
    (x,y) ↦ (1⊗g*)x − (h⊗1)y.

This follows by applying Hom to the resolution with a vertex term for each of the two vertices and one relation term for the arrow; applying it to complexes computes derived Hom. Projection to P⊗V₂ gives the absolute coevaluation followed by q₂*, by restriction to vertex 2. There is a corresponding projection to U⊗V₁. In particular when g* is invertible on these vector complexes, projection identifies F(Y) with P⊗V₂.

There is also a test for a surviving summand at the arrow. If in some degree r the image of g*:Extʳ(Z₁,Y)→Extʳ(Z₂,Y) is not contained in the image of q₂*:Extʳ(P,Y)→Extʳ(Z₂,Y), then P[−r−1] is a direct summand of GY. Choose a functional on Extʳ(Z₂,Y) killing the second image and taking value one on g*u for some u in the first source. Projection from F(Y) followed by this functional splits onto P[−r]. A section is given by the pair (h⊗u,1⊗g*u), which agrees along the arrow. The projection kills the incoming coevaluation by naturality of the Serre pairing. Its shifted target splits off the fiber, as claimed. Taking Y=P gives a necessary image inclusion in every degree for finite left dimension.

For the following ordinary realizations, let H₁,H′ be B-modules of positive dimensions a,d. Take C′ to be the lower triangular two-block algebra with square blocks of sizes a,d and full rectangular lower block. Use the two representations as the diagonal components of ρ. On primitive right components Res_ρ DC′ is the projection H₁⊕H′→H₁. Given an extension Z₁→U by H₁ and a projective P, put Z₂=P⊕H₁⊕H′. Choose a lift P→Z₁ of h and define g by this lift, the kernel inclusion and zero, respectively. The epimorphism of diagrams has the prescribed kernel. It splits on forgetting B since DC′ is injective as a right C′-module. In a right C′-linear splitting the off-diagonal entries of the B-action belong to Hom_{−C′}(DN,DC′)=N and satisfy the derivation identity by multiplication. Hence the diagram gives an ordinary section of the triangular retraction. The dimensions of C′ and N are a²+ad+d² and a dim U+d dim P.

## Removing the return at l

Use the notation of the [quartic construction](2026-12-01-153205-a-quartic-base-and-a-growing-regular-resolution.md). Write C for its quartic algebra, D₀ for its three-vertex path algebra, E=S₂(D₀), H=Sₛ, and m=rad Pₗ=M⊠R. Products of old modules are inflated by zero at the two new vertices. For v=(i,j), j=1 or 3, the original nonsplit source and H vanish at v. Put P=Pᵥ. The coefficient Q⊠E of the added sink vanishes at v, so P is the old product projective. The full injective Iᵥ fits into

    0 → Īᵥ → Iᵥ → L → 0,      Īᵥ=Iᵢ(C)⊠Iⱼ(D₀).

Indeed the added source contributes dim mᵥ=1, and the injective has zero space at s. For U take either Iᵥ or Īᵥ. In both cases choose for h the nonzero map Pᵥ→U determined by the space at v. Put H′=H. For a split source use H₁=H. For a nonsplit source take H₁=Iᵢ(C)⊠E and use the nonzero extension of Iⱼ(D₀) by E, tensored with Iᵢ(C). In the full case coinduce this extension across the added source. This is exact here because RHom(m,H₁)=0 by the orthogonality of R and E. Coinduction fixes H₁ and gives Iᵥ as quotient. Restriction recovers the original nonsplit extension. The two needed affine Ext¹ groups are one-dimensional by the [rational calculation](../../../results/gorenstein-symmetry-counterexample/quartic-transfer.md).

At Y=Iᵥ both Vᵢ are k in degree zero, and g* is an isomorphism because g is an isomorphism at v. All the original targets vanish. Hence F(Iᵥ)=Pᵥ and the comparison is an isomorphism Pᵥ→Pᵥ. Indeed q₂* is nonzero on Hom(Pᵥ,Iᵥ), and End(Pᵥ)=k. We get GIᵥ=0. The same argument applies simultaneously at mutually incomparable chosen vertices when all kernels vanish there, since the other diagrams have zero spaces at those vertices.

For the full U, Neₗ≠0, so GL contains L[−1]. For the truncated U the two sources vanish at l, as does the original nonsplit source. It follows that GL=m exactly. Applying G to the sequence for Iᵥ now gives GĪᵥ=m[−1]. Thus the actual injective dies and the entire truncated quotient is sent to one shifted ordinary radical. The continued resolution of that radical can be tested on its class.

| Chosen vertices | U | Choice at Z₁ | Dimension of the resulting algebra | Degree of the cyclic polynomial of L | Lowest nonzero coefficient |
|---|---|---|---:|---:|---:|
| (3,3) | full | split | 438 | 9 | −2 |
| (3,3) | full | nonsplit | 1,824 | 10 | −2 |
| (3,3) | truncated | split | 436 | 10 | −36 |
| (3,3) | truncated | nonsplit | 1,800 | 10 | −57 |
| (1,3), (3,1) | truncated | both split | 410 | 9 | −864 |
| (1,3), (3,1) | truncated | both nonsplit | 982 | 9 | −1441 |

In particular none of these six adjoints kills L after any number of steps. The right regular dimension is infinite in all six by the twist construction.

## Where the simple returns in the truncated construction

One can see the actual summands uniformly, even for the pair whose integral orbit below fills all nine old coordinates. Keep the two original rows and allow arbitrary further blocks with Neₛ=Neₗ=0. Then the transfer of H=Pₛ stays equal to W=j(X⊠E), where X=fib(F→V[2]) is the original nonzero two-extension. Also GL contains m. Write T₀,G₀ for the original functors. The quartic construction gives RHom(T₀ⁿH,L)=0 for all n and G₀L=m. Consequently RHom(W,G₀m)=0. Splitting off the original targets gives a triangle Gm→G₀m→⊕ Fᵢ(m). It follows that RHom(T³H,L) contains a summand

    RHom(T²H,m) = RHom(W,Gm) = ⊕ᵢ RHom(W,Fᵢ(m))[−1].

Consider one arrow with endpoints P,U and source arrow g as above. Suppose RHom(W,P) and RHom(Z₂,m) are both nonzero. Then RHom(W,F(m)) vanishes exactly when

    RHom(Z₁,m)=0      and      RHom(W,P) → RHom(W,U) is an isomorphism.

Indeed split the map V₁→V₂ on cohomology over the field. The image contributes P to F(m) for each basis element; this must vanish as a coefficient space since W sees P. The cokernel is now V₂≠0, and its summand is fib(h) tensored with V₂. Its orthogonality means precisely that W sees h as an isomorphism. Since W then sees U, the remaining summand U⊗V₁ forces V₁=0. The converse follows from the same fiber formula.

For any of the six types P=Pᵥ, U=Īᵥ, one has RHom(W,U)=0 by injectivity of Iⱼ(D₀) and Eⱼ=0. Also RHom(Z₂,m) contains Hom(Pᵥ,m)=k, since q₂ splits onto the projective. Applying RHom(W,−) to the relative fiber gives RHom(W,F(m))=RHom(W,Pᵥ)⊗RHom(Z₂,m). The groups from F and V to Pᵢ(C) occur only in degree two, with dimensions bᵢ=5,3,2 for i=1,2,3. Thus RHom(X,Pᵢ(C)) has dimension bᵢ in each of degrees two and three. RHom(E,Pⱼ(D₀)) has dimension one in degree one for j=1,3. Hence RHom(T³H,L) contains bᵢ copies of k in each of degrees four and five for every such arrow.

The split original coefficient contributes L⊗RHom(H,Y)[−1] as a direct summand of GY, because its precomposition is zero on the H component. By adjunction G⁴L therefore contains bᵢ copies of each of L[−5] and L[−6] per arrow. This holds with arbitrary sources and sections for those arrows, and with arbitrary further blocks vanishing at s and l on their quotient side. In dimensions 410 and 982 the two multiplicities are each at least seven. Further iteration gives at least 14ⁿ shifted copies after 4n steps in each example.

## A restriction independent of the source diagrams

Let G₀ be the class matrix of the original 332-dimensional algebra's adjoint, and W the lattice of its nine old coordinates. It preserves W and acts there with determinant one. For a fixed set of truncated vertex pairs let Λ⊆W be generated over ℤ[G₀] by the classes of all Pᵥ and Īᵥ in that set. Consider any added blocks for which each primitive component of DN has class in Λ. The correction G−G₀ has image in Λ for every source and every section. Indeed resolving RHom_B(Z,Y) by C′-injectives expresses F(Y) by a bounded complex of sums of primitive components of DN. Thus G and G₀ induce the same operation on W/Λ. Cayley–Hamilton expresses G₀⁻¹ on W as an integral polynomial in G₀, so this operation is an automorphism.

Finite left dimension would kill the class w=[(1,1,1)⊠E], meaning the vector (1,1,1) on the quartic factor tensored with [E]. It is the difference of the original quotient class [K] and [H]; eventual vanishing on both follows from the [regular criterion](2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md). Hence w must belong to Λ. The [integral calculation](../../../results/gorenstein-symmetry-counterexample/quartic-transfer.md) gives the order of its residue for a single v=(i,j):

| Quartic vertex i | Order for j=1 | Order for j=3 |
|---:|---:|---:|
| 1 | 211332 | 211332 |
| 2 | 210532 | 210532 |
| 3 | 1404892 | 1404892 |

These orders exclude arbitrary sources, arrows and sections with all new primitive quotient classes in one of these six lattices. For the pair (1,3),(3,1), the generated lattice equals W. That pair passes the integral restriction. Its two explicit realizations in the table fail because the cyclic polynomial of L has a nonzero root.

## Canonical implications

An arrow between coefficient blocks can kill one or two old injectives, and truncation preserves their death while removing the immediate return at l. Any coefficient algebra meeting l through its quotient still restarts the split row there. On the quartic product an arrow that survives the fourth-adjoint test has to identify the groups from W to its two quotient modules whenever W sees P and the second source maps to m. This tests the map between the quotients as well as their dimension vectors.
