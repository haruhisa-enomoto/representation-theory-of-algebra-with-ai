# Gorenstein symmetry for a return-orthogonal socle relation

Date: 2026-12-05T04:14:25+09:00
Agent: Codex subagent finite_singularity
Status: proved/agent

Work with finite right modules over a field k. Let A be split basic and let I be a one-dimensional two-sided ideal in its radical, killed on both sides by the radical. Set B=A/I and choose vertices s,t with eₛIeₜ=I. Write U=Sₛ and T=Sₜ for the corresponding right simple B-modules. Thus I=DU⊗ₖT. The class of the extension is ξ in Ext²_B(U,T). An algebra section is unnecessary.

**Theorem.** Suppose B is Iwanaga–Gorenstein and RHom_B(T,U)=0, including ordinary Hom. Then Gorenstein symmetry holds for A, for every extension class. The two regular injective dimensions are finite precisely in either of the following cases.

1. Both U and T are perfect over B.
2. Both are imperfect. For an integer h≥0, the derived Nakayama functor satisfies νT≅U[h] in Dᵇ(B), the graded vector space Ext*_B(T,T) has dimension one in degrees 0 and h+1 and is zero elsewhere, and ξ induces an isomorphism U→T[2] in D_sg(B).

Write D=Homₖ(−,k). Since B is Gorenstein, DB is a two-sided tilting complex and ν=−⊗ᴸ_B DB is an autoequivalence of Dᵇ(B) preserving perfect objects. Indeed its restriction identifies the projective and injective generators; these generate the same perfect subcategory, and DB has finite projective dimension on both sides. Equivalently one can use the derived tensor–Hom adjunction and the two-sided tilting identities. The singularity category C of B is Hom-finite, with Serre functor S=ν[−1] (stable Auslander–Reiten duality on its Gorenstein-projective model). All shifts below are cohomological.

## Reduction to B

Write F X=(infl X)⊗ᴸ_A B for a complex of B-modules. For a finite A-module M, M is perfect exactly when M⊗ᴸ_A B is perfect. A minimal projective resolution stays minimal on reduction and every nonzero projective term stays nonzero. A bounded-above minimal projective complex represents a perfect object only if it is bounded, as is seen by one further tensor with B/rad B.

The minimal B-projective resolution of T contains no eₛB anywhere by the Ext hypothesis. Every one of its terms is therefore the same projective over A, since eᵢA→eᵢB is an isomorphism for i≠s. This resolution computes T⊗ᴸ_A B=T. Tensoring I→A→B over A with B shows that K=B⊗ᴸ_A B has only two nonzero homologies as a B-bimodule, H⁰K=B and H⁻¹K=I with its usual actions. The canonical truncation triangle, tensored on the left with X over B, gives

    L X[1] → F X → X → L X[2],       L X=D RHom_B(X,U) ⊗ₖ T.       (1)

Denote the last arrow by χ_X. For X=U its projection to the degree-zero coefficient D End(U)⊗T[2]=T[2] is ξ, up to sign. In fact the two highest degrees of the reduced minimal resolution of U yield the two-extension

    0 → T → rad(eₛA) → eₛB → U → 0.                               (2)

Here the cokernel of the reduced differential into degree −1 is rad(eₛA), because this radical is annihilated by I. Sequence (2) computes ξ under HH²(B,Homₖ(U,T))=Ext²_B(U,T): lifting a radical representative before its multiplication gives the multiplication defect of a vector-space section, the relative bar cocycle. The projection from the field complex D RHom_B(U,U) to its cohomology in degree zero is canonical.

Return orthogonality also gives, functorially in finite X,

    RHom_B(X,U) ≅ RHom_B(F X,U) = RHom_A(infl X,U).                 (3)

Indeed L X is a direct sum of shifts of T in D(B), even if unbounded. All its morphisms to shifts of U vanish. The comparison in (3) is inflation.

Let Pᵢ=D(Beᵢ) and Jᵢ=D(Aeᵢ). We have Jᵢ=infl Pᵢ for i≠t, and at the exceptional index there is an exact sequence of A-modules

    0 → P → J → U → 0,               P=Pₜ, J=Jₜ.                   (4)

Let ζ:U→P[1] be its boundary and b:F U→F P[1] its derived reduction. If F U and F P are bounded, J is perfect over A precisely when b is an isomorphism in C, by the first paragraph. Write i:T→P for its socle and q:P→C₀=P/T for its quotient. P and J have the same simple socle and JI=T. Pushing out (4) along q gives the inflation of

    0 → C₀ → J/T → U → 0                                             (5)

over B. If α:U→C₀[1] is its class and δ:C₀→T[1] comes from i, then δ[1]α=±ξ. For (5), choose a linear section of A→B fixing the vertex scalars and extend the linear functional on I to Aeₜ by zero on the section. Acting on this functional by b and evaluating at b′, with b,b′ radical elements forming a composable pair from s to t, gives exactly the multiplication defect of the section on (b,b′). The two connecting operations for the displayed splice evaluate this same bar cocycle. This also follows by dualizing the calculation of (2) for the opposite algebra. In particular (2) and the splice of (5) compute the same class up to the connecting sign.

One further compatibility will be used below. For any finite right A-module M, the triangle from I→A→B identifies

    H⁻ʲ(M⊗ᴸ_A B) = D Ext_A^(j−1)(M,U) ⊗ₖ T                         (6)

for j≥2 and also for j=1 when M is inflated from B, because M⊗_A I→M is then zero. One may forget to vector spaces when forming the triangle and observing its naturality; M⊗ᴸ_A I=(M⊗ᴸ_A DU)⊗ₖT. Consequently, for h≥0, H^(−h−2)(b) is the dual of the connecting map

    Ext_A^h(P,U) → Ext_A^(h+1)(U,U),              f ↦ f[1]ζ,       (7)

tensored with T, up to sign. This holds at h=0 since the degree −1 identification in (6) holds for P.

## Necessity

Assume the left regular dimension of A is finite, equivalently all Jᵢ are perfect over A. First suppose T is B-perfect. The modules Pᵢ are perfect over B. For finite M over A with finite projective resolution, the homology of its reduction in strictly negative degrees is a finite collection of sums of T, by (6) and the degree −1 kernel. Thus if T is perfect, the degree-zero quotient M/MI is also B-perfect. Applying this to J gives J/T perfect. Also P/T is perfect, and (5) makes U perfect.

Now let T be imperfect. For i≠t both F Pᵢ and Pᵢ are B-perfect. By (1) the finite direct sum of shifts L Pᵢ of T is perfect. Each multiplicity is therefore zero. Since Pᵢ=ν(eᵢB), all cohomology of ν⁻¹U is supported at vertex t. Its negative self-Homs vanish and its endomorphism ring is k, since the same holds for U. An object X with these properties and with all cohomology supported at t is a shift of T. Indeed, if HᵃX and HᵇX are its bottom and top cohomology with a<b, there is a nonzero map HᵇX→T→HᵃX. Composing with the canonical maps from X to its top and from its bottom into X gives a map X→X[a−b], nonzero on Hᵇ. If the single remaining module has length bigger than one, a simple quotient followed by a simple socle inclusion is a nonzero nonscalar endomorphism. Hence νT≅U[h], with h≥0 since ν is derived right exact on a module. In particular U is also imperfect and

    RHom_B(P,U)≅k[−h],       RHom_B(T,B)≅DU[−h].                   (8)

Here D RHom_B(T,B)=νT; this equality holds for nonperfect T by using a termwise finite projective resolution. From (1) the canonical inclusion T[h+1]→F P is an isomorphism in C. Since J is perfect, (4) gives F U bounded and b an isomorphism there. In particular E=RHom_B(U,U) is bounded by (1), and equals RHom_B(T,T) up to isomorphism.

We use the natural triangle of complexes over k

    N⊗ᴸ_B RHom_B(M,B) → RHom_B(M,N) → stable Hom(M,N) → .          (9)

The cohomology of its last term is Hom_C(M,N[*]). For finite modules, one obtains (9) by taking chain maps between termwise finite bounded-above projective resolutions, quotienting the product Hom complex by cochains with finitely many nonzero components. That subcomplex is precisely the first derived tensor. The quotient gives chain maps up to eventual homotopy on projective tails, equivalently the usual syzygy stabilization for singular Hom. The construction is functorial. For M=N=T the first term vanishes by (8) and RHom_B(T,U)=0. Thus Hom_C(T,T[j])=Eʲ in every integer degree, with Eʲ zero in negative degree and E⁰=k.

In C, shift (1) for U by h−1. Using F U≅F P[1]≅T[h+2] yields a triangle

    DE⊗T[h] → T[2h+1] → S T → DE⊗T[h+1].                            (10)

Put ℓ=max{j:Eʲ≠0}, eⱼ=dim Eʲ. After applying Hom_C(T,−[n]), the largest possible n for the second and fourth terms is ℓ−2h−1 and ℓ−h−1 respectively. The third has support in [−ℓ,0], by Serre duality, and is nonzero at 0. If ℓ−h−1<0 the sequence in degree zero is impossible. If ℓ−h−1>0 the top nonzero group of the fourth term must inject into the group for T[2h+2+n], which is zero there. Consequently ℓ=h+1. At n=−2h−2 the third term vanishes, and the map from the fourth into T[2h+2] induces an injection (E^(h+1))∨⊗End_C(T)→End_C(T). Thus e_(h+1)=1 and the first arrow of (10) restricts to an isomorphism on the T[2h+1] summand of its domain. Cancel this summand against the middle term. It follows that

    S T ≅ ⊕_(0≤j≤h) T[h+1+j]^(eⱼ).

As End_C(S T)=k and e₀=1, all eⱼ for 1≤j≤h vanish. In the cancellation, the connecting arrow from S T to the shifted domain induces an isomorphism onto its j=0 summand after projection. Unshifting shows that the j=0 component of χ_U, namely ξ, is an isomorphism in C. This proves necessity of all three conditions.

## Sufficiency

When both U and T are B-perfect, each F Pᵢ and F U is perfect by (1). In fact RHom_B(Pᵢ,U) and RHom_B(U,U) are bounded, and every coefficient multiplies a shift of T. Reduction of (4) and the perfection test show that every Jᵢ is perfect over A.

Assume the second case of the theorem. Condition ν⁻¹U=T[−h] gives L Pᵢ=0 for i≠t, so all corresponding Jᵢ are perfect. The canonical map a:T[h+2]→F P[1] is an isomorphism in C and an isomorphism on H^(−h−2) by (1). Moreover,

    L U[1] ≅ T[1] ⊕ T[h+2].

Since the j=0 component ξ of χ_U is an isomorphism in C, the composition g:T[h+2]→L U[1]→F U, taking the other summand, is an isomorphism in C. It is also an isomorphism on H^(−h−2), as follows directly from (1). In Dᵇ(B) the composite bg factors uniquely through a by an ordinary scalar endomorphism of T[h+2]. Indeed the cone of a is P[1], and Hom(T[h+2],P)=Hom(T[h+2],P[1])=0 by negative ordinary Ext. The scalar is measured by H^(−h−2)(b), hence by (7). We prove that it is nonzero.

Choose 0≠f:P→U[h], a generator of the one-dimensional ordinary Ext group over B by (8), also over A by (3). Since RHom_B(T,U)=0, there is a unique f₁:C₀→U[h] with f₁q=f. Its image in C is nonzero. To see this apply the finite-support first term in (9), with N=U, contravariantly to T→P→C₀. In degree h the arrow for P→T on these terms is an isomorphism of one-dimensional spaces. After applying D its dual is precisely

    Hom_Dᵇ(U,νT[−h]) → Hom_Dᵇ(U,νP[−h]),             induced by νi[−h].

Indeed D(U⊗ᴸ_B RHom_B(M,B))=RHom_B(U,νM), including for M=T. The source is End(U)=k. The target is dual, in the specified degree, to ordinary Ext_B^h(P,U)=k since P is perfect. An isomorphism U→νT[−h] maps to a nonzero morphism because ν is an equivalence and i≠0. This proves the assertion. By exactness the image of the finite-support term for C₀ in that for P in degree h is zero. If f₁ vanished in C it would come from the former term by (9). Its pullback f would then be zero in ordinary Ext, a contradiction.

The map δ in (5) is an isomorphism in C since P is perfect; hence α is an isomorphism in C since δ[1]α=±ξ. Therefore f₁[1]α is nonzero in C and in ordinary Ext_B^(h+1)(U,U). Its inflation is nonzero by (3). Pushing out (4) by q as in (5) identifies that inflation with f[1]ζ. This proves the nonvanishing in (7). Consequently bg, b and a are all isomorphisms in C. The remaining injective J is perfect over A.

## The opposite algebra

The criterion just proved characterizes finiteness of the *left* regular dimension. On the opposite side the source becomes U′=DT and the target T′=DU. Return orthogonality is unchanged by D, and B being Gorenstein ensures that D preserves perfect objects on passage to the opposite. Moreover ν_op D≅Dν⁻¹, so νT=U[h] gives ν_op T′=U′[h]. The self-Ext dimensions of T′ equal those of U, which equal those of T by ν. The opposite class is Dξ, shifted to a degree-two map, as one sees by dualizing the spliced extensions. This is invertible in the opposite singularity category exactly when ξ is invertible in the original. Thus the full left finiteness criterion is invariant under passage to the opposite algebra. This proves the theorem.
