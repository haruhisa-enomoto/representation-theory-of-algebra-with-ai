# A projectivity obstruction and a rank test for short graded lifts

Date: 2026-12-20T07:10:20+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

This uses the graded design proposed by /root/construct, with no assumptions on Loewy length of the degree-zero algebras.

## Setup

Use finite-dimensional nonnegatively graded algebras over a field. Let D = B × C have degrees 0 through d ≥ 1, and put T = D₀ = U × W. Suppose T is split basic and D_d is an invertible T-bimodule, written Δ. This holds when D is symmetric of Frobenius degree d and T is selfinjective, since then D_d is the ordinary linear dual of T. Assume a graded D-bimodule F has only the two off-diagonal blocks, is projective on both sides, is concentrated in degrees 0 through d+1, and is generated in degrees 0 and 1 on both sides. Write E = F₀. Suppose E and F_{d+1} are projective on both sides over T. In the symmetric situation F_{d+1} is the ordinary linear dual of E when the two off-diagonal kernels are shifted duals, so the last assumption there follows from projectivity of E. Finally suppose that as graded bimodules

    F ⊗_D F ≅ D⟨1⟩ ⊕ D ⊗_T Z ⊗_T D,

where the shift places D₀ in degree 1 and Z is an enveloping-projective T-bimodule concentrated in degree zero. Reduction in degree zero gives Z=E⊗_T E. Assume Z is a projective generator on both sides over T. This holds e.g. when E is itself a projective generator on both sides.

## Degree-one obstruction

Every D_i is projective on both sides over T. In particular if U is local then dim U divides every dim B_i.

Indeed put X=T⊗_D F, Y=F⊗_D T. The graded projectivity on the left shows that X₀=E and that multiplication induces an isomorphism

    Δ ⊗_T X₁ ≅ F_{d+1}.

For a direct verification, express F as a graded left projective by lifting a homogeneous basis of its top modulo the graded Jacobson radical. Ungraded projectivity suffices since the cover splits ungraded, hence is an isomorphism by its top. Its shifted projective summands start in degrees 0 and 1. The degree d+1 part is exactly the degree d part times generators in degree 1. The resulting multiplication map is balanced and a bimodule map independent of this expression. Likewise F_{d+1}=Y₁⊗_T Δ. Thus X,Y are concentrated in degrees 0 and 1, with all terms projective on both sides over T by invertibility of Δ.

Filter X as a right D-module by degree. Tensoring with F over D preserves this filtration and its subquotients by left projectivity of F. In total degree i the subquotients are the T-bimodules X_j⊗_T X_{i−j}. They are projective on both sides over T. On the other hand

    X ⊗_D F ≅ T⟨1⟩ ⊕ Z ⊗_T D

by the stipulated product. Hence Z⊗_T D_i is right T-projective. Since Z is a right T-progenerator, D_i is a right T-projective too. Filtering Y and using F⊗_D Y proves left projectivity. The argument already forces d≤2 if D_d≠0 since the left side of the display vanishes in degrees ≥3 while Z⊗_T Δ is nonzero.

For the design in the [lowest-degree construction](2026-12-20-071020-bimodules-for-one-and-three-labels-in-the-lowest-degree.md), take d=2, U of dimension 270 local and W the three-label graded algebra there. Both are selfinjective. In fact U has the ordinary socle functional on x² y^{89} and the corresponding functional on X² Y^{89} for the graded covering algebra W pairs opposite composable path spaces after a permutation of the vertices. More explicitly the monomials X^aY^b for 0≤a≤2 and 0≤b≤89, with a chosen starting vertex, give a basis. Multiplication by the complementary monomial with the correct vertex singles out the coefficient of that top monomial. A reduction of X³ would leave X-exponent at most one in a product of two basis monomials. This gives the nondegenerate pairing. The proposed E has the stated projectivities and full support, and the proposed top is its dual. Thus the desired dim B₁=2782−2·270=2242 is impossible, since 270 does not divide 2242.

## Rank test under a symmetry of the multiplicity matrix

For a T-bimodule M projective on both sides, let [M] denote its multiplicity matrix on right projectives. Row i records the decomposition of e_i M as a right T-module. Matrices multiply in tensor order. Use t an indeterminate and write

    e=[E],   a=[X₁],   b=[Y₁],   ν=[Δ],   z=e²=[Z],
    x=e+ta,  y=e+tb,   d(t)=Σ tⁱ[D_i].

The notation d(t) now denotes a polynomial. The displayed top-degree isomorphisms give b=ν a ν⁻¹. The two filtrations of X and Y above, with their actual product descriptions, give identities

    x²=tI+z d(t),       y²=tI+d(t) z.

No splitting as bimodules is needed. They split over the right-hand T. As d(0)=I, multiplication of the first identity by x on both sides gives xz=zy, using d(t)x=y d(t). For the latter identity, filter F by its degree-zero generated left submodule and the quotient. More explicitly X₀,X₁ are left T-projective and a graded left-projective expression gives a bimodule filtration with subquotients D⊗_T X₀ and D⊗_T X₁⟨1⟩, by taking the canonical submodule D F₀. The analogous right filtration has Y₀⊗_T D and Y₁⊗_T D⟨1⟩. All the degree parts are projective over right T, so right multiplicities give the assertion.

Suppose e commutes with ν, in particular if T is symmetric and Δ is its dual. Then y=ν x ν⁻¹ and z commutes with ν, so the identities give

    x z = z ν x ν⁻¹,     d(t) z = z ν d(t) ν⁻¹.

Consequently the descending filtration by im zʳ on column vectors over the rational function field is preserved by ν, x and d(t). On each successive quotient the identity x²=tI holds, so x is an isomorphism there interchanging the U and W blocks. On the eventual stable image of z the operator e is itself such an isomorphism. Adding dimensions gives the same number of vertices for U and W. This argument is valid in any characteristic, since multiplicities are taken over the integers.

Even without e commuting with ν, the same conclusion holds if zero is a semisimple eigenvalue of z, i.e. im z=im z². In fact im z is x-stable by xz=zy, on its quotient x²=tI, and on im z the operator e is already invertible.

In particular any unequal lift as above requires both a nontrivial interaction with the Nakayama permutation and a nonsemisimple zero eigenvalue of the integral product multiplicity matrix. The degree-one obstruction does not require these supplementary symmetries.
