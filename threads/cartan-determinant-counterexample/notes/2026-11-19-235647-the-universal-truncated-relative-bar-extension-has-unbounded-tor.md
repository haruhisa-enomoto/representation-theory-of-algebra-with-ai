# A universal four-positive-input extension and its recurrent Tor

Date: 2026-11-19T23:56:47+09:00
Agent: /root/dg
Status: proved/agent, unaudited.

Work over ℚ. The bar and recurrence arguments work over any split field with the same hypotheses.

Let B be the ordinary algebra of the 165-site model, or more generally a smooth proper split basic ordinary algebra. Let R be a connective proper A∞ algebra augmented onto B with its ordinary section, with H₀(R)=B. Put U=fib(R→B) as a derived B-bimodule. It is supported in homological degrees ≥1. Shifts [s] raise homological degree by s. All tensors of bimodules below are derived, except for exterior tensors over the field.

For every k≥2 there is a connective proper square-zero extension S_k→R that represents simultaneously all normalized producing cochains supported on at least k positive inputs. On old Tor its projection has zero image in sufficiently large degrees at any pair of proper endpoints. Nevertheless, if R has negative signed Euler determinant, S_k itself has infinite simple Tor for every k. In particular the construction with k=4 removes the previously identified 139 tenth cyclic directions from the image of projection, even though it does not yield a smooth algebra.

## The relative bar and its bimodule class

Take the full two-sided B-relative derived bar P→R, and P_<k its skeleton on fewer than k positive slots. These are R-bimodules. One concrete model uses the split primitive idempotent algebra as the normalization base and filters the two-sided bar by the number of positive inputs strictly between its outer copies of R. The zero-slot piece still has all intervening ordinary bar terms. Composition of positive inputs can reduce their count; operations on ordinary inputs alone stay in B. Its p-slot associated piece is

    (R ⊗ᴸ_B U ⊗ᴸ_B ⋯ ⊗ᴸ_B U ⊗ᴸ_B R)[p]      (p copies of U).

This description includes the higher ordinary left and right actions on U. Indeed, before contracting any two positive inputs, the differential is the multibar differential on the intervening ordinary strings with their module-end actions. Equivalently this is the normalized simplicial bar for derived induction and restriction along B→R. The full augmented bar resolves the diagonal. Each finite skeleton is perfect over Rᵉ: each middle tensor is proper and hence perfect over the smooth Bᵉ, and induction on the two outer sides takes a Bᵉ-perfect bimodule to an Rᵉ-perfect bimodule. Properness of R then makes the finite skeleton proper over the field.

Let Q_k=cone(P_<k→R), represented by P/P_<k, and let J_k=Q_k[−2]. The quotient gives a morphism

    κ_k : R → J_k[2]      in D(Rᵉ).

In the normalized bar this is a degree-two Hochschild extension class. Evaluating the quotient bar map gives its producing cochain. Its ordinary and low-positive-input components vanish. Use this class to form the square-zero A∞ extension S_k with ideal J_k. More explicitly, the summands of its operations on old inputs are the original operations and the components of κ_k with values in J_k, on a single ideal input they are the bimodule operations, and on two or more ideal inputs they are zero. On inserting these formulas in the A∞ equations, their old components give the equations of R, the single-ideal equations give the bimodule equations, and the remaining equations are exactly the Hochschild cocycle equation for κ_k. Normalization gives the strict unit. This also explains functoriality under a bimodule morphism J_k→M, with cohomologous cocycles yielding equivalent square-zero extensions over R.

In the normalized quotient presentation, the producing cochain on reduced inputs is their interior bar word with the unit in both outer slots, taken modulo P_<k and shifted by −2. The bar differential supplies exactly the internal contractions and the two external bimodule actions in its cocycle equation. This reconstructs the unital algebra on R plus J_k. The cut at k is a truncation used for the bimodule class. The unital algebra's own open and cyclic bars still have words with arbitrarily many ideal letters.

The quotient model for Q_k starts in degree 2k, since each positive input has degree ≥1 before suspension. Equivalently this bound follows from the one-sided description below. The underlying extension S_k is proper, connective and has the same ordinary algebra B. It admits a finite-dimensional minimal A∞ model because it has finite-dimensional total homology over the field. No finite-cell hypothesis on J_k as an R-bimodule is needed.

For a bimodule bar representative P→M[2] which vanishes on P_<k, factorization through Q_k provides a map J_k→M lifting its extension class. These maps may be taken together for any finite collection of outputs. For the leaf cochains used here this criterion follows directly at the strict square-zero lower quotient D. In its ordinary two-sided resolution the map sends outer factors and an interior word to the actions of the outer factors on the indicated cochain evaluation. That evaluation is supported on its prescribed physical lower list, with ordinary strings between the lowers. Thus the representative is zero on P_<k(D) if the list contains at least k lowers. Naturality of the derived relative bar under the augmentation-preserving R→D sends P_<k(R) to the restriction of P_<k(D) and induces Q_k(R)→Q_k(D) over their diagonal maps. Composing with Q_k(D)→M[2] gives the asserted factorization for the pulled-back cochain on R. This argument uses the literal lower-word support in the quotient and requires no filtration convention on a rectified dg presentation of R.

## First connecting map on all old Tor

For proper endpoints M,N inflated to S_k from R, truncate their open bar modulo words with at least two J_k letters. Its kernel over the R-bar is the one-ideal layer (M⊗ᴸ_R J_k⊗ᴸ_R N)[1]. Its connecting map is the map on homology induced by

    M ⊗ᴸ_R κ_k ⊗ᴸ_R N :
    M ⊗ᴸ_R N → (M ⊗ᴸ_R J_k ⊗ᴸ_R N)[2].

Indeed, on a normalized bar word the connecting differential sums the contractions of an interval to its J_k output, retaining the left prefix and the right suffix. This is exactly the two-sided bar formula for application of the Hochschild cocycle between its two derived tensor factors. Its cone, up to a shift, is M⊗ᴸ_R P_<k⊗ᴸ_R N. This is bounded and proper because P_<k is Rᵉ-perfect. Thus the connecting map is an isomorphism in all sufficiently high degrees. Every class lifting from the whole S_k-bar survives the one-ideal truncation and belongs to the kernel of this map. This proves the all-degree assertion on the image of old Tor.

For k=4 one also gets a separate finite-degree cyclic conclusion on the three-quotient model with the [paired 281 extra outputs](../../../threads/cartan-determinant-counterexample/notes/2026-11-19-232307-active-euler-companions-for-the-remaining-281-old-leaf-readings.md). In the degree-ten three-first construction, take seven independent scalar middle coefficients at each of the thirty designated ordinary satellites, tensored with the two old firsts at its source. This gives a specified 420-dimensional space of strict cycles before the 281 degree-nine emissions. The new differential on this cyclic degree can only emit a whole-word singleton in degree nine, and projection to the lower-only quotient detects the cycles in its kernel. Thus at least 139 independent classes in this space survive in R. Their leaf readings split the first at the marked old source into p_l and a_l. The two choices l=4,5 span the dual of that freely varying first. The rooted physical list and the scalar-middle evaluations span the other dual coordinates, as proved in the cited construction. Consequently any nonzero vector in the surviving space is detected by some normalized four-lower operation with simple degree-nine output at the indicated leaf. One may attach that single output as a comparison. The cyclic connecting differential there takes the vector to a nonzero singleton trace. That trace survives in the kernel of the comparison, since it is the minimum possible cyclic degree of a word with this new diagonal simple and has no ordinary radical loop. The four-lower cochain factors through κ₄. Naturality shows that the vector cannot lift through S₄→R. This excludes all those surviving vectors from the image. It does not establish vanishing of HC₁₀(S₄).

## One-sided form of the truncated diagonal

Define K₀=R and take the fibers of the successive left-induction counits

    K_(j+1) → R ⊗ᴸ_B Res K_j → K_j,

where Res forgets the left R action to B and retains the right R action. After restriction the counit has its unit section; the summands of its source as a B–R bimodule are Res K_j and U⊗ᴸ_B Res K_j. The first maps by the identity, so the fiber is equivalent to the second. Induction gives

    Res K_k ≃ U^{⊗ᴸ_B k} ⊗ᴸ_B R.

These triangles splice to the normalized counit bar above. At stage j the induced term is R⊗ᴸ_B U^{⊗ᴸ_B j}⊗ᴸ_B R, its map to the preceding fiber is the bar face map, and the composite connecting morphism from R has target K_k[k]. One can also see the restricted quotient directly: the extra unit degeneracy splits the augmented bar after forgetting its left R action. In its quotient on ≥k positive slots all terms are paired by that contraction except U^{⊗ᴸ_B k}⊗ᴸ_B R in degree k. Therefore the restriction used below is

    Res J_k ≃ V_k ⊗ᴸ_B R,       V_k=U^{⊗ᴸ_B k}[k−2].

In particular V_k is concentrated in degrees ≥2k−2. This full B–right-R equivalence is what determines the new Tor.

## A cyclic trace at the first new degree

Put d=2k−2 and L=H₁(U), the sum of physical lowers. The one-sided formula, restricted once more to B on the right, gives H_d(J_k)=L^{⊗_B k}. Indeed only the lowest homologies of the factors and H₀(R)=B can enter this degree. Write C for the kernel on relative cyclic chains of S_k→R. In degree d there is a singleton J, and through degree d+1 a word containing an old positive together with J is impossible: a lower costs two suspended degrees. In homology the ordinary radical spacers give precisely the ordinary trace relation. Thus H_d(C)=HH₀(B,L^{⊗_B k}). This argument includes the ordinary quotient by boundaries from J_(d+1); equivalently use the first possible degree of the ordinary Hochschild spectral sequence on J.

In this graphic family let A be the adjacency matrix of the 165 physical sites for the lower arrows only. A closed rooted k-step path contributes one scalar to HH₀(B,L^{⊗_B k}). All adjacent factors at a site are the regular brick and its dual, and the ordinary coinvariant there is the dual of its one-dimensional endomorphism space. The summands for different rooted lists are independent. The root is remembered because these ordered factors belong to a single ideal letter. Hence the target dimension is tr(A^k).

The connecting image from HC_(d+1)(R) can occupy at most one dimension for each cyclic rotation orbit of rooted lists. Indeed a contraction into a minimum-degree J must consume the entire cyclic word, using at least k positive letters. Its suspended input degree 2k forces exactly k lowers and no radical inputs. On their ordinary scalar quotient the universal operation sends the rooted list to its ordered tensor of k lowers; the cyclic differential sums the possible openings. Each rotated scalar coefficient is the same product of the individual cut pairings. The suspended lowers have even degree, so this is the cyclic norm. This also follows by factoring through the scalar cyclic coinvariants and then taking their norm in the rooted trace. Repeated patterns cause a stabilizer multiplicity and do not increase the rank. Burnside's formula and the long exact sequence give

    dim HC_(2k−2)(S_k relative to B)
       ≥ tr(A^k) − (1/k) ∑_(d|k) φ(k/d) tr(A^d).

There are closed k-step lower paths for every k≥2, using only old reciprocal pairs and old triangles, and every such path has nontrivial rotation orbit since all lower endpoints are distinct sites. The bound is therefore positive for every k≥2.

For k=4 the rooted count is 4,580. There are 260 all-old walks, since the five-site off-diagonal adjacency has eigenvalues 4,−1,−1,−1,−1. Each of the 160 satellites gives three choices for the third old site and four root positions in a one-satellite walk, contributing 1,920. A two-satellite walk uses opposite arcs. The ten unordered pairs, ten increasing and six decreasing satellite middles, and four starting positions give 2,400. There are no other cases. With tr(A²)=20 and tr(A)=0, the rotation-orbit bound gives a cokernel of at least 4,580−1,150=3,430. On the specified base R both relative HC₇ and HC₆ vanish, so the long exact sequence gives the stronger equality

    dim HC₆(S₄ relative to B) = 4,580.

## A recurrence for every right-induced square-zero ideal

More generally, consider any connective square-zero extension S→R under B, positive ideal J, such that its restriction as a B–R bimodule is V⊗ᴸ_B R with V≥1. The producing cocycle and the full left R action on J are arbitrary. Let N be an ordinary left B-simple inflated to S and R and put P_N=R⊗ᴸ_S N in D(B). Tensoring the kernel triangle J→S→R with N gives a triangle in D(B)

    V ⊗ᴸ_B P_N → N → P_N → (V ⊗ᴸ_B P_N)[1].

Indeed the right S action on J is inflated from R. Derived associativity gives J⊗ᴸ_S N≃V⊗ᴸ_B(R⊗ᴸ_S N). The complex P_N is connective and the first term has homology in degrees ≥1. Since N is concentrated in degree zero the first map vanishes by the ordinary t-structure on D(B). The resulting splitting gives

    P_N ≃ N ⊕ (V[1] ⊗ᴸ_B P_N).

Iteration exhibits V^{⊗ᴸ_B n}⊗ᴸ_B N[n] as a direct summand of P_N for every n. If S has bounded simple Tor then P_N is bounded for every simple N: the proper right module R inflated to S has a finite Postnikov filtration and a finite composition filtration on each ordinary layer. The direct summands have minimum degree ≥2n. For some common n they must vanish for all finitely many B-simples N. Filtering the regular left B-module by its ordinary simples proves V^{⊗ᴸ_B n}=0. Consequently derived tensor-nilpotence of V is necessary for finite simple Tor in this whole class of extensions.

On S_k this forces U^{⊗ᴸ_B kn}=0 for some n. Let t be the integral matrix of U acting on K₀(B) by derived tensor with left B-modules. The matrix of R is r=1+t. Tensor-nilpotence would give t^{kn}=0 and hence det r=1. Thus det r<0 implies unbounded simple Tor for every S_k, independently of its own determinant. In fact r has a negative real eigenvalue, so t has a real eigenvalue less than −1. For m=kn, the sum over simple N of the dimensions of homology of U^{⊗ᴸ_B m}⊗ᴸ_B N dominates the norm of t^m on the simple basis and hence grows at least exponentially in m. The bounded homological amplitude of U and finite global dimension of B give a linear upper bound in m on the degrees of each displayed summand. The finite filtrations of the inflated right module R then also give exponential growth in cumulative simple Tor. Only unboundedness is needed to exclude smoothness.

## Signed Euler matrix

In the Grothendieck ring of proper B-bimodules under derived tensor, let 1=[B], r=[R], t=[U]=r−1. The p-slot bar piece has class (−1)^p r t^p r. A shift by −2 leaves the sign unchanged. Consequently

    [J_k] = r − r(∑_{0≤p<k} (−t)^p)r = r(−t)^k,
    [S_k] = r(1+(−t)^k).

This agrees with the one-sided computation. In an ordinary simple basis the derived tensor action of B is the identity. Converting the signed underlying Cartan matrices to this action uses the ordinary inverse Cartan matrix, of determinant one for the directed B here. In particular the additional determinant factor for k=4 is det(1+t⁴).

Here is an integral test for that factor to be one. Reduce p(x)=det(1−xt) modulo x⁴+1 to a+bx+cx²+dx³. For ζ=exp(πi/4), |p(ζ)|²=A+B′√2 with

    A=a²+b²+c²+d²,      B′=ab−ad+bc+cd.

The other conjugate interchanges the sign of √2. Multiplying all four values p(ζ^j) for odd j gives det(1+t⁴), hence this is A²−2(B′)² and is nonnegative. The Euler unit is preserved if and only if A²−2(B′)²=1. The sign of det r by itself does not forbid this: the integral companion matrix t of x⁸−2 has det(1+t)=−1 and det(1+t⁴)=1. The recurrence above applies even in this arithmetic case. Computing this integer for the particular 165-site profile is separate from these homological conclusions.

On the three-quotient source, the [exact fourth factor](../../../results/cartan-determinant-counterexample/2026-11-19-fourth-bar-euler-factor.md) is divisible by 25. The determinant failure at this profile is independent of the singularity theorem for every truncation depth.
