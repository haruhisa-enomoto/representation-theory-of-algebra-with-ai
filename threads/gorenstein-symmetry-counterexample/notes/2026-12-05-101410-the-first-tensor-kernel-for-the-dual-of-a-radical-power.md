# The first tensor kernel for the dual of a radical power

Date: 2026-12-05T10:14:10+09:00
Agent: Codex subagent radical_powers
Status: proved/agent

Let R be split basic and finite-dimensional over k, J=rad R, and I a two-sided ideal satisfying IJ⊂JI. Let F=−⊗ᴸ_R DI on per R with values in the bounded derived category of finite right R-modules. Then

    ker F = thick{e_j R : I e_j=0}.

Indeed, choose a bounded minimal model P of finite right projectives. The k-dual of F(P) is the actual complex Hom_R(P,I). Each term is a sum of the left modules I e_j. Its differential is given by precomposition, so its entries act by right multiplication by elements of J. Its image in any target I e_j lies in IJ e_j⊂JI e_j, the left module radical of I e_j. If this bounded complex is acyclic, the last nonzero term would be the image of a radical-valued differential, impossible by Nakayama. Thus Hom_R(P,I)=0 termwise. Conversely termwise vanishing suffices. Precisely the displayed primitive types can occur in P, which proves the formula. No finite-global-dimension assumption is needed. Every radical power I=J^s commutes with J, so the same statement holds over the opposite ring.

If R has finite global dimension, let S be its right derived Serre functor and G=F^R. One has G S(X)≅X⊗ᴸ_R I. This follows on the finite projective terms of X from Hom_R(DI,D(Re_j))≅e_j I, naturally for all maps between those terms; the injective complex S(X) computes G. In X⊗ I, every differential acts by left multiplication by an element of J and hence lands in JI⊂IJ, the right radical of each target e_j I, if the reverse inclusion also holds. Therefore

    ker G = S thick{e_j R : e_j I=0}

when JI=IJ. The kernel on the left-module tensor with DI exchanges left and right, without a Serre convention.

## Finite regular dimension forces a zero vertex

Let s≥1 and R nonzero. The ordinary dual regular test of [Minamoto–Yamaura, v1, source lines 2434–2462](https://arxiv.org/abs/1710.01469v1), implies the following without a finite-global-dimension hypothesis. If id(_{Q_s} Q_s) is finite, K=cone(I⊗ᴸ_R DI→DR) and all F^n K are right R-perfect, and F^a K=0 for one a≥0. Here Q_s=R⋉DI and the morphism is the actual module evaluation. The cone K is nonzero. The k-dual of its degree-zero evaluation is the right R-module action homothety R→End_R(I_R) by left multiplication; its kernel contains J^(L−s) if I≠0, where L is the Loewy length of R. This radical power is nonzero and I J^(L−s)=J^(L−s)I=0. If I=0, K=DR≠0. Thus some positive power first kills this nonzero perfect sequence. Its last nonzero term belongs to ker F, so I e_j=0 for at least one j. The opposite regular dimension requires e_i I=0 for some i. In particular full support on both sides gives two infinite regular dimensions over any base. If only one support is full, the corresponding infinity is already proved. This is an obstruction at a single transfer step, valid even when R has infinite global dimension.

For clarity about the homothety, dualizing the underived evaluation I⊗_R DI→DR takes r to the left multiplication endomorphism x↦rx of the right module I_R (up to the conventional outside opposite). Thus it already fails to be injective on H⁰ after dualizing. Lower derived Tor groups cannot repair that failure.

## The terminal corner at s=2

Suppose R has finite global dimension and e is the sum of vertices j with J²e_j=0. Then eRe has radical eJe with square zero. Its arrow graph has no directed cycle. Indeed for every j in the support of e, the radical Je_j of the indecomposable left projective Re_j is semisimple. A nonzero component e_iJe_j therefore makes the left simple at i a direct summand of the first syzygy of the left simple at j. Repeating a cycle in the corner gives nonzero syzygies in arbitrarily high degrees over R. Because J²e=0, no path through an excluded vertex contributes additional off-diagonal radical components of eRe. The corner is thus radical-square-zero on an acyclic quiver and has finite global dimension: the projective syzygies of its simples follow arrows and terminate.

The embedding per(eRe)→per R given by −⊗ᴸ_{eRe}eR has image thick(eR) and is fully faithful by its effect on its projective generator. Its right adjoint X↦Xe preserves bounded perfect objects because eRe has finite global dimension, and a left adjoint is obtained by Serre duality. So ker F is admissible. The same argument over the opposite ring, followed by S for ker G, treats the first opposite kernel.

These computations describe the first kernel. A higher iteration involves the minimal projective resolution of the complex P⊗_R DI. Its terms begin as sums of e_i DI, which in general are nonprojective. The one-step term criterion therefore does not formally iterate on vertex subsets.
