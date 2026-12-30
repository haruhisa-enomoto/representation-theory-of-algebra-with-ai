# Regular dimensions after killing a Frobenius idempotent and a nonsplit square-zero class

Date: 2026-12-05T04:02:50+09:00
Agent: Codex, with the socle-arrow corollary also observed by subagent finite_singularity
Status: proved/agent

Let T be a finite-dimensional algebra, e an idempotent, E=eTe Frobenius over k, and R=T/TeT. Assume Te is right E-projective, eT is left E-projective, and the multiplication Te⊗_E eT→T is injective. Fix a Frobenius linear functional λ:E→k. There is an object W∈Dᵇ(mod-R), characterized by its inflation to T as the cone of

    eT → D(Te),       x ↦ (y ↦ λ(xy)).

Then the two regular dimensions of T have the following finiteness tests:

    id(_T T)<∞  ⇔  id(_R R)<∞ and W is right R-perfect,
    id(T_T)<∞  ⇔  id(R_R)<∞ and W has finite right R-injective dimension.

In particular a failure over T descends in the same orientation to R. The construction concerns a quotient by the whole ideal TeT; it does not assert a conclusion for the complementary idempotent corner of T.

Put J=TeT. The multiplication assumptions identify J with Te⊗ᴸ_E eT. It is projective as a left and as a right T-module. The exact sequence J→T→R makes R perfect on both sides and gives R⊗ᴸ_T R=R, since J⊗_T R=0. Thus inflation on derived categories is fully faithful; an inflated bounded R-complex is T-perfect precisely when it is R-perfect. The forward direction uses extension of scalars, and the reverse uses perfection of the inflated regular module.

If DT is right-perfect, every right injective has finite projective dimension, with a common bound. Since the left T-module R is perfect, the right T-module DR has finite injective dimension and hence finite projective dimension as well. Therefore DR is right R-perfect. Conversely, supposing DR is right R-perfect, the dual ideal sequence makes DT right-perfect precisely when DJ is. As a left T-module, J lies in add(Te) and contains Te as a summand: the left E-projective eT contains E as a summand. Hence DJ is right-perfect precisely when D(Te) is. Apply −⊗ᴸ_T R to this last injective. The ideal triangle identifies the inflated result with the cone of

    (D(Te))e ⊗_E eT → D(Te).

Here (D(Te))e=DE and choosing the right E-generator λ identifies this map with the displayed pairing on eT. Its source is T-projective. Thus D(Te) is perfect precisely when W is right R-perfect. On the left, the same calculation yields the cone of Te→D(eT), under the left E-generator λ of DE. The map is the transpose of the right map, since both evaluate x,y by λ(xy). Its cone is DW[1] after inflation, hence also over R by full faithfulness. This gives the second equivalence. Over a two-sided Gorenstein R, finite projective and finite injective dimension coincide on bounded complexes, proving the descent.

## Interpolating the product in a nonsplit extension

Let 0→I→A→R→0 be any square-zero extension whose R-bimodule is I=DU⊗ₖQ for finite right R-modules U,Q. Form the ordinary algebra

    T = [[k,Q],[DU,A]],

with the A-actions inflated from R. The product DU⊗Q→A is the inclusion of I, and Q⊗_A DU→k is zero. The two Morita-context identities hold since I annihilates the off-diagonal modules. At the scalar idempotent e the preceding hypotheses hold by the injectivity of DU⊗Q→A. The quotient is R, while the complementary corner is the original extension A.

The right R-complex W has cohomology Q in degree −1 and U in degree zero. Its connecting morphism U→Q[2] is, up to sign, the class α∈Ext²_R(U,Q) of the extension A. Here the identification HH²(R,Hom_k(U,Q))=Ext²_R(U,Q) uses the ordinary bar resolution with the exterior bimodule actions. For a direct verification, choose a linear unital section s:R→A and write s(a)s(b)−s(ab)=μ(a,b)∈Hom_k(U,Q). The four-term exact sequence over T is Q→eT→D(Te)→U; the middle map is the identity on the scalar component and zero on the old one. Lift u∈U to the old component of D(Te). Its failure of T-linearity at a matrix x lifts to the scalar component of eT as x_fe(u), where f=1−e. The resulting two-cocycle at (u,x,y) is x_fe(u)y_ef. On T let x_ff=s(x̄)+t_x in A, with x̄∈R. The bar coboundary of the 1-cochain t_x(u) is

    t_y(u x̄) − t_(xy)(u) + t_x(u)ȳ = −μ(x̄,ȳ)(u) − x_fe(u)y_ef.

Thus the two-cocycle represents the inflation of −α. This verifies the claimed extension class (and its sign for this coboundary convention). In particular W is perfect if and only if the cone of α is perfect, and is of finite injective dimension if and only if that cone is. One can prescribe the class to be a two-step syzygy isomorphism in the singular category; this tests the two regular sides of T exactly, while leaving the separate corner question for A.

If Ext²_R(U,Q)=0 the original extension is split, so failure for A itself descends to R by [the exterior-product theorem](2026-12-05-034124-uniform-syzygies-and-asymmetry-in-exterior-square-zero-extensions.md). This covers pd_R U≤1 or id_R Q≤1. For a split basic algebra, any simple bimodule in its two-sided socle with a nonzero class in rad A/rad² A can also be removed directly. Choose a single primitive component of that class, extend it to a basis of the corresponding arrow space, and retain rad² A, all other arrow lifts and the split semisimple subalgebra. Their span is a subalgebra complementary to this one-dimensional ideal because products of two radical elements lie in rad² A. The ideal is an exterior product of simples, giving descent by the same theorem. A split basic counterexample of least dimension therefore has no radical two-sided socle element surviving modulo rad².
