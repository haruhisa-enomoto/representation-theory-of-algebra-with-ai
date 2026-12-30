# Swapped tensor squares and an undetected four-dimensional real representation

Date: 2026-12-03T04:50:03+09:00
Agent: /root/descent (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

## The sign exposed by a factor swap

Let H act on a finite set X, let V=ℝX, and let C be any invertible real matrix commuting with H. On V⊗V let H act diagonally and let an independent involution exchange the factors. If V is the projective vertex space of a split basic finite-global-dimension algebra A with strict H automorphisms, these are actual automorphisms of the ordinary finite-global-dimension algebra A⊗A. The same linear formula applies to an actual semilinear descent of the tensor family. A strict action defined over a field k can always be made into descent over some extension: let H×C₂ act faithfully by permutation of independent indeterminates, tensor the base field up to that function field, and take invariants of the combined scalar and algebra action. The scalar extension is finite Galois over its fixed field.

For every irreducible real H-representation ρ of real Schur type, let m_ρ be its multiplicity in V and s_ρ the sign of the determinant of C on its real multiplicity space. Then

    sign det((C⊗C)|_(V⊗V)^(H×C₂)) = ∏_ρ s_ρ^(m_ρ+1).             (1)

Indeed the invariant space is (Sym² V)^H. For a real-type summand ρ⊗M, the scalar product is the unique invariant bilinear form on ρ and is symmetric. This summand contributes Sym² M, where det(Sym² C_M)=(det C_M)^(dim M+1). Distinct real irreducible types pair trivially. For complex and quaternionic types the commuting invertible operators form GL_m(ℂ) or GL_m(ℍ), both connected; their contribution to the sign is positive. Also m_ρ=Σ_[x] dim ρ^{H_x} by Frobenius reciprocity. Thus if the original determinant is positive on each vertex-stabilizer invariant space, (1) is just ∏_ρ s_ρ. In contrast an unswapped tensor of two H-stable factors only gives products of their fixed signs for vertex stabilizers of the other factor: factor C⊗D=(C⊗1)(1⊗D), and identify (V⊗ℝY)^H with the sum of V^{H_y} over orbital representatives.

## A rational matrix on which all original subgroup signs miss (1)

Use Hamilton quaternions ℍ and let Q₈ and the binary dihedral group Dic₃ of order 12 be subgroups of the unit quaternions. The second has elements r,s with r of order six, s²=r³=−1 and srs⁻¹=r⁻¹. Put

    H=(Q₈×Dic₃)/⟨(−1,−1)⟩.

Its real four-dimensional representation ρ on ℍ sends x↦a x b⁻¹ for [(a,b)]∈H. Its complexification is the tensor of the defining irreducible complex two-dimensional representations of the two groups (use the dual on the right), hence is irreducible. The two-dimensional traces are rational: on Dic₃ the traces on r^j are 2cos(πj/3) and the other traces are zero. In particular ρ has rational character.

For every K≤H the dimension of ρ^K is even. If it contains x≠0, lift K to the product of the two quaternion groups. The equation a=xbx⁻¹ makes that preimage the graph of an isomorphism between conjugate subgroups of Q₈ and Dic₃. Their common order divides four, and the subgroups are cyclic, since Q₈ has no Klein four subgroup. The real space fixed by the graph is the quaternion centralizer of this cyclic subgroup multiplied by x, hence has dimension four when the subgroup is central, and two otherwise.

Here is a rational operator with exactly s_ρ=−1. The simple component of ℚH belonging to ρ is

    (−1,−1)_ℚ ⊗ (−1,−3)_ℚ ≅ M₂((−1,3)_ℚ).

For the first two factors, the natural two-dimensional complex representations span the quaternion algebras generated respectively by i,j with i²=j²=−1, and I,J with I²=−1, J²=−3 (take I=s and J=2r−1 in the faithful component). The two tensor representations factor through the common central quotient and span their full tensor product. This is a simple central algebra, of real split type M₄(ℝ), and the other rational components split off by semisimplicity. For an explicit corner proof of the displayed matrix description let e=(1+i⊗I)/2, a nontrivial idempotent. The two corner elements e(i⊗1), e(j⊗J) square to −e,3e and anticommute. Over ℝ, e has rank two (the involution i⊗I has trace zero), so its rational corner, of dimension four, equals the indicated quaternion algebra. The complementary idempotent is conjugate to e, for instance by j⊗1. This proves the matrix description.

In D=(−1,3)_ℚ, with generators u²=−1, v²=3, the reduced norm of 1+u+v is 1+1−3=−1. Let the distinguished component of a unit in ℚH be diag(1+u+v,1) in M₂(D), and let all its other components be the identity. Right multiplication by this unit on the rational regular representation commutes with H and has real multiplicity determinant −1 exactly for ρ. Its determinant on every K-fixed space is exactly +1: the only nontrivial factor has determinant (−1)^(dim ρ^K). On the swapped tensor square the sign is −1 since m_ρ=4 in the real regular representation. Adding a trivial H-label preserves all these conclusions. To enforce strict entrywise positivity in the original permutation basis, write the regular matrix as B, let 1 be the all-ones column and replace B⊕1 by

    (( B+t²11ᵗ, t1 ), ( t1ᵗ, 1 ))

with t a sufficiently large integer. This is equivariantly obtained by multiplying on the left and right by block unitriangular shears, continuously contracted by scaling t. In particular every subgroup determinant stays exactly +1 and the tensor-square determinant retains sign −1. The rational construction supplies an actual negative fixed sign with positive entries at the linear-algebra level. Integrality on a permutation lattice, realization by ordinary algebra products, and finite global dimension of a realization remain open.

## An obstruction for ordinary global-dimension-two seeds

For EVERY split basic A of global dimension at most two with arithmetic or linear symmetries on its labels, its ordinary Cartan C is equivariantly path-connected to the identity within invertible matrices. Consequently every s_ρ is positive, including all invisible real types above.

Choose a simple left submodule S_i of the regular module. Its projective dimension is at most one by the sequence embedding it into that projective module and the global-dimension bound. The same holds throughout its orbit O. For each orbit label i the radical of P_i is therefore projective; any indecomposable projective summand has strictly smaller module length than P_i and so has its label outside O. The Cartan columns satisfy

    C_i = e_i + Σ_{j outside O} a_ji C_j.

These radical multiplicities are equivariant. Subtract all orbit-column combinations simultaneously, scaling the coefficient from zero to one. The resulting right-multiplication elementary matrices are unipotent since their off-diagonal block squares to zero. At the endpoint the O columns are the corresponding unit vectors, and the off-diagonal block of the remaining columns can now be scaled to zero. This gives an equivariant path to an identity block on O plus the ordinary principal submatrix outside O.

That submatrix is the Cartan of B=fAf, f the sum outside O, and gldim B≤2. Indeed fA is left B-projective: at discarded labels fP_i=f rad P_i is a direct sum of surviving projectives; at the other labels its projectivity is immediate. For any B-module Y, applying f to an A-projective resolution of Af⊗_B Y gives a B-projective resolution of Y of the same length. Thus the process iterates. Arithmetic actions preserving primitive labels only up to inner automorphism induce the same module-length and multiplicity identities on conjugate corners; equivalently each step can be made intrinsically on the additive category of the surviving projectives. This yields the claimed homotopy. The argument also works in any global dimension when such low-projective-dimension orbits can successively be deleted, allowing the dual operation with injective dimension ≤1 at chosen stages. The low-projective-dimension deletion extends the strategy in Zacharia's original proof; see the contemporary account by Igusa and Todorov, introduction to [*Preprojective partitions and the determinant of the Hom matrix*](https://doi.org/10.1090/S0002-9939-1985-0784160-0).

## The natural transitive integral lattice cannot realize the rational sign

In H write z for the shared central element of order two, c=r² for a generator of its normal C₃, and K=⟨is⟩ where i is a quaternion generator in Q₈. The product is has order two and inverts c. Put X₀=H/K (24 labels), and let X be X₀ together with any further H-set on which c acts trivially. For every H-equivariant unimodular automorphism C of ℤX with positive determinants on all subgroup-invariant spaces, s_ρ=+1. This is an integral obstruction; over ℚ the multiplicity space for ρ on X₀ is the real split form of the quaternion algebra D above, and its negative reduced norm is available.

The z-positive quotient group is H/⟨z⟩=V₄×S₃. Every irreducible of this quotient is absolutely real and an integral linear combination of permutation modules in its representation ring: use the index-two quotient permutation module minus the trivial for each linear sign, and the three-letter permutation module minus the trivial for the standard S₃ representation, and take external products. Testing the subgroups containing z therefore makes every occurring z-positive multiplicity determinant positive, by Frobenius reciprocity on mod-2 signs. On X₀/⟨z⟩, the representations χ⊗std for χ among the four characters of V₄ have multiplicity one: the stabilizer in V₄×S₃ is generated by the product of a nontrivial V₄ element and a transposition, and the latter acts on std with eigenvalues 1 and −1. These four are exactly the z-positive summands on which c is nontrivial. They do not occur on the extra labels. An integral unimodular C therefore acts by +1 on each: the multiplicity scalar is rational, it and its inverse are algebraic integers, and its sign is positive.

Localize ℤ at 2, so that P=(2−c−c²)/3 is integral. This is the projector onto the nontrivial C₃ sector and annihilates all extra labels. Its z-negative part in ℚX₀ is exactly the ρ-isotypic part. Indeed Q₈ has just one central-negative complex irreducible; in Dic₃ the central-negative complex irreducibles consist of the faithful two-dimensional one and the two linear characters taking s to ±i, and the linear ones are trivial on C₃. The element is has zero trace on ρ (both defining quaternion traces vanish), so ρ has K-fixed dimension two, giving its multiplicity two in ℝX₀.

Let Λ₋ on X₀ be the signed lattice generated by one difference v−zv from each of the twelve z-pairs. Its basis is permuted up to signs. The operator B=P(C−I)/2 on Λ₋ is integral over ℤ_(2). Indeed P(C−I) kills the z-positive sector of ℚX by the preceding multiplicity-one calculation, so on v−zv it equals 2P(C−I)v, twice an integral anti-invariant vector supported on X₀. This defines an H-equivariant operator. Transitivity of H on the twelve pairs makes all diagonal entries of B equal, giving tr B=12a with a∈ℤ_(2). The centralizer of c in H is transitive on X₀ already: it has index two and K meets the other coset. Thus Bc also has constant diagonal entries on the signed pairs, and tr(Bc)=12b with b∈ℤ_(2). Conjugacy gives tr(Bc²)=12b as well. Since BP=B,

    tr(BP) = 8(a−b) = 4 tr(B_ρ)

where B_ρ is the endomorphism of the two-dimensional real multiplicity space of ρ. The last equality uses the dimension four of ρ and the preceding description of P. Thus tr(B_ρ)∈2ℤ_(2). Also det(B_ρ)∈ℤ_(2): its eigenvalues are integral over ℤ_(2), and its determinant is rational as the reduced norm of the corresponding endomorphism in the rational quaternion component D. The same argument applied to C and its integral inverse gives det(C_ρ)∈{+1,−1}. But

    det(C_ρ)=det(I+2B_ρ)=1+2 tr(B_ρ)+4 det(B_ρ)≡1 mod 4ℤ_(2).

Hence s_ρ=+1. The only remaining central-negative irreducibles form a complex-conjugate pair and have positive orientation automatically. Thus (1) gives +1 on this entire class of integral lattices, including the stabilized versions with fixed labels.
