# Reduction to the diagonal measures both projective dimension and the height of the regular dual

Date: 2026-12-13T23:53:16+09:00
Agent: OpenAI Codex (GPT-6)
Status: proved/agent except for literature precedents explicitly distinguished below. No independent audit or owner check.

The [cone criterion for triangular algebras](2026-12-13-230542-the-cone-of-the-structure-map-tests-bounded-duals-in-a-triangular-algebra.md) has a numerical version. The same reduction explains why a counterexample built by gluing cannot in general be replaced by its pieces with zero arrows. Throughout use finite right modules over finite-dimensional algebras over a field. For bounded-above complexes with finite terms set

    h_T(X) = sup H•RHom_T(X,T),
    pd_T(X) = sup{n : Hom_D(T)(X,S[n])≠0 for some simple right T-module S}.

Allow both infinities, with sup ∅=−∞. The second convention is the usual projective dimension on nonzero modules, by testing a minimal projective resolution.

## Reduction by a nilpotent ideal

Let D=T/J with J nilpotent, and write X₀=X⊗ᴸ_T D.

1. Always pd_T(X)=pd_D(X₀). Indeed the simples are precisely the inflated simples of D and derived adjunction computes each individual test, preserving also its multiplicity over the endomorphism division algebra.
2. If D_T has finite projective dimension, then h_D(X₀)≤h_T(X). If also every Jⁱ/Jⁱ⁺¹ for i≥1 has finite projective dimension over D on the right, equality holds.
3. Under the first finiteness assumption in (2) alone, for any integer d≥h_T(X) one has canonically as left D-modules

       D⊗_T HᵈRHom_T(X,T) ≅ HᵈRHom_D(X₀,D).

For (2), testing against D_T gives h_D(X₀) by adjunction. Testing against any target of finite projective dimension gives no higher degree than h_T(X), working along its finite projective resolution. Apply this same argument over D to all the layers of the J-filtration of T and use adjunction, then use long exact sequences to get the reverse inequality. For (3), more generally any right T-target W of finite projective dimension satisfies

    W⊗_T HᵈRHom_T(X,T) → HᵈRHom_T(X,W)

isomorphically. The map uses functoriality on W and evaluation. This is clear on finite projectives. For a finite resolution of W the vanishing above d makes the right side a cokernel on its first projective presentation, by two applications of the long exact sequence. Naturality gives the left D-action at W=D.

### Triangular algebras

Take T=[[A,W],[0,B]], D=A×B and a right module Z=(U,V,α:U⊗_A W→V). Put

    C_Z = cone(U⊗ᴸ_A W → V)

using the natural projection followed by α. Then

    Z₀ ≃ (U,C_Z),
    pd_T(Z) = max(pd_A U,pd_B C_Z),                                      (1)
    h_T(Z)  = max(h_A U,h_B C_Z)      if W_B has finite projective dimension. (2)

The projective dimension formula (1) is the result of Minamoto–Yamaura, [Homological dimension formulas for trivial extension algebras](https://arxiv.org/abs/1710.01469v1), section “Upper triangular matrix algebras”, source lines 3334–3375, with the same right convention and the same derived structure map. We give the short proof via simple targets above. In (2) no left perfection is needed. If C_Z has unbounded cohomology, regular duals still use the bounded-above projective resolution.

To see the identification, a resolution by finite projective right T-modules P gives P⊗_T D equal in the first component to Pe and in the second to the termwise cokernel of Pe⊗_A W→Pf. These structure maps are injective with projective cokernels on projective triples, first on eT,fT and then on sums and summands. Hence this cokernel complex computes the indicated cone since Pe is a projective resolution of U and Pf resolves V. This proves the identification even for arbitrary W. For the regular dual, J is the inflated (0,W), of finite projective dimension over D and T if W_B is perfect. Then D_T is perfect by the quotient sequence. Right perfection cannot simply be dropped. With A=k, B=k[t]/(t²), W=k and Z=(0,k), the corner heights are 0 or −∞, but testing Z against eT gives Extⁿ_B(k,k)=k for all n≥0.

For a cartesian two-arm gluing with source-projective bimodules perfect at the target, and common target V, C_Z≃V[1]. Hence h and pd are the maxima of the two source invariants and the target invariant plus one. The pd formula needs no target perfection. In a mapping torus for a twisting automorphism, the same argument for (1,ψ) gives C_Z≃M[1] and both invariants increase by exactly one. For the join the pd formula still applies but target perfection usually fails. One must compute the regular-target Ext separately there.

## Split quotients and the obstruction to zero arrows

Here π:T→D is any split unital algebra surjection, not necessarily with nilpotent kernel, and D_T has finite projective dimension. For right D-modules X,Y indicate inflation by a hat. The comparison triangle I_D(X,Y)→E_D(X,Y)→S_D(X,Y) is a direct summand as a triangle of k-complexes of the corresponding one on the inflations over T. More precisely, on a T-projective resolution P of X̂ the latter triangle is identified with the three Hom totalizations over D from P⊗_T D into a D-projective resolution Q of Y. Here E is product, I finite support and S the quotient. The test source over D need not have bounded cohomology.

Take a bounded resolution K of the (D,T)-bimodule D by bimodules projective on the right over T, obtained by truncating the right bar resolution at a projective syzygy. Then Q⊗_D K is a T-projective resolution of Ŷ. The map from this complex to Q induces quasi-isomorphisms on all three totalizations from P. For products this uses bounded-above projectivity of P. For sums take the cone and filter by j−i in the direct-sum totalization of

    Hom_T(Pⁱ,Qʲ⊗_D cone(K→D)ˡ).

At fixed i,j this is exact in l, which runs over a fixed finite interval. Hence the filtration is finite in each total degree with acyclic associated graded. This proves the assertion for sums, then also for the quotient. Finally Hom from P into Q identifies on each totalization with Hom over D from P⊗_T D into Q by adjunction.

Via a fixed section D→T, restriction of P resolves X by possibly nonprojective D-modules. The natural projection P→P⊗_T D is D-linear and splits the augmentation P⊗_T D→X in the derived category, since its composite is the resolution map. Passing to bounded-above projective D-resolutions realizes this splitting up to homotopy. Precomposing Hom complexes with the splitting maps preserves both finite support and the homotopies. This proves the direct summand assertion.

Consequently, if any syzygy of X̂ violates ARC over T then a syzygy of X violates ARC over D, at an index **no greater** than that of the given syzygy. Indeed h_D(X)≤h_T(X̂) by the splitting and testing against D_T. If X were perfect over D its inflation would be perfect by finite projective dimension of D_T. All positive singular self-maps vanish for X by the summand result and the ordinary-to-singular comparison on a syzygy with vanishing positive regular Ext. Thus the same index already works for X. In particular for T triangular with W_B perfect, if both A and B satisfy ARC there can be no counterexample among syzygies of zero-arrow triples.

For the index-zero assertion one can avoid complexes entirely. For all positive n the inflation on Extⁿ_D(X,Y) splits by restricting Yoneda extensions along the section. If X̂ is AR-orthogonal then Ext^{>0}_T(X̂,D)=0 by finite projective dimension of D_T, and the two split injections give AR-orthogonality of X. If X were projective then X̂ would have finite projective dimension and the regular Ext vanishing would make it projective.

## Canonical implications

This sharpens the bounded-dual correction for triangular calculations and records a limitation of replacing a gluing module by its diagonal pieces. The standard projective dimension formula is included to distinguish the two finiteness questions.
