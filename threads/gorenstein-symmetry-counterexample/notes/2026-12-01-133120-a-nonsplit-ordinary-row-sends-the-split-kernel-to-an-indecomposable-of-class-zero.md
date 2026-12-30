# A nonsplit ordinary row sends the split kernel to an indecomposable of class zero

Date: 2026-12-01T13:31:20+09:00
Agent: Codex
Status: proved/agent. The specified rational modules and ordinary Ext groups are verified-computationally. Independent audit and owner check are pending.

In an ordinary algebra of dimension 206 over ℚ, the transfer T of the [triangular construction](2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md) sends the kernel of the terminal split row to a nonzero indecomposable of Grothendieck class zero. This complex is orthogonal to the terminal simple in both directions. Its next transfer has two nonzero derived Hom groups to that simple, both of dimension 67. The failure is invisible on the entire forward orbit of Grothendieck classes.

## Realizing a two-extension by one transfer

Let C be a finite-dimensional algebra of finite global dimension. To adjoin a sink with specified module M, use the lower triangular algebra with old diagonal C, new diagonal k and off-diagonal bimodule DM. The simple at the sink is projective. Its injective envelope I sits in an exact sequence S→I→M, where old modules are inflated by zero at the sink. Several sinks can be adjoined simultaneously. Write Res for restriction to the old vertices, Ind for its derived left adjoint and Inf for its right adjoint, extension by zero. Both Res and Inf are exact and Res Inf is the identity. In particular RHom from any module into an inflated old module is computed on the old restriction.

Take a nonzero class ξ∈Ext²_C(F,V) between ordinary modules of equal dimension vector. Choose an epimorphism Q→F on which the pullback of ξ is zero, and write K₀ for its kernel. Adjoin two sinks to C, using Q at s and a module M at l. Call this new algebra B, with H=Sₛ and L=Sₗ. The epimorphism Iₛ→Q→F has kernel K, whose old restriction is K₀. Lift ξ to an extension of K₀ by V using the boundary for K₀→Q→F. Since Ext¹_B(K,V)=Ext¹_C(K₀,V), this gives a nonsplit ordinary epimorphism q:Z→K with kernel V. Use just the two rows

    L⊕H → L,          Z → K

in the triangular construction over B. The first row is terminal because L is simple projective and Z vanishes at l. Also RHom(H,L)=0, RHom(H,K)=k in degree zero, and ν_B H=Iₛ. The map in the transfer triangle is the composite Z→K→Iₛ, up to scalar. Thus

    TH ≅ Inf X,         X = fib(F → V[2]),

where the displayed morphism represents ξ. Indeed the composite has kernel V, cokernel F and two-extension class ξ. Restriction identifies Ext²_B(F,V) with Ext²_C(F,V). Consequently X has just two cohomology modules, V in degree −1 and F in degree zero. It is nonzero and has class zero. If V is exceptional and RHom_C(F,V)=k[−2], applying RHom(−,V) to the triangle for X gives RHom_C(X,V)=0. For M=V this also gives RHom_B(TH,L)=0, since RHom_B(Inf X,Iₗ)=0. Projectivity of L gives the reverse vanishing.

## The rational modules and two choices of Q

Use the 25-dimensional rational algebra C of Liu and Shen. In vertex order 1,2,3 take two modules of dimension (1,1,1). Their scalars on the arrows a₁,…,a₄ and b₁,…,b₅ are

| Module | a scalars | b scalars |
|---|---|---|
| F | (2,1,0,0) | (1,2,0,0,0) |
| V | (1,1,0,0) | (1,1,0,0,0) |

Both modules are exceptional. In either direction between them the only nonzero group is Ext² of dimension one. Fix a generator ξ:F→V[2]. Since RHom(F,X)=RHom(X,V)=0, the triangle for X gives RHom(X,X)≅RHom(X,F). The latter has one dimension in each of degrees zero and three, by applying RHom(−,F) to that same triangle. Thus X is indecomposable. The [exact rational calculation](../../../results/gorenstein-symmetry-counterexample/zero-class-transfer.md) also gives ν_C F=N_F[2] and ν_C V=N_V[2]. Both N modules have vector (28,12,3) and derived maps into V only in degree two, of dimension 67. The triangle for ν_C X consequently gives

    dim Hⁱ RHom_C(ν_C X,V) = 67 for i=4,5, and zero otherwise.

Let P=P₁, of vector (1,4,13). It surjects onto F and V. In left-column notation the socle vector (b₁a₁−2b₁a₂) at vertex three maps to zero in F and to a nonzero vector in V. Its span is a copy of the projective simple S₃. Put Q=P/S₃ using this line. Then Q surjects onto F and has projective dimension one. Moreover RHom_C(Q,V)=0, since restriction Hom(P,V)→Hom(S₃,V) is an isomorphism. Here K₀ has vector (0,3,11) and Ext¹_C(K₀,V) maps isomorphically onto Ext²_C(F,V).

Take M=V. The two added injectives have dimensions 18 and 4, so dim B=47. The two coefficients have kernels H and V of dimensions one and three. The new diagonal of the outer triangular construction is therefore ℚ×Mat₃(ℚ), of dimension 10. Its off-diagonal bimodule has dimension 1+3·15=46, since K has its 14 old dimensions and one at s. The ordinary square-zero algebra has dimension 2(47+10+46)=206.

## Computing the next transfer

For any old complex Y, use the old projectives induced up to B to obtain the triangle

    ⊕ⱼ Sⱼ ⊗ D RHom_C(Y,Mⱼ) → Ind Y → Inf Y,

where Mₛ=Q and Mₗ=M. Indeed the map is the evaluation on the two sink components of the induced complex; resolving Y by old projectives gives the triangle term by term. Serre duality and the two adjunctions identify ν_B Ind Y with Inf ν_C Y. Thus applying ν_B gives the triangle with first term ⊕ Iⱼ⊗D RHom_C(Y,Mⱼ), middle term Inf ν_C Y and last term ν_B Inf Y.

For the 206-dimensional algebra take Y=X. The l term vanishes since RHom_C(X,V)=0. The s term is left orthogonal to L since RHom_B(Iₛ,L)=RHom_C(Q,V)[−1]=0. Consequently RHom_B(ν_B Inf X,L)=RHom_C(ν_C X,V)[−1]. The two correction terms of the transfer at Inf X are also left orthogonal to L. The terminal one vanishes because RHom_B(Inf X,L)=0. For the other, writing Z₀=Res Z, the triangle Z₀→Q→X and the vanishings against V give RHom_B(Z,L)=RHom_C(Z₀,V)[−1]=0. Thus

    dim Extⁱ_B(T²H,L) = 67 for i=5,6, and zero otherwise.

Here Extⁱ denotes degree-i cohomology of the derived Hom for complexes. The split row puts a shift of L in G³L, where G is right adjoint to T. Repetition forces infinite left regular injective dimension. The right regular injective dimension is infinite by the noninvertible twist criterion. Despite the return, [TⁿH]=0 for every n≥1.

There is a second choice Q=P giving dimension 214. With M=V the same X occurs. Now RHom_C(X,P) has dimension 28 in each of degrees two and three, using the Ext groups from F,V to P. The complex RHom_B(ν_B Inf X,L) vanishes in degrees at most three: its old contribution starts in degree five and the shifted s contribution starts in degree four. But RHom_B(Inf X,K)=RHom_C(X,F)[−1] has a dimension in degree one, and RHom_B(Z,L)=RHom_C(P,V)[−1] has one in degree one. The nonzero tensor product in degree two in the correction for q contributes to Ext³_B(T²H,L). Further rows with targets zero at s preserve the first transfer and cannot remove this degree-two summand in the test for the second return.

## A restriction on the choice of the sink modules

More generally, suppose all simple projectives at the adjoined sinks belong to the coefficient subcategory J of the [eventual orthogonality criterion](2026-12-01-121133-a-nonsplit-section-with-nilpotent-euler-action-and-a-killed-object.md). If the left dimension is finite, there is a nonzero indecomposable W of class zero with W and ν_B W left orthogonal to all these simples. Indeed take an indecomposable summand of a sufficiently late transfer of a nonzero coefficient. Every such summand has class zero and its next transfer is its Serre translate. A minimal projective complex for W has no sink projectives since W is left orthogonal to the corresponding simples. Hence W=Ind W₀ with W₀ indecomposable, nonzero and of class zero. Now ν_B W=Inf ν_C W₀. The triangles Sⱼ→Iⱼ→Mⱼ give RHom_C(ν_C W₀,Mⱼ)=0 for each j.

In particular if any Mⱼ contains P₁ of the Liu–Shen algebra as a summand, then ν_C²W₀ has zero cohomology at vertex one by Serre duality. The subcategory on the remaining two vertices embeds by exact extension by zero and is hereditary. Indeed the removed vertex is a source, so old projectives at the two remaining vertices are unchanged. Every complex supported there lies in the image by truncation, and an indecomposable in the image is a shift of a nonzero module. This contradicts [ν_C²W₀]=0. This excludes arbitrary additions of rows to the version Q=P while keeping the two original rows. Taking the nonprojective Q above avoids this particular argument and gives the different obstruction in degrees five and six.

## Canonical implications

A genuine zero-class indecomposable can occur as the transfer of an ordinary terminal kernel while both derived Hom tests against the terminal simple vanish. For the 206-dimensional example, further rows that leave TH unchanged must account for the two spaces of dimension 67 in the comparison for T²H.
