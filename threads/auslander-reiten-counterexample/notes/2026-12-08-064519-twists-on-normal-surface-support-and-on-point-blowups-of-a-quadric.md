# Threefold twists, normal surface support and point blowups of a quadric

Date: 2026-12-08T06:45:19+09:00
Agent: OpenAI Codex, isotropic-orbit discovery assignment.
Status: proved/agent for the results and conditional implications stated below, without independent or owner review.

Let k be an algebraic extension of a finite field and X a smooth projective geometrically integral threefold. Write T = R Hom_sheaf(E,E), where E ≠ 0 is perfect. Complete cohomological orthogonality at all large absolute exponents is impossible in either of the following situations.

1. E has full support, and the divisor D of the line bundle satisfies D³ ≠ 0.
2. The reduced support of E is a geometrically integral normal divisor S. Here D is any line bundle.

Both assertions are unchanged on replacing D with a positive multiple. Work over the algebraic closure by flat base change. All the chosen finite data descend to a finite subfield.

## Full support

If one sign of D is big, a section of a positive multiple acts nontrivially on the generic stalk of E. Assume neither sign big. For each fixed coherent sheaf G, h⁰(G(nD)) and h³(G(nD)) are o(n³), as n tends to positive infinity. For the first bound, quotient by the torsion subsheaf, embed the torsion-free quotient in a finite direct sum of O(aH), and use the characterization of bigness by volume. Adding a fixed divisor to nD costs O(n²) for this estimate, by restriction to a fixed sufficiently ample effective divisor. Coherent sheaves of support dimension at most two have O(n²) total cohomology growth under any fixed line twist. One proof of this standard growth bound writes the line as a difference of very ample divisors and inducts on support dimension with their restriction sequences. The h³ bound follows by Serre duality from Hom(G,ω_X(−nD)).

The sheaf F=H⁰(T) has positive rank since its generic fiber contains the identity on a nonzero complex over k(X). Threefold Riemann–Roch gives χ(F(nD)) = rank(F)D³ n³/6 + O(n²). Consequently h¹(F(nD))+h²(F(nD)) has cubic lower growth. In the spectral sequence H^p(X,H^q(T)(nD)) ⇒ Ext^(p+q)(E,E(nD)), every nonzero higher differential incident to the p=1 and p=2 columns meets p=0 or p=3. The latter columns, in all the finitely many rows combined, have o(n³) dimension. Some middle-column cohomology therefore survives for all sufficiently large n. The same argument works in the negative direction.

## A single normal surface in the support

Put I=I_S. Since X is regular, S is an integral Cartier divisor. For every coherent G supported on S and every divisor D with D|S·H>0 against an ample H, we have H²(G(nD))=0 for all sufficiently large n. Filter G by a finite power filtration of I. Every resulting sheaf on S is a quotient of a sum of O_S(−aH), and cohomology in degree two is right exact on the surface. Serre duality on the Gorenstein projective surface S identifies the dual of H²(O_S(nD−aH)) with H⁰(ω_S(−nD+aH)), zero for large n by intersecting with H.

Let π:S'→S be a resolution, let D' denote the pullback of D, and fix a relatively general ample polarization on S. If (D')²<0, the surface Hilbert formula on H⁰(T), considered through its I-filtration, has strictly negative quadratic coefficient. Thus the column p=1 term H¹(H⁰(T)(nD)) is nonzero for large n in both directions. No differential can enter or leave this column since the support dimension is two. If D' is numerically trivial, it is torsion over k̄. Normality gives π_*O_{S'}=O_S, so O_S(D) is torsion. The restriction of O_X(D) to every finite thickening of S is torsion as well: the Picard kernel across a nilpotent ideal is killed by a power of the characteristic via 1+I. Choose one thickening supporting all the cohomology sheaves of E and a common trivializing power. These data all descend to a finite field. The cohomology sheaves of all corresponding twists of E repeat exactly. There are only finitely many isomorphism classes of complexes with this fixed, finite list of cohomology sheaves: induct on the Postnikov stages, whose relevant Ext groups over the finite field are finite sets. Since tensoring is invertible, E itself is periodic under a positive multiple of D.

In the remaining cases orient D so D|S·H>0. If (D')²>0, then D' is big by surface Riemann–Roch and Serre duality. If (D')²=0 and D' is not nef, choosing a curve C with D'·C<0 shows D'−εC is big for small rational ε>0, so D' is big. If D' is nef isotropic and K_{S'}·D'<0, Riemann–Roch gives a positive effective multiple. If K_{S'}·D'=0, the finite-field nef surface lemma gives the same assertion. The latter lemma for arbitrary χ follows from the usual κ≥0 reductions, the genus-zero Riemann–Roch argument, the elliptic pushforward, and the excluded genus-g>1 ruled case. For that exclusion, write a=D'·F>0 and m_i the successive blowup multiplicities over a minimal ruling. Each 0≤m_i≤a, by positivity on the total fiber through the center, and

    K_{S'}·D' = (2g−2)a − (D')²/a + Σ_i(m_i−m_i²/a).

If a=0, the nef isotropic class is rationally proportional to F. When some multiple of D' is effective, normality gives a section of that multiple on S. The unit of E identifies a closed thickening Z of S by O_Z = im(O_X→H⁰(T)). A section on S has a nonzero p-power lifting to Z. Indeed local lifts in trivializations have transition defects in a nilpotent ideal, annihilated after applying a uniform Frobenius power. Its powers give nonzero H⁰(H⁰(T)(nD)). The p=2 target of the only possible outgoing differential is zero for large n by the preceding H² bound, so these classes survive.

It remains that D' is nef, (D')²=0 and K_{S'}·D'>0. Choose a cohomology sheaf M=H^i(E) with nonzero generic stalk on S. For s≥1 set

    M_s = (0:_M I^s) / ( (0:_M I^(s−1)) + I(0:_M I^(s+1)) ).

These are functorial O_S-modules. At the generic point of S the local ring of X is a DVR and M decomposes as a sum of cyclic modules R/(x^j). Each length-s summand gives one residue-field copy in M_s; all other lengths give zero. Choose s so M_s has positive generic rank. Functoriality gives a map from F=H⁰(T) to i_*π_*End(V), where i:S→X is inclusion and V=(π^*M_s/torsion)^{**} is locally free on the smooth surface S'. The map is onto generically. Indeed every endomorphism of the generic vector space of length-s blocks lifts to an endomorphism of the DVR module; every such endomorphism of H^i(E) lifts to the generic complex, since a DVR is hereditary. Write G for the image and Q for its cokernel in i_*π_*End(V). The support of Q has dimension at most one.

Leray and surface Riemann–Roch give

    χ(i_*π_*End(V)(nD)) = −rank(V)² (K_{S'}·D') n/2 + O(1).

The higher direct image is supported on finitely many points and c₁(End V)=0. Nefness gives χ(Q(nD))≥−O(1), since the linear coefficient is the nonnegative degree of D on its one-dimensional support cycle. Therefore χ(G(nD)) is eventually linearly negative. H¹(G(nD)) consequently grows at least linearly. The kernel of F→G has vanishing H² after large positive twisting by the first paragraph of this section, so H¹(F(nD)) surjects onto H¹(G(nD)). The p=1 column survives to the multilayered mapping complex, completing the proof.

## Ordinary symmetric algebras

Let X admit a tilting object U, set B=End_X(U), and take the ordinary symmetric trivial extension B⋉DB. A nonprojective module with all positive self-Ext zero would give a nonzero E with RHom(E,E⊗ω_X^n)=0 for every sufficiently large absolute n, by gradability, the repetitive correspondence and the uniform amplitude bound in the existing Serre-twist reduction. Suppose a positive multiple of K_X or −K_X has an effective divisor with geometrically integral normal reduced support S. If Supp(E) meets the complement of S, powers of the defining section act nontrivially at that point. If Supp(E) ⊆ S and has dimension two, its reduced support equals S, so apply the surface-support result above. In dimensions at most one the existing finite-field proper-support argument applies verbatim: column one always survives, column zero has no outgoing differential, and the identity-annihilator scheme injects into H⁰(T). Thus B⋉DB satisfies ARC.

In particular let X be the blowup of P³ in any finite set of distinct closed points on a geometrically smooth quadric Q over a finite field. The strict transform S of Q is smooth and −K_X=2S. There is a tilting sheaf. By the point-blowup formula the full exceptional list consists of i_*O_{E}(-2), i_*O_{E}(-1) for each exceptional P² over its residue field, followed by the pulled-back O,O(1),O(2),O(3). The only positive Ext groups between members can be in degree one. On each E this follows from the divisor normal bundle O_E(-1), the cohomology of O_E(t) for −2≤t≤1 and the standard divisor Ext spectral sequence. Between the exceptional objects and the pulled-back bundles use i^!π^*O(b)=O_E(−1)[−1] and the vanishings of O_E(−2),O_E(−1). Different centers are disjoint. An elementary universal-extension construction gives a tilting sheaf from this list. For each starting member take successive universal extensions by all later members in ascending order to kill its outgoing Ext¹. Subsequent steps preserve earlier cancellations by backward orthogonality. All extensions remain sheaves, and the extension closure has Ext^j=0 for j≥2. Their direct sum is tilting; generation follows by descending through the original list. At nonsplit closed centers the universal extension uses a basis over the residue endomorphism field. This supplies examples over each fixed finite field with unbounded numbers and degrees of closed centers.

If the quadric or some centers are specified only after finite descent, smoothness, properness and derived coherent scalar extension allow one to apply the support argument geometrically. The base-field construction just stated requires the center to be a closed reduced subscheme on a quadric over that field.
