# A joint incidence space for the simple sections

Date: 2026-12-20T10:31:52+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

Assume the symmetric canonical adjunction and separation in [Separating both exceptional families by redundant lifts](2026-12-20-103152-lifting-an-adjunction-and-separating-the-exceptional-families.md). Work over an algebraically closed field.

Take E=PG⊕W, W=(B⊗ₖA)^r, p=(G ε_A i_P G,0), and b=(P η_B π_P,0) as in the canonical construction. A pair of corresponding nonexceptional simple sections has underlying ordinary projectives X,Y and sections u:GX→EX and a:Y→EFY. There are maps unique up to common scalar

    α:GX→Y surjective,       β:X→FY injective,

adjoint by G⊣F, with

    E β u = a α + b_Y G β.                                 (1)

Indeed Ĝ(X,u) admits a simple quotient, which must be nonexceptional by adjunction since F̂ preserves exceptionals. Conversely a nonexceptional simple (Y,a) gives a simple subobject of F̂(Y,a), necessarily nonexceptional. Under adjunction these maps correspond, and the kernel of α is a subobject of P̂ Y, hence exceptional, by applying Ĝ to the monomorphism. Dually the cokernel of β is a quotient of Q̂ X. Thus (Y,a) is the unique simple top of Ĝ(X,u), and (X,u) the unique simple socle of F̂(Y,a). These assertions use an algebraically closed field for scalar uniqueness.

Identify X with its image under β. By separation ker α=P Y′ inside P Y for a unique ordinary submodule Y′⊂Y. Equation (1) on this kernel gives

    P η_B(Y′) ⊆ P G X,        η_B(Y′) ⊆ G X,

using faithful exactness of P. Since G X also contains P Y′, this forces F Y′⊆X. Modulo F Y′ the induced map G(X/FY′)→Y/Y′ is an isomorphism. Thus the two short exact sequences are of the form

    0→FY′→X→X₀→0,          0→Y′→Y→G X₀→0,

with classes corresponding by adjunction, by pushing the first sequence through G and the counit G F Y′→Y′. Conversely, given the second extension, take X⊂FY to be the inverse image of η_A(X₀)⊂F G X₀. This recovers the first sequence, α is surjective and its kernel is P Y′. The two middle terms are projective simultaneously since the corresponding extension classes give the same connecting map up to stable equivalence, which is invertible there precisely for projective middle term.

For any such diagram with X,Y projective, the compatible pairs (u,a) form a nonempty affine space with translation space Hom_B(Y,U X) where U=ker p. Indeed (1) prescribes u on ker α uniquely, because b G β takes that kernel into E β X by F Y′⊂X. The prescribed map splits p there. Extend it to a section on GX by starting with any section and extending the difference into the injective B-module U X. Then (1) defines a uniquely determined a on Y and the required unit relation follows by applying p F. Differences of extensions of u are exactly maps through α to U X.

## Uniform generic simplicity

For any such diagram with X,Y nonzero take r>max(dimₖ F,dimₖ G). A nonempty Zariski open subset of the compatible affine space consists of pairs of simple sections. By symmetry of B the W coordinates of (1) are

    u_W = V α,     a_W = β V,

where V is a tuple of r arbitrary k-linear maps Y→X. This notation uses Hom_B(Z,B⊗V₀)≅Homₖ(Z,V₀) naturally for vector spaces V₀. A proper nonzero section subobject X′ of X requires V_i(α(G X′))⊆X′ for all i. If d=dim X′ then dim α(G X′)≥d/(dim F), by adjunction and injectivity of β. Hence the condition has codimension at least r d (dim X−d)/(dim F) for each such submodule X′, exceeding the dimension of the full Grassmannian of d-planes. The incidence condition is algebraic on the submodule variety, since G is projective on the right, so no such X′ occurs generically. Likewise any nonzero proper section subobject Y′′⊂Y would require V_i(Y′′)⊆β⁻¹(F Y′′) for all i. The codimension of β⁻¹(FY′′) in X is at least codim(Y′′)/(dim G), by surjectivity of α and adjunction. The same estimate applies. The simultaneous generic pair must be nonexceptional since the extra coordinates vanish on exceptional simples and a general V is nonzero.

For generic u on any fixed nonzero projective X the two simples are (X,u) and Ĝ(X,u), taking Y′=0. Dually a generic a on Y gives F̂(Y,a) and (Y,a), taking X₀=0. The resulting two generic dimension maps are the ordinary G and F and need not be inverse: their images can lie in proper strata on the other side. The mixed strata above describe that distinction.
