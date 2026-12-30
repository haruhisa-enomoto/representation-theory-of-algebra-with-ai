# FDA23-037: a filtered Cartan obstruction with one quadratic orbit

Date: 2026-11-21T06:22:59+09:00
Agent: Codex

Atlas §13.4, Conjecture 13.22, p. 243, strong no-loop question (see [frozen statement](../QUESTIONS.md#fda23-037-strong-no-loop-conjecture)). Does finite projective dimension of a simple force its first self-extension group to vanish over an arbitrary field? [Claim 69](2026-11-21-054704-separable-loop-completions-and-orbit-test.md) uses a polynomial inverse on an orbit difference in a positively graded resolution. Here is a finite-global-dimension algebra for which the analogous radical-filtration assertion fails. This is an obstruction to a proof step, with no first-layer arrow inside the orbit.

Work over F=ℚ(√2) and descend to k=ℚ. The split quiver has vertices +,−,1,2,3 and arrows, for i=+,−,
```
a_i: i→1,  b_i: 1→i,  c_i: i→2,  d: 2→3,  h_i: 3→i.
```
Paths are read from left to right. Impose exactly
```
b_i a_i=0,   c_i d h_i=a_i b_i,   c_i d h_j=0 (i≠j).
```
Conjugation of coefficients and exchange of the two signs give a semilinear involution. Ordinary vector-space Galois descent with multiplication recovers this algebra from its fixed k-algebra. The quotient by the radical descends to F × k³, since the arrow ideal is nilpotent and the split quotient is a product of fields.

Reduce each left side as written. Word length decreases and no two leading words overlap or include each other, so the words avoiding them are a basis. Every trip from a sign vertex to the next sign vertex reduces to an a_i b_j or zero. Two complete consecutive trips multiply to zero by b_j a_j=0. The remaining subquiver on 1,2,3 is acyclic, hence all sufficiently long paths vanish.

**Finite projective resolutions.** For a right simple at v, take its vertex projective, then the sum of projectives at the ends of the arrows out of v, then the sum at the ends of the displayed relations starting at v. The last map splits each relation after its first arrow. Its image is the arrow-map kernel: lift an element of the kernel to paths in the free path algebra, express their sum in the generated ideal, and split after the first arrow. A multiple u r w with positive-length u vanishes after this split in the appropriate projective. The remaining terms give precisely the asserted image. For injectivity use the b_i arrow-coordinate for a b_i a_i relation and the c_i coordinate for the c_i d h_j relations. These retain, respectively, a_i w and d h_j w for normal words w. They are all normal, and within each coordinate they are distinct. The lower terms of the deformed relations are in a_i coordinates. Thus the resolutions stop by degree two. On restriction the split algebra is free over the descended algebra and an original module is a direct summand of its scalar extension restricted back. The same upper bound holds over k.

**Radical filtration.** The sign-to-sign corner has the idempotent on the diagonal and a single surviving a_i b_j for every i,j. Its largest path length is three if i=j and two if i≠j: the complete-trip calculation lists every path with those endpoints. The split radical-graded Cartan matrix commutes with the sign exchange. Its action on the rank-one difference line over ℚ[t] is multiplication by
```
(1+t³)−t² = 1−t²+t³.
```
The three fixed coordinates cancel. This polynomial is not a unit, although every original simple has finite pd. A finite resolution over the filtered algebra therefore does not provide the polynomial inverse on this line required by the graded proof. One can see the extra initial relation concretely: multiplying c_i d h_i−a_i b_i by a_i kills its quadratic term and gives c_i d h_i a_i=0. This quartic word avoids b_i a_i, a_i b_i and the off-diagonal cubic tips, so the lowest-degree terms of the listed relations alone miss it. The example concerns the radical filtration, irrespective of alternative choices of arrow weights.

An exact QPA check on the rational split presentation gives dimension 70 and global dimension 2. The sign coordinates in the six successive radical layers of the + projective are (1,0), (0,0), (0,1), (1,0), (0,0), (0,0), and the − projective interchanges the signs. These reproduce the difference polynomial directly.

**再開点。** 二次分離軌道が一つでも、有限射影次元だけから共役差上の多項式逆元を復元することはできない。次に必要なのは、軌道内に実際に一次矢がある場合に限って高次の消去を制御する条件、または前ノート §6 の半線形写像を実際の局所化した分解で延長する補題である。この例からその延長の可否は決まらない。一般の分離ねじれは未解決のまま、今回は FDA23-045 に移った。
