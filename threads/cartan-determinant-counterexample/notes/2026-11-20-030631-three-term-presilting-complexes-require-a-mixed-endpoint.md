# Three-term projective complexes in the negative perpendicular

Date: 2026-11-20T03:06:31+09:00
Agent: /root/endomorphism
Status: proved/agent over ℚ, unaudited.

Let Z and R be the exceptional complex and the 14-dimensional directed algebra of Claim 208. The projective order is P₁,P₂,P₃. The two adjacent Hom spaces have dimension three and the long Hom space has dimension five. Z has its terms in ordinary cochain degrees 0,1,2. For Qᵢ=Pᵢ[1−i], the complex RHom(Z,Qᵢ) has just one cohomology group, of dimension 2,3,3 in degrees 0,1,2 respectively. These are the projective evaluations of the exceptional-module resolution in the [perpendicular construction](2026-11-20-022004-hereditary-slices-and-universal-extensions-in-the-negative-perpendicular.md). Every object T of Z⊥ has χ(T,T)≤0.

## Three projective terms with pure endpoints

Suppose T is any nonzero complex of Z⊥, represented minimally in three consecutive degrees by

    P₁ᵃ  →  P₁ᵘ ⊕ P₂ᵇ ⊕ P₃ʷ  →  P₃ᶜ.

Then Hom(T,T[1]) is nonzero. If u w>0, its dimension satisfies

    dim Hom(T,T[1]) ≥ −χ(T,T) + (17/6)u w.

Both endpoint multiplicities and all middle multiplicities are unrestricted. In particular this excludes complexes with quadratic differentials from either end and arbitrary projectives in the middle.

Write X for the three matrices from kᵃ to kᵇ and Y for the three from kᵇ to kᶜ. Write Q and R′ for the length-two entries P₁ᵃ→P₃ʷ and P₁ᵘ→P₃ᶜ. Let K=∩ker Xᵢ, and C'=kᶜ/(Σ im Yᵢ), with dimensions k and c'. The layer calculation below gives

    2k ≤ 3w,          3c' ≤ 2u.

A cochain of degree −1 is exactly a pair of scalar maps U:kᵘ→kᵃ and V:kᶜ→kʷ. Its boundary has only three possibly nonzero entries, all in the middle term. The entries, up to the common sign convention for the Hom differential, are XU, VY and QU+VR′. Let h be the dimension of the space of degree −1 cycles. There is no degree −2 cochain, since Hom(P₃,P₁)=0. Thus h=dim Hom(T,T[−1]).

Every degree-zero cochain supported on the middle long entry P₁ᵘ→P₃ʷ is closed. This space has dimension 5uw. To give a boundary confined to this space, a pair (U,V) must have XU=0 and VY=0. The pairs with those two properties form a space of dimension uk+wc'. The long entry on this space has kernel of dimension h. The contribution to degree-zero cohomology is consequently exactly 5uw−uk−wc'+h. It follows that

    dim Hom(T,T) − dim Hom(T,T[−1])
        ≥ 5uw − uk − wc' ≥ (5−3/2−2/3)uw.

The Euler formula proves the quantitative bound, since the degree-two contribution is nonnegative. When uw=0 the same endpoint inequalities make every degree −1 cycle zero. Indeed if u=0 then c'=0, and if w=0 then k=0. The identity of the nonzero object survives in degree zero, yielding dim Hom(T,T[1])≥1−χ(T,T).

## Endpoint layers for all three-term candidates

Let T be any nonzero object in the perpendicular with a minimal representative in degrees 0,1,2. The first term has no P₃ summand and the last has no P₁ summand. Such a summand would split as a stalk by directedness and minimality, and none of the projective stalks belongs to the perpendicular. Thus the general form is

    P₁ᵃ ⊕ P₂ˢ  →  P₁ᵘ ⊕ P₂ᵇ ⊕ P₃ʷ  →  P₂ᵗ ⊕ P₃ᶜ.

Form G=(P₁ᵃ→P₂ᵇ→P₃ᶜ) in ordinary degrees 0,1,2 by keeping the middle linear part. It is a complex, since the only possibly nonzero twofold composite in T is the composite through P₂ᵇ. Form F=(P₁ᵘ→P₂ᵗ) in degrees 0,1 and H=(P₂ˢ→P₃ʷ) in degrees 1,2. The extreme linear pieces of T are F[−1] and H[1]. The only remaining entries can go from F[−1] to G or from G to H[1], both through length-two paths. In particular H[1] is a subcomplex and F[−1] a quotient. Writing T' for the kernel of that quotient gives termwise split triangles

    H[1] → T' → G,        T' → T → F[−1].

The following dimensions are exact:

    H⁰ RHom(Z,G) = k^(3w−3s),       H¹ RHom(Z,G) = 0,
    H² RHom(Z,G) = k^(2u−3t).

Moreover the maps in RHom(Z,H) and RHom(Z,F) on the indicated scalar spaces are respectively injective and surjective:

    k^(3s) ↪ k^(3w),        k^(2u) ↠ k^(3t).

Indeed the projective evaluations identify RHom(Z,H) with a two-term complex in degrees 1,2, and RHom(Z,F) with one in degrees 0,1. They also bound RHom(Z,G) in degrees 0 through 2. The second triangle identifies RHom(Z,T') with RHom(Z,F)[−2], supported in degrees 2,3. From the first triangle its degree-three cohomology vanishes, so H¹ RHom(Z,F)=0. The same triangle injects H⁰ RHom(Z,H[1]) into H⁰ RHom(Z,T')=0, giving the injectivity on H. The remaining long exact sequence gives the three dimensions for G. The normalized projective stalks Q₁ᵏ and Q₃ᶜ' split off G, where k and c' measure the common kernel and cokernel of its linear arrow entries as above. Taking their contributions gives the stronger bounds 2k≤3w−3s and 3c'≤2u−3t.

If T is presilting, then st=0. An identity connecting a P₂ summand in both endpoint degrees is a closed degree-two cochain, and its residue cannot be a boundary in a minimal complex. In addition, F and H must each be rigid as representations of their three-arrow Kronecker quiver. For H, vary just the three entries P₂ˢ→P₃ʷ. Every variation is a closed degree-one endomorphism cochain of T, since all incoming and outgoing differentials at these two positions vanish on the relevant sides. Projecting arbitrary degree-zero boundaries to this component yields exactly the usual changes of bases at the displayed P₂ and P₃ summands. No other entries can contribute because maps starting on the first P₂ cannot reach a smaller projective and a map out of the middle P₃ cannot reach a smaller one. Projection therefore gives a surjection from Hom(T,T[1]) onto the Kronecker self-Ext¹ space. The variations realize every class in the target, and every boundary projects to zero. For F the same argument uses the middle P₁, which receives no differential, and the last P₂. Thus both Kronecker deformation quotients vanish.

For s>0, the injective evaluation gives w≥s. Rigidity then gives s²+w²−3sw=dim End(H)>0. Consequently w/s>(3+√5)/2. For t>0, the surjective evaluation gives 2u≥3t, and rigidity gives u²+t²−3ut>0. Hence u/t>(3+√5)/2. Combined with the pure endpoint obstruction, a presilting three-term representative must have exactly one mixed-end parameter s or t nonzero, with the corresponding strict slope inequality. The case where the other summand at that endpoint has multiplicity zero is included. The current argument does not settle those two remaining shapes or complexes of larger amplitude.
