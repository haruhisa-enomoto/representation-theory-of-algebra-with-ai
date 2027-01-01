# A dichotomy on pairs of indecomposables in a hereditary product

Date: 2027-01-01T06:32:35+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

Let H,K be path algebras of arbitrary finite acyclic
quivers over an algebraically closed field k. Suppose C
is a 2-cluster tilting subcategory of finite left modules
over Λ=H⊗ₖK. For indecomposable M over H and N over K write

    E(M,N) : M is a summand of D N⊗_K R for some R∈C,
    F(M,N) : N is a summand of D M⊗_H R for some R∈C.

All tensor products in these two conditions are ordinary.
For instance DN⊗_K R is dual to Hom_K(R,N) with the
induced H-action.

**Theorem.** For all nonprojective indecomposables M,N,

    E(M,N)     or      F(τ_H M,N)                              (1)

holds. If either M or N is exceptional, **exactly one**
holds. The analogous assertions with H,K interchanged
hold simultaneously. Here exceptional means End=k and
first self-extensions zero.

For example if I_i is a nonprojective vertex injective
of K, then for each nonprojective indecomposable M over H
the following are complementary conditions,

* M occurs at vertex i of some object of C,
* I_i is a summand of Ext¹_H(M,R) as a K-module for
  some R∈C.

Indeed D I_i⊗_K R computes R_i, and Dτ_H M⊗_H R
identifies with Ext¹_H(M,R) by the hereditary formula.
The theorem needs neither bipartiteness nor infinitude
of representation type.

## The two almost split maps

In the bounded derived categories write S_H,S_K for
the Serre functors, so S_H M=τ_H M[1] for nonprojective
indecomposable M, and likewise for K. For modules use a
superscript L on a derived tensor. The following
adjunctions respect all the actions and compositions,

    Hom_Λ(R,M⊗N) = Hom_H(D N⊗^L_K R,M),
    Hom_Λ(M⊗S_K⁻¹N,R) = Hom_H(M,D N⊗^L_K R).                (2)

These are derived Hom spaces. For the second, recall
that S_K⁻¹N=RHom_{Kᵒᵖ}(D N,K), so
RHom_K(S_K⁻¹N,−)=D N⊗^L_K− by finite projective
resolutions. The same formulas hold in the other
coordinate.

Choose the almost split maps

    α:M→τ_H M[1],         β:N→τ_K N[1].

Each is nonzero and kills every nonsplit epimorphism
into its source, and in fact every map of modules to
its source that is not a retraction. Put X=M⊗N and
Y=τ_H M⊗N. If E(M,N) fails then

    α⊗1 : X→Y[1]

kills all maps R→X from C. Indeed by (2) such a map
corresponds to one from D N⊗^L_K R, which has cohomology
only in degrees −1,0. It factors through degree-zero
cohomology, namely D N⊗_K R, and the map out of this
module cannot be a retraction. Similarly, if F(τ_H M,N)
fails then 1⊗β out of Y kills all maps R→Y from C.

Take a right C-approximation of X with its kernel,

    0 → R₁ → R₀ → X → 0,               R₀,R₁∈C.

Such a sequence exists by the projectives and the Ext
test. If both conditions fail, α⊗1 factors through
X→R₁[1]. Composing with the shifted 1⊗β then gives
zero, contrary to the nonvanishing of α⊗β by the
Künneth formula. This proves (1).

## Excluding simultaneous occurrence

Suppose both conditions hold. By (2) and hereditary
splitting of complexes, a split projection onto M and
its section give R∈C and maps

    M⊗S_K⁻¹N →ᵘ R →ᵃ M⊗N

such that the partial Serre trace in the K coordinate
of au is 1_M. Explicitly in the Künneth decomposition

    Hom_Λ(M⊗S_K⁻¹N,M⊗N)
      = End(M) ⊗ D End(N)
          ⊕ Ext¹_H(M,M) ⊗ D Ext¹_K(N,N)

the partial trace evaluates the first summand at 1_N
and kills the second. To verify the normalization, take
P=S_K⁻¹N. The pairing on maps P→N and maps N→N
is the Serre pairing. Under D N⊗^L_K P=RHom_K(P,P),
the section uses 1_P, and under the tensor adjunction
the projection pairs D N⊗^L_K N with 1_N. On a pure
morphism from P to N this composite is its Serre trace.
All other degrees contribute zero, proving the formula.

Likewise from the second condition there are R′∈C and

    M[−1]⊗N →ᵛ R′ →ᵇ τ_H M⊗N

with partial trace 1_N in the H coordinate, since
S_H⁻¹ τ_H M=M[−1]. Upon shifting this composite by one,
its Künneth decomposition has spaces

    D End(M) ⊗ End(N)
          ⊕ D Ext¹_H(M,M) ⊗ Ext¹_K(N,N),

and evaluation of the first summand at 1_M gives 1_N
up to the shift sign.

Now v[1]a=0 by rigidity of C. Hence the composite
(bv)[1](au) vanishes. If M or N is exceptional, both
second summands just displayed are zero. The Serre trace
of the composite is, up to sign, the scalar pairing of
the two first summands, by the tensor Serre formula.
When End(M)=k the first element is 1_M⊗λ with
λ(1_N)=1, and the second has value ±1_N on 1_M,
so this pairing is ±1. When End(N)=k the same
conclusion follows with the roles reversed. This is
the contradiction.

More generally, when both M and N have endomorphism
ring k, simultaneous occurrence forces the two mixed
components above to have nonzero pairing in every such
choice, cancelling the scalar contribution. Only the
exclusivity assertion used this trace argument. It
requires just rigidity of C.
