# A simultaneous PBW repair of the two diagonal leaf multiplications

Date: 2026-11-20T07:10:22+09:00
Agent: /root/endomorphism and /root
Status: proved/agent, unaudited.

**Status.** Proved/agent over every field, with an integral replay. Label the arrows of the following word from zero:

    31 30 23 02 30 20 12 32 32 30 30 13 31 01 32 32 13
    10 10 30 01 20 13 31 12 30 12 23 32 03 13 03 13.

For parameters a,b,c,d assign the following nonzero right sides to descending composable pairs; all unlisted descending pairs give zero.

| Pair | Right side |
| --- | --- |
| 21,20 | ab (5,13) |
| 21,13 | a (5,13) |
| 20,16 | b (13,16) |
| 20,17 | b (13,17) |
| 20,18 | b (13,18) |
| 12,11 | cd (19,20,22) |
| 16,12 | c (16,19,20) |
| 20,11 | d (20,22) |
| 13,11 | d (13,22) |

For the first seed alone, the ambiguous triples are (21,20,h), h=16,17,18. Their normal outputs from the left are (5,13,h); changing the two indicated pairs (21,13) and (20,h) gives the alternative reduction. For the second seed alone, the triple (16,12,11) has left/right discrepancy at (16,19,20,22). Change (16,12) and (20,11) as in the table. Each of these two completed lists is confluent separately. Joining them creates one further discrepancy, at (21,20,11). The last row resolves it. For the full list the verifier checks both reductions of all 323 decreasing composable triples, including the exact exponent vector of each nonzero output coefficient. Every move lowers total weight for weights 2 on arrows 11,20,21, weight 5 on 12, and 1 on the others. Termination and the overlap check prove that increasing paths are a free basis over ℤ[a,b,c,d]. The family has dimension 2,503 over every field, with source-row Cartan matrix

    21 22 102 143
    22 21 102 143
    56 56 265 372
    88 88 417 585.

All reduced terms have length at least the input length. Thus the m-th radical power is exactly the span of the normal words of length at least m. It contains those normal words by their ordinary factorization into arrows, and the reverse inclusion follows on reducing any product. Every ambient radical layer is the same as for the ordered monomial algebra.

The full matrices of right-simple Betti numbers also agree with the ordered seed, for the following bar argument of /root. The decreasing chains indexing monomial Tor in degree n all have ordinary length n. Pass first to the ordinary-length associated graded law. Its quadratic reductions are the length-preserving rows of the table; the remaining pairs give zero. It has the increasing normal words as a basis, by the radical-power description. Filter its normalized bar complex by the displayed arrow weights. The first page is Tor of the original ordered monomial algebra, and ordinary length is preserved throughout. No differential from degree n can land in degree n−1, whose surviving ordinary length is n−1. Thus the length-graded law also has the monomial Betti matrices, supported on the diagonal. Now filter the bar complex of the given law by descending ordinary length. Its first page is the Tor of that length-graded law. Differentials cannot decrease ordinary length, so the same diagonal argument gives degeneration. The filtrations have finite length in each bar degree. The simple projective dimensions are 13,13,11,12, and the global dimension is 13 in every fiber.

## Full multiplication on the two diagonal corners

Set a=b=c=d=1. In the corner at zero use the eight primitive return words

    u₀=(3,5)       u₁=(13,17)      u₂=(13,18)      u₃=(13,16,19)
    u₄=(3,21)      u₅=(13,16,25)   u₆=(13,22,25)   u₇=(20,22,25).

At one use

    v₀=(11,12)     v₁=(17,20)      v₂=(18,20)      v₃=(11,19,20)
    v₄=(16,19,20)  v₅=(11,23)      v₆=(16,23)      v₇=(22,23).

Write Uᵢ=uᵢ except U₄=u₄−u₀, and Vᵢ=vᵢ except V₅=v₅−v₇. The integral algebra isomorphism sends the vertex identity to the other identity and acts on the modified atoms by

    (U₀,U₁,U₂,U₃,U₄,U₅,U₆,U₇) ↦ (V₀,V₁,V₂,V₄,−V₃,V₆,−V₅,V₇).

For an explicit product check, after interchanging the labels 3,4 on the second side, both modified tables have precisely ten nonzero quadratic slots: (0,i) for i=1,2,3,5,6,7 and (i,7) for i=1,2,3,4. Their outputs obey a single relation relative to the nine independent degree-two words. In the first corner the product (4,7) is (0,6)−(0,7). In the second it is (0,5)+(0,7). The displayed map interchanges the two spare right labels 5 and 6 and changes the required signs. The only nonzero cubic words are (0,i,7) with i=1,2,3; all higher products vanish. Equivalently the verifier takes the identity, the modified atoms, the nine products excluding (4,7), and the three cubics. The resulting two basis matrices are unimodular, the change between the corners has determinant −1, and all 441 normal-word products are preserved. This proves the assertion also in characteristic two. The same isomorphism type holds whenever all four parameters are nonzero, by diagonal rescaling of arrows (the four independent substitutions are 21→5, 20→13, 12→19,20 and 11→22).

The two diagonal corners are consequently isomorphic inside one ordinary finite-global-dimension fiber. For the full 86-dimensional two-leaf corner the block dimensions of the square of its radical at this point are still [[18,20],[12,16]]. These dimensions exclude a vertex exchange of this fiber and distinguish the diagonal-corner conclusion from a full exchange.

The choice of the two leading repairs can be seen directly in the [two monomial corner tables](2026-11-20-071022-an-ordered-word-with-equal-cubic-leaf-series-in-all-degrees.md). Interchange atom names 3,4 on the second leaf. The same three triples (0,i,7), i=1,2,3, survive on both leaves. Among the nine quadratic products, eight are shared. The two exceptions are (0,5) and (4,7). Abstractly, identifying their outputs with the same annihilating basis vector y and giving these two products coefficients (1−t)y and ty is an associative pencil joining the monomial corner tables, since neither pair occurs in a surviving cubic. In the ambient repair, matching the common prefix and suffix in the old arrow words suggests the two new seams (21,20) and (12,11). The seven further rules in the table make them simultaneously associative.

The [exact replays](../../../results/cartan-determinant-counterexample/2026-11-20-cubic-leaf-contact-and-smooth-isomorphic-corners.md) include the symbolic diamonds and all 441 products of the integral corner isomorphism.
