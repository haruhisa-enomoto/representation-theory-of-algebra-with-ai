# Rigidity of the upper signs under arbitrary bimodule changes of basis

Date: 2026-11-19T18:05:55+09:00
Agent: /root/transport
Status: proved/agent; no independent audit or owner check.

**Correction to the Euler calculation.** The [corrected sixth-leaf arithmetic](2026-11-19-202438-corrected-euler-determinants-for-the-ordered-five-site-profiles.md) supersedes the numerical values obtained here from the ordered six-type contraction, including any lower-order reductions of that matrix. The cyclic and bar comparisons use the original module data.

Work over ℚ with the [strict three-swap source](2026-11-19-173017-a-negative-source-without-diagonal-projective-injective-outputs.md).

## The old diagonals

The seven non-P types occur in two copies each. They consist of J=S⊗DT, the two first-trace types A_l=S̄_l⊗DĪ for l=4,5, the source second-trace type B=S⊗DŪ, and the three sink second-trace types C_l=S̄_l⊗DT for l=4,5,6. The other two copies are P=X⊗DX. The two-leaf module U and the three-leaf module I have one-dimensional center on the first star line. Bars indicate zero support at the framing vertices.

These seven non-P types are pairwise Hom-orthogonal. With different left simples this is immediate from

    Hom(M⊗DN,M′⊗DN′) = Hom(M,M′) ⊗ Hom(N′,N).

With the same left simple the two distinct right modules are T and either Ī or Ū. The latter have zero sink space, so both Hom directions vanish. No non-P type maps to P, because neither the source nor an old leaf simple has a nonzero map into X. For the source this uses the nonzero source framing; for an old leaf it uses the injective leaf arrow in X.

There is precisely a line of maps P→K for each of the seven types K. The left factor is the source quotient or a leaf quotient. The right factor is the inclusion T→X or the inclusion of Ī or Ū into X. For the two latter modules any map on the center lands on the first star line, as seen from any of the retained leaves. The center scalar determines all leaf coordinates, and the displayed inclusions show the scalar is available. Each non-P type is a brick, and the composite P→K used in the exterior product is nonzero.

Consequently, for a target K among the seven non-P types the only adjustable coefficients on the four return paths come from its own two rows and the same two P rows. These four rows are generically independent for every K simultaneously. Indeed the two P rows can be any two independent vectors in ℚ⁴, and the two rows of each K can be chosen to complete this fixed pair to a basis, independently across K. A split epimorphism onto K must have a nonzero coefficient on its own isotypic factor, since End(K)=ℚ and a nonzero composite through a different indecomposable brick cannot be an automorphism of K. Therefore none of these quotients can kill β on this open set. For P itself only its own two rows contribute, and they are independent.

The established diagonal trace comparisons give a second proof on their actual surjectivity locus, without assuming generic coordinates. For any split quotient f:U_ii→K, the induced map on ordinary derived traces is split surjective. If fβ=0, it annihilates the image of the diagonal product comparison in every degree. A split quotient whose trace is nonzero in a degree where the comparison is onto is thus impossible. Each first-trace packet summand has nonzero trace in degree one, each second-trace packet summand in degree two, and both P and J in degree three. This rules out each of the displayed indecomposable targets.

## Old off-diagonal upper modules

There is one P=X_i⊗DX_j, at most one R_l=X_i⊗D S̄_l,j for each right leaf, m_l copies of each left leaf L_l=S̄_l,i⊗DX_j, one N=S_i⊗DX_j when increasing, and the J copies of S_i⊗DT_j. There are d=4 or 7 middle paths, respectively. Write β_K for the vector in ℚᵈ of scalar product coefficients into one copy K. The product into any R_l vanishes because Hom(S̄_l,X)=0. All other types can receive products through every middle. The external maps are the identities, the evident simple quotients, or the sink inclusion. The following table records all rows that can affect a split projection to K after composing products.

| Target K | Rows from other types with nonzero product after projection | Test on its own copies |
|---|---|---|
| P | none | its single β row is nonzero |
| R_l | none, and no other type has any map to R_l | its fixed η coordinate is nonzero |
| L_l | P | the m_l rows together with the P row have rank m_l+1 |
| N | P | the N row and the P row are independent |
| J | P and N when present | their rows and all the J rows are independent |

Here right leaves can map into P, some L_l, N or J, but their β rows vanish. From N or J to an old left leaf the map of left simples is zero. The map J→N would require X_j→T_j, which vanishes because the sink framing of X is surjective. For a map to R_l the P source would require S̄_l→X, every simple left source would require S_i→X_i or S̄_k,i→X_i, and other right leaves are orthogonal to S̄_l. These observations and the factorization of Hom prove the table. The rank conditions are nonempty open conditions on the free product rows. In fact m_l+1≤3 on an increasing edge and m_l+1≤5 on a decreasing edge. In the strict profile J_ij≤2 and J_ij≤3 respectively, within d minus the one or two contributing rows. Therefore no split quotient to an old off-diagonal indecomposable is inactive, even allowing all types in the domain of its projection.

## Upper modules meeting a satellite

The first leg of a decreasing satellite has three P_o⊗DY upper copies and no other upper type on that block. Their three extension classes are independent because their images under the fixed map P_o→X and evaluation on Y are the independent y₄,y₅,y₆. On an increasing first leg the forward upper is zero.

On the forward second leg the factors Y⊗D S̄_l and Y⊗D S_o are mutually Hom-orthogonal between distinct simples. On a full site the two copies of each of leaves 4 and 5 have independent extension classes in different Künneth bidegrees; leaf 6 has one nonzero class. The three source-simple extensions are independent, since their images along the source quotient give y₄,y₅,y₆. On a weak site each leaf occurs once with nonzero class, and the two source-simple extensions are independent for the same reason. No nonzero isotypic projection kills η. On the reverse block j→v the one or two old left leaf simples are mutually Hom-orthogonal and each has a nonzero allowed product. All other reverse or additional old/satellite and satellite/satellite upper blocks carry single unchanged exterior brick factors with nonzero allowed products. Thus every upper type meeting a satellite also passes the test.

Over a finite-dimensional algebra a nonzero direct summand contains an indecomposable summand isomorphic to one of the listed types. A split quotient that kills both operations gives such a split quotient after projecting onto that indecomposable. The blockwise arguments therefore rule out any nonzero inactive split upper on the common open set, including decomposable targets and arbitrary changes of multiplicity basis or maps between different types.

## Consequence for arrow sign gradings after arbitrary upper basis change

The ordinary framed-star signs are inner by primitive vertex signs, by the [ordinary framed-star argument](2026-11-19-173017-a-signed-euler-determinant-at-one-kronecker-component.md). The singleton label-six extension on every satellite forces equal auxiliary parity of the two Kronecker arrows. Different terminal simple types are Hom-orthogonal, so arbitrary upper basis changes preserve this argument. One can even allow a linear involution on the two-dimensional space of Kronecker arrows fixing the two idempotents. Compatibility with Y preserves the line of arrows acting by zero. The character of its sole self-extension is the quotient of the characters on this line and on the one-dimensional arrow-space quotient: choose an equivariant complementary line and compute the two-term hereditary Hom complex. The mixed singleton equates these characters, so the involution acts by a common scalar on the entire arrow space. Normalize all ordinary arrows to be even.

Allow any sign involution on the upper bimodule compatible with the operations. Its even and odd eigenspaces are bimodule summands since the base is now even. Each direct old lower is a single brick, with a shift b_ij in 𝔽₂. On an old off-diagonal choose an equivariant, split projection of the upper to its unique P copy, equipped with its eigenspace shift t_ij. This exists by decomposing both eigenspaces as ungraded modules and using uniqueness of Krull–Schmidt multiplicities. Its restriction to the displayed P is a nonzero scalar: a section and the identity of P cannot factor through the other indecomposables. Its only other potentially nonzero components are maps from right leaves.

No right leaf receives β. Nor can its η contribute to the left pure (2,0) Künneth component after projection to P, since the right leaf's corresponding factor there would be Hom(S̄_l,X)=0. The projection thus preserves the P product row and its pure left η component up to the same nonzero scalar. A nonzero old pure left self-extension in this coordinate is a generic allowed choice. Equivariance of η gives t_ij=b_ij. Generic nonzero scalar products through all old and satellite middles give b_ih+b_hj=b_ij and b_iv+b_vj=b_ij for the two types of middle. As in the [ordinary sign argument](2026-11-19-173017-a-signed-euler-determinant-at-one-kronecker-component.md) these equations make all lower shifts simultaneous site shifts. Remove them. Thus all lower letters are even and the ordinary base remains even. The odd eigenspace of the upper would then be an inactive split quotient. The preceding calculations exclude it. This rules out any new signed determinant from the tested arrow signs and arbitrary upper radical basis changes; the determinant remains −1 in the parity group ring. It does not determine finite total simple Tor.
