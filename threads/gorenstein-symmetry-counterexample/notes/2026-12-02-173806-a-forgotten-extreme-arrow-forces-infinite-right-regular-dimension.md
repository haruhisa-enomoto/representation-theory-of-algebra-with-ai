# A forgotten extreme arrow forces infinite right regular injective dimension

Date: 2026-12-02T17:38:06+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred.

Let B be the [directed six-vertex algebra](2026-12-02-172033-an-ordinary-two-sided-return-preserving-the-roots-and-killing-a-module.md). Write K for a horizontal Kronecker layer and B₀ for the subalgebra obtained by deleting the independent central degree-two arrow x. The extra bimodule I=xK runs from layer 0 to layer 2. Restricting to B₀ deletes just this arrow. The evaluation functors at layers 0 and 2 are denoted by ev₀ and ev₂.

Let G be the composite around one circuit in an ordinary cyclic square-zero transfer over split directed coefficient algebras, starting and ending at B. Functors and adjoints below are derived. Suppose the following hold.

1. There is a nonzero indecomposable ordinary module Z with GZ≅Z, x_Z=0 and ev₂ Z=A. Write Z₀ for its restriction to B₀.
2. There is a horizontal derived equivalence D with ev₀ G≅D ev₂. On the positive modules Xₙ the terminal modules are Rₙ and GXₙ≅Xₙ₊₁.
3. The Euler pairing χ_K(Rₙ,D⁻¹A) is nonzero for all large n.
4. Either x acts by zero on the output of G, or its action ev₀ G→ev₂ G factors naturally in derived complexes through a horizontal functor L with RHom_K(L(−),A)=0. The latter factorization is required on the whole input category. Ordinary bimodule factorizations inducing such derived ones suffice.

Then the right regular injective dimension of the square-zero algebra is infinite. The proof does not require an integral class table or a known kernel for G.

## The extra summand of the right adjoint

As a B₀-bimodule, I is induced from the regular K-bimodule at the terminal and initial layers. The terminal layer has no outgoing arrows and the initial layer has no incoming arrows. Thus I is projective on each side and I⊗_(B₀)I=0. For every B-complex Y there is the natural two-term relative induced resolution with terms
```
B ⊗_(B₀) I ⊗_(B₀) Res Y   →   B ⊗_(B₀) Res Y   →   Y.
```
Its first map is multiplication on the left minus the action on Y. Restriction to B₀ writes the second term as Res Y ⊕ (I⊗Res Y), and the first differential is a graph into this sum. This proves exactness, and the indicated ordinary tensors compute derived tensors. Derived adjunction applied to Y=GX gives the natural triangle
```
RHom_B(GX,Z)  →  RHom_(B₀)(Res GX,Z₀)  →  RHom_K(ev₀ GX,A)  → .
```
Up to sign the second map takes f to (ev₂ f)x_(GX), since x_Z=0. The fourth hypothesis gives a natural nullhomotopy: in the factorization case this map passes through the zero derived Hom functor RHom_K(L(−),A). The representing object for the first term therefore splits as
```
GᴿZ ≅ P ⊕ H[−1],       P=(Res G)ᴿ Z₀,       H=(ev₂)ᴿ D⁻¹A.
```
The last right adjoint is derived coinduction. Choose an identification GZ≅Z. Its adjoint Z→GᴿZ has zero component in H[−1], since Hom_B(Z,H[−1])≅Hom_K(ev₀ GZ,A[−1])=0: both horizontal arguments are ordinary. Applying G and composing with the counit now exhibits Z as a retract of GP.

## Persistence and the counit

If the right regular dimension were finite, the [graded Cartan comparison](2026-12-02-150432-when-a-return-across-one-hereditary-layer-forces-symmetry.md) would give χ_B(V,Y)=χ_B(GV,GY) for every Y and every V in a sufficiently late derived image. In our column convention the Euler matrix is the inverse transpose of the Cartan matrix. The stable-image equality for its transpose gives exactly the indicated first argument. For a circuit of several links, apply the equality in their product category once for each successive link. Choose a single n so late that Xₙ and all its successors belong to these images. For every r≥0,
```
χ_B(GʳXₙ,GʳH)=χ_B(Xₙ,H)=χ_K(Rₙ,D⁻¹A)≠0.
```
In particular GʳH is always nonzero. For every m≥0, the object Gᵐ⁺¹GᴿZ contains both Z as a retract of Gᵐ⁺¹P and the nonzero summand Gᵐ⁺¹H[−1]. It cannot be isomorphic to GᵐZ≅Z in this Hom-finite Krull–Schmidt category. But finite right regular injective dimension requires Gᵐ to make the [counit](2026-12-02-172033-a-finite-counit-requires-boundary-data-on-generic-and-positive-fibres.md) invertible for all sufficiently large m. For a full circuit this follows by composing the counits of its links after sufficiently many iterations of the product-category functor. This proves the assertion.

In the six-vertex model take the constant regular A with B₁=id, B₂=0, and the constant Z with u=r₁=id, r₂=x=J=0. It is a brick. The horizontal reflection D fixes A and Rₙ has dimensions (n+1,n), so χ_K(Rₙ,A)=1. The return core and all the displayed extensions by its correction modules fix Z: both differences of consecutive u evaluations vanish on it. The first evaluation of the return is the terminal evaluation. The reflection acts by D on all layers and can be chosen to discard x. The theorem applies to G given by the return followed by this reflection, including when the return has a nontrivial right action of x. Thus the obstruction persists after one joins every direct summand of the coefficient. For a variant transmitting x through the reflection, the same proof applies in the other cyclic order if the return discards x or factors its output action through a horizontal complex in the stated left perpendicular of A.

The fixed point assumption can be weakened to Z=GZ′ with GᵐZ indecomposable and nonzero for all m. The adjoint of GZ′≅Z still has no component in H[−1] since ev₀ GZ′ is ordinary. This gives the same retract of GP and proves persistence without any periodicity of Z.
