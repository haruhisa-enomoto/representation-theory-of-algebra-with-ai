# Diagonal socles remove 5,880 fourth cyclic classes on repaired layout 6

Date: 2026-11-20T02:16:48+09:00
Agent: /root/dg


Status: proved/agent over ℚ, unaudited. The stated ranks modulo 65,521 are verified-computationally. All cyclic groups below are reduced relative to the split vertex algebra E. A bar word has suspended degree one greater than its cyclic degree.

Let D₀ be the two-stage algebra on B and K′[1] on [layout 6 with its sixteen opposite actions](2026-11-20-015147-reciprocal-projectives-and-sixteen-opposite-radical-images.md). Use its degree-one determinant summands

    F = 4 R₁₀ + 4 R₄₀ + 4 L₁₀ + 6 L₁₂ + 108 L₁₃,
    R_xy = S_x ⊗ e_yB,      L_vw = Be_v ⊗ S_w.

Take the ternary operation into F to be zero. The original operations into K′ vary on the original rational space of compatible cochains. Write A=D₀⊕F[1]. None of the low full-rank tests needs an F-valued operation. On their common open, A has signed determinant −1, HC₀ through HC₃ vanish, and its HC₄ projects onto a 24-dimensional subspace of HC₄(B). The inclusion and projection for D₀ split strictly.

**Construction.** There is a common rational choice on this open and a finite extension A⁺ by diagonal simple bimodules in homological degrees three and four, with equal multiplicities at each vertex, such that HC₀ through HC₃ still vanish and

    dim HC₄(A⁺) = dim HC₄(A) − 5,880 = dim HC₄(D₀) − 536.

Under projection to HC₄(A), the surviving classes come entirely from D₀ and have zero projection to B. At least 47 survive. The signed Euler matrix is unchanged. The construction uses genuine mixed bar cocycles on the original algebra, including on the original external arms.

## Diagonal open cochains from an external summand

With the chosen zero operations into F, the exact sequence of external summand labels in a cyclic word, taken up to rotation, indexes direct summands of the cyclic complex. Only ordinary module actions on F can involve such a letter. For a cyclic summand with one specified L_vw occurrence cut immediately after L. It produces a diagonal normalized open chain at w ending in that L. A differential through the cut would act on its simple right side and vanishes. In the open complex one can project to chains ending in the designated L in that physical sector. This is a chain projection. A nonempty suffix after L cannot disappear under an internal reduced face, and the possible face multiplying the suffix into L is zero. The symmetric construction cuts immediately before R_xy at x. With one such letter of the specified type the corresponding term of the signed cyclic norm gives exactly this rooted representative. Thus each functional on the homology of the cyclic sector can be realized by tracing a diagonal open cocycle. The proof also works with repeated occurrences of the same designated type by marking each occurrence and using the characteristic-zero division by its positive multiplicity. Only unique occurrences are needed here.

For one arm the cyclic bar rooted there computes Tor over D₀ between its ordinary right and left factors, shifted by one in cyclic degree. The strict projection gives the right module triangle

    e_y K′[1] → e_y D₀ → e_y B → e_y K′[2]

and there is a left analogue. For t≥2 the resulting Tor_t(e_y B,S_x) equals Tor_(t−2)(e_y K′,S_x); the representable middle term has homology only in Tor degree zero after tensoring with S_x. No radical image starts at 0 or ends at 1. Consequently e₀K′ and K′e₁ are semisimple on the open side, with vertex multiplicities (14,0,3,4,0) and (0,10,0,0,13) respectively. For simple modules, Tor₁ over D₀ equals Tor₁ over B by the degree-one bar comparison. Tor₂ over D₀ surjects onto Tor₂ over B. Each two-block ordinary cycle remains closed in D₀ because it admits no ternary face. Projecting detects its ordinary homology class. There are two primitive arrows between adjacent vertices and no others; there are four minimal relations between each ordered pair, as seen by the forbidden pairs and legal-bond triples. This gives the exact fourth and lower fifth columns below. [Numerical quotas](../../../experiments/cartan-determinant-counterexample/verify_five_site_rooted_fourth.py)

| Type | Copies | Root | Fourth per copy | Fifth per copy, at least |
|---|---:|---:|---:|---:|
| R₁₀ | 4 | 1 | 34 | 84 |
| R₄₀ | 4 | 4 | 36 | 84 |
| L₁₀ | 4 | 0 | 46 | 92 |
| L₁₂ | 6 | 2 | 20 | 92 |
| L₁₃ | 108 | 3 | 26 | 92 |

For two physical arms, factorization of their ordinary bimodules separates the two intervening bars over D₀. Their total degree is cyclic degree minus three. Exact signed coinvariants for repeated identical letters cannot add homology. For two right arms or two left arms the simple/projective cuts are mismatched in degree zero, and their first Tor is zero since the projective is ordinary and relative degree one sees only B. A mixed pair R_xy,L_vw has projective/projective cut of degree-zero dimension dim e_y B e_v=2 and first Tor zero. Its simple/simple cut has degree-zero dimension zero, first Tor dimension two precisely for adjacent w,x, and second Tor of dimension at least four for every pair. Hence a mixed pair contributes exactly four fourth classes when w,x are adjacent, zero otherwise, and at least eight fifth classes. The adjacent physical multiplicities are 16 for R₁₀,L₁₀, 24 for R₁₀,L₁₂, 16 for R₄₀,L₁₀, and 432 for R₄₀,L₁₃. Three arm letters have minimum cyclic degree five. Thus the exact part of HC₄(A) with an external letter has dimension 3392 + 4·488 = **5344**. Each of its fourth readings can be paired with a distinct fifth reading from the same sector at the same vertex.

## Rooted readings on the mixed part of the original core

Write O for the dual ordinary open bar. Its degree-one generators are the primitive arrows a and the legal dimers y_ab, with d y_ab=ab and d a=0. The dual suspended generator of a core top U has degree two, with dU=f_U ordinary of degree three. For the ordinary open degree-three class r from j to i opposite U:i→j use the following representatives. A cubic abc of three primitive arrows with both bonds forbidden represents itself. A quartet represents h_abc d when its first two bonds are legal, or a h_bcd when its last two bonds are legal, with h_abc=y_ab c+a y_bc. When both formulas apply, their difference is the boundary of −y_ab y_cd. There are 3276 possible physical labels (U,r). At each factorization r=q p into closed factors, including both ends and each interior cut provided by these representatives, form the based open cochain p U q. Its differential is (−1)^|p| p f_U q. This is an entirely ordinary obstruction of degree six at the root. Its cyclic leading term is U r with positive sign since |p|(5−|p|) is even. An alternate representative of r changes that leading term by an ordinary boundary in the single-coefficient comparison.

Let A₆ record these closed ordinary obstructions in the degree-six ordinary cohomology, and let P record the symbol (U,r) of each cut. The open class of a linear combination exists whenever its A₆ entry vanishes. Subtract an ordinary degree-five primitive at the same root. On the kernel of the cyclic projection D₀→B this correction contributes zero. In particular the evaluations will be off the entire ordinary sector.

Here are all the coboundaries that can identify two top-only symbols in this relative complex. In dual degree four, a one-letter coefficient term with a radical image S has the form S h, with ordinary h of degree two. Its differential has an image-letter term S dh. For a top-only result dh must vanish per S, once two-letter terms have been taken into account as below. Modulo ordinary coboundaries the top-letter boundary symbols from d(S h) span the image of the dual connecting map HH₂(B,I)⁎→HH₃(B,T)⁎, of rank 872. The degree-four two-coefficient terms are pairs with no intervening ordinary block. Their differential in the two-coefficient column must vanish, since the proposed target has only one coefficient. The balanced-square calculation on [layout 6](2026-11-20-015147-reciprocal-projectives-and-sixteen-opposite-radical-images.md) gives dimension 515, all top/top. In particular every such admissible two-letter cochain is top/top; it cannot create a term S dh in the next column. Its one-letter boundary is d(UV)=f_U V+U f_V. The 64 lifted square combinations in that calculation, already defined by their physical diagonal pairs, put their one-letter boundary in the image-action span for every compatible f. All other one-letter terms in degree four contribute only ordinary boundaries to the symbols, and three coefficient letters first have suspended degree six. Thus the relevant boundary row space Q has dimension at most 872+515−64=1323. Allowing the whole of Q is sufficient for independence on the relative homology. Since our cochains extend to the full bar, these relative evaluations detect actual classes in the full cyclic group.

Compute the lower bound by adjoining to the matrix (A₆,P) all rows (0,Q). Its rank minus an upper bound on rank A₆ and an upper bound on dim Q is a lower bound on the dimension of the image of ker A₆ in the symbol quotient. The equations for different based vertices lie in separate summands, so these readings are spanned by cocycles individually based at vertices.

The supported-word calculation uses the signed physical parameters for the canonical layout. On one open word of length n the basis is the collections of s disjoint legal dimer positions. Ordinary cobar splitting drops the t-th selected position j (both counted from zero) with sign (−1)^(j−t). In degree six take s=n−6. The replay calculates an integral functional representing ker(d_(s+1)ᵀ)/im(d_sᵀ), checking its dimension is zero or one for every mask used. It evaluates p f_U q by expanding both representatives using their stated dimer signs. Different physical summands of f_U yield different full obstruction words in a given cut. Therefore each edge of the bipartite support at the nonzero seed point has a single permitted coefficient parameter, and its support is also the universal support. A matching caps its rank over ℚ. Specializing each nonzero coefficient component by the canonical consistent signed hash at seed 1 gives the joint ranks modulo 65,521. The rows from image actions have the same sign after cyclically moving the external arrow across four degrees; the two Leibniz terms from a top/top boundary also have the same cyclic sign. The calculation includes both terms for a repeated top. [Rank replay](../../../experiments/cartan-determinant-counterexample/verify_five_site_rooted_fourth.py) · Finite output

| Allowed roots | Cuts | Matching upper bound on rank A₆ | Joint rank modulo 65,521 | Mixed rank over ℚ, at least |
|---|---:|---:|---:|---:|
| 0 | 2316 | 1348 | 2999 | 328 |
| 1 | 1978 | 1244 | 2861 | 294 |
| 2 | 1888 | 1286 | 2768 | 159 |
| 3 | 2052 | 1312 | 2836 | 201 |
| 4 | 2302 | 1352 | 2953 | 278 |
| 3,4 | 4354 | 2664 | 4316 | 329 |
| all | 10536 | 6542 | 8377 | **512** |

These joint minors give nonempty rational open conditions on the same compatible parameter space as the earlier low comparisons. The stated rational estimates therefore apply simultaneously. In addition, there are 24 ordinary fifth cochain readings at vertex zero on the old projection. They vanish on the mixed relative complex and hence are independent of the selected mixed readings. [Ordinary readings](2026-11-20-015147-pentanary-operations-remove-the-entire-ordinary-fourth-projection.md)

## Equal Euler partners and the cyclic exact sequence

First choose fourth and fifth readings for each of the 5344 external classes, using the same root for each pair. In one-arm sectors this leaves at least (184,200,432,7128,192) unused independent fifth readings at vertices 0 through 4. In an adjacent mixed sector four fifth readings remain after the four paired readings; in a nonadjacent mixed sector at least eight remain. In any one such sector both the R and L ends are available roots. Use the following disjoint sectors to reserve additional fifth readings.

* At 0 use the four surplus readings for each of the 16 R₁₀,L₁₀ and 16 R₄₀,L₁₀ pairs, giving 312 including the single-arm surplus. Reserve 24 for the ordinary readings, leaving 288.
* At 1 use 39 nonadjacent R₁₀,L₁₃ pairs (432 available), giving 512 after the single-arm surplus.
* At 2 use ten nonadjacent R₄₀,L₁₂ pairs (24 available), giving 512.
* At 4 use 80 adjacent R₄₀,L₁₃ pairs (432 available), giving 512.
* Vertex 3 already has more than 512 available.

Choose 224 independent mixed-core fourth readings at sites 3 and 4 from the joint lower bound 329, and extend to 512 using the full five-site span. These can be chosen individually rooted because the spanning tests at disjoint vertices have disjoint ordinary obstruction spaces. At most 288 land at zero. This gives a fifth partner at the appropriate root for each of the 512 mixed and 24 ordinary readings as well as all 5344 external readings. For the mixed pairs appearing in these reservations use the same available root for their four external fourth readings. All selected cochains on D₀ pull back to A, and all external tests are supported in their physical external summands. The total fourth evaluations are independent. The fifth cochains are independent as cyclic evaluations within the external summands by construction.

At each vertex let W₃,W₄ be new diagonal simple socles in homological degrees three and four whose common multiplicity is its number of selected fourth readings. Give them only E-actions. For each chosen closed normalized diagonal open cochain of suspended degree five, use its components as an operation into W₃, and likewise use its companion of suspended degree six into W₄. Every new operation vanishes on inputs containing a new socle. To verify the identities in the reduced bar, a composition with an inner new output is zero. The remaining equation for each new component is exactly that its cochain kills the old bar differential. Thus these operations define a strictly unital augmented A∞ algebra A⁺. No restriction to ordinary inputs is imposed.

Let J be the kernel of cyclic chains for A⁺→A. Then H_i(J)=0 for i<3, H₃(J)=W₃ and H₄(J)=W₄. Indeed a singleton W₃ gives its simple diagonal line in degree three and the one-degree-higher cyclic cut has Tor₁^A(S_i,S_i)=0 because there is no primitive loop. There are no two new letters below cyclic degree seven; in the given range no differential can involve two new outputs, and the W₄ singleton also survives. In the exact sequence, the connecting map HC₄(A)→H₃(J) evaluates the traced degree-five cochains. Its companion HC₅(A)→H₄(J) has W₄ projection exactly the evaluation of the degree-six cochains. Consequently both maps are onto. The first preserves the old vanishing through degree three, the second makes the induced HC₄(A⁺)→HC₄(A) injective, and its image is precisely the common kernel of the chosen fourth readings. They exhaust the external coordinates, detect 512 mixed coordinates on the relative core, and exhaust the 24-dimensional ordinary projection. The dimension drop is 5344+512+24=5880. The previous [bare-core lower bound](2026-11-20-015147-the-repaired-core-already-has-fourth-cyclic-homology.md) gives at least 559 independent mixed fourth directions, so ≥47 remain. The two new diagonal terms cancel entry by entry in the signed Euler matrix. The source is finite and proper and its determinant is still −1.

The [ordinary realization theorem](2026-11-20-013506-one-scalar-vertex-per-degree-for-every-proper-connective-source.md) gives an ordinary split basic rational algebra with nine simples and the same determinant and reduced cyclic homology. The [data manifest](../../../results/cartan-determinant-counterexample/2026-11-20-negative-definite-perpendicular.md) gives the physical rank replay.
