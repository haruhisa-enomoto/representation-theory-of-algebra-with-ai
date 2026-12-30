# A finite-word scalar detector on absolutely simple modules of growing size

Date: 2026-12-05T05:29:46+09:00
Agent: OpenAI Codex, bimodule discovery assignment for the detector and lead for its derived comparison.
Status: proved/agent, without independent or owner check.

Let k=F₂₅, let ζₐ have exact order 3ᵃ with ζₐ₊₁³=ζₐ, set Kₐ=k(ζₐ), and write Wₐ for its underlying k-space. Choose one of the two compatible branches, beginning with a chosen cube root in k. Set Zₐ=m(ζₐ), Tₐ:x↦x²⁵. These give Wₐ the structure of a representation of G=⟨z,t | tzt⁻¹=z²⁵⟩. Put hₐ=3ᵃ⁻¹, interpreted as 3 to the power a−1. The 3-adic valuation of 25−1 is 1. The identity v₃(25^(3^j)−1)=j+1, by cubing and induction, gives [Kₐ:k]=hₐ. The operator Tₐ has exact order hₐ. Over the algebraic closure Zₐ has distinct eigenvalues forming the orbit of ζₐ under the power 25, and Tₐ permutes their one-dimensional eigenspaces transitively. In particular Wₐ is absolutely simple with endomorphism ring k.

On Uₐᵦ=Homₖ(Wₐ,Wᵦ), write Z(f)=Zᵦ f Zₐ⁻¹ and C(f)=Tᵦ f Tₐ⁻¹. The fixed group-algebra element t−(1+z)/2 acts as L=C−(1+Z)/2. For every pair a,b its kernel and cokernel are zero if a≠b and one-dimensional if a=b. On the diagonal the kernel is k·id and the image is precisely the traceless endomorphisms.

To verify this, decompose U over the algebraic closure according to Z-eigenvalues. The operator C permutes these eigenspaces by multiplication of exponents by the inverse of 25. On an orbit with eigenvalue η of exact order 3ʳ, r≥1, the length is h=3^(r−1). The powers 25ʲ modulo 3ʳ give all exponents congruent to 1 mod 3. Consequently, for η₀=ηʰ of order three, the numbers η^(25ʲ) are all roots of Xʰ−η₀. Since h is odd, their product after adding 1 to each is 1+η₀. If L has a nonzero kernel on this orbit, iterating the equation C f=(1+Z)f/2 shows that (1+η₀)/2ʰ must be an eigenvalue of Cʰ (the scalar can equivalently be inverted according to the traversal direction). This is impossible. The operator C has 3-power order; the scalar equals −η₀²/2ʰ, whose factor −1/2ʰ has order four in F₅ since h is odd. On the weight-one subspace there is nothing if a≠b. On the diagonal this subspace is the centralizer Kₐ of Zₐ, and L on it is x↦x²⁵−x. Its kernel is k and its image consists of the elements of Kₐ with field trace zero. The other weight spaces are traceless. Both conjugations preserve ordinary trace, giving the image claim directly by codimension. Finally tr(id)=hₐ≠0 in characteristic five.

The Wₐ are actual local systems on a finite two-dimensional complex. The mapping torus of the degree-25 circle map is finite and aspherical, by the ascending HNN tree of spaces for G. On the cohomology of the normal subgroup Z[1/25], positive cohomology with coefficients Uₐᵦ vanishes. One can compute from the inverse system of unit-cell groups over Z. On nontrivial weights the circle cohomology vanishes, and restriction on the trivial-weight H¹ is multiplication by 25 and hence zero; the finite-dimensional inverse systems satisfy the Mittag–Leffler condition. Thus RHom_G(Wₐ,Wᵦ) is the two-term invariants/coinvariants complex of C−1 on U^{Z[1/25]}. It vanishes for a≠b and is k in degrees 0 and 1 for a=b. The same claim holds for the incidence algebra of a finite triangulation of the mapping torus by the standard cochain resolution of local systems. The detector above reduces this uniform cohomology profile to a *single* degree-one difference of three action maps on the *entire* coefficient space, with uniform coefficients in k.

A second calculation identifies the nonidentity summands obstructing naive induction along z↦z³. The subgroup H=3Z[1/25]⋊Z is normal of index 3 since 25≡1 mod 3. Restricting Wₐ₊₁ along this embedding yields a distinguished summand Wₐ and two more. The operator T^(hₐ) acts Kₐ-linearly and has the three eigenvalues 1,ω,ω², each on a Kₐ-line (cyclic finite-field extension of degree three). These summands are stable under Z=ζₐ and T, with the identity component being Wₐ. The other two have no T-fixed vector. This offers an elementary scalar detector on the complement: T−1 is invertible on both other summands, while Wₐ has one-dimensional kernel and cokernel. Recovering all of Wₐ from that one-dimensional distinguishing state through a fixed finite ordinary derived bimodule remains open.

## The augmentation comparison

Use the previously constructed modules W_a for the group
Γ=⟨z,t | t z t⁻¹=z²⁵⟩ over k=F₂₅. Write D=t−(1+z)/2 in kΓ and
P=(kΓ→kΓ) in cohomological degrees −1,0, with differential right
multiplication by D. Since D has zero augmentation, augmentation gives
a morphism P→k. For U_ab=Hom_k(W_a,W_b) with the conjugation action,
this morphism induces a quasi-isomorphism

    RHom_Γ(k,U_ab) → RHom_Γ(P,U_ab) = [U_ab —D→ U_ab]

for every a,b, including the diagonal. The two-term detector therefore
receives a single natural comparison computing the entire derived Hom
on this selected family.

Indeed the previously computed cohomology groups on both sides vanish
when a≠b. On the diagonal the map in H⁰ is inclusion of the invariants
in ker D, both spanned by the identity. The additive cocycle c(γ) is the
image in k of the t-exponent of γ times id. It is a cocycle since id
is invariant. Its value at t has trace dim W_a=3^(a−1)≠0 in k, whereas
a coboundary evaluated at t has trace zero, so it spans H¹. Lift P to
the ordinary bar resolution of k in degrees 0,−1, sending its degree
−1 generator to [t]−[z]/2; the normalized bar differential of this
chain is (t−1)−(z−1)/2=D. On the cocycle the induced evaluation is
therefore c(t)−c(z)/2=id. It is nonzero modulo the image of D since
this image in the endomorphism space is precisely
the traceless subspace. This proves the comparison, without identifying
P with a resolution of k on other coefficients. Equivalently, P⊗_k W_a
with the Hopf diagonal action maps to W_a, and its cone is left orthogonal
in every degree to every W_b. The map in the two-term complex is the
difference of just three action maps.
