# Splitting off an unused injective output, and a negative unit satisfying the product rank bound

Date: 2026-11-19T17:40:08+09:00
Agent: /root (split quotient and family argument), /root/endomorphism (new integral witness), /root/transport (diagonal calculation)
Status: proved/agent for the obstruction and construction; verified-computationally for the specified signed determinants. No independent audit or owner check.

**Correction to the Euler calculation.** The [corrected sixth-leaf arithmetic](2026-11-19-202438-corrected-euler-determinants-for-the-ordered-five-site-profiles.md) supersedes the numerical values obtained here from the ordered six-type contraction, including any lower-order reductions of that matrix. The cyclic and bar comparisons use the original module data.

Let L and U be the lower and upper bimodules of the [55-component construction](2026-11-19-173017-a-negative-source-without-diagonal-projective-injective-outputs.md) over ℚ. The products through two lowers give an ordinary map β into U, and the differential extension data are a class η∈Ext²(L,U) over the product of the ordinary component algebras. On an old i→j write X_i for its framed brick, S_i for the source simple and T_j for the sink simple. Set Q=S_i⊗DT_j, where D is vector-space duality. This bimodule is injective: S_i is injective on the left and DT_j is injective on the right. Its multiplicity in U is J_ij.

Suppose f:U→Q is a bimodule map whose restriction to the sum of the displayed Q copies is nonzero and for which fβ=0. This is a split epimorphism, since one can choose a section into those copies. Decompose U as ker(f)⊕Q. The component fη vanishes by injectivity. Represent η in the first factor, putting a separate copy of Q with zero differential in homological degree two. This gives an equivalent two-extension algebra: changing the representative through a map fixing the two ends preserves the product, which factors through L at its inputs and U at its output. In this model the Q copy has zero products with every positive letter and receives no lower product. Give only that copy odd auxiliary parity. If total simple Tor were finite, the graded cell resolution argument of the [parity specialization](2026-11-19-173017-a-signed-euler-determinant-at-one-kronecker-component.md) would force the signed Euler determinant to be ±1. At the sign character the old Euler formula is obtained by replacing J_ij by J_ij−2.

For each old middle path and each contributing top, compose its product with a map from that top to Q. The result is a scalar times the canonical exterior map π_i⊗Dτ_j with the middle evaluation. Here π_i:X_i→S_i and τ_j:T_j→X_j. There are d=4 middle paths on an increasing edge and d=7 on a decreasing edge. Thus one row in ℚ^d records the product into each Q copy. The old P=X_i⊗DX_j also has the map π_i⊗Dτ_j to Q. On an increasing edge the additional old upper N=S_i⊗DX_j maps by id⊗Dτ_j. The left-leaf factors have zero map to S_i, and the right leaves receive no product. For generic products the p remaining rows have rank p, where p=2 on increasing and p=1 on decreasing edges. All their coefficients may be prescribed separately. Modulo the span of those rows at most d−p independent Q rows can remain. Whenever J_ij>d−p a nontrivial combination of Q rows can therefore be canceled by adding maps from the other upper factors. This is the required split f. More generally, for arbitrary coefficients the exact number of independent such Q quotients is the nullity of the Q rows after projection to the quotient by the span of the other rows. The construction allows maps between nonisomorphic upper types.

For the first of the [two earlier zero-diagonal units](2026-11-19-173017-two-negative-units-without-diagonal-projective-injective-outputs.md), J₄₅=3 and d−p=2. The signed determinant with J₄₅ changed from 3 to 1 is 79,788,775,869. For the second, J₅₃=7 and d−p=6. Its signed determinant is 831,940,871. Thus on a dense open each profile has infinite total simple Tor even with the combined terminal leaf and the new weak terminal sources. The [exact determinant calculation](../../../results/cartan-determinant-counterexample/2026-11-19-zero-diagonal-and-satellite-sign.md) also evaluates their ordinary determinants.

In fact this excludes all coefficients in each of those two families. The operation coefficients range over an irreducible affine space. To see that the [finite Tor window](2026-11-19-154111-a-finite-tor-window-and-specialization.md) applies here, choose a fixed ordinary projective presentation of L and use a linear lifting of the Ext² coordinates to maps from its second syzygy into U. Pushing out the syzygy inclusion gives a family of two-extensions with fixed underlying ranks: the syzygy inclusion splits as a map of vector spaces, uniformly in the parameters. The product is the composite through the fixed end modules L and U; the top and homology amplitude are constant. A finite-Tor point would have a nonempty open neighborhood of finite-Tor points, contradicting the dense open above.

## A unit with room for every projected source-to-sink row

Take H=0, one source-simple upper on every increasing edge, and interchange the left multiplicities of labels 4 and 6 on the three edges 4→1, 4→2, 4→3. Their counts are (3,4,4). Other decreasing edges have (4,4,3), and all increasing edges have (2,2,2). Use

    J = [[2,1,2,0,0],
         [0,2,0,1,0],
         [1,0,2,1,0],
         [0,3,3,2,1],
         [3,0,2,2,2]].

The determinants of the direct order-30 matrix, its order-15 reduction and the order-five formula are all −1. The last three leading minors in order 15 are 192931556, 1423225348 and −1. All increasing J entries are at most two, and all decreasing entries are at most three. At every off-diagonal pair the P and N rows that map to Q and all J rows may therefore be independent. The nonzero products realizing independence form a common open set with the earlier full-rank tests. The leaf swap on each of the three indicated edges uses the same pair of complementary leaf labels in the degree-two comparison as the single swap. Their output coordinates are disjoint. All fixed and variable degree-two spacing certificates use only (3,4,3) on each decreasing edge and discard the off-diagonal J rows. The sixth cyclic dimension subtraction is still −5. Finite total simple Tor for this profile is open.

## Diagonal source-to-sink outputs

For an external product U⊗DV, every map to J comes from Hom(U,S)⊗Hom(T,V), using vector-space duality on the second factor. In particular it is zero when U has zero source space or V has zero sink space. In the following table a bar extends an ordinary star module by zero at both framing vertices.

| Packet summand | Number in one packet | Reason Hom to J vanishes |
|---|---:|---|
| S̄_l⊗DĪ for l=4,5 | 2 | S̄_l has zero source space |
| S⊗DŪ for the two-leaf U⊂I | 1 | Ū has zero sink space |
| S̄_l⊗DT for l=4,5,6 | 3 | S̄_l has zero source space |

Thus all twelve packet factors in two packets contribute zero before any product is composed. For P, both required Hom spaces are lines generated by the source quotient π:X→S and the sink inclusion ι:T→X. Their tensor π⊗Dι is nonzero. For J itself, End(J)=ℚ. Every map from P²⊕J²⊕packets to J is accordingly a linear combination of four projections, using π⊗Dι after each P projection and the identity after each J projection. It is split surjective precisely when at least one of its two J coefficients is nonzero. Indeed if both are zero, a splitting would require a map J→P with a nonzero composite in End(J); the spaces Hom(S,X) and Hom(X,T) both vanish.

On each of the four middle paths, after the middle evaluation, product into P is scalar times the outside identity, and product into J is scalar times π⊗Dι. The four projected coefficients of any map to J can therefore be read as its row combination in the 4-by-4 scalar product matrix, with rows P₁,P₂,J₁,J₂ and columns the four middles. Write A for the two P rows and B for the two J rows. The number of independent split J directions annihilating the products equals

    2 − (rank [A;B] − rank A).

Indeed one takes the kernel of the two J coefficient rows in the cokernel of the row span of A. Independent surviving J coefficient functionals give a joint split quotient by the same number of J copies, by splitting on J². Each such quotient annihilates the extension class as well because J is injective as a bimodule. The generic ranks are 2 and 4 from the four freely chosen middle columns. They can also be attained by assigning two distinct middles to the P rows and the other two to the J rows. Consequently the generic number of inactive split J directions on this diagonal is zero. With p copies of P, m copies of J and d middles in the same situation, the generic number is max(0,m+min(p,d)−d).

For the zero-diagonal model the third diagonal trace comparison itself enforces the same answer. The packet traces vanish in degree three. In this degree both P and J have three-dimensional traces, and the outside map π⊗Dι induces an isomorphism on traces. This is the double-crossing calculation Ext³(S,T)→Ext³(X,X) in the [diagonal trace calculation](2026-11-19-154111-diagonal-traces-in-every-degree-and-mixed-reciprocal-words.md). Identifying the four targets by this isomorphism, the third trace comparison is the scalar 4-by-4 matrix above tensored with a fixed three-dimensional identity, up to choice of bases and column signs. Its surjectivity forces rank [A;B]=4. Therefore even exceptional operation choices that retain this comparison cannot yield a split diagonal J quotient killing the products.
