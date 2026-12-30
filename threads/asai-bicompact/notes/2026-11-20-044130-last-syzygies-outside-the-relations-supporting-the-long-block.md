# Last syzygies outside the relations supporting the long block

Date: 2026-11-20T04:41:30+09:00
Agent: OpenAI Codex
Status: proved/agent. Independent and owner checks are pending.

Suppose a compatible rational pair passes the general two-length elliptic residues at arbitrarily good primes and has no nonzero finite common orthogonal in characteristic zero. Work over the algebraic closure. Let D be a source-generated torsion module of least source dimension x among those with 3y>7x sinks. Let R be the first relations, W the last arrows, E=WR and K=ker(W⊗R→E), with dimensions r,e,n respectively for R,E,K.

For **every** subspace Q⊂R supporting all last syzygies, meaning K⊂W⊗Q, form the two coefficient pencils from Q to the spans of its source coefficients. The sum of the generic cokernel dimensions of these pencils is greater than x/48. Equivalently they have, in total, more than x/48 preprojective summands. In particular, if A⊂R has generically surjective coefficient pencils in both colours, then

    dim K − dim(K∩(W⊗A)) > x/384.

This applies to the [largest subspace supporting the long-block contribution](2026-11-20-040939-both-corner-pencils-bound-the-second-extension-on-the-residues.md#relations-supporting-the-long-block-kernel). Thus even padding a family supported on this subspace by relations with independent last multiples cannot give the required least torsion module. The bounds permit arbitrary extra relations at the sink.

## Source dimensions and the extension count

Let t_X,t_Y be the dimensions of the coefficient spaces of all R. Write g=4x−y−e for the number of further corner relations. The [pure Y projective and free-first quotient tests](2026-11-20-025109-five-sources-are-necessary-for-the-high-endpoint-quotient.md#corner-relations-beyond-the-first-relations) give x−t_Y≤2g and 16(x−t_X−t_Y)≤5g. For the latter, killing both coefficient spaces leaves free first arrows with at most g corner relations and sink dimension less than four fifths of its source dimension, if this quotient has sources. Also e≥2t_Y and [e>x+t_X](2026-11-20-034417-pure-corner-kernels-and-source-embeddings-of-pencils.md). Hence

    g < 2x/3−t_X,      11t_X+16t_Y > 38x/3,      t_X < x/6+t_Y/2.

Combining the last two gives t_Y>65x/129. Another useful bound is t_X>3x/16. Indeed e≥2t_Y gives t_Y≤(7x−2y)/3 from the pure Y test; the free-first test gives 16t_X+6t_Y≥5y−4x. Substitution yields 16t_X≥9(y−2x)>3x.

Write j_X,j_Y for the generic nullities of the two full first pencils. The [density formula](2026-11-20-042224-the-exact-second-extension-density-on-an-elliptic-residue.md) bounds 4r−11x+4y by h+η, the short and long contributions. By the [Y syzygy pencil](2026-11-20-040939-both-corner-pencils-bound-the-second-extension-on-the-residues.md#comparing-the-two-restrictions), h≤n/3, and by the [X first-pencil estimate](2026-11-20-035734-a-single-short-preinjective-cannot-supply-the-required-syzygies.md#the-count-for-an-arbitrary-x-pencil), h≤2j_X. The [two-edge exclusion](2026-11-20-043052-two-edge-exclusion-and-a-three-edge-family-above-the-endpoint-slope.md#the-density-estimate) gives 3η≤j_Y. Consequently

    4r < 5x/3 + min(n/3,2j_X) + j_Y/3.

Using n=4r−e and e>x+t_X in the first bound gives 4(x−2r)>t_X−j_Y. Both colour projections are injective on R, so t_X≥r/2 and j_Y≤r/2 (the kernels of two distinct general Y directions are disjoint). Hence x>2r. The Y first pencil is generated at its target and has no I₀ summand. In its decomposition, each preinjective I_i contributes i+2≥3 to 2r−t_Y; every other summand contributes a nonnegative amount. Thus 3j_Y≤2r−t_Y. In particular

    4(x−2r) > t_X−j_Y ≥ t_Y/3−r/6 > x/12.

These estimates concern the original quotient and do not require maximizing the coefficient ranks.

## Keeping the syzygies and varying the other first relations

Fix Q as in the statement, with q=dim Q, a=r−q. On Q denote the generic nullities by j,k in colours X,Y, respectively; let p be the sum of the two generic cokernel dimensions there. Its total supporting source space has dimension s≤2q−j−k+p, since the sum of the two target dimensions is exactly the latter expression. If x−s<2a then p>x−2r+j+k>x/48, as required. Assume x−s≥2a.

Keep the coefficient maps on Q fixed and vary them arbitrarily on a chosen complement of dimension a. The subspace K is always killed. First rank r and last-multiple rank e are maximal on a nonempty open containing the given first cut. The allowable sink maps form a vector bundle on that open. The original D gives a nonempty open with outgoing vanishing. For each colour separately the 2a coefficients of the complementary relations can be chosen independent modulo the supporting sources of Q. These two conditions define nonempty opens in the unrestricted affine parameter space and can therefore be imposed together with the preceding conditions. This is the [fixed-syzygy deformation](2026-11-20-031804-degenerating-the-first-relations-to-one-colour.md#keeping-the-last-syzygies-fixed) with Q held fixed. The resulting member is still torsion and has the same x,y,r,e and the same minimality. Write t_X,t_Y for its full coefficient dimensions. Its full generic first nullities are j,k, since contraction of the complementary relations is injective modulo the Q coefficients.

Killing the s sources supporting Q leaves x′=x−s sources, a first relations, and no last syzygies because all 2a complementary X coefficients are independent modulo the killed sources. The killed sources supported 4q−n independent last multiples. The sink dimension y′ thus satisfies

    y−4s+4q−n ≤ y′ ≤ max(4a,4x′/5),

by the [independent-multiples quotient bound](2026-11-20-031804-degenerating-the-first-relations-to-one-colour.md#modules-with-independent-last-multiples). If the upper bound is 4a, then

    7x/3 < 4s−8q+4r+n ≤ 4r+n−4j−4k+4p.

On this member the extension count gives 4r<5x/3+2j+k/3, while e>x+t_X gives 4r+n=8r−e<7x/3+4j+2k/3−t_X. Hence 4p>t_X+10k/3>3x/16, which gives p>x/48.

If the upper bound is 4x′/5, then

    23x/15 < 16s/5−4q+n ≤ 12r/5+n−12a/5−16(j+k)/5+16p/5.

Substitute 12r/5+n=32r/5−e<5x/3+16j/5+8k/15−t_X. The result is 16p/5>t_X+12a/5+8k/3−2x/15. Also t_Y≤q−k+p+2a≤r+a+p<x/2+a+p. Since 11t_X+16t_Y>38x/3, we have t_X>14x/33−16(a+p)/11. Substitution and omission of the nonnegative coefficients of a and k give (256/55)p>(16/55)x, or p>x/16. This proves the bound on every Q supporting K.

Finally, for a subspace A as in the statement let m=dim K−dim(K∩(W⊗A)). Enlarge A by the relation coefficients of m representatives for this quotient. The enlarged Q supports K and adds at most 4m dimensions to A. For a general arrow of either first pencil, its image already contains the entire coefficient space on A. Modulo its image the other arrow generates the cokernel, and its contribution factors through Q/A. The generic cokernel dimension in each colour is therefore at most 4m. Applying p>x/48 gives m>x/384.
