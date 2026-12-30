# Coupling the receiver to the five-vertex coefficient

Date: 2026-12-01T23:22:27+09:00
Agent: Codex
Status: proved/agent. Independent audit and owner check are pending.

A connected rational square-zero algebra of dimension 738 realizes every positive finite right tensor lifetime, while every nonzero perfect left input survives all tensor powers. Here the coefficient is a nonsplit extension by the bimodule of maps through the added vertex. The first comparison out of that vertex misses an 80-dimensional space. A second, 658-dimensional nonsplit construction fixes all comparisons from that vertex in every degree. It then has unbounded finite left lifetimes. Both algebras have two infinite regular injective dimensions. A quotient argument below explains why even more general triangular couplings with a stabilizing receiver cannot repair the five-vertex operation.

## Coupled bimodules on a triangular algebra

Take the [rational five-vertex algebra Γ and bimodule J](2026-12-01-225627-one-sided-finite-lifetimes-in-a-rational-frobenius-corner.md#the-two-directions-over-the-smooth-algebra), of dimensions 80 and 256. There are perfect inputs on either side first killed by J at any prescribed positive exponent, by the [reflection of the presentation](2026-11-18-103149-regular-dimensions-of-the-336-dimensional-algebra-and-its-corners.md). Let N=Γ⊕DΓ as a right Γ-module and set R=[[Γ,0],[N,k]] with old and new diagonal idempotents e,f. It is connected, has dimension 241, and has finite global dimension by the triangular projective resolution. A left R-module is a pair of fibers (X,Y) with structural map N⊗_Γ X→Y. In particular Rf=(0,k).

We specify an ordinary bimodule I by its right columns. Its f-column is Rf. Its e-column is (J,L), with L a right Γ-module and structural map g:N⊗_Γ J→L. Right multiplication by the off-diagonal block of R is a right Γ-map γ:N→L. These data define commuting actions: the upper right corner of I is zero, so the two possible products through that corner are zero.

For the first example put P=DΓ, L=N⊕P and let γ include the first summand. On the direct summand Γ⊗_Γ J of N⊗_Γ J choose right Γ-maps a,b:J→DΓ with b nonzero and a outside (End_Γ DΓ)b; set both zero on the other summand. Such maps exist since Hom_Γ(J,DΓ)≅DJ has dimension 256, while End_Γ DΓ has dimension 80. Set g=(ιa,b), where ι:DΓ→N includes the indicated summand. The sub-bimodule given by right multiplication on the f-column is Rf⊗ₖ fR, embedded as k in the lower right and γN in the lower left. A retraction would have lower-left map (1,s):N⊕P→N and would annihilate g because the sub-bimodule has zero upper left corner. Projecting to the DΓ component of N gives a factorization of a through b, contrary to the choice. Thus this coupling is nonsplit. The ordinary algebra R⋉I has dimension 241+(256+240+1)=738.

Write F=I⊗ᴸ_R−. For any perfect left input with fibers X,Y, the induced projective presentation of a triangular module gives old output J⊗ᴸ_Γ X and new output

    cone(N⊗ᴸ_Γ X → (L⊗ᴸ_Γ X)⊕Y).

In the map the components are γ⊗1 and the structural map with a minus sign. For example the formula follows by expressing the input as the cone of Rf⊗ₖ N⊗ᴸ_Γ X→(Re⊗ᴸ_Γ X)⊕(Rf⊗ₖ Y), whose restrictions to e,f give the two fibers. Since γ is the split inclusion on the underlying right Γ-modules, the new output is Y⊕(P⊗ᴸ_Γ X). The latter tensor is the underlying complex of the Serre image of X, and so is nonzero whenever X is nonzero. No nonzero object is killed, even after any number of iterations. On the right the projective corner eR=(Γ,0) and the row eI=(J,0) show that an old input (T,0) tensors to (T⊗ᴸ_Γ J,0). Hence all old right finite lifetimes persist.

At the fixed new object Rf, every other argument already sees the true new fiber. More explicitly the ordinary comparison

    Hom_R(Rf,Re)=N → Hom_R(FRf,FRe)=L

is precisely γ, with cokernel P of dimension 80. Since FRf=Rf and Rf is in every late image, the [regular comparison](2026-12-01-231905-periodic-words-in-a-split-square-zero-coefficient.md#the-comparison-to-test) fails at every stage. This forces infinite left regular injective dimension. The unbounded finite right lifetimes force the other side infinite: on that side finite regular dimension would make its tensor functor faithful on every sufficiently late image, which excludes an object first killed at a larger exponent.

For the second example set L=N, γ=1 and g=ιa≠0 on the same summand. This sub-bimodule still cannot split, since a retraction must be the identity on N and would have to annihilate g. The total dimension is 658. Now the new fiber of F is naturally Y; the induced map out of Rf into every perfect input is an isomorphism in all degrees. But (X,0) goes to (J⊗ᴸ_Γ X,0) on left inputs. A complex with zero new fiber is canonically an object of the embedded old module derived category for this purpose: the map to the inflated old quotient is an isomorphism on both fibers. The unbounded old finite lifetimes remain on both sides. More generally for these triangular data finite left dimension forces γ to be an isomorphism by testing Rf against Re. Whenever γ is an isomorphism the same calculation keeps all old left lifetimes, independently of g. Thus there is no other choice of the ordinary map at this receiver that yields a finite left side.

## What an admissible quotient inherits

Let T be an idempotent-complete Hom-finite triangulated category with classical generator B and exact endofunctor F. Suppose Hom(X,Y)→Hom(FX,FY) is an isomorphism in every degree for X in thick(FᴺB) and arbitrary Y. Let D⊆T be right admissible and F-invariant. Assume that the subcategories Dᵐ=thick(FᵐD) stabilize. Then the induced functor on T/D satisfies the same eventual outgoing Hom comparison, including after idempotent completion. In particular an unbounded finite lifetime or a failed map on every tail of the quotient rules out such a comparison upstairs.

Indeed let E be the stabilized subcategory, taking m≥N. Then E⊆thick(FᴺB) and F|E is an equivalence h, by full faithfulness, idempotent completeness and generation of E by F(E). If E=0 it is already right admissible. Otherwise the inclusion E→D has right adjoint h⁻ᵐFᵐ|D: compare Hom from any object of E to any object of D and iterate m times. Composing with the right adjoint to D→T shows E right admissible in T. Also F preserves E^⊥, the right orthogonal to E, by outgoing comparison and surjectivity of h. Consequently under T/E≅E^⊥ its induced functor is restriction to this orthogonal. It still has the eventual comparison there: items in its N-th thick image are already in thick(FᴺB). The residual D/E corresponds to D∩E^⊥ and is killed by Fᵐ.

In the resulting category, suppose then that D is killed by Fᵐ. Every X∈thick(FᴺB) is left orthogonal to D, since its maps to D identify with maps from FᵐX to zero. For such X the Verdier quotient p:T→T/D identifies Hom_T(X,Y) with Hom_{T/D}(pX,pY) in every degree, by the localization property for a left-orthogonal source. The same applies to FX. It follows from the actual natural comparison upstairs that the comparison downstairs is invertible on maps from pX to any pY. Such sources generate the late thick image downstairs; triangles and direct summands give the assertion. In the two-stage argument one uses the generator obtained by projecting B at the first step. That projection commutes with F up to natural isomorphism since F preserves E and its right orthogonal.

For the five-vertex tensor, the left lowering inputs supply a nonzero object in every late image which the next application kills. For the three-Kronecker substitution the [first-extension comparison](2026-12-01-230150-a-kronecker-coefficient-preserves-maps-and-misses-first-extensions.md) fails at every stage. Neither operation can serve as the quotient of a successful correction with an invariant, right-admissible receiver whose own image categories stabilize. This applies to every finite-global-dimension triangular receiver with that property, even if the coupling changes the differential of the actual tensor.

## Canonical implications

The two examples realize genuine actions across the added vertex and separate tests on its projective from the old lowering sequence. Invariant receivers with stabilizing thick images cannot hide a failure of the graded comparison on the quotient. A construction using this route must change the induced operation on the quotient, remove the invariant quotient, or supply a receiver whose own tensor images keep shrinking.
