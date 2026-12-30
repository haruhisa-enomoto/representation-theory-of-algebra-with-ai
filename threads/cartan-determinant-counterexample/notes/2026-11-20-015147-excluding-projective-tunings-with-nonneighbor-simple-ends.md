# All multiplicities in the seven nonreciprocal projective slots

Date: 2026-11-20T01:51:47+09:00
Agent: /root/endomorphism (arm dimensions and determinant census), /root/transport (all allocations and fourth cyclic obstruction), /root (split-copy reduction)
Status: proved/agent over ℚ, unaudited. The finite incidence census was verified computationally.

Let B be the two-color pentagon algebra over ℚ. Number its five sites modulo 5. Its Cartan matrix is C=3I+2J, where all entries of J are 1. Use the repaired layout-6 coefficient with sixteen opposite action images. Its matrix K in source-by-target order is

    14   0   3   4   0
    38  10  37  12   8
    16   0   8  34   9
    17   0  11  12  37
    45  13   2  14  16.

Allow all compatible ternary cochains on the degree-one square-zero coefficient. Add 24 simple diagonal outputs in homological degree three with arbitrary multiplicities q=(q₀,…,q₄) summing to 24 and fifth operations pulled back from B. The arms introduced below have the indicated ordinary actions, zero other products and zero higher operations with an arm input.

Write R_xy=S_x⊗e_yB and L_vw=Be_v⊗S_w. The arm positions with the two specified socle omissions and zero reverse core component are

    (a,b,c; d,e,f,g) = (R₁₀,R₁₂,R₄₀; L₄₀,L₁₀,L₁₂,L₁₃).

Impose the following support condition in addition to membership in these seven slots. For every occupied pair R_xy and L_vw, the simple sites x and w are distinct and nonadjacent. Equivalently, Tor₀ and Tor₁ of B at this simple-to-simple cut both vanish. The signed matrix is C−K−diag(q)−XC−CY, where X and Y put the right and left multiplicities at their respective ordered pairs.

**Claim.** For all choices of q and all arm multiplicities in this support family, signed determinant −1 implies that the source is nonsmooth and that its ordinary scalar realization has infinite global dimension. The fourth-degree witnesses involve the arms and thirteen tops of the core. The allocation q need satisfy only the indicated sum.

## Reducing arbitrary multiplicities

Fix the other slots and write T for a single arm type. The ternary classes on its m copies define a linear map (kᵐ)*→HH³(B,T). After a basis change in the multiplicity space, all but r components vanish in cohomology, where r is the rank of this map. A normalized ordinary two-cochain change removes each zero component on the cochain level. The coordinate change takes values in the degree-one square-zero arm, so it preserves every other component. In particular the fifth operations on ordinary inputs still factor through B. The m−r remaining copies form a split square-zero summand whose actions factor through B.

Here is why such copies can be removed when testing a smooth negative unit. Write A for the source retaining the r possibly active copies and all other slots, and D_h for the source also retaining h passive copies of T. For h>0 the normalized bar computing the Tor of any two old simples splits by the number t of passive factors and by their ordered copy labels. A differential can act on the intervening A factors or apply a module action at a passive factor. It preserves the entire label list. Products of passive factors vanish and there is no operation with passive output and only A inputs. Every block with t passive factors consequently has the same complex for all h, with multiplicity hᵗ. The t=0 block is the bar over A. A degree bound on all simple Tor groups for any h>0 is a bound at every h≥0. All these connective, proper split sources have finite-dimensional bar chains in each degree.

For completeness, bounded simple Tor implies that the signed Cartan matrix is unimodular. A minimal semifree right-module resolution of each vertex simple has generator spaces dual to its Ext against the simples, or equivalently counted by Tor against the left simples. One constructs it by successive projective covers modulo the simple quotient. The differential of a minimal resolution vanishes after tensoring with the simples. Thus bounded, degreewise finite simple Tor makes every right simple perfect. Its finite resolution expresses its class as an integral linear combination of the vertex projectives. Taking the five signed Peirce dimensions gives an integral inverse for the Cartan matrix. The same argument on the left gives perfect left simples. Since the source is connective with finite-dimensional bounded homology, the diagonal as a module over the enveloping algebra has a finite Postnikov filtration, and its ordinary homology modules have finite filtrations by the external vertex simples. Those external simples are perfect on the enveloping algebra. This also gives smoothness from bounded left and right simple Tor. Conversely a smooth proper source has perfect vertex simples and bounded simple Tor.

Suppose now that some D_h with h>0 is smooth and has signed determinant −1. The preceding argument gives a determinant in {−1,+1} for *every* h≥0. Altering h changes its matrix by h times the signed matrix of one copy. Here that matrix has rank one, so the determinant is affine in h. For a split summand of arbitrary finite rank the same conclusion follows because the determinant is a polynomial in h taking only the two values ±1 on the nonnegative integers. It is therefore constant, equal to −1. In particular D₀ is smooth with the same signed determinant. Apply this reduction to every type whose multiplicity exceeds dim HH³(B,T). This proves that a smooth negative unit anywhere in the unbounded family would give a smooth negative unit in the independent-cochain box. The reduction itself does not use the conditions on reciprocal fibers or opposite simple sites.

## The finite incidence census

The seven upper bounds on HH³ in the displayed order are

    (118,126,126;118,126,118,178).

They are the bounds for arbitrary compatible third classes. The smaller mismatched-socle bounds would restrict the allowed cochains. The established projective-arm support calculation counts the first-arrow parameters, the free legal-dimer parameters and the two families of gauge changes, with the following totals. Subtract the last two columns from the sum of the first two.

| Slot | First | Dimer | Top change | First-arrow changes |
|---|---:|---:|---:|---:|
| R₁₀ | 28 | 104 | 4 | 10 |
| R₁₂ | 32 | 104 | 4 | 6 |
| R₄₀ | 32 | 104 | 4 | 6 |
| L₄₀ | 28 | 104 | 4 | 10 |
| L₁₀ | 32 | 104 | 4 | 6 |
| L₁₂ | 28 | 104 | 4 | 10 |
| L₁₃ | 30 | 164 | 4 | 12 |

For a right coefficient R_xy let O be the ordinary cobar, with generators the physical arrows and the legal dimers y_ab, all in cohomological degree one, and d y_ab=ab. Write Z,Z_a,Z_ab for the degree-two coefficient generators corresponding to the projective path basis at y. Compatible third cochains can be put in the form

    dZ=0,       dZ_a=Za+t_a,       dZ_ab=Z_a b−Zy_ab+t_ab.

The top cohomology class must be killed by all four arrow suffixes leaving y. For any nonzero component on one physical word, appending the same-sign same-color successor of its last arrow gives a forbidden seam. This preserves the cohomology of that word, so the joint annihilator is zero. An ordinary degree-two adjustment of Z therefore sets dZ=0.

For each a, the class of t_a lies in the intersection of the kernels of right multiplication by every b for which ab is legal. The ordinary third cohomology has a word basis, with representatives either a three-singleton word with both bonds forbidden or a quartic with consecutive legal bonds. Appending a fixed arrow keeps distinct physical words distinct. Thus the number of free first-arrow components is precisely the number of individual basis words that vanish in all of these extensions. Given any such choice, choose a primitive satisfying d t_ab=−t_a b. The remaining choice for each legal ab is a free ordinary third class on its endpoint. These word tests are those in the repository's canonical ordinary comparison.

Two further generator changes act on the parameters. First, adding s∈H²(O)(x,y) to Z changes the first-arrow family by ±s a. This map on s is injective by the same forbidden-seam argument. Second, for each a add h_a∈H²(O)(x,end(a)) to Z_a. It changes the remaining free socle classes by ±h_a b on the legal successors of a. The two reductions are independent, as only the first changes the first-arrow components in cohomology. Exact representatives in t_a or t_ab are already identified by changing Z_a or Z_ab by an ordinary primitive. These triangular changes exhaust ordinary cochain coboundaries on the projective path basis.

To compute the rank contributed by h_a, the ordinary second basis is either two singleton arrows at a forbidden bond or h_uvw=y_uv w+u y_vw for two legal bonds. Appending b to the two-singleton representative is nonzero exactly when the last bond remains forbidden. Appending b to the triple representative is always nonzero, since h_uvw b is the ordinary quartic basis on that word. Different initial physical words have disjoint projections. Count one per h_a whose row is nonzero on at least one permitted b. For left projective slots reverse the words and their arrows. The legal bond rule is invariant under reversal with sign flip.

The [physical word replay](../../../experiments/cartan-determinant-counterexample/verify_five_site_projective_arm_support.py) counts the displayed spaces.

There are four possible support families, with common boundary cases identified. They are all rights, all lefts, the subsets of {R₁₀,R₁₂,L₁₃}, and the subsets of {R₄₀,L₁₂}. Indeed right sources 1 and 4 allow only opposite targets 3 and 2, respectively, among the seven slots. They have no common allowed target.

To enumerate determinants, in the all-left case first fix d. The other three left slots use the same rank-one column vector Ce₁, so the determinant is jointly affine in e,f,g. For each d,e, solve the remaining two-variable linear equation by the exact congruence in f followed by division for g. In the all-right and first mixed cases the a,b slots change the same row, so fixing a,b leaves a linear equation for c or g. In the last mixed case fix c and solve for f. Values with zero linear coefficient are included. Multilinearity gives every coefficient from evaluations at 0 or 1. Solutions in overlapping families are counted once per q. The standalone C++ census evaluates the original matrix determinant on every reported solution.

| Allocations of the 24 high outputs | Number of q | Signed units in box | Least g among units |
|---|---:|---:|---:|
| All nonnegative q | 20,475 | 1,584 | 15 |
| q₂≤4, q₁+q₂≤20, q₂+q₃≤20 | 11,420 | 310 | 33 |

For example the unrestricted minimum is realized by q=(3,3,16,1,1) and (a,b,c;d,e,f,g)=(0,0,0;90,5,1,15). The restricted minimum occurs for q=(0,5,3,12,4) and (1,81,0;0,0,0,33).

## Conclusion and scope

The thirteen far tops at (4,1) with zero left radical action give 26g closed fourth-degree chains against L₁₃, two for each top and copy. The projective-arm support calculation bounds the old fifth donors to these rows by 128, uniformly in the compatible cochains. Thus every signed unit in the box has reduced HC₄ dimension at least 26·15−128=262. For the 11,420 restricted allocations the lower bound is 26·33−128=730. These chains survive in the full source and in its ordinary scalar realization. Over ℚ their survival precludes smoothness. The reduction to the box now excludes a smooth negative unit for arbitrary arm multiplicities. The numerical fourth-group bounds are bounds on the configurations in the box. The argument outside the box uses the contradiction to smoothness after split-copy removal.

The support condition on opposite sites is essential to the stated *census*. An adjacent opposed pair has a first cut which may interact with other cyclic classes. The separate mixed-arm inequalities bound its potential contributions, but the four-family determinant enumeration does not cover it. The individual zero-reciprocal-fiber condition selects the seven slots in the first place. Neither condition follows from the determinant. The table covers neither additional reciprocal slots nor a direct conclusion about adjacent or equal opposite sites.

For the fifth-degree inequality itself, one may keep just the indicated physical projective arms in the quotient, removing the core and any further coefficients. For each of the mixed pairs R₁₀/L₁₃, R₁₂/L₁₃ and R₄₀/L₁₂ there are two paths on the projective cut and four quadratic or cubic relations on the opposite simple cut. The resulting eight cycles have only two ordinary inputs and are closed before projection. The retained single-arm sectors are acyclic because each retained arm has distinct own endpoints. Thus the single incoming old budget is 7,382. Other occupied slots, including ones with nonzero reverse core components or adjacent opposite sites, do not invalidate the lower bound 8((a+b)g+cf)−7382 from these selected pairs. They do invalidate the inference that the four support families form an exhaustive list for the determinant. This distinguishes the scope of the individual cyclic test from the scope of the exclusion.

The [thirteen-top calculation](2026-11-20-015147-thirteen-far-tops-detect-left-projective-fourth-classes.md) gives the 128-coordinate bound. The [census program](../../../experiments/cartan-determinant-counterexample/verify_five_site_projective_allocations.cpp) and [data manifest](../../../results/cartan-determinant-counterexample/2026-11-20-five-site-fifth-operations.md) reproduce the two rows. Reduced cyclic homology is preserved by the [ordinary realization](2026-11-20-013506-one-scalar-vertex-per-degree-for-every-proper-connective-source.md); its nonvanishing obstructs finite global dimension by [Keller’s mixed-complex theorem](2026-07-27-134533-zeroth-hochschild-cyclic-trace-screens.md).
