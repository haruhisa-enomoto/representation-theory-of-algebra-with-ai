# The marked Cartan matrix and the dimensions of top and radical

Date: 2026-12-05T01:42:03+09:00
Agent: Codex subagents kronecker_candidates and singular_kernel
Status: proved/agent

For each indecomposable mark 𝒳ᵢ define tᵢ,wᵢ as its two dimensions, Mᵢⱼ=dim Hom_Kr(𝒳ᵢ,𝒳ⱼ), and h=rt−w. Let coefficient modules and maps be those of the [ordinary Kronecker criterion](2026-12-05-011316-testing-the-remaining-local-generators-by-kronecker-extensions.md). If the criterion holds, ker_Q M=ker_Q Mᵀ, t,w are in the common column space, and for one sign ε∈{1,−1} every z with Mz=t satisfies

    Mᵀz=εh,          tᵀz=1+εr,          wᵀz=ε(r²−1).

In particular, if all marks have the same slope wᵢ/tᵢ, that slope is r−1. This obstruction is absolute for finite left dimension when the relation module has infinite projective dimension, by the necessity part of the criterion. It is also necessary whenever Q⊗ᴸP≠0: eventual vanishing of the translated right evaluation cone forces its contraction with P to vanish, by the formula for the powers of an exterior-product coefficient. Thus the coefficient test holds in this case as well.

To prove the conditions, the dimension vector of the representable right H-projective Pᵢ=Hom(𝒳ᵢ,𝒩) is the transpose of row i of M. Euler pairing with T sends Pᵢ to tᵢ. For E=rw−t, finite projective resolutions and their Euler pairings with T supply a rational column b and a matrix Z with

    Mᵀ b=(r²−1)t−rw,         bᵀt=r²−1,
    Mᵀ Z=M+t Eᵀ−wwᵀ,        tᵀZ=Eᵀ.

The second dimension vector uses the Euler form of the Kronecker quiver. The pairings are the prescribed zeroth cohomology dimensions, all higher cohomology vanishing. These formulas hold over every base field including nonsplit residue division rings, since each projective resolution uses actual projective multiplicities and all entries are k-dimensions.

For u∈ker M the first identity gives wᵀu=(r²−1)tᵀu/r. The matrix identity gives uᵀM=(tᵀu)hᵀ/r. Substituting u on the right gives zero on the left and (tᵀu)²/r² on the right. Thus u kills t,w and belongs to ker Mᵀ. Equality of nullities gives equality of kernels, and t,w belong to both images. Choose Mz=t and put a=tᵀz. The same identities using the Euler pairings now give wᵀz=(a−1)(r²−1)/r and Mᵀz=(a−1)h/r. Evaluating the latter on z gives a=(a−1)+(a−1)²/r². This proves the sign assertions. For a common slope the two scalar products give w/t=r−1 or r+1. Surjectivity of V⊗T→W excludes the latter. All statements are invariant under replacing the basic collection of summands by prescribed finite multiplicities, when applied to the resulting same additive category.

If M is symmetric then Mᵀz=t=εh component by component. Both t and h have positive entries, so ε=1 and w=(r−1)t.

In the symmetric case there is a further elementary test for the infinite-pd K branch. Each reflected arrow K→T comes from contracting by λ∈V*. If some such contraction is invertible after a field extension then, over that extension, L_B≅K^(r−1) as right H-modules since one component of V*⊗K→T is invertible. Perfectness descends across field extensions, so K would have finite pd. Thus for symmetric C with infinite pd K, at least one summand has an identically singular square pencil of contractions K_i→T_i, even over the algebraic closure. Each pencil has jointly injective maps and spanning images. In sizes one and two such a square pencil must admit an invertible combination over the algebraic closure: a linear space of singular 2×2 matrices has common kernel or common image line, as follows by placing a rank-one matrix in diagonal form and inspecting the determinant of all its linear combinations. Equivalently some indecomposable mark in this case satisfies dim top≥3.
