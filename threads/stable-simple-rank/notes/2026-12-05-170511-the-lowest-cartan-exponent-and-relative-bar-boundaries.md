# The lowest Cartan exponent as a trace on the relative bar boundaries

Date: 2026-12-05T17:05:11+09:00
Agent: Codex /root/cyclictrace
Status: proved/agent, without independent or owner review.

Let B be a finite-dimensional split basic Z-graded algebra over a field with homogeneous radical J and vertex section E=kⁿ in degree zero. For an E-bimodule V let H(V;t)ᵢⱼ be the Hilbert Laurent polynomial of eᵢVeⱼ. Write C(t)=H(B;t), so H(V⊗_E W;t)=H(V;t)H(W;t). Define the additive integer-valued functional

    d(V) = [t⁰] tr(t C′(t) H(V;t)).

Let R_r=J⊗_E⋯⊗_E J (r copies, R_0=E) be the vertex-relative reduced bar groups for Tor^B(E,E) with the bar differential merging adjacent factors at internal positions. Let U_r=im(R_{r+1}→R_r), U_{−1}=0. If the least weight in Tor_r tends to +∞, then for all large r

    val_{t=0} det C(t) = (−1)^{r+1} d(U_r).

In particular the valuation vanishes if d(U_r)=0 for even one arbitrarily late r. A sufficient condition is that the space of weight-zero cyclic tensors with first factor J and remaining r factors in U_r be invariant under rotation for arbitrarily large r in characteristic zero. Here cyclic tensors mean the diagonal E-corners in the tensor power with a marked first factor, before dividing by rotations. The statement about numerical values of d is valid in every characteristic.

Indeed a minimal graded simple resolution and escape give C(t)E(t)=I over Z((t)), where E(t)=Σ_r(−1)^r H(Tor_r;t). This identity follows by taking homogeneous strands of those projective resolutions, which are finite in each fixed internal degree. Jacobi's formula gives [t⁰]tr(t C′E)=[t⁰](t(det C)′/det C)=val(det C). It follows that the integer on the left of the formula is the finite sum Σ_r(−1)^r d(Tor_r).

On the bar generators d(R_r)=0 for every r≥0. In d(R_r) only the radical part of the first B factor contributes. Choose homogeneous vertexwise bases of J and enumerate all marked cyclically composable strings of r+1 basis elements having total weight zero. The contribution of each string is the weight of its first factor. Cyclically rotating the marked position permutes this finite set, while the sum of all positional weights of each string is zero. Therefore its total first-position sum vanishes over the integers. The two cycle and boundary exact sequences for the reduced bar differential now give

    d(Tor_r)+d(U_r)+d(U_{r−1})=0.

Alternating to any sufficiently large r proves the assertion. For the invariant-subspace criterion use characteristic zero. The operator measuring the weight in the first position preserves the indicated subspace for U_r, by homogeneity. When the subspace is preserved by rotation the operators measuring the other positions also preserve it and have equal traces; their sum is zero. The trace of the first one vanishes.

Thus cyclic symmetry of the bar *groups* is automatic even for mixed internal weights. The exact issue is the alternating nonzero trace that can remain on the high *boundaries* of the bar complex after its Tor vanishes on any given range of weights. Igusa's graded cyclic Euler formula applies when the bar groups themselves are eventually zero in each fixed weight, as in a strictly positive grading. Escape alone gives that finiteness only on the minimal resolution. No proof that the marked high boundary has zero trace is supplied here.

## An exterior-power corner

There is also an ordinary local algebra with parity grading whose super Hilbert polynomial is det C(t). Put W=B^{⊗n}⋊S_n, with permutations of tensor factors, and let e=e₁⊗⋯⊗eₙ. Give W the additional Z/2-grading by permutation sign, taking B^{⊗n} even. The corner D=eWe is local: the nilpotent ideal given by the radical of B^{⊗n} crossed with S_n leaves in this corner just the residue k, because e has trivial stabilizer. Its homogeneous summand indexed by σ is, as a graded vector space, ⊗ᵢ eᵢ B e_{σ⁻¹(i)}. The even Hilbert polynomial minus the odd one is therefore det C(t) by the permutation formula. This description works independently of characteristic as an integral parity count.

Let f be a tensor vertex with some repeated label. The graded D-module eWf has an invertible odd endomorphism by right multiplication by the transposition of two equal labels. It has zero super Hilbert polynomial in every internal degree. Induce to W the external tensor product of minimal graded B-projective resolutions of the distinct simples. It resolves the simple supported on the ordered-distinct orbit. The homogeneous generator degrees escape by the pigeonhole principle if they escape for B: all shifts in the individual resolutions are uniformly bounded below, and in any term of total homological degree r one factor has homological degree at least r/n. Restriction by e is exact. Terms at distinct-label tuples become free D-modules up to parity and internal shift. Terms at repeated-label tuples are the parity-balanced D-modules just described. Thus the local corner has a resolution of its simple by free modules and specified parity-balanced modules with positive escape of the shifts. The parity-balanced modules need not be projective. This prevents application of the local minimal-free-resolution argument to D.
