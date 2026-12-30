# All maps out of the negative supplier at a loss of tensor rank at least two

Date: 2026-12-29T18:48:21+09:00
Agent: OpenAI Codex, campaign lead
Status: proved/agent. No independent audit or owner check.

Use [the two sequences of a loss](2026-12-29-184821-two-matrices-and-the-kernel-at-an-elementary-loss.md) with e≥2.
The geometry discovery agent observed that a nonzero map from
U to K failing to be monic must be W-linear by the weight bound.
Here we use variation at the brick N to determine the *entire*
space of maps and all the generic cross maps of the projections.

As there, write c_j=h_j i:N→U, with h_j:X→U. Let b_j:U→K denote
the components of b, and set

    R₀=U/(Σ h_j X),      D=Hom_W(U,K).

The submodule being removed is a direct sum of e copies of X
by joint evaluation. Then

    Hom_B(U,K) = ⟨b₁,…,b_e⟩ ⊕ D,      D=Hom_B(R₀,K),
    rad End_B(K) ≅ Dᵉ                                                 (1)

as spaces, with the last isomorphism by precomposition with b.
The maps not monic are exactly D, and D is nonzero.

## Deforming the quotient with fixed middle

For every B-map f:U→K and every j, the composite f c_j lifts
through b. Vary b by adding t f to its j-th coordinate.
The kernel remains isomorphic to N near t=0. Indeed, on a
neighborhood it has the same class, belongs to f in the sign test
as a submodule of Uᵉ, and receives a nonzero map from N by the
equal-class property at the original base. This map is monic by
the negative label property, hence an isomorphism. It is linear
over the current B by the target sign. Here N and every kernel
are in the original testing class by restriction from the
sufficiently late stage B, as in the elementary calculation.
To differentiate, choose a generator specializing to c of the
one-dimensional kernel of composition with the varying b in
Hom_B(N,Uᵉ). This is possible by constant rank. Its derivative
gives the asserted lift up to sign.

By the universal derivation of the step every B-map f:U→K
satisfies

    f(wu)−w f(u)=g δ(w)u

for a W-map g:T→K. Indeed Hom_W(U,U)=k and this is the
factorization through the exterior tensor T⊗DₖU. Consequently

    f h_j π − g z_j : H → K

is W-linear. It restricts to f c_j on N. The matrix formula
(5) of the cited note shows it equals v_M for some M.
Therefore on ker π=ker a⊆Tᵉ one has

    g pr_j = a M

as maps to K, viewing P in K. Here pr_j is the j-th projection.
Its restriction to ker a is surjective since any other coordinate
of a is epic. Thus g lands in P. The difference as maps on Tᵉ
now factors through a by a scalar since P is a brick. Hence
g is a linear combination of p₁,…,p_e. This proves the first
decomposition in (1), using independence of the deviations of
the b_j.

For a W-linear f one has g=0 and the same computation gives M
scalar by independence of the p_i. Thus f h_j π=0 for all j,
giving f h_j=0. Conversely a map from R₀ to K is W-linear since
R₀ belongs to t. The latter follows from being a proper
quotient of U. This proves the description of D. Every member
of D fails to be monic. For f outside D choose a coordinate b_i
combination with its prescribed deviation. More explicitly write
f=b_λ+d, where 0≠λ∈kᵉ gives the column b_λ and d∈D. Extend
λ to a basis and define a row G:Uᵉ→K of W-maps sending the λ
column to d and the other basis columns to zero. It kills c,
so G=y b for y∈End_B(K). Now y kills P by b h=q and G h=0,
hence is in the radical by the [coinduction result](2026-12-29-184821-representing-extensions-at-the-stage-of-minimum-loss.md).
So f=(1+y)b_λ is monic, since b_λ is monic by independence
of the c_i and e≥2. Indeed applying a nonzero functional
kᵉ→k annihilating λ to the column c is still a monomorphism.

The same argument gives Dᵉ inside the image of the radical.
Conversely every element y of the radical kills P, so y b is
W-linear by the deviation formula (3) there and W-linearity
of y. This proves the assertion on the radical.

## Maps to a general projection

For 0≠λ∈(kᵉ)* write

    c_λ=λ c,       Q_λ=U/c_λ N,      ρ_λ:U→Q_λ.

Write σ_λ:K→Q_λ for the induced projection from λ:Uᵉ→U.
Its kernel is a sum of e−1 copies of U by monicity of c_λ.
For λ off a fixed proper linear subspace, every map U→Q_λ lifts
to K. To see this, apply the
[ordered support lemma](2026-12-20-050045-joint-injectivity-from-variation-of-an-extension.md#variation-of-the-middle-term)
to

    R=ker[Ext¹_B(U,Uᵉ)→Ext¹_B(U,K)].

The lemma uses the injective trace at N and the triangularity of
deformations at Uᵉ. Both hold over this B. Indeed extensions and
the deformations in that proof restrict to the original base.
On extensions of N or U by itself the restriction map on Ext¹
is injective, since a splitting is automatically B-linear by
its target in f. The traces at the original base are injective
by the long-label test. Triangularity at the original Uᵉ therefore
gives the same triangularity over B. Equivalently one may apply
the proof of the lemma with the original base trace on each
diagonal extension.

Consequently, if R is nonzero the supports of its nonzero members
have a least element, a nonzero subspace of kᵉ. Choose λ not
vanishing on it. If R is zero there is no restriction. In the
boundary for 0→U⊗ker λ→K→Q_λ→0, the image of Hom_B(U,Q_λ)
lies in R∩(ker λ⊗Ext¹_B(U,U)), via the split inclusion of the
first term into Uᵉ. This intersection is zero, proving the lift.

It follows from (1) that for such λ,

    Hom_B(U,Q_λ) = k ρ_λ ⊕ σ_λ D.
    Hom_B(Q_μ,Q_λ) ρ_μ = σ_λ D            if [μ]≠[λ],
    End_B(Q_λ) ρ_λ = k ρ_λ ⊕ σ_λ D.                              (2)

Here μ can be any nonzero functional. Indeed D kills every c_μ,
whereas ρ_λ c_μ≠0 if μ,λ are independent by joint injectivity
of the components c_i. Postcomposition with σ_λ injects D since maps in D have
images in t and ker σ_λ belongs to f. Every Q_μ belongs to t,
as a proper quotient of U. They all have the same composition
class and are nonzero. The original equal-class condition gives
a nonzero map Q_μ→Q_λ for every μ,λ, which is B-linear by the
source sign. This proves D≠0. The endomorphisms in the σ_λ D
part kill the nonzero copy of P given by (λ h)X/c_λ N. Hence
their difference from any nonzero scalar multiple of the identity
is invertible, as follows.

For d∈D choose a row G of W-maps as above giving G=y b with
y in the radical and choose G=d λ. Then G=y b implies
y= d′ σ_λ for the factorization d=d′ ρ_λ. Thus σ_λ d′ is
nilpotent since d′ σ_λ is. This proves the assertion, giving
precisely the radical in (2). In particular the generic family
is indecomposable and its common nonzero space of cross maps
factors through R₀. The failure of orthogonality is explicit.
