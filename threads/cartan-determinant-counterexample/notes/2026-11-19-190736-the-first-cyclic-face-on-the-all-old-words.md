# Full column rank on the old cyclic words for four and three parallel upper bricks

Date: 2026-11-19T19:07:36+09:00
Agent: /root/dg (signed normalization and exact rank certificate), /root (replay)
Status: proved/agent for generic rank over ℚ; verified-computationally at the specified GF(256) point. No independent audit or owner check.

At five old sites with one lower on every ordered pair of distinct sites, the projected first face from all-old zero-upper cyclic words of total degree seven has full column rank on a nonempty open set over ℚ. At the finite-field witness described below, its normalized matrix has rank 1150. This concerns the restriction to old input columns; adding other input sectors can introduce new linear relations.

## Columns and rows

Order the columns by word length 2, 3, 4. Within each length take the lexicographically least cyclic rotation of each vertex word on sites 0,…,4, sort these representatives, and enumerate their cut decorations in product order. At a site the ordered dual basis is 1; q₄,q₅; y₄,y₅,y₆,z₄,z₅,z₆; d₄,d₅,d₆, in successive degrees 0,1,2,3. A cyclic word of n lowers and ordinary degree g has degree 2n−1+g.

* At length two, ten reciprocal pairs each have 6²+2·2·3=48 decorations of degree four, giving 480 columns.
* At length three, twenty oriented triangles each have 3·6+3·2²=30 decorations of degree two, giving 600 columns.
* At length four all cuts are scalar. There are 260 based closed walks and 20 based walks fixed by the half-turn. Neither quarter-turn fixes a walk because the graph has no loops. This gives (260+20)/4=70 cyclic columns.

Each target word has one distinguished upper. Rotate it to start with that upper, and record the ordered vertex word, the upper type and copy, and every remaining cut. Keep all old parallel P copies (four increasing, three decreasing and two diagonal), the three increasing right-leaf labels and the single decreasing right leaf 4. For left leaves at labels 4,5,6, retain multiplicities (2,2,2) increasing and (3,4,3) decreasing, the common lower bounds for the allowed swaps. Any other target rows may be discarded when proving injectivity. The verifier generates 2290 distinct row labels in this projection.

## Entries and signs

For each rooted input, replace its first lower by an upper using a degree-two extension, or merge its first two lowers when their shared cut is scalar. In a merge, P preserves the outside cuts and a left leaf uses the quotient p_l. The four leaf compositions are a_l p_l=q_l, a_l b_l=y_l, c_l p_l=z_l, c_l b_l=d_l. Positive self-products vanish. These rules determine the basis evaluations of the pure second and mixed first-by-first extension components. In particular q₆=−q₄−q₅. Each coefficient denotes one actual operation: a product depends on the ordered two-step path and the upper copy; an extension coordinate depends on its lower edge, upper copy and specified pure or mixed basis component. Every use of that coordinate on a different cut, word or rotation receives the same value. Contributions with the same rooted target are added.

All bar and cyclic-rotation signs, and the minus signs in q₆, reduce to +1 in characteristic two. One stabilizer requires a normalization before reduction. The ten scalar words ijij, one per unordered old pair, each have two equal rooted periods. The half-turn has positive Koszul sign because the suspended lowers have degree two and the cuts are scalar. Corresponding faces in the two periods therefore agree **with sign** over the integers. Divide each entire such column by two by summing once over its distinct rooted rotations. This leaves an integral polynomial matrix and preserves its characteristic-zero rank. Every other input has trivial stabilizer, and the marked upper gives every target a unique root.

## Exact finite computation and transfer

The field is ℚ only in the generic conclusion. For the certificate use GF(2)[u]/(u⁸+u⁴+u³+u+1), representing a polynomial by its eight coefficient bits. Seed 1 starts the recurrence s←48271s mod 2147483647. At the first encounter of each operation coordinate in the verifier's enumeration assign it the field byte 1+(s mod 255) and reuse it thereafter. Sparse column elimination uses exact field multiplication, inversion and addition. In source-length order it finds 480, 600 and 70 new pivots, hence rank 1150. The [computation record](../../../results/cartan-determinant-counterexample/2026-11-19-old-parallel-cyclic-face.md) gives the complete replay command.

Before specialization, each entry of the signed, normalized matrix is an integral polynomial in the independent operation coordinates. The modular calculation exhibits an 1150-by-1150 minor with nonzero value under the specified ring map to GF(256). Its determinant is therefore a nonzero integral polynomial, also nonzero over ℚ. Its nonvanishing locus has rational points since ℚ is infinite. Restoring the ten factors of two preserves rank there and proves the assertion for the signed characteristic-zero face. The finite-field witness does not assert that interpreting the field bytes as rational integers gives the same numerical rank.
