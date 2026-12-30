# Support of a radical power after two consecutive Tor zeros

Date: 2026-12-05T09:48:20+09:00
Agent: Codex
Status: proved/agent

Let R be a finite-dimensional algebra, J=rad R, s≥1, S=R/Jˢ and X a finite left R-module. Write Pᵢ for the terms of its minimal left projective resolution and ΩᶦX for the images of its differentials (with Ω⁰X=X). For i≥1 one has

    Torᵢᴿ(S,X)=Torᵢ₊₁ᴿ(S,X)=0  ⇒  JˢPᵢ=0 and Jˢ⁻¹ΩᶦX=0.

For s=1 the assertion means Pᵢ=ΩᶦX=0. No grading or assumption on the field is needed.

Write dᵢ:Pᵢ→Pᵢ₋₁ and Z=im dᵢ₊₁. In the resolution reduced modulo Jˢ the class of Jˢ⁻¹Pᵢ is killed by the induced differential since dᵢ is radical. Exactness in degree i gives Jˢ⁻¹Pᵢ⊆Z+JˢPᵢ. The image of Jˢ⁻¹Pᵢ in Pᵢ/Z therefore equals its own radical multiple, hence is zero by Nakayama. This proves Jˢ⁻¹Pᵢ⊆Z and Jˢ⁻¹ΩᶦX=0. The second vanishing, shifted to Tor₁(S,ΩᶦX), makes S⊗Z→S⊗Pᵢ injective. Equivalently Z∩JˢPᵢ=JˢZ. Thus JˢPᵢ=JˢZ⊆Jˢ⁺¹Pᵢ by minimality, and nilpotence gives JˢPᵢ=0.

More generally the assertion works for two-sided ideals I,K with KJ=JK=I. Vanishing of the two Tor groups with R/I gives KPᵢ⊆Z+IPᵢ; Nakayama on its image gives KPᵢ⊆Z. The intersection identity gives IPᵢ=IZ⊆IJ Pᵢ=JI Pᵢ, forcing IPᵢ=0.

## Projective dimension and the simple support

For finite q=pd(S_R) we obtain JˢPᵢ=0 and Jˢ⁻¹ΩᶦX=0 for every i>q and every finite left X. A right simple type occurs as a composition factor of Jˢ precisely when its primitive label e satisfies Jˢe≠0. The projective Re cannot occur in these high left resolutions. The left simple corresponding to e has injective dimension at most q by testing Ext from all simples. By field duality the corresponding simple right module has projective dimension at most q. Conversely, if all simple right constituents of Jˢ have finite projective dimension, then so does Jˢ by a composition series and S_R is perfect by the quotient sequence. These arguments use a basic primitive frame or its Morita equivalent. In particular, for Jˢ≠0, if m denotes the largest finite projective dimension of these simple right constituents, then m≤q≤m+1.

For s≥2, if all left modules over R/Jˢ⁻¹ have a short exact presentation by two members of one fixed finite additive category, the high left syzygies just obtained have that same presentation over R. Thus R is left (q+1)-Igusa–Todorov. This implies Gorenstein symmetry in both orientations: the finite projective dimensions of left modules are uniformly bounded by the Igusa–Todorov inequality. The finite injective dimensions of the high left syzygies are also uniformly bounded by duality and two rotations of their presentations. In a finite-left, infinite-right failure those syzygies of DR have finite injective dimensions growing at least as their indices. For a finite-right, infinite-left failure the high left regular cosyzygies already contradict finite left finitistic dimension. [The regular syzygy bounds](2026-12-05-085632-consecutive-terms-of-the-regular-resolution-supported-on-one-corner.md)

This applies for s=2 or 3. In the second case a module annihilated by J² has a projective cover over R/J² with semisimple kernel. In particular, right perfection of R/J³ suffices for both orientations of symmetry without any separate left perfection assumption.

## The square of the radical

For s=2 all left syzygies past q are semisimple. Let G be the set of right simple labels of finite projective dimension, and B the other labels. There is no arrow from G to B in the right Gabriel quiver. Indeed every eᵢS has finite right R-projective dimension, and for i∈G the radical of eᵢS is a semisimple perfect right module by the sequence with top at i. Its constituents are the targets of all arrows starting at i. In particular e_G R e_B=0. The corner at G has finite global dimension: right modules supported on G have the same minimal resolutions there and over R. Moreover J²e_B=0 by the preceding support test, so the corner at B has radical square zero.

It follows that for a strongly connected R with J²≠0 and infinite global dimension, neither left nor right J² is perfect. Indeed nonzero J² has a right simple constituent, which would lie in G under the right perfection hypothesis. Strong connectivity then makes G all vertices; the left assertion uses Rᵒᵖ. For split basic R of this kind, the graded extension R⋉D(J²) therefore has both regular injective dimensions infinite. On the finite-left side the degree-zero part of the regular dual would force J²_R perfect by the ordinary trivial-extension dimension formula, and the other side is its opposite. [Minamoto–Yamaura, the formula for modules in two adjacent degrees](https://arxiv.org/abs/1710.01469v1)

The result of Chen, Iyengar and Marczinzik for the Jacobson radical itself says that its injective dimension equals the global dimension for a semiperfect noetherian ring. Its higher-syzygy discussion concerns syzygies of the semisimple quotient. The two Tor degrees here concern the ordinary powers Jˢ. [Chen–Iyengar–Marczinzik, first main theorem and its discussion](https://arxiv.org/abs/2210.08691v1)
