# Self-orthogonal sheaves on divisors of smooth projective threefolds

Date: 2026-12-05T18:03:03+09:00
Agent: Codex (rational_scroll, constructing agent)
Status: proved/agent, without independent audit or owner check

## Pure scalar bricks with irreducible support

Let X be a smooth projective threefold over a field k. Let the Fᵢ be pairwise nonisomorphic, mutually self-orthogonal coherent sheaves with End(Fᵢ)=k. Suppose each Fᵢ is pure of dimension two with irreducible support, allowing different prime divisors for different sheaves. Their classes generate a free direct summand of the integral numerical Grothendieck group. At most two members lie on any one prime divisor, and this number is attained.

For rank-zero perfect complexes F and G, write d_F=ch₁(F), u_F=ch₂(F), and similarly for G. Hirzebruch–Riemann–Roch on the smooth threefold gives

    χ_X(F,G) = deg(K_X d_F d_G/2 + d_G u_F − d_F u_G).

Indeed the codimension-two and codimension-three parts of ch(Fᵛ)ch(G) are −d_F d_G and d_G u_F−d_F u_G, respectively, and td₁(X)=−K_X/2. In particular no nonzero complex supported in codimension at least two can have all its self-Hom concentrated in degree zero. Its Euler square vanishes, whereas its identity is nonzero. This applies to complexes on arbitrary thickenings of a projective-line fiber over a point of a base surface.

Fix a prime divisor E. Set α=deg(K_X E²)/2=χ_X(O_E,O_E), an integer since E is Cartier. At its generic point a coherent sheaf F with support E has some positive length r over the ambient discrete valuation ring, and d_F=rE. If F is a self-orthogonal scalar brick, the Euler square is 1=α r². Thus α=1 and r=1. The ideal of E acts as zero generically, hence acts as zero everywhere by purity. F is the direct image of a rank-one torsion-free sheaf on the reduced integral divisor E.

For two members Fᵢ,Fⱼ on E, put tᵢ=deg(E uᵢ). The formula becomes

    dim Hom_X(Fᵢ,Fⱼ) = 1+tᵢ−tⱼ.

Any nonzero map between two rank-one torsion-free sheaves on E is generically nonzero. Nonzero maps in both directions have nonzero composites at the generic point. The composites are nonzero scalars, so the two sheaves would be isomorphic. For distinct members one Hom therefore vanishes, and the other has dimension two. In particular |tᵢ−tⱼ|=1. At most two rational numbers can have this pairwise distance. Between different prime supports all Hom vanish by purity. Consequently the family Euler matrix, after ordering each two-member block, is a direct sum of unitriangular integer matrices. Its inverse gives integral coordinate functionals on numerical K₀ by integer combinations of the pairings χ_X(−,Fᵢ). This proves the direct summand assertion for every finite family, and the finite numerical rank then bounds any family.

A sharp example is the blowup X of projective three-space along a line. Let i:E→X be its exceptional divisor, and π:E→P¹ the contraction on it. Take the direct images i_*π^*O and i_*π^*O(1). For these line bundles L,M on E, the normal contribution RHom_E(L,M⊗O_E(E)) vanishes since π is a projective-line bundle and the normal bundle has relative degree −1. The standard Cartier adjunction triangle then identifies RHom_X(i_*L,i_*M) with RHom_E(L,M), in turn the Hom complex of the two line bundles on P¹. The higher groups vanish, and the cross Hom dimensions are two and zero.

The threefold in this sharp example admits a tilting bundle of endomorphism global dimension three. Projection from the line identifies X with the projective bundle q:P_{P¹}(O⊕O⊕O(1))→P¹, in the quotient convention. The relative hyperplane bundle is denoted O(ξ) and q^*O(1)=O(h). The six bundles O(jξ+bh), with 0≤j≤2 and 0≤b≤1, generate by the projective-bundle decomposition. Write T for their sum. Higher Ext vanish: relative twists −1,−2 have zero direct images in every degree, and nonnegative relative twists have direct image Symᵐ(O²⊕O(1)) with no higher image. The twists from the base have degree at least −1. In lexicographic order on (j,b) these line bundles form a strong exceptional sequence, so A=End(T) is directed and has finite global dimension. The canonical bundle formula gives −K_X=3ξ+h, whence the same computation shows Ext_X^{>0}(T,T⊗ω_X⁻¹)=0. For a finite-dimensional algebra of finite global dimension d, Ext_Aᵈ(DA,A)≠0. Indeed pd_A DA=d by duality and by the equality of the injective dimension of the opposite regular module with its finite global dimension. Both that equality and the final nonvanishing follow by applying Hom(−,A) to the last differential of a minimal projective resolution of maximal length: some homomorphism from its last projective into A has image outside the radical, whereas every boundary has image there. Under tilting, DA corresponds to T⊗ω_X[3]. Thus Ext_Aⁱ(DA,A)=Ext_X^{i−3}(T,T⊗ω_X⁻¹), proving d≤3 and d=3 since H⁰(ω_X⁻¹)≠0.

For the blowup of a smooth projective threefold Y along a smooth geometrically connected curve C of genus g, the same Euler coefficient for the exceptional divisor is α=1−g. Indeed K_X=f^*K_Y+E, E²f^*K_Y=−deg(K_Y|C), E³=−deg(N_{C/Y}), and deg N_{C/Y}=−deg(K_Y|C)+2g−2 by adjunction. Thus no nonzero degree-zero-Hom-only complex whose codimension-one class is a multiple of E can exist there when g≥1. For the blowup at a k-rational smooth point, K_X=f^*K_Y+2E and E³=1, giving α=1.

## Opposite extensions on two components

Let D=D₁∪D₂ be a reduced Cartier divisor in a smooth projective threefold, with smooth components meeting transversely along a nonempty smooth curve C. Put i:D→X and N=O_D(D). Suppose N|C is trivial and T is an invertible sheaf on D with restrictions O_{D₁}(C) and O_{D₂}(−C). Then i_*O_D and i_*T have the same class on X and have a nonzero map in each direction, but their direct sum has a positive self-extension.

The exact sequence presenting O_D as an extension of O_{D₁} by O_{D₂}(−C) presents T in the opposite order after interchanging the components and tensoring by T. Multiplying the canonical section of O(C) on the appropriate component and extending by zero gives the two nonzero maps.

For any invertible L on D, the global Cartier resolution of i_*O_D gives

    RHom_X(i_*O_D,i_*L) = RΓ(D,L) ⊕ RΓ(D,LN)[−1],
    RHom_X(i_*L,i_*O_D) = RΓ(D,L⁻¹) ⊕ RΓ(D,L⁻¹N)[−1].

The second follows from i^!i_*O_D=O_D⊕N[−1], since Li^*i_*O_D is split by that same resolution and i^!(−)=Li^*(−)⊗N[−1]. Thus T need not extend to X. Vanishing of the two cross first Ext groups forces H⁰(D,TN)=H⁰(D,T⁻¹N)=0. A section of N|D₁ multiplied by the canonical C-section extends by zero to a section of TN, and similarly a section of N|D₂ gives one of T⁻¹N. Consequently H⁰(D_i,N|D_i)=0 for both components. In the normalization exact sequence for N the nonzero H⁰(C,N|C)=H⁰(C,O_C) now injects into H¹(D,N). This gives a nonzero Ext²_X(i_*O_D,i_*O_D). The same argument works assuming just H⁰(C,N|C)≠0 if the stated T exists.

## The first thickening at an exceptional plane

Let X=Bl_p Y for a smooth projective threefold Y and a smooth k-rational point p. Let E be the exceptional plane. For any bounded coherent complex F supported set-theoretically on E, Ext³_X(F,F)=0 implies that the canonical section s_E² acts by the zero morphism F→F(2E). Trivialize ω_Y near p. On the inverse image of this neighborhood one has ω_X=O(2E), whose Hom from F to its twist is zero by threefold Serre duality. Restriction there computes these Hom groups since F is supported over p. In particular all cohomology sheaves of F are annihilated by I_E². For an ordinary sheaf F this places F scheme-theoretically on 2E. This conclusion for complexes concerns their cohomology and the zero morphism; it does not assert a derived lift to 2E.

For an explicit classification with a splitting hypothesis, take X=Bl_p P³ and choose the standard affine neighborhood of p. Its inverse image is the total space of O_{P²}(−1) with projection p₀ to E. A coherent sheaf supported on 2E is a coherent V=p₀*F on P² with action φ:V→V(−1) satisfying φ²=0. Suppose V splits as a sum of line bundles. A component from a summand O(a) to the twisted O(b−1) of φ vanishes unless b≥a+1. If the greatest and least summand degrees differ by at least two, a nonzero map from one least summand to a greatest summand twisted by O(−2), zero on the other summands, commutes with φ. It gives Hom_X(F,F⊗ω_X)≠0, hence Ext³_X(F,F)≠0. Only two consecutive degrees can occur for self-orthogonal F. Then the only action is one matrix of constants from the lower to the higher part, and row and column changes reduce it to a rank normal form. The only nonzero indecomposables are

    F_a(n)=O_{aE}⊗p₀^*O_{P²}(n),   a=1 or 2,   n∈Z.

Each is self-orthogonal. Distinct sheaves with the same a are incompatible. F₂(n) is compatible with exactly F₁(n) and F₁(n+1) among the reduced candidates. Thus at most two distinct types in this subclass can be mutually self-orthogonal. This classifies split V, without any assertion that arbitrary V splits.

For the computation set d=m−n in RHom_X(F_a(n),F_b(m)). Apply Hom to the Cartier resolution of F_a(n). Under p₀* the resulting differential is multiplication by the ath power of the divisor equation. The graded piece O(d+j) in the source matches identically the piece indexed by j+a in the target whenever j+a<b. Cancelling these equal pieces leaves the direct sum

    ⨁_{j=max(b−a,0)}^{b−1} RΓ(O(d+j))
      ⊕ ⨁_{j=0}^{min(a,b)−1} RΓ(O(d−a+j))[−1].

The two acyclic line-bundle twists on P² are −1 and −2. Substituting each a,b∈{1,2} into the direct sum in both orders gives the compatibility claims. In particular F₂(n) has endomorphism dimension four.
