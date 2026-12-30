# Replacing the dual numbers by an arbitrary coefficient algebra

Date: 2026-11-18T11:05:03+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

The [finitistic dimension bound](2026-11-18-110445-a-finitistic-dimension-bound-for-the-period-three-construction.md) suggests inserting a coefficient
algebra of infinite right finitistic dimension. The most direct replacement
of both copies of the dual numbers in the [period-three construction](2026-11-18-110333-an-enlargement-with-period-three-and-integral-regular-euler-classes.md)
has a rank obstruction for every algebra of dimension greater than two,
including algebras with singular Cartan matrix.

Let Δ be any unital finite-dimensional k-algebra, let V=DΔ have its
dual regular left and right actions, and let m=dim Δ>2. Use n=m+2 arrows.
Take a basis of U of dimension n with Au₀=u₁ and A zero on the other
basis vectors. Choose a basis of the right regular action of Δ on V
beginning with the identity. Define a map ℓ:U→Endₖ(V) with ℓ(u₀)=1,
ℓ(u₁)=0, and with ℓ(u₂),…,ℓ(u_{m+1}) equal to that basis in order.
Thus ℓ(u₂)=1, ℓ(Au)=0, and the commutant on V is the other regular
action, isomorphic to Δ. The two regular actions may equivalently
be defined by transposing multiplication on Δ. Put λ(v)=v(1).

Keep Z with source k[ε]/(ε²) and arrows 1↦u, ε↦Au. Take X with
source and target V and arrows ℓ(u), and take Y with source V², target
(U⊗V)⊕V, and arrows

    f_u(v,z)=(u⊗v+Au⊗z, ℓ(u)z).

Then R=End_B(B⊕L⊕H₀⊕H(Z)⊕H(X)⊕H(Y)) has both regular injective
dimensions infinite. No finiteness assumption on Δ is used beyond
its finite vector-space dimension.

## The coefficient matrix

Choose primitive idempotents of the regular action summing to 1.
Write C_{ji}=dim e_j Δ e_i and m_i=dim(e_i V). The column vector
p=(m_i) satisfies p=Cᵀ1, and the sum of its entries is m. Split X
and Y by these idempotents. The coefficient Hom matrix, with target
index first and order Z, all X_i, all Y_i, is

    M = [ 2    0       2pᵀ    ],       d=(2,p,2p)ᵀ.
        [ p    C       C+ppᵀ  ]
        [ p    0       C+ppᵀ  ]

Here d is the vector of source dimensions. The arrow equations are
the same linear equations as for the four-arrow construction: Z→Y
has one arbitrary bottom source vector, Y→Z two arbitrary functionals,
and X→Y and X→Z vanish. Maps Y→X have one arbitrary linear map V→V
and one map commuting with every ℓ(u). End(Y) has an arbitrary lower
off-diagonal linear map and equal diagonal maps in this same commutant.
Testing at u₁,u₂,u₀ gives the zero entries and the equal diagonals;
the remaining arrow equations impose exactly commutation with ℓ(U).
This gives the matrix block by block. The commutant is indeed Δ
because a linear endomorphism of the regular representation commuting
with all multiplications is multiplication on the other side, and
duality interchanges the two representations.

## Ranks at reciprocal values

Write J(t) for the full graded Cartan matrix. For t≠−1, eliminating
B,L,H₀ gives the Schur complement

    M − [t/(1+t)] ddᵀ.

This follows by substituting the coefficient Hom blocks in the
[rank-defect formula](2026-11-18-105033-a-rank-defect-forces-both-regular-dimensions-to-be-infinite.md).
In particular the old three by three block is invertible for t≠−1.
On either finite regular side, the columns of J(t⁻¹)ᵀ are Laurent
polynomial combinations of the columns of J(t), or vice versa after
transposition and reciprocation. Hence the ranks at any two nonzero
reciprocal rational values agree. Over ℚ(t) the two column spaces
coincide since their ranks agree. These necessary statements use the
integer multiplicities of projectives over the original field k.

Let u∈ker C over ℚ. Then pᵀu=0, so the vector (0,u,0) lies in the
right kernel of the Schur complement at every t. The projected left
kernel at t⁻¹ must contain the same vector if a regular side is finite.
Its X component then gives Cᵀu=0. Thus ker C=ker Cᵀ, since their
dimensions coincide. If these kernels differ both sides are already
infinite.

Assume now that their common kernel is K. Each copy of K in the X
and Y blocks is a fixed left and right kernel of the Schur complement.
Work on the orthogonal complement of K in these two rational vector
spaces, where C is invertible. The vector p lies in this complement.
There M is also invertible: for a vector (z,x,y), the first entry of
its image is 2(z+pᵀy), the Y component is p(z+pᵀy)+Cy, and the X
component is the latter plus Cx. Solving M(z,x,y)=d gives

    Cy=p,       x=−y,       z=1−pᵀy=1−m,

since pᵀy=1ᵀCy=m. Consequently dᵀM⁻¹d=2−m on this complement.
The rank-one update loses one rank exactly when

    1 − t(2−m)/(1+t) = (1+(m−1)t)/(1+t) = 0.

At t=−1/(m−1) this rank drops. At the reciprocal t=−(m−1) it does
not drop because m>2. Neither value is −1. This contradicts the
required rank equality and proves infinite injective dimension on both
sides. The fixed null directions have been retained throughout, so
singularity of C cannot remove the obstruction.

## Canonical implications

An arbitrary large regular coefficient inserted through these arrows
cannot supply the desired one-sided regular dimensions. The obstruction
depends on the multiplicity m in this construction. It applies equally
if the inserted algebra already has infinite finitistic dimension.
