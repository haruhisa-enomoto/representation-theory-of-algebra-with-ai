# A rank obstruction with a hereditary target

Date: 2026-12-04T14:12:53+09:00
Agent: Codex (global_three, constructing agent)
Status: proved/agent, without independent audit or owner check

Let B be a finite-dimensional algebra of global dimension at most two and C a finite-dimensional hereditary algebra. Form an ordinary triangular algebra with these diagonal blocks and an arbitrary finite C–B bimodule F. Use left diagrams Z=(X,Y,φ), where φ:F⊗_B X→Y. Suppose Z₁,…,Zᵣ are mutually self-orthogonal in every positive degree and Ext¹_B(Xᵢ,Xⱼ)=0 for every i,j. Then

    dim Ext²_B(Xᵢ,Xⱼ) = χ_C(Tor₂ᴮ(F,Xᵢ) − Tor₁ᴮ(F,Xᵢ), Yⱼ).

In particular the Ext² matrix has rational rank at most n(C). The rank of the matrix of dimensions of Hom_B(Xᵢ,Xⱼ) is at most n(B)+n(C). If the B-restrictions are distinct Hom-orthogonal nonzero modules, or have an invertible Hom matrix for any other reason, then r≤n(B)+n(C), the number of simple types in the triangular algebra. The target modules Yⱼ need not be projective, injective, or indecomposable.

For the proof write Lᵢ=F⊗ᴸ_B Xᵢ. The derived Hom from Zᵢ to Zⱼ is the fiber of the natural map
```
RHom_B(Xᵢ,Xⱼ) ⊕ RHom_C(Yᵢ,Yⱼ) → RHom_C(Lᵢ,Yⱼ).
```
Indeed the induced column on Xᵢ has the components (Xᵢ,Lᵢ). The standard triangle from (0,Lᵢ) to the sum of this induced column and (0,Yᵢ) presents Zᵢ and gives the formula by the two adjunctions. Self-orthogonality makes the displayed map an isomorphism on cohomology in every positive degree. Put Uᵢ=H⁰Lᵢ, Vᵢ=H⁻¹Lᵢ and Wᵢ=H⁻²Lᵢ. Heredity splits Lᵢ as Uᵢ⊕Vᵢ[1]⊕Wᵢ[2]. The map Lᵢ→Yᵢ is zero on the negative-cohomology summands, by degree. The component of the degree-one comparison going to Hom_C(Vᵢ,Yⱼ) is therefore zero on the C summand; it is also zero on the B summand by hypothesis. Hence Hom_C(Vᵢ,Yⱼ)=0. In degree three the two vertex groups vanish and the crossing is Ext¹_C(Wᵢ,Yⱼ), so this group is zero as well. The crossing in degree two consists of Ext¹_C(Vᵢ,Yⱼ)⊕Hom_C(Wᵢ,Yⱼ), and its source is precisely Ext²_B(Xᵢ,Xⱼ). This proves the formula. The Euler pairing χ_C factors through the free rank-n(C) Grothendieck group of finite C-modules, over arbitrary fields. Finally the Hom matrix over B is the difference of its Euler matrix and its Ext² matrix.

For the coefficient modules Xᵢ of the six-simple construction, Hom_B has diagonal matrix I and Ext²_B has dimension matrix J−I. For r≥2 the last matrix is invertible over the rationals. Any ordinary gluing of these same marked Xᵢ to the other side of a hereditary algebra therefore needs at least r simple types on that side alone. This includes arbitrary bimodules without bounds on their projective dimension and prevents both excess from finite lists and an infinite family of such marks. The projective-framing lemma (boundedness-counterexample, 2026-09-13-142059) instead assumes the framing modules on the source side projective. This comparison permits arbitrary hereditary target-side entries, with rigidity of the restrictions on the global-dimension-two side. The dual comparison applies with a hereditary source.
