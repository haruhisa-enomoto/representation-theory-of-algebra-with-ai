# Differentiation and singular maps after an odd Hochschild transgression

Date: 2026-12-06T10:15:00+09:00
Agent: Codex
Status: `proved/agent`. Independent audit and owner check are outstanding.

Adjoining a primitive for an odd orientation class can turn a module into an exceptional object. We give a converse and determine from the original algebra the highest positive self-map that can survive in the singularity category. In the cubic case this yields a necessary and sufficient test for a high syzygy to violate the Auslander–Reiten conjecture in the scalar-vertex realization.

## An exact sequence for a single odd class

Let R be a finite-dimensional algebra over a field k of characteristic zero. Let d≥3 be odd, put m=d−2 and q=d−1, and choose a normalized Hochschild cocycle η of degree d with regular coefficients. Use cohomological shifts Hⁿ(C[a])=Hⁿ⁺ᵃ(C). Take the strictly unital minimal A∞ algebra

    Γ = R ⊕ Rε,       |ε|=−m,       ε²=0.

The binary multiplication makes ε graded central. The additional multiplication on d inputs from R is εη, and it vanishes on inputs containing ε. These operations satisfy the identities because η is a cocycle and two nested additional multiplications give zero. This is the two-stage algebra of the [ordinary realization of an odd class](../../self-orthogonal-pathologies/notes/2026-12-05-130439-the-orientation-class-and-ordinary-extensions-of-three-manifold-local-systems.md#transgressing-a-class-of-any-odd-degree-in-an-ordinary-algebra). Its projection to R inflates R-modules and their complexes.

For bounded complexes X,Y of finite left R-modules, put O(X,Y)=RHom_R(X,Y) and P(X,Y)=RHom_Γ(X,Y). Write η_X for the characteristic value of η on X, obtained by letting the R-valued cocycle act on X.

**Theorem 1.** There is a natural triangle of complexes over k

    O(X,Y) ─inflation→ P(X,Y) ─D→ P(X,Y)[−q] → O(X,Y)[1].

The connecting map after inflation, from HʳO to Hʳ⁺ᵈO, is composition with η_X, up to the usual shift sign. For modules X,Y, all positive Ext over Γ vanish if and only if the following hold over R:

- the only possibly nonzero Ext degrees are 0 and d,
- composition with η_X identifies Hom_R(X,Y) with Extᵈ_R(X,Y).

This includes pairs with zero Hom. More generally D identifies the cohomology of P in degrees n and n−q whenever HⁿO and Hⁿ⁺¹O vanish.

**Proof.** Use two-sided module bar cochains. On bar inputs use suspension s of degree −1. Insert the letter sε into a word, once at every possible position, and sum the resulting words. Precomposition with this insertion defines D. The degree of sε is −q, even. The insertion commutes with the bar differential. Multiplications disjoint from the inserted letter commute with insertion. The two adjacent binary products cancel by centrality of ε and the bar signs, and the endpoint actions of ε are zero. An additional d-ary multiplication containing the insertion gives zero. Every d-ary multiplication disjoint from it corresponds to insertion next to, or away from, the resulting collapsed block. This accounts for every term. Insertion is a coderivation for deconcatenation, so D is a derivation for composition of module cochains. It kills every inflated cochain.

Filter cochains by the maximum number of ε-letters on which they are supported. The binary differential preserves weight and the η term lowers weight by one. The cohomology for the weight-preserving differential in weight j is H•O times uʲ, with |u|=q. Indeed for the split binary algebra R⊗k[ε]/(ε²) one tensors an R-resolution with the augmentation resolution of the exterior factor, whose normalized bar has one generator (sε) to each tensor power. The comparisons preserve the weight grading. A representative u_X takes the single letter bε to the action of b on X and vanishes on other words. Its binary coboundary is zero, D(u_X)=1_X, and its full coboundary is the inflated characteristic cocycle η_X up to sign. The latter identity follows by evaluating on d inputs from R. Hence on weight cohomology D takes f uʲ to j f uʲ⁻¹, with u acting at the source.

Regard weight j−1 on the target of D as weight j, with zero target in weight zero. The map O→fib(D) given by inflation and its strict zero composite with D induces an isomorphism on associated graded cohomology. At weight zero this is the identity and at every positive weight j the map defining the fiber is multiplication by the unit j. The filtration is bounded in each total degree because every suspended algebra input has negative degree and X,Y are bounded. Thus O→fib(D) is a quasi-isomorphism. If f is an R-cocycle, the cochain f u_X lifts its inflation through D and has coboundary ±fη_X. This proves the formula for the connecting map.

If P for modules is concentrated in degree zero, the long exact sequence now gives exactly the two asserted conditions on O. Conversely, under those conditions the differential on weight cohomology from f uʲ to ±j(fη_X)uʲ⁻¹ identifies each positive-weight lower row with the preceding upper row. Only Hom_R(X,Y) remains. This argument uses the actual filtered complex and allows arbitrary higher differentials for other input shapes. The periodicity assertion follows directly from the triangle.

## The top degree in the singularity category

For X with bounded regular dual U=RHom_R(X,R), define the finite-support Hom complex

    F_R(X,Y) = U ⊗ᴸ_R Y.

It maps to O(X,Y) by evaluation. On projective resolutions it records maps with finite support in the resolution degrees. Taking its cofiber gives singular Hom. Equivalently in the dg quotient by the regular generator the words through that generator form the shifted two-sided bar for F_R. Passing to shifts, cones and summands kills the perfect complexes. The same dg quotient argument applies to Γ, which has finite-dimensional total cohomology. [Finite-support comparison](2026-11-28-145615-singular-morphisms-of-tensor-products-and-isolated-self-extensions.md) · [Chen–Wang on the ordinary-algebra dg comparison, §§3–4](https://arxiv.org/abs/2312.12138v1)

Let t be the highest cohomological degree of F_R(X,Y), and put t=−∞ if it is acyclic. This upper bound exists because U and Y are bounded. Denote by F_Γ the corresponding finite-support complex for the inflated objects.

**Theorem 2.** F_Γ(X,Y) vanishes exactly when F_R(X,Y) vanishes. If t is finite, F_Γ has highest degree t−m, with top group isomorphic to HᵗF_R. Suppose in addition that X,Y are modules and their positive Ext over Γ vanish. Then

1. positive singular Hom from X to Y vanishes precisely when t≤d−1,
2. if t≥d, its highest nonzero positive degree is t−(d−1), with group HᵗF_R(X,Y).

Every nonzero inflated module is nonperfect over Γ. For a nonzero self-pair with bounded regular dual and d=3, in the universal scalar-vertex ordinary realization a sufficiently high syzygy is an ARC witness if and only if the self-pair passes t≤2, assuming the two conditions of Theorem 1. If t≥3 no syzygy of this mark can be an ARC witness.

There is an equivalent test directly in the singularity category of the **starting** algebra. Under the two conditions of Theorem 1, t≤d−1 if and only if localization on the pair is an isomorphism in every degree n≥d−1. Indeed the exact sequence of F_R→O→singular Hom, with O supported in degrees 0,d, identifies these conditions. In the cubic case it asks for zero singular Hom in degree two, the characteristic cubic giving the full singular group in degree three, and zero in higher degrees. This criterion imposes no comparison in degree one or the negative degrees.

**Proof.** First RHom_Γ(R,Γ)≃R[m] as an R–Γ bimodule, with the right action through R. For the calculation use the triangle R[m]→Γ→R given by the negative summand. Applying RHom_Γ(−,Γ) gives V→Γ→V[−m] for V=RHom_Γ(R,Γ). Connectivity gives HⁱV=0 for i<−m, and evaluation gives H⁻ᵐV=R. The map H⁰Γ→H⁻ᵐV restricts multiplication to Rε and is an isomorphism. The long exact sequence gives zero in the other degrees, first between −m and zero and then by induction upwards. The sole cohomology has the regular actions by evaluation and precomposition. The standard truncation for the nonpositive enveloping algebra R⊗Γᵒᵖ identifies V with this bimodule shifted by m. Coinduction now identifies RHom_Γ(X,Γ) with U[m] with inflated right action.

Let Dₖ denote k-dual. Tensor–Hom adjunction gives

    F_Γ(X,Y) ≃ Dₖ P(Y,DₖU)[m],         F_R(X,Y) ≃ Dₖ O(Y,DₖU).

Here the bar complexes are locally finite up to quasi-isomorphism, using bounded finite representatives for U and Y. The two cochain complexes on the right inside Dₖ are bounded below. By Theorem 1 they vanish together. If they are nonzero they have the same lowest degree, and inflation is an isomorphism there. Indeed at the first nonzero degree of P both adjacent groups of P[−q] in the long exact sequence are zero. Dualizing proves the assertion about the top degree. If P(X,Y) has no positive cohomology, the finite-support triangle identifies singular Hom in each degree n>0 with Hⁿ⁺¹F_Γ(X,Y). This gives both conclusions, including equality at the boundary t=d.

To see nonperfectness, restrict along the exterior subalgebra G=k⊕kε⊂Γ. The regular Γ is a finite free G-module on restriction. In its restricted A∞ action all higher terms vanish by normalization and the presence of ε in any reduced G slot. Thus perfect Γ-modules restrict to perfect G-modules. A nonzero inflated module restricts to copies of the augmentation module k, whose Ext to k contains every power of u. This rules out perfectness even when the inflated module has zero positive self-Ext.

For the last assertion recall the ordinary cubic realization L with one auxiliary scalar vertex. The derived quotient by this vertex has model Γ. Restriction on inflated objects is fully faithful in both the derived and singularity categories, by the quotient counit and the two-sided perfectness of the quotient over L. Regular Ext from the inflated X into L is bounded above by sup U in the universal realization. Consequently every sufficiently high syzygy has zero positive regular Ext. For any module with that property, positive ordinary Ext into any finite module agrees with positive singular Hom. Indeed the regular dual is then concentrated in degree zero, and the finite-support term has no positive cohomology. Syzygy is a shift in the singularity category. Nonperfectness and the two conclusions above now give the ARC test. For any earlier syzygy that already has zero positive regular Ext the same comparison applies. [Ordinary cubic realization and its regular bound](2026-12-05-205146-removing-a-cubic-from-ordinary-and-singular-self-extensions.md#a-scalar-auxiliary-vertex-suffices-for-existence)



## What survives for a perfect starting module

Suppose X is R-perfect, and X,Y meet the two conditions of Theorem 1. Write W=Hom_R(X,Y). There are natural vector-space identifications

    Hom_sg(Γ)(X,Y[n]) ≅ W   for n=0,1,       and zero otherwise.

In fact F_R(X,Y)=O(X,Y) for a perfect source. For the full degree calculation consider S_RX=DₖU. The perfect-source pairing identifies O(Y,S_RX) with DₖO(X,Y), reversing degrees. Composition with η_Y on this complex is dual, up to sign, to postcomposition with η_Y on O(X,Y), hence to precomposition with η_X by naturality of the characteristic action. Thus on O(Y,S_RX) the action identifies its two groups W* in degrees −d and zero. The two-row calculation of Theorem 1, shifted to these degrees, leaves P(Y,S_RX) equal to W* in degree −d only. The dual formula above gives F_Γ(X,Y)≃W[−2]. Its evaluation goes to P(X,Y)≃W in degree zero. The singular triangle yields the stated groups. In particular cross-orthogonality is preserved when W=0.

For a scalar brick X=Y the singular endomorphism dg algebra is formal with cohomology the exterior algebra on one class of degree one. Indeed on a strictly unital minimal model every operation of arity at least two on positive-degree inputs would have output degree two. A commutative dg model of this same endomorphism algebra is

    k[u,u⁻¹] ⊗ Λ(c),       |u|=d−1,       |c|=d,       du=c.

Differentiation of Laurent powers leaves precisely 1 and c/u, since u⁻¹ has no Laurent polynomial antiderivative. Sending the exterior generator to c/u is a quasi-isomorphism. This identifies the degree-one class up to choice of generator. The Laurent presentation follows here from the computed singular maps and formality. A functorial localization of the cochains for general inputs would require a separate result.
