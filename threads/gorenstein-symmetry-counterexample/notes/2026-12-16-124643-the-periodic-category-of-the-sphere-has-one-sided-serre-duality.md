# The sphere gives a periodic category with one-sided Serre duality inside the Gorenstein-projectives

Date: 2026-12-16T12:46:43+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use k a field and p any positive integer, including 1. In the
[Poincaré product](2026-12-16-124341-poincare-duality-a-product-formula-and-a-test-for-gorenstein-projectivity.md) take Y=S^{p+1}. Use shifts d and
d+p+1 in the original and product construction respectively, with d
sufficiently large. We use cochain grading. Put

    B = k[t],       K = k[t,t⁻¹],          |t|=−p,         s=t².

These are associative algebras on one generator with zero differential,
with t inverted for K. If p is odd, t need not be graded central.
The element s is always central of even degree. The loop algebra of
S^{p+1} is B by the one-cell Adams–Hilton calculation.

Write R' for the ordinary counterexample obtained by this operation.
With T the original smooth connective algebra, write

    𝒮' = D_sg(left R') ≃ per(T⊗B) / D_fd(T⊗B),
    𝒢' = stable category of finite Gorenstein-projective left R'-modules.

View 𝒢' as a full subcategory of 𝒮'. Let 𝒞 be the full subcategory of
𝒮' on which s:X→X[−2p] is invertible. Put C=T⊗K and let 𝒟 be the
derived category of left C-modules perfect on restriction to K. They
are precisely the T-modules with the indicated periodic structure
and finite-dimensional cohomology in one period. Here the periodic
structure is part of the data, given by the invertible operator t
commuting with the T-action with the Koszul signs.

**Theorem.** The category 𝒞 is thick, lies in 𝒢', and there is an
enhanced equivalence

    𝒞 ≃ 𝒟                                                       (1)

by Laurent extension. There is a fully faithful right Serre functor
on 𝒞 given under (1) by

    𝑺 = (v⊗id)[d+p],        h=Θ_T[d]⊗_T −,        h ⊣ v.          (2)

In fact it represents the duality against the *whole* singularity
category. For W∈𝒞 and X∈𝒮' one has natural isomorphisms

    D Hom_{𝒮'}(W,X) ≃ Hom_{𝒮'}(X,𝑺W),        D = Homₖ(−,k).       (3)

Every nonzero object of 𝒞 has only finitely many successive left
Serre duals, even in 𝒮' or in 𝒢'. A left Serre dual of Y here means
an object representing D Hom(−,Y) in the form Hom(U,−). For any
category among the three, Y∈𝒞 has such a dual precisely when it is
in the image of (2). In particular for Z∈D_fd(T), put

    JZ = [Z⊗B] ∈ 𝒞,         corresponding to Z⊗K.

Then JZ has at least m successive left duals precisely when
Z∈vᵐ D_fd(T). In particular all JZ for simple Z lack a left dual.

The subcategory generated thickly by the finitely many images of the
simples has a classical generator and the same one-sided duality.
Its period divides 2p, and divides p when p is even. The functor J is
periodic on objects with period p in either parity. The distinction
between the two periods matters for signs.

## 1. Laurent extension

The central element s acts on 𝒮' by the given presentation. Its
invertibility is closed under shifts, cones and summands. A periodic
object is left orthogonal to all targets of eventual positive
vanishing, by periodicity. It is therefore in 𝒢' by the [comparison
triangle](2026-12-16-120843-a-comparison-triangle-for-opposite-tails-of-singular-maps.md). Here the singularity category is Hom-finite,
also directly by the [triangle for maps of perfects](2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md#2-the-graded-maps-in-the-left-quotient)
and local finiteness. It is idempotent complete by the product result.

Write U=T⊗B. Inverting s on per U kills D_fd(U). On maps between
perfects this is localization of graded Hom at s, by extension of
scalars, restriction and compactness of the source. The same statement
holds starting from 𝒮'. For precision, the category with maps given
by the central fractions has the universal property of inverting the
central maps, as the fractions commute through all arrows. The full
image of per U in per C is this category on graded maps. The two
localizations, first killing D_fd(U) and then inverting s, give the same
category by universality. Indeed the cones killed at the first step
are already killed by Laurent extension. Equivalently apply the same
roof description on the triangulated homotopy categories, in all
degrees. This proves full faithfulness on maps with **either** variable
in 𝒞, since those graded Hom groups already have s invertible. It
also proves the mapping-complex comparison for the enhanced functor.

For W∈𝒞 take a perfect lift P on U. Then cone(s_P) is finite-total.
In particular the cohomology maps by s are isomorphisms far enough
in negative degrees. Each group is finite-dimensional and P is
bounded above. Thus K⊗_B P has finite cohomology in one period.
It is K-perfect. Indeed a graded K-module is free on a homogeneous
basis taken in one period, and one can choose cycles lifting that basis
for the cohomology of a dg module.

Conversely if W belongs to 𝒟, restrict it to U and take the standard
truncation P=τ_{≤0}W there. This is possible because U is connective.
As a B-module P is perfect. Choose a basis of cohomology in degrees
1−p,…,0. Multiplication by t carries these bases to bases in every
lower period. A finite sum of shifts of B maps to the chosen cycles
by a quasi-isomorphism. A B-perfect U-module is U-perfect by the
finite diagonal of T. Indeed applying that diagonal to the module
builds it from exterior products of perfect T-modules with its
underlying B-module. Now cone(s_P) is finite-total and Laurent
extension returns W. This proves (1). The same smoothness argument
gives perfection on C for every object of 𝒟. Its graded maps to and
from perfect C-modules in the following arguments will be taken with
ordinary degreewise k-duality whenever written D.

## 2. Relative duality and the odd sign

Write h_K,v_K for h,v extended in the T-variable. They are still a
localization and its fully faithful right adjoint. For W∈𝒟 and any
perfect C-module X,

    RHom_C(W,X) ≃ RHom_C(h_K W,h_K X).                              (4)

To see this, let L run over the compact kernel of h on T. Its exterior
products L⊗K generate the big kernel of h_K, by testing the unit on
restriction to T. On U the lift P from §1 satisfies

    RHom_U(P,L⊗B)=0

by the [fibre test and its proof](2026-12-16-124341-poincare-duality-a-product-formula-and-a-test-for-gorenstein-projectivity.md#3-the-fibre-test).
Indeed P is B-perfect. Laurent extension preserves these zero maps
since P is perfect on U. Thus W is left orthogonal to the generators,
and to their localizing closure by compactness. Applying this to the
cone of the unit X→v_K h_K X proves (4).

Here is the relative duality calculation, taking account of K even
when it is not graded commutative. Put H_K=(Θ_T⊗K)⊗_C −. For W
perfect over K there is a natural right C-module identification

    RHom_C(H_K W,C) ≃ RHom_K(W,K).                                   (5)

Indeed tensor-Hom adjunction writes the left side as

    RHom_{Tᵉ}(Θ_T,RHom_K(W,T⊗K)).

The inner term is T⊗RHom_K(W,K), by K-perfection. Duality of the
perfect diagonal makes RHom_{Tᵉ}(Θ_T,−) the derived trace over T.
Evaluating it on this module with the regular T on the left returns
RHom_K(W,K), with its right T-action from W and right K-action from
K. All identifications use the symmetry of complexes with its signs.

As graded bimodules D K≃K[p]. The functional dual to t⁻¹ has degree
−p and generates on the right. Left multiplication by t on this
generator differs from right multiplication by (−1)^p, exactly
the shift sign on the left action on K[p]. This computation works
in characteristic two as well. Thus

    D W ≃ RHom_K(W,D K) ≃ RHom_K(W,K)[p].

For any perfect X, duality on the perfect source and (5) give

    D RHom_C(X,W) ≃ D W ⊗_C X ≃ RHom_C(h_K W,X)[d+p].

Apply this at h_K X, which is perfect by the vertex row formula for h.
By (4) the result is RHom_C(W,X)[d+p]. Dualizing degree by degree
and using the adjunction gives

    D RHom_C(W,X) ≃ RHom_C(X,v_K W)[d+p].                           (6)

Here maps from perfects into W are finite in each degree since W
is K-perfect. This justifies double duality. Also v_K W is K-perfect.
On forgetting K, v acts on cohomology by the exact embedding F on
A=H⁰T modules, by the [tensor algebra formula](2026-12-16-104618-a-tensor-algebra-for-a-fully-faithful-functor-and-the-conormal-of-a-flag.md) and
the initial matrix prescription. In particular each degree stays
finite. Thus both sides of (6) come from singular maps with one
variable in 𝒞, by §1. This proves (2) and (3). The same argument
on morphisms gives natural duality in both variables.

## 3. The end of each backward orbit

Take any of the full categories 𝒞,𝒢',𝒮'. Suppose Y∈𝒞 and D Hom(−,Y)
is represented covariantly by U₀. Its values on s_X are isomorphisms,
by centrality and invertibility on Y. Hence Hom(U₀,s_X) is invertible
for every X. Centrality gives the same conclusion for precomposition
with s_{U₀} on every shifted target. By Yoneda, U₀∈𝒞. Formula (3)
therefore gives Y≃𝑺U₀, and the converse follows from (3) as well.
This proves the assertion for all three categories, with uniqueness
at each step.

Over K the sum of the k-dimensions of cohomology over one period
strictly increases on every nonzero object under v_K. This is exactly
the column-sum inequality for F, with shifts only permuting the
degrees of one period. Consequently no nonzero object admits arbitrarily
many successive left Serre duals. If Z⊗K belongs to im(v_Kᵐ), restriction
to T shows Z belongs to im(vᵐ) on unbounded modules, since it is a
summand and the image is closed under summands by the unit test.
A finite-total image has finite-total preimage by the same cohomology
inequality, which is valid also on modules of arbitrary dimension
by the vertex prescription. Conversely a preimage in D_fd(T) extends
to K. This proves the stated criterion for JZ.

For the thick subcategory generated by the simple images, J sends
D_fd(T) there and v preserves D_fd(T), so (2) restricts to a right
Serre functor. This restriction is fully faithful and misses each
simple image by the argument just given. In this subcategory any left
dual would also have to be a preimage, since every object already has
a right dual. Finally s gives the period 2p, and t itself does so
with period p when p is even. For all p the free K-module is isomorphic
to its shift by p, by the unit t of degree −p interpreted as a map
of free left modules. Tensor with Z to obtain the objectwise statement.

The category of all W in (1) is allowed to be larger than the thick
subcategory of the simple images. This distinction avoids a generation
assumption on general periodic modules. For comparison, realization
of a single Laurent endomorphism algebra by inverting a sphere
generator also occurs in the [ARC sphere calculation](../../auslander-reiten-counterexample/notes/2026-12-06-193616-the-sphere-and-the-periodic-quotient-of-a-single-negative-map.md).
