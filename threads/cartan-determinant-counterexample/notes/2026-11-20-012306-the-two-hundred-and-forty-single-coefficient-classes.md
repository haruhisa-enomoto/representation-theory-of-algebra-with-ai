# The full single-coefficient comparison on the split five-site core

Date: 2026-11-20T01:23:06+09:00
Agent: /root/dg

Status: proved/agent over ℚ and verified-computationally on the stated layouts. Unaudited. Let K be the [split core with far partners](2026-11-20-012306-eight-far-partners-and-splitting-their-action-images.md), including all four neighboring seven-arrow changes. Write I for the radical action image and T=K/I. There are also ten adjacent passive tops for the monochrome five-cycle comparisons. The coefficient sequence identifies HH₂(B,K) with a 240-dimensional subspace of HH₂(B,T). On the original layout the rank of the projected map from ordinary HC₄ is at most 230 and equals 230 for compatible coefficients. Changing one physical opening raises this number to 232. Three additional changes raise it to 240. A separate two-coefficient comparison is needed to determine HC₃ of the full source.

## The radical images

Every radical image S is on an adjacent pair of vertices. In the bar with semisimple coefficients, an open return of Hochschild degree two has either two primitive arrows with forbidden product, or three arrows abc with both bonds legal. For two arrows this follows by quotienting the ordinary one-letter composites. For three arrows the two splittings ab|c and a|bc define the same class up to sign when both products exist; one alone is a boundary. A four-arrow word in two blocks must have the form ab|cd and is the boundary of a|b|cd. At an adjacent pair a two-arrow return is impossible. The legal triple has signs ++− or +−− as fixed by its endpoints; minus-positive is forbidden. Its two same-sign arrows have different colors and the remaining arrow has either color. Thus there are exactly four HH₂(B,I) coordinates per image S.

The dual of the connecting map from HH₃(B,T) to HH₂(B,I) sends a radical return h_abc=y_ab c+a y_bc to a sum of arrow multiples at tops acting into S. For any composable primitive e, both h_abc e and e h_abc are nonzero open degree-three cohomology classes: they are the pair of consecutive dimer terms on the quartet; if the third internal bond is also legal, the two adjacent-pair representatives differ by a boundary and are still nonzero. If all unprocessed contributions at a particular top are on one side and their arrows differ, their physical quartets distinguish both the arrow and the remaining triple. Each incident radical variable must vanish in a vector in the dual kernel.

On the split core with four right rotations, the multiplicities of the radical image lines are

| Pair | (1,0) | (1,2) | (2,3) | (3,2) | (3,4) | (4,0) | (4,3) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Lines | 32 | 32 | 36 | 12 | 40 | 46 | 8 |

One-sided top equations eliminate 202 of the 206 images in the first round. Only the four images of the (1,3) one-run tops remain: those tops also act on the left into images now eliminated using the neighboring double-run tops. The remaining four are eliminated by their original right actions. The rank is **824** and the cokernel vanishes over every field. The same elimination handles each indicated relocation; only the physical endpoints of some images change.

## The 240 top directions

The elementary open-word calculation gives 376 primitive-return coordinates, with ordinary exterior action rank 312. The 64-dimensional kernel is the [primitive comparison already computed](2026-11-20-012306-eight-far-partners-and-splitting-their-action-images.md). Of the 138 core tops, sixty are diagonal and cannot have a three-arrow return. Each of the 68 far tops has two legal three-arrow returns: all signs agree and colors alternate. Each of the ten adjacent passive tops has four. This gives 176 additional coordinates. Their action boundary is zero in HH₁(B,I): an endpoint primitive acting on ab|c or a|bc leaves an ordinary composite, zero in HH₁ with simple coefficients, and the action of a composite is zero on K. Surjectivity of the preceding radical connecting map now identifies HH₂(B,K) with these 64+176 dimensions via the semisimple-top projection.

These one-coefficient homology classes lift to actual degree-three cycles in the kernel of cyclic projection to B. A representative has a single coefficient and two ordinary blocks, so no ternary operation can act. Boundaries from two or more coefficients do not change the projection to the one-coefficient quotient. Hence any deficit of the ordinary HC₄ connecting map onto HH₂(B,K) gives at least that many reduced third cyclic classes, even after adjoining independent coefficient summands.

## The old connecting map

A row of the dual projected map is the cyclic product of a top’s compatible ordinary third cochain with its primitive or legal-triple degree-two return cochain. For a triple use h_abc as above. Passing from T to K changes neither expression; its only scalar differential is the ordinary cochain of the corresponding top. The [signed-variable equations](2026-11-20-005205-exact-rank-56-on-the-sixty-four-protected-returns-of-the-coupled-unit.md) enforce all action-image compatibilities on each extended physical word. Thus the coefficients multiplying a single top word agree wherever that word occurs, including between the two- and three-arrow sectors.

There are 344 possible old columns. Four monochromatic five-cycles and the hundred six-arrow one-dimer representatives are the earlier physical donors. A seven-arrow closed word has six arrows of one sign and one of the other. Its physical rotation is fixed by cutting at the unique forbidden −+ bond. For a set J of pairwise disjoint legal bonds, the ordinary cobar monomial has one quadratic letter at each j in J and a primitive at each remaining position. Splitting dimer j has sign (−1) raised to j minus the number of earlier dimers, using zero-based positions. In five blocks the cochains have two dimers. Take the kernel of the transpose of the three-to-two splitting modulo the image of the transpose of the two-to-one splitting. The direct rational computation gives either dimension zero or one on each word, including 240 nonzero seven-word physical columns in total. Its integral functional on dimer pairs gives the old-column evaluation. Cubic and quartic top cochains times the two allowed returns have expanded lengths five, six, or seven, so no other lengths contribute.

Cycle rotations of a five-block ordinary word have positive sign. The verifier places each top and return dimer, sums the cyclic evaluations at all matching physical positions, then specializes the independent signed components at integer values. Independent primitive rows at the modular point form a basis of the entire primitive dual target because their size reaches the action-kernel upper bound. Appending all 176 triple rows gives 240 independent target coordinates. The maximum matching on their possible source supports supplies an upper rank bound over ℚ and the finite-field calculation supplies the lower bound.

Write AR, AL for the right and left openings of ABCDEF and DR, DL for those of its rotation DEFABC. Initially all four words at 0 use DR; at 1,2,3,4 they use AR. For each (site,p,d) below only the named word moves.

| Opening changes | Primitive rank | Triple rank | Hall rows / neighbors | Joint upper and attained rank |
|---|---:|---:|---:|---:|
| Initial | 64 | 176 | 104 / 94 | 230 |
| (2,1,1) to DL | 64 | 176 | 100 / 92 | 232 |
| Previous change, plus (2,0,0), (3,0,0), (3,0,1) to AL | 64 | 176 | 0 / 0 | 240 |
| All four at 2 and all four at 3 to AL | 64 | 176 | 0 / 0 | 240 |

The [standalone verifier](../../../experiments/cartan-determinant-counterexample/verify_five_site_rotated_units.py) supports the option `--split-returns`, repeatable `--open SITE,P,D,MODE`, and `--hall` for the physical deficient set. The layout used for the final algebra is given in the [four-vanishing construction](2026-11-20-012306-a-negative-ordinary-algebra-with-four-vanishing-cyclic-groups.md).
