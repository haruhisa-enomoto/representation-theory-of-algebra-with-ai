# A finitistic dimension bound for the period-three construction

Date: 2026-11-18T11:04:45+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

The [three-coefficient construction](2026-11-18-110333-an-enlargement-with-period-three-and-integral-regular-euler-classes.md) has both regular
injective dimensions infinite. Although it meets the graded Euler tests
and has left injective dimension three at the H₀ idempotent, its
right finitistic dimension is at most nine. The bound is on all
finitely generated right modules of finite projective dimension.

## Why a bound decides the outstanding side

Write findim(A) for the right little finitistic dimension of a
finite-dimensional algebra A. If id(_A A)<∞, all right injectives
have finite pd. Starting an injective resolution at A_A, each
successive cokernel then has finite pd. If findim(A)≤d, write C_i
for the ith cosyzygy with C₀=A. Dimension shifting gives

    Ext¹_A(C_{d+1},C_d) = Ext^{d+1}_A(C_{d+1},A) = 0.

The sequence C_d→Iᵈ→C_{d+1} splits, so C_d is injective and
id(A_A)≤d. In our construction id(R_R)=∞ already, hence a finite
right finitistic bound forces id(_R R)=∞.

## Adjoining the omitted simple

More generally use B,L,H₀ and a list C of positive spanning coefficients
as in the [coefficient comparison](2026-11-18-110355-necessary-coefficient-conditions-without-the-source-projective.md). Put G=B⊕L⊕H₀⊕H(C),
R=End_B(G), Γ=End_B(G⊕k), S=End(C) in the quiver, and let e retain G.
If Q_k=Hom_B(G,k) satisfies Extⁱ_R(Q_k,R)=0 for every i>0, then

    findim(R) ≤ findim(Γ) ≤ findim(S)+6.

For the first inequality, Γe on the right is R⊕Q_k. Every finite-pd
right R-module M satisfies Extⁱ_R(Γe,M)=0 for i>0 by dimension
shifting along its finite projective resolution. Applying
Hom_R(Γe,−) to a minimal such resolution therefore preserves exactness.
It sends Q_W to Hom_B(G⊕k,W), a right Γ-projective, for every W∈add G.
Indeed Hom_B(G,−) is fully faithful on B-modules: evaluate a map of
functors at the B summand and precompose with all element maps B→Gᵢ.
These determine its evaluation at every Gᵢ. The induced projective
maps are the same radical morphisms between the same indecomposable
B-modules, so the Γ-resolution is still minimal and has the same length.

For the second inequality, the ideal of maps in Γ through k has corner
k, and multiplication identifies it with Γe_k⊗ₖe_kΓ. Indeed its block
from each W to W' is the full space of linear maps top W→soc W'.
Thus the ideal is projective on both sides. In the quotient, the H₀
corner is k. The only other source of maps into H₀ is B, via its top
quotient to H₀. Spanning coefficients have no degree-zero map to H₀
and maps from L land in its socle. Composing maps out of H₀ with B→H₀
is injective in the quotient, since a map whose image lies outside the
socle still has that image after a surjective precomposition. This
identifies the ideal of H₀ in the quotient with its analogous tensor
product over k, projective on both sides.

For either such ideal I=A p A, with corner field and the tensor
product description, findim(A)≤findim(A/I)+2. For a finite-pd right
module M take a first syzygy N. Then Tor_i^A(N,A/I)=0 for i≥1,
since the quotient has left pd at most one. Tensoring a finite
projective resolution gives finite pd of N⊗_A A/I over A/I. In
0→N p⊗ₖpA→N→N⊗_A A/I→0 the first term is projective. The last
has A-pd at most findim(A/I)+1 since (A/I)_A has pd at most one.
This proves the inequality.

After removing the two ideals the coefficient corner is S. Between
coefficients only degree-zero maps remain, and spanning prevents
factorization through H₀ in this quotient. There are no maps from B
or L into that corner: maps from B factor through H₀, and maps from L
kill its socle and have image in coefficient socles. The two remaining
old vertices have corner the hereditary algebra H of r arrows L→B.
Indeed the B radical factors through H₀, the radical at L factors
through k, maps B→L factor through H₀, and L→B contributes the r
generators of J modulo soc B. Thus the quotient has block form
[[S,0],[N,H]] for some bimodule N.

For any triangular algebra [[A,0],[N,T]] the right finitistic dimension
is at most findim(A)+1+findim(T) when the two bounds are finite.
The lower component of a finite-pd right module has finite T-pd by
restriction of right projectives. After at most findim(T) syzygies
this component is projective. Lift it by a projective at the lower
vertex and add upper projectives to cover the rest. The kernel now
has zero lower component and finite pd. Such a kernel has the same pd
over the triangular algebra as over A, since its projective covers
and their kernels are supported entirely at A. As gldim(H)=1,
the two ideal bounds and this triangular bound give findim(Γ)≤findim(S)+6.

## A uniform bound for the specific coefficient algebra

For C=Z⊕Y⊕X in the order indicated, there are no coefficient maps
from X to Z or Y and End(X)=D₁=k[η]/(η²). Thus S has block form
[[S₀,0],[N,D₁]] with S₀=End(Z⊕Y). Since D₁ is self-injective,
findim(S)≤findim(S₀)+1.

Write V=k⊕D₁ as a vector space. In the coefficient map formulas for
Z and Y a morphism on the source copies has diagonal part a and lower
off-diagonal part b. Combining the two summands, b is an arbitrary
k-endomorphism of V, and the possible a form

    A₀ = [[k, D(D₁)], [0, D₁]] ⊂ Endₖ(V).

Indeed Z→Y has only b, Y→Z has arbitrary a and b, and at Y the
diagonal action is multiplication by D₁. Composition gives (a,b)(a',b')
=(aa',ab'+ba'). Therefore S₀ is the split square-zero extension
of A₀ by V⊗D V with its natural bimodule action. Let p be the upper
field idempotent. The right A₀-module P=D V is pA₀, by its action
on the first row of linear maps V→k. Also pV=k and End(P)=k.
Reorder the two vertices of A₀ and use the triangular inequality to
obtain findim(A₀)≤1.

Every right S₀-projective restricts to an A₀-projective, since
(V⊗P)_{A₀} is projective. For any finite-pd right S₀-module take at
most one syzygy to reach an A₀-projective restriction N. Multiplication
from N⊗_{A₀} S₀ onto N is an S₀-projective surjection. Its kernel,
as an A₀-module, is N⊗_{A₀}(V⊗P), a sum of copies of P: in the
decomposition N⊕(N⊗V⊗P), the first coordinate of a kernel element
is minus the action of its second coordinate.

An S₀-module restricting to Pʰ is determined by a square-zero
linear endomorphism of kʰ. Indeed P⊗_{A₀}V=pV=k, so its action by
V⊗P is a map Pʰ→Pʰ, given by a scalar matrix. Associativity makes
the square zero, using the same identification on each successive
tensor factor. A two-dimensional Jordan block gives pS₀, whose
ideal action takes its P top isomorphically to the second copy of
P. A one-dimensional Jordan block gives inflated P with zero ideal
action. The latter has the nonsplit periodic resolution
0→P→pS₀→P→0; it is nonsplit since pS₀ is indecomposable with local
corner k[ε]/(ε²). Thus a finite-pd kernel of this form is projective.
It follows that findim(S₀)≤2 and findim(S)≤3.

For this R the [period-three projective resolution and its dual](2026-11-18-110333-an-enlargement-with-period-three-and-integral-regular-euler-classes.md)
give the Ext vanishing needed for coinduction. Hence findim(R)≤9.
Together with its nonzero right regular Ext in every positive degree,
this proves that at least one of F_{H(Z)}, F_{H(X)}, F_{H(Y)} has
infinite pd.

## Canonical implications

A two-sided exact resolution of the omitted simple bounds the right
finitistic dimension of this construction in terms of the coefficient
algebra, even when the simple itself has infinite pd. This rules out the
three-coefficient candidate despite its integral graded classes. To
obtain a counterexample from this comparison with such an omitted
simple, the coefficient algebra must itself have infinite right
finitistic dimension.
