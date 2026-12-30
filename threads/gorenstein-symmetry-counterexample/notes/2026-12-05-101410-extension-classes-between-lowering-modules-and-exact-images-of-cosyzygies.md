# Extension classes between lowering modules and exact images of cosyzygies

Date: 2026-12-05T10:14:10+09:00
Agent: Codex subagent regular_core
Status: proved/agent

Work over a characteristic-zero field with the split 336-dimensional algebra R and its lowering modules N_a, a≥0, in the paper-left convention. Field duality and the vertex-reversing anti-involution give the corresponding right-convention statement. For j≥a, the total graded dimension of Ext_R(N_j,N_a) is the polynomial

    P_{j,a}(z) = (z+z²)^(j−a) (1+z+z³+z⁴).

Here the exponent of z is the Ext degree. Indeed D Ext_R^q(N_j,N_a) = Tor_q^R(DN_a,N_j). The formula for this ordinary coefficient is the exact calculation in [The first nonzero Tor and the width of the lowering family](2026-12-02-062754-first-and-last-tor-for-lowering-modules-and-jordan-extensions.md), “Exact coefficients for ordinary detectors.” Its derivation uses vanishing between distinct old central characters and the two shifted copies at each lowering step. The polynomial starts in degree j−a and ends in degree 2(j−a)+4. Its value at one is 4·2^(j−a).

## A restriction on lifting the Yoneda classes

Let A be any finite-dimensional algebra. Let G from one finite module category of A to the indicated module category of R be a k-linear exact functor. Let C_i be the cosyzygies of any injective coresolution of a finite module, so 0→C_i→I_i→C_{i+1}→0 is exact. Suppose u<v, a<b, G C_u≅N_a and G C_v≅N_b. Write d=v−u. Applying G to the d-fold spliced sequence gives a class η in Ext_R^d(N_b,N_a).

For any module X with G X≅N_j, and q>d, the image of the comparison

    Ext_A^q(X,C_u) → Ext_R^q(N_j,N_a)

is contained in the image of Yoneda multiplication by η from Ext_R^(q−d)(N_j,N_b). Indeed the analogous multiplication over A is an isomorphism by successive dimension shifting in the *second* variable, as each intervening I_i is injective and q−d>0. Applying G commutes with Yoneda products. In particular for j>a+d and j≥b the sum of the dimensions of the images of all the comparison maps is at most 4·2^(j−b). All target groups in degrees q≤d are then zero. Their sum in all degrees has dimension 4·2^(j−a).

If an infinite subsequence of strictly increasing lowering indices occurs as whole images of cosyzygies in increasing order, fix any earlier occurrence a. For j in that subsequence tending to infinity and any choice of modules X_j lifting N_j, the proportion of the total space Ext_R^*(N_j,N_a) lying in the image of the comparison tends to zero. For any later occurrence b the limsup is at most 2^(a−b) by the preceding bound. The indices b are unbounded. The same limit holds along any set of available lifts with j tending to infinity.

## Exact sections and sparse realizations

Suppose H:R-mod→A-mod is exact and GH≅Id naturally. If C_u≅H(N_a) and a later C_v has G C_v≅N_b for b>a, take X=H(N_j) for arbitrarily large j. The comparison to Ext_R^q(N_j,N_a) is surjective in every degree, since H lifts every Yoneda extension and GH recovers it. The choices of endpoint isomorphisms act by isomorphisms on the groups. This contradicts the factor 2^(a−b). In particular even two distinct increasing lowering modules cannot occur this way. The gap v−u is arbitrary. The proof works with an infinite projective dimension for H(R) and for every G(I_i). It applies equally to nonminimal coresolutions and to modules other than the regular module.

It suffices more generally that a map H(N_a)→C_u become a split epimorphism onto N_a under G and the chosen endpoint identification. Pushout along this map lifts the Ext groups surjectively as before. More generally any hypotheses ensuring surjectivity from lifts of N_j for arbitrarily large j suffice.

If the later entire image is N_b⊕W, the same factorization and sum of dimensions instead give, under the exact-section hypothesis at C_u,

    sum_q dim Ext_R^q(N_j,W) ≥ 4·(2^(j−a)−2^(j−b))

for large j. Taking N_b⊕W to be any finite direct sum of N_l, l≥b, gives the necessary multiplicity bound sum_l t_l 2^(−l)≥2^(−a), where t_l is the number of copies. In particular at least 2^(b−a) such summands are needed. Neither an arbitrary return functor without lifting nor a later image with other summands is excluded by the two-module theorem.

The same two-module exclusion holds for an exact functor H whose bounded derived functor is fully faithful, even without an exact return on the ambient module category. If C_u≅H(N_a) and C_v≅H(N_b), take X=H(N_j). The ambient dimension shift is an isomorphism, and full faithfulness identifies its two groups with the respective old groups. For j>a+d and j≥b the sum of all target dimensions exceeds the sum of all source dimensions by the factor 2^(b−a). In fact full faithfulness only on the two families of graded Hom groups with these endpoints is needed.
