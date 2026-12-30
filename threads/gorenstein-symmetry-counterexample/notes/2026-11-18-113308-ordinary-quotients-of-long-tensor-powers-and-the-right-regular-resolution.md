# Ordinary quotients of long tensor powers and the right regular resolution

Date: 2026-11-18T11:33:08+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let B be a finite-dimensional algebra of finite global dimension over
a field, X an ordinary finite B-bimodule, and R=B⋉X its square-zero
extension. Write Q(W)=W⊗_B^L X on bounded complexes of finite right
B-modules. If id(R_R) is finite, there is an integer a independent of W
such that for all n≥a and all bounded finite right B-complexes V,

    RHom_{Bᵒᵖ}(QⁿW,V) → RHom_{Bᵒᵖ}(Qⁿ⁺¹W,QV)

is an isomorphism. In particular, if QʰV=0 for any h≥1, the left side
vanishes for every W and every n≥a. Neither the nilpotence index h nor
the input W affects a.

## The regular evaluation map

Put D=Homₖ(−,k). The [two-degree projective-dimension formula](2026-10-07-094556-square-zero-dual-regular-test.md)
gives Xᵃ⊗_B^L cone(X⊗_B^L DX→DB)=0 at some a if id(R_R)<∞,
with tensor powers derived. For Z=QⁿW and n≥a, tensor on the left
by W⊗_B^L Xⁿ and dualize the evaluation isomorphism. This gives an
isomorphism of left B-complexes

    RHom_{Bᵒᵖ}(Z,B) → RHom_{Bᵒᵖ}(QZ,X).

Tensoring on the left by V gives the stated Hom isomorphism. Indeed
Z and QZ are perfect over B, so projective duality identifies the
two terms with RHom(Z,V) and RHom(QZ,QV). On a projective model the
map sends a morphism to its tensor with X, by the formula
ev(x⊗φ)(b)=φ(bx). Applying the comparison h times proves the vanishing.

For an ordinary V, every epimorphism H⁰(QⁿW)→V with W ordinary gives
a morphism QⁿW→V inducing that epimorphism on cohomology. This follows
from QⁿW being concentrated in nonpositive degrees. Consequently
a nonzero V killed by some Qʰ cannot be an ordinary quotient at
arbitrarily large n if the right regular injective dimension is finite.

## Application to the reflected chain

Over ℚ use the five-vertex Γ, its bimodule J and the right modules
H_j=D L_j from the [central-character calculation](2026-11-18-111036-a-central-character-separates-the-two-unbounded-resolution-families.md).
Here H_j⊗_Γ J=H_{j−1} for j>0 and H₀⊗_Γ^L J=0. For any ordinary
bimodule epimorphism X→J, right exactness gives an epimorphism

    H⁰(QⁿH_n)=H_n⊗_Γ X⊗_Γ⋯⊗_Γ X → H₀

for every n. Thus finite id((Γ⋉X)_{Γ⋉X}) requires QʰH₀≠0 for every
h≥1. This tests the regular module even if every positive step has
acquired additional derived cohomology.

There is also a restriction independent of an epimorphism to J.
Suppose QH_j≅H_{j−1}⊕H_{j−1}[1] on arbitrarily long intervals of
consecutive positive indices. The total graded endomorphism dimension
of each H_j is four. Indeed the old resolution identifies the Ext
groups with the Lie cohomology of sl₂⊕kt on End(V_j), where V_j is
the irreducible of highest weight j. The sl₂ cohomology is one
dimensional in degrees zero and three and zero elsewhere, by the
Whitehead lemmas, unimodular duality and End_{sl₂}(V_j)=k. The
exterior cohomology of kt gives the four degrees 0,1,3,4. In
particular the original J has the indicated derived splitting, since
its two lowering cohomologies are successive shifts of H_{j−1} and
Ext²(H_{j−1},H_{j−1})=0.

If the regular comparison held from a, take an interval j=l,…,l+a
with l≥1. Set Z=QᵃH_{l+a}, a direct sum of 2ᵃ shifts of H_l. The
total dimensions of RHom(Z,H_l) and RHom(QZ,QH_l) would be 4·2ᵃ
and 4·2ᵃ⁺² respectively. Hence the right regular injective dimension
is infinite. A modification working only at reflected indices
separated by arbitrarily long unmodified intervals fails this test.

## A second module can detect the coefficient

Suppose 0→U⊗ₖD T→X→J→0 is an ordinary bimodule extension over Γ.
Let N be an ordinary left module with J⊗_Γ^L N=0, Qʰ(DN)=0 for
some h, and RHom_Γ(N,T)≠0. A finite right regular dimension then
requires QⁿW⊗_Γ^L U=0 for every W and all sufficiently large n,
uniformly in W. To see this, apply RHom_{Γᵒᵖ}(−,DN) to the triangle
for QZ. Its J term is D(Z⊗_Γ^L J⊗_Γ^L N)=0. Hence

    RHom_{Γᵒᵖ}(QZ,DN)
      ≅ D(Z⊗_Γ^L U) ⊗ₖ RHom_Γ(N,T).

Both factors are complexes of finite vector spaces. The regular
comparison forces the left side to vanish for Z=QⁿW with n large,
and the second factor is nonzero.

If H⁰(QⁿW)=H₀ for arbitrarily large n with W ordinary, it suffices
for the opposite conclusion that Tor₁^Γ(H₀,U)≠0. Indeed the
truncation map QⁿW→H₀ induces a surjection on degree −1 after
tensoring with U, because the lower truncation tensored with U is
concentrated in degrees ≤−1. The [2544-dimensional construction](2026-11-18-113308-two-five-simple-algebras-changing-every-positive-reflected-step.md)
realizes this case even though QH₀≠0.

## Canonical implications

For ordinary bimodule enlargements mapping onto J, every derived
power must preserve the reflected endpoint to allow finite right
regular dimension. Long unchanged intervals fail a separate Hom
dimension test. Even when the endpoint survives its first tensor,
a different module killed by Q can force a specified new coefficient
to disappear throughout the regular tail.
