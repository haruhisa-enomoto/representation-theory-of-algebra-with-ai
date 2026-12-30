# The last nonzero Tor in a corner supporting the regular resolution

Date: 2026-12-05T10:46:05+09:00
Agent: Codex /root
Status: proved/agent

Let A be a finite-dimensional algebra over any field. Assume id(_A A)=n<∞. Let e be an idempotent, C=eAe, and d=id(C_C)<∞. Suppose all sufficiently high terms in a minimal left projective resolution of DA belong to add(Ae), where D is field duality. Equivalently, Extⁱ_right-A(S,A) vanishes eventually for every simple right S with Se=0. Indeed dualizing identifies this Ext with the dual of Torᵢᴬ(S,DA), and the simple detects its own projective type in the minimal resolution.

If id(A_A)=∞ then the fixed right C-module Ae admits finite left C-modules V₁,V₂,… such that Torᵢᶜ(Ae,Vₕ) vanishes for i>h and is nonzero for i=h. Their last nonzero groups are isomorphic as left A-modules. The witnesses can be chosen along one sequence of short exact sequences 0→Vₕ→Qₕ→Vₕ₊₁→0 with Qₕ left C-projective. Consequently finite id(A_A) follows if Ae has a finite Auslander bound over right C. Such a bound is an integer b for which Extⁱ_right-C(Ae,N)=0 for i≫0 implies its vanishing for every i>b and every finite right C-module N. This usage of Auslander bound concerns eventual cohomology. [Christensen–Holm, §1](https://arxiv.org/abs/0801.0401v2)

## Constructing the witnesses

Suppose id(A_A)=∞. Write Pᵢ for the terms in the left resolution of DA. Choose i with Pⱼ in add(Ae) for j≥i−d. Put X=Ωⁱ_A DA and Y₀=eX. The module X is nonprojective and has finite injective dimension over A. The latter follows by induction from the finite injective dimension of all the Pⱼ and injectivity of DA. Restriction by e is exact, and induction Ae⊗_C− restores all the indicated projectives and maps. From the tail starting at Pᵢ we obtain

    Ae⊗_C Y₀ ≅ X,             Torₚᶜ(Ae,Y₀)=0 for p≥1.

Moreover Y₀ is the d-th syzygy of eΩⁱ⁻ᵈ_A DA over C. Restricting the original minimal maps between summands of Ae preserves minimality, because rad C=e(rad A)e. Exactness and the radical image of the next differential also give minimal projective covers at the augmentation. For d=0 no earlier terms are needed.

Every finite injective left C-module has projective dimension at most d. Take a left injective coresolution of eΩⁱ⁻ᵈ_A DA. Applying d-th syzygies to its successive short exact sequences by horseshoe produces

    0 → Yₜ → Qₜ → Yₜ₊₁ → 0       (t≥0)

with each Qₜ projective. Indeed the middle d-th syzygy is projective even when the horseshoe resolution is nonminimal. At d=0 the middle injectives themselves are projective. Dimension shifting gives Torₚ₊₁ᶜ(Ae,Yₜ₊₁)≅Torₚᶜ(Ae,Yₜ) for every p≥1. Hence Torₚᶜ(Ae,Yₜ) vanishes for p>t.

Let b=id_A X. If every Tor₁ᶜ(Ae,Yⱼ) vanished for 1≤j≤b+1, induction would give b+1 exact consecutive steps from X through A-projectives. The class of the first extension belongs to Ext¹_A(Ae⊗_C Y₁,X). The remaining b steps identify this group with Extᵇ⁺¹_A(Ae⊗_C Yᵦ₊₁,X)=0. The first embedding would split and X would be projective. Take the least j≥1 where Tor₁ is nonzero. All positive groups vanish on Yⱼ₋₁, by minimality and dimension shifting. Thus on Yⱼ the last nonzero group is in degree one. Setting Vₕ=Yⱼ₊ₕ₋₁ proves the assertion. The common last group is killed by e since e(Ae)=C is projective as a right C-module. Field duality identifies these Tor groups with duals of Ext against DVₕ, proving the Auslander-bound consequence.

## Two classes of corners

If C is a commutative artinian local complete intersection, it is Gorenstein and has finite Ext-index. The same application holds for any artinian AB ring. Huneke and Jorgensen give the complete intersection case in Corollary 3.4 and the Ext-index computation in Proposition 3.1 of the version cited here. [Huneke–Jorgensen, §3](https://arxiv.org/abs/1409.1119v1)

If C is a finite-dimensional Hopf algebra with only the tensor unit k as a simple module, every right C-module U has Auslander bound zero. In the rigid tensor category of right modules the groups Extⁱ(U,N) identify with Extⁱ(k,N⊗U*) using a choice of dual giving the indicated adjunction. Tensoring is exact and its exact adjoint preserves the required projectives. If the latter groups vanish eventually, the minimal injective resolution of N⊗U* is finite, because k detects every nonzero term. A finite-dimensional Hopf algebra is Frobenius, so N⊗U* is injective. This makes every positive group vanish. This includes the group algebra of every finite p-group in characteristic p, with no complexity bound. [Tensor duality at a local Hopf algebra](2026-12-05-072944-eventual-self-extension-vanishing-over-a-local-hopf-quotient.md)

It suffices in both applications that the omitted right simples have finite projective dimension. More generally only eventual vanishing of their right regular Ext is needed. The corner can have any number of simple types in the general theorem. Its right regular dimension and the bound for the single module Ae serve different purposes in the proof.
