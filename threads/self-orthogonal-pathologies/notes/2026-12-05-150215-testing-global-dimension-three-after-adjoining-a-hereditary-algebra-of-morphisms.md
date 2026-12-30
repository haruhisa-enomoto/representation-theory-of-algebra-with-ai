# A test on the old projectives for a hereditary algebra of new morphisms

Date: 2026-12-05T15:02:15+09:00
Agent: Codex (three_bound, constructing agent)
Status: proved/agent, without independent audit or owner check

Use finite right A-modules. For a nonprojective indecomposable U, τ_A U denotes its Auslander–Reiten translate. Extend this notation additively.

Let A have global dimension at most four. Choose objects U_b of projective dimension at most one and with no projective direct summands, and a homomorphism from a basic hereditary algebra K, with the indicated idempotents, to their stable endomorphism algebra. Use the projectives of A and the U_b as the objects for Γ. All maps with an old endpoint are the ordinary A-maps. Between new objects use the pullback from stable A-maps along the displayed homomorphism from K. Compositions through old objects have K-coordinate zero. In particular this permits an embedding of K into stable maps that selects only some of the available morphisms. Write i for inflation from K, L for old evaluation, and j_!,j_* for the left and right derived adjoints of L. In the K-category choose the side for which iK is a right Γ-module; then the vector spaces Hom_A(P,T_b) below form a left K-module.

Set T_b=τ_A U_b and T=⊕_b T_b. There is an honest K-action on T: the AR correspondence sends stable maps between the U_b to maps between T_b modulo injectives, and Hom_A(I,T_b)=D Ext¹_A(U_b,I)=0 for all injectives I. Equivalently this is the K-action in the Serre calculation below. For an old projective P let W_P=Hom_A(P,T) be a left K-module, and define an A-complex

    C_P = Cone(P → RHom_{left K}(W_P,T))

by evaluation. Take a hereditary projective presentation Q₁→Q₀→W_P for left K-modules to represent it explicitly by P→Hom_K(Q₀,T)→Hom_K(Q₁,T) in degrees −1,0,1. There is no unknown comparison map in these terms.

Then gl.dim Γ≤3 if and only if the following two tests both hold.

1. Ext⁴_A(S,T) is injective as a left K-module for every old simple S.
2. For every indecomposable old projective P and simple S, Hom_D(A)(S,C_P[m])=0 for m≥3. Under test 1 it suffices to check m=3,4.

### The two old projective columns

For an A-projective P let h_P denote its representable Γ-projective. It agrees with ordinary coinduction Hom_A(A⊕U,P) because its maps have an old endpoint. For new b write h_b for the representable new object. For a minimal A-presentation 0→B₁→B₀→U_b→0 there is a projective resolution

    0 → h_B₁ → h_B₀ → h_b → iP^K_b → 0.

At old objects it is the original exact sequence, and at new objects the kernel and image calculation uses that the maps through old projectives lift to B₀. It follows by evaluation that inflation from K is homological, and pd_Γ(iY)≤3 for every K-module Y. Its bounded derived image is all objects with cohomology supported at the new vertices, by truncations. Old induction and coinduction are fully faithful and are respectively left and right orthogonal to that image. At every new b, old induction has Tor amplitude at most two since U_b^*=Hom_A(U_b,A) is a second syzygy of Ext¹_A(U_b,A) on the opposite side. Coinduction has amplitude at most one by pd U_b≤1.

For the old Γ-simple S′ above S, set L_S=i^*S′. It is the cone of j_!S→S′, viewed on the new vertices. Its cohomology in degree −1−a is T_a(S)=Tor_a^A(S,U^*) for a=0,1,2; other degrees vanish. These groups have the induced K-actions. The truncation of coinduction gives a canonical triangle

    h_P → j_*P → i E_P[−1] → h_P[1],     E_P=Ext¹_A(U,P)=D W_P.

Consequently its comparison in degree m is

    d_m : Ext^m_A(S,P) → Hom_D(K)(L_S,E_P[m−1]).

In degrees 3 and 4 the targets have, respectively, the hereditary pieces Hom_K(T₁,E_P), Ext¹_K(T₀,E_P) and Hom_K(T₂,E_P), Ext¹_K(T₁,E_P). Against an inflated module iY, Ext⁴_Γ(S′,iY)=Ext¹_K(T₂,Y), and all higher extensions vanish. Thus the necessary supported test is T₂ K-projective, equivalently test 1 by the dual A-presentation. It kills Hom_D(K)(L_S,E_P[4]) as well.

The two tests against each old projective are precisely that d₃ be onto and d₄ an isomorphism. Indeed those conditions, together with the just proved degree-five target vanishing, say Ext_Γ^{≥4}(S′,h_P)=0. By the ordinary resolution of iP^K_b above the same then holds against h_b. All simple Γ-modules have finite projective dimension since the old induction triangle controls the old simples by bounded complexes of projectives and inflated K-modules. A finite module of finite projective dimension d has Extᵈ against the regular module nonzero, by minimality of its last differential. The vanishing against these projective targets therefore bounds pd S′ by three. The converse follows directly from gl.dim Γ≤3 and the same long exact sequence.

### Identifying the comparison by evaluation

Let ν_Γ be the derived Nakayama (Serre) functor, and use the (K,Γ)-bimodule iK. Homological inflation and Serre duality yield i!ν_Γ(iK)=DK, naturally with actions. Evaluate ν_Γ of the displayed projective resolution at the old vertices. The complex ν_AB₁→ν_AB₀→D U_b^*, in degrees −2,−1,0, has a single cohomology T_b in degree −2. Hence Lν_Γ(iK)=T[2] as a K–A complex, with the induced action. The old-evaluation triangle gives

    i DK → ν_Γ(iK) → j_*T[2] → i DK[1].

Its boundary, shifted by −2 and applied to Y, gives a natural map

    κ_Y : RHom_A(LY,T) → D(i^*Y)[−1].

Its cone is D RHom_Γ(iK,Y)[−1], by Serre duality. For Y=S′, Hom_Γ(iK,S′)=0 so this cone is concentrated in degrees at most zero. After applying RHom_{left K}(W_P,−) the cone is still in degrees at most one by heredity. Thus there are natural identifications in degrees m≥3

    Hom_D(A)(S,RHom_{left K}(W_P,T)[m])
          ≅ Hom_D(K)(L_S,E_P[m−1]).

These identifications carry Hom_D(A)(S,η_P[m]), with η_P evaluation, to d_m. Indeed compose j_*η_P with the shifted Serre boundary on T and apply RHom_{left K}(W_P,−). The resulting j_*P→i D W_P[−1] is the coinduction truncation: such a map is uniquely determined by its H¹, by the triangle for h_P and the absence of negative Hom. At b its H¹ sends ξ∈Ext¹_A(U_b,P) to the functional on Hom_A(P,T_b) obtained by pushing ξ along u:P→T_b, pairing with the identity of b. This is exactly the perfect pairing D Ext¹_A(U_b,P)=Hom_A(P,T_b).

For the last identification one can compute the shifted Serre boundary on h_b with target index a explicitly. At b its two initial injective terms are Hom_A(U_b,ν_AB₁) and Hom_A(U_b,ν_AB₀), naturally D Hom_A(B₁,U_b) and D Hom_A(B₀,U_b). The next map of the Γ-injective complex goes to D Hom_Γ(U_a,U_b), sending a functional x on Hom_A(B₀,U_b) to f↦x(f p) for p:B₀→U_a. A cycle for Ext¹_A(U_b,T_a) gives the usual AR functional on stable Hom_A(U_a,U_b), and this formula restricts that functional along K(a,b)→stableHom_A(U_a,U_b). Evaluating at the identity gives the claimed pairing for u_*(ξ), naturally in P.

Thus all d_m in the needed degrees are the maps on Ext induced by the single explicit evaluation η_P. At m=3,4 these have the required surjectivity and isomorphism exactly when test 2 holds. To see the finite range, Hom(S,RHom_K(W_P,T)[5]) is Ext¹_K(W_P,Ext⁴_A(S,T)) by heredity and global dimension four, and so is zero under test 1. Higher degrees vanish as well. The cohomology sequence of C_P gives the assertion.

## Canonical implications

For SOP-001 the global dimension of this enlargement is decided on old simples and old projectives by the two tests above. A family with Ext¹_A(U,M)=0 passes to ordinary modules by derived coinduction, with unchanged mutual Ext. If its size exceeds n(A)+n(K), passing both tests gives excess in global dimension at most three.
