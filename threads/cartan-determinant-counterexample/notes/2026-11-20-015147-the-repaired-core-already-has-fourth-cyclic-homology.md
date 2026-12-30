# Fourth cyclic homology from a single coefficient of repaired opening 6

Date: 2026-11-20T01:51:47+09:00
Agent: /root/endomorphism
Status: proved/agent over ℚ, unaudited. The stated finite incidences were verified computationally.

Let B be the five-site monomial algebra of the repaired layout, E its vertex algebra, and K′ the first coefficient bimodule on opening 6 with the sixteen opposite actions. Write D for the two-stage algebra on B and K′[1], with any compatible ternary class into K′. Work over the rationals. The image of the degree-four relative cyclic homology of D→B in reduced HC₄(D) has dimension at least 296. Using the existing balanced-square computation gives the stronger bound 559. Both bounds persist after adding the 24 diagonal degree-three simples by operations on five ordinary inputs, and after moving the determinant projectives to degree five.

Let I be the linear span of the action images in K′ and T=K′/I. Both I and T are semisimple bimodules. The 138 named tops form a basis of T and there are 222 distinct action images forming a basis of I. In the ordinary Hochschild long exact sequence we have

    HH₄(B,T) → HH₃(B,I) → HH₃(B,K′) → HH₃(B,T) → HH₂(B,I).

For a semisimple coefficient line at (i,j), use the ordinary dual cobar word complex from j back to i. There are respectively 28,10,22,22,10 open third classes for displacements 0,1,2,3,4 and four second classes at each displacement. The physical incidences give dim HH₃(B,T)=3276 and dim HH₂(B,I)=888. Thus at least 2388 independent top directions lift to HH₃(B,K′).

To obtain additional classes from I, fix an action image s at (i,j) and an ordinary third cochain basis word w from j to i. The functional on HH₃(B,I) given by this coordinate kills the first connecting image whenever

* [w a]=0 for every left action aU=s, and
* [b w]=0 for every right action Ub=s.

Indeed, the Hochschild differential on a lifted top U only takes its exterior faces into I. On a right action it removes the initial ordinary arrow b; on a left action it removes the final ordinary arrow a. All actions on a dimer vanish. Consequently the two listed products, with their Hochschild signs, are the corresponding entries of the dual connecting map. Demanding their separate vanishing suffices even when actions coincide in their image. Functionals attached to different (s,w) are distinct basis coordinates of HH₃(B,I) dual, hence linearly independent on the cokernel.

The following table gives the entire individual-vanishing count. An entry n×k means n images at that displacement each admit k independently vanishing words.

| Displacement of s | Number of images by number of words | Independent functionals |
|---|---|---:|
| 1 | 4×1, 70×2, 4×3, 66×4, 4×8 | 452 |
| 2 | 8×10 | 80 |
| 3 | 8×10 | 80 |
| 4 | 4×1, 26×2, 4×3, 24×4 | 164 |

This adds 776 to the 2388 top directions, so dim HH₃(B,K′)≥3164. The [word replay](../../../experiments/cartan-determinant-counterexample/verify_five_site_bare_fourth.py) reconstructs all named module actions from the canonical core and the specified repair. It uses the ordinary length-three/length-four word basis and the one-arrow extension test and checks the complete dimension matrix. The [output](../../../results/cartan-determinant-counterexample/2026-11-20-five-site-fifth-operations.md) contains the intermediate counts.

Let L denote the normalized cyclic kernel of D→B. Filter L by number of K′ letters. In total degree four the one-letter contribution on the first page is HH₃(B,K′). There is no preceding column within L. Its only possible outgoing differential lands in the two-letter group in total degree three. Three letters have minimum total degree five. The two-letter degree-three group is the cyclic balanced square of K′ over B. The unbalanced vertex trace has 515 top/top pairs, 263 top/image pairs and 762 image/image pairs. Every image/image pair vanishes upon balancing: write one image as a radical arrow acting on a top, rotate the necklace if necessary, and move its arrow onto the other image. All arrows annihilate I from either side. The target therefore has dimension at most 778. At least 3164−778=2386 dimensions survive in H₄(L).

In the long exact sequence for D→B the only incoming group to H₄(L) is ordinary reduced HC₅(B), of dimension at most 2090 by the [ordinary necklace count](2026-11-20-015147-mixed-projective-arms-give-fourth-and-fifth-cyclic-classes.md). Thus at least 296 independent relative classes survive in HC₄(D). Alternatively, [the balanced-square calculation on layout 6](2026-11-20-015147-reciprocal-projectives-and-sixteen-opposite-radical-images.md) gives dimension at most 515 over the rationals. Substituting this yields 559 surviving classes. The larger estimate uses that previous linear comparison.

Represent the surviving classes by cycles in L, so every monomial has a K′ letter. A word of total degree four with one K′ letter has at most three ordinary letters, and with two K′ letters at most one. A new operation requiring five ordinary inputs therefore vanishes on all of these representatives. They remain cycles after adding the high simple outputs. Their images under projection recover the independent old classes, which proves independence there. If further operations on mixed inputs are allowed, the relative kernel for adding 24 degree-three outputs has H₃ of dimension at most 24 by the chain-length bound; even without the restriction to ordinary pentanary inputs the corresponding lower bounds are 272 and 535. Finally, adding outputs of degree five leaves the cyclic kernel zero through degree four. The projection consequently induces an isomorphism on HC₄ regardless of their active operations.

The word counts are verified-computationally. The filtration and persistence arguments are proved/agent.
