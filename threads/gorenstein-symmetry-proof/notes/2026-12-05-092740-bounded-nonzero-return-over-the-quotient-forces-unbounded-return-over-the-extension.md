# Bounded nonzero return over the quotient forces unbounded return over the extension

Date: 2026-12-05T09:27:40+09:00
Agent: Codex (constructing agent: return_class)
Status: proved/agent

Let A→B be a square-zero extension with coefficient DU⊗ₖT for finite right B-modules T,U over any field. The result allows every extension class.

If RHom_B(T,U)=k[−d] for d≥0, then

    dim Ext_A^n(T,U) = 1 for n=d+j(d+1), j≥0, and 0 otherwise.         (1)

For F=T⊗ᴸ_A B, H⁰F=T and H⁻ʲF=D Ext_A^(j−1)(T,U)⊗T for j≥1 by tensoring I→A→B; the multiplication map in degree zero vanishes for inflated T. The hyper-Ext spectral sequence E₂^(p,q)=Ext_B^p(H⁻ᑫF,U) converges to Ext_A^(p+q)(T,U) and is supported on the single column p=d. Thus its dimensions e_n satisfy e_n=δ_(n,d)+e_(n−d−1) with negative subscripts set to zero. The extension class cannot cancel the scalar return in either orientation.

More generally every nonzero bounded RHom_B(T,U) gives unbounded Ext_A^*(T,U). If the latter were zero, F=T would give the vanishing of the former as well. Otherwise, if both were bounded, let ℓ and b be their highest nonzero degrees over B and A, respectively. The last nonzero corner E₂^(ℓ,b+1) is a tensor product of two nonzero vector spaces. All possible incoming and outgoing terms vanish, so the abutment Ext_A^(ℓ+b+1)(T,U) would be nonzero. In the [dual-number diagram](2026-12-05-082655-the-ordinary-extension-class-of-the-dual-number-corner.md), write X for the module U and Y for T. This also shows Q_A is imperfect when return Ext is nonzero and bounded: the projective sequence 0→Y^(dim H)→fA→Q→0 would otherwise make Y A-perfect.
