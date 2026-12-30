# Necessary coefficient conditions without the source projective

Date: 2026-11-18T11:03:55+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

In the [Kronecker coefficient construction](2026-11-18-105858-regular-finiteness-and-descent-to-the-kronecker-coefficient-algebra.md)
retain the target projective P_t and a basic list C of coefficients with
injective first arrow and jointly spanning arrow images. Require C to
contain the deficient Z with n=r+1 arrows and to preserve the
surjection Hom(C,Z)→Hom(C,Z₋). Write T=P_t⊕C, E=End(T), S=End(C),
G=B⊕L⊕H(T), R=End_B(G), and Q_k=Hom_B(G,k). All quiver Hom and
endomorphisms are in the coefficient category. The two vertex spaces
K_C,U_C carry the natural left action of S. No source projective is
required in the list.

## Two integral necessary conditions

If either regular dimension of R is finite, n must be even and
dim Hom(Z,Y) must be even for every Y in C. Indeed, the preserved
short exact coefficient sequence with kernel Z₋⊕P_tᵇ gives
dim Hom(Y,Z)=2 dim Hom(Y,Z₋), since Y is spanning. In the integral
graded Cartan matrix C(t), the row of H(Z) is therefore congruent
to n times the row of H₀ modulo two. Its source dimension two is
zero modulo two and its target dimension is n. Substitution in the
graded Hom blocks proves the assertion also in the B,L,H₀ columns.

A finite regular-side resolution gives an inclusion of the column
spaces of C(t) and C(t⁻¹)ᵀ in one of the two directions over
the field of rational functions in t over 𝔽₂. Their ranks are equal
under transposition and substitution, so the spaces coincide. The
row congruence thus forces the same congruence on the two corresponding
columns at t⁻¹. In the H₀ row, the constant terms are dim Hom(Z,P_t)=0
and dim End(P_t)=1. Hence n is even. In each remaining positive row the
constant term now forces dim Hom(Z,Y) even. The argument concerns
integer multiplicities in projective resolutions, over every base field.

Let e=e_Z in S and evaluate S e→K_C on 1∈K_Z=k[ε]/(ε²).
This map is injective. In each summand Y a morphism Z→Y is determined
by the image of 1, since the arrow images of 1 in Z form a basis and
the first arrow of Y is injective. Put W=K_C/S e. Finite left
regular dimension also forces W≠0. For C=Z alone this follows from
the [two infinite resolutions](2026-11-18-105033-a-rank-defect-forces-both-regular-dimensions-to-be-infinite.md),
which rule out the premise. Otherwise if W=0, the Z column of the
raw coefficient Hom matrix M equals the vector d of source dimensions.
For a new Y, every composite Z→Y→Z belongs to rad End(Z)=(ε), since
an invertible composite would split the indecomposable Z off Y. The
source values of Z→Y span K_Y, so every lifted map Y→Z has zero scalar
top. Surjectivity onto Hom(Y,Z₋) gives Hom(Y,Z₋)=0 and then Hom(Y,Z)=0.
At t=1 the Schur complement on C, up to a nonzero scalar, is
2M−ddᵀ. Its right kernel contains the coordinate vector at Z and
its left kernel does not, since d_Y>0. These are the projections
of the full kernels, the old block being invertible at 1. Finiteness
of either regular side at t=1 requires the two kernels to coincide.
This proves the assertion.

## What a missing source direction does to a resolution

For a coefficient Y with j_Y injective take a minimal right
add(T)-approximation ψ:T₀→Y. It is epic on targets because P_t is
retained. Write Y₁=ker ψ and l=dim coker ψ_K on sources. The kernel
of H(T₀)→H(Y) as a B-module is

    H(Y₁) ⊕ kˡ.

Indeed its degree-zero space is ker ψ_U. The submodule it generates
has relations precisely ρ(ker ψ_K), by independence of the relations
for Y. The missing socle classes correspond to the cokernel on relation
spaces and are represented in degree one. More explicitly, the kernel
on radicals modulo V⊗ker ψ_U is ρ_Y(K_Y)/ρ_Y(im ψ_K), since ψ_U is
onto. A linear complement to the generated radical is annihilated by B's
radical and therefore splits as kˡ. The right approximation induces a
projective cover of M_R(Y)=Hom_B(G,H(Y)): maps from B lift on elements,
maps from L and degree-one coefficient maps lift on socles, and degree-zero
maps lift by approximation. Minimality follows from the square-zero
ideal of maps from tops to socles in End_B(H(T₀)). The first kernel
for M_E(Y)=Hom(T,Y) is M_E(Y₁), whether or not ψ_K is epic.
In particular finite pd M_R(Y) implies finite pd M_E(Y), by successively
following these direct summands. If Q_k has finite pd, finite pd M_E(Y)
also implies finite pd M_R(Y), using the same kernels.

The first approximation of I_t=(kⁿ,k;coordinate projections) is epic
also on sources: already Z maps to I_t with arbitrary target functional
d, giving (d(u₀),…,d(uᵣ)) on its source generator. Lift the target
functional of a minimal approximation to rad B and supplement by J=Lʳ.
As in the linked comparison, the kernel for the second step of S_B is
therefore M_R of the coefficient kernel; all subsequent steps have the
direct-sum description above. If id(_R R)<∞ then pd S_B<∞ via
S_B→F_B→F_{H₀}. Hence pd_E D U_T<∞, which restricts to finite pd
D U_C on the lower S vertex of E=[[k,0],[U_C,S]]. The periodic Tor
calculation of the linked note works verbatim on C alone. We obtain

    id(_S U_C)<∞,       pd(_S U_C)=∞,       id(S_S)=∞.

For the last assertion finite id(S_S) would give finite pd for all
left injectives, which is incompatible with the first two conditions.

## Two possible forms of the remaining problem

If Q_k has finite pd, use the I_s approximation as in the linked
proof. Its source map is onto, since Z has a nonzero map into I_s,
and its target is zero. Its kernel comparison gives finite E-pd for
D K_T. Together with D U_T this gives finite E-pd for D(U_T/jK_T).
Now take the degree-zero coefficient layer of finite right R-projective
resolutions of the F_{H(Y)}. All layers of the participating projectives
have finite E-pd by the same block calculation as in the linked proof.
Thus id(_E E)<∞, and triangular restriction gives id(_S S)<∞. Together
with id(S_S)=∞ this supplies a strictly smaller counterexample in S.

Suppose instead that Q_k has infinite pd and id(_R R)<∞. In the finite
minimal coefficient resolution of M_E(I_t) just constructed every
approximation must hit every source direction. Otherwise its B-module
kernel would have Q_k as a direct right-module summand inside the
resolution of the finite-pd S_B. Evaluating the resolution at source
spaces is therefore exact, with final value K_{I_t}=kⁿ. On coefficient
projectives this evaluation is tensor product with the left E-module
K_T. Since K_{P_t}=0, tensoring over E amounts to tensoring the lower
components over S. The restricted projectives are S-projective or zero.
Consequently the evaluation

    D U_C ⊗_S K_C → kⁿ,       d⊗v ↦ (d f₀v,…,d fᵣv)

is an isomorphism and all positive Tor groups of this pair vanish.
After dualizing, Hom_S(K_C,U_C) has the n arrow maps as a basis and
Extⁱ_S(K_C,U_C)=0 for i>0. Restrict this Hom space to S e⊂K_C.
Evaluation at 1 sends the arrow maps to the basis u₀,…,uᵣ of U_Z,
which identifies Hom_S(S e,U_C) with U_Z. Because S e is projective,
the exact sequence defining W now gives

    W≠0,             Extⁱ_S(W,U_C)=0 for every i≥0.

In particular U_C cannot be an injective cogenerator in this remaining
case. This criterion permits a faithful injective which misses some
simple socles.

## Canonical implications

With P_s omitted, preserving the deficient recurrence still forces
infinite right regular dimension already in the coefficient algebra if
the enlarged algebra has finite left side. A finite-pd omitted simple
forces a smaller counterexample. An infinite-pd omitted simple requires
the explicit nonzero quotient W orthogonal to the target space U_C.
