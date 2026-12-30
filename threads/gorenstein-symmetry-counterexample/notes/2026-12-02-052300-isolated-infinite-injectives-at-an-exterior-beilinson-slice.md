# A global-dimension-two exterior slice and an almost-split repair

Date: 2026-12-02T05:23:00+09:00
Agent: Codex finite_side
Status: proved/agent. Independent audit and owner check pending. Finite calculations are identified separately.

Work over Q, with ordinary right modules and ordinary composition in E=End_R(G). Let L be a positive multiple of three, G₀=C_L×C₂ and assign exterior letters the grades

    x=(1,0), y=(1,1), z=(−2,1).

The graded cover R has a vertex at each grade and the three exterior arrows at each vertex. The eight ordered square-free words based at each grade give dim R=16L. A symmetric trace sums coefficients of xyz over the vertices. Each monomial has a complementary word ending at its starting vertex and the pairings in opposite orders have the same sign. Let B retain the arrows between length layers 0→1 and 1→2, the first coordinate taken modulo three. The nonwrapping paths form a subalgebra. The wrapping paths form a square-zero ideal, since two wraps require path length at least four. The complementary-word pairing identifies the wrapping ideal with DB as B-bimodules. Hence R=T(B). The directed three-layer algebra B has global dimension at most two. The quadratic relation x² yields a nontrivial second syzygy over B, proving equality. Its dimension is 8L.

Let U_i=e_(i,0)R/(xR). Its basis, in increasing ordinary exterior degree, is 1,y,z,yz. Its radical-square action is nonzero. Multiplication by x identifies Ω_R U_i with U_(i+1). A map U_i→U_j is completely determined by the image of the top generator and the degrees give

    dim Hom(U_i,U_j)=1 if j=i or j=i+1, and zero otherwise.

The second map sends top to socle. All projective factorizations between these modules vanish because an element annihilated by x in a free module belongs to the x-ideal, which acts by zero on every U_j. Thus all U_i are pairwise nonisomorphic bricks, and Ω has orbit length L. Dualizing reverses syzygy on the labels, since R is Frobenius.

For marks i≡0 modulo three the whole U_i is inflated from B. Its projective resolution over B has one projective in each degree 0,1,2, with heads at (i,0),(i+1,0),(i+2,0). The two differentials are the x-arrows. They annihilate after testing against any similarly placed U_j. Thus Ext¹_B(U_i,U_j)=0 and Ext²_B(U_i,U_j)=Q exactly when j=i+3. These are genuine degree-two classes. In particular at L=3 a single U has Ext¹_B(U,U)=0 and Ext²_B(U,U)=Q.

## Exact primitive dimensions in the finite family

For G=R⊕(sum U_i at a nonempty set I of marks), H=Hom_R(G,−), write I_N=D Hom_R(N,G) for the right E-injective of a summand N. The classical presentation from a minimal projective presentation of N gives Ω_E² I_N=H(τ_R N)=H(Ω_R² N) for each nonprojective indecomposable N. Explicitly dualize 0→Hom_R(N,G)→Hom_R(P₀,G)→Hom_R(P₁,G) and identify the dual Hom terms with H(P_j) by symmetry. The result is minimal since P₁→P₀ is radical and no projective summand in its kernel can split in P₁. The old injectives indexed by eR are projective. Minimal right add(G)-approximations compute the subsequent syzygies via H. Finite relative dimension is the number of nonprojective steps before reaching add(G). In particular H reflects membership in add(G) since G contains R.

Suppose no two marks are adjacent. For a mark i and its next clockwise mark i+d, the target U_(i+2) traverses U_(i+2),…,U_(i+d) using ordinary projective covers. For every intermediate U_k both k and k−1 are unmarked, so no proper mark maps into it. The last U_(i+d) is marked, hence pd I_(U_i)=d. For one mark the cyclic gap is d=L. For two marks spaced by 2 the second syzygy being already marked gives pd two. On the opposite algebra the same proof uses the preceding gap. Consequently both regular dimensions equal the maximum gap. For L≥9 with marks {0,3}, all old dimensions vanish and one obtains

    dim E=16L+18;    right marked pds (3,L−3);    opposite (L−3,3).

Thus a directed Ext² linking the two summands in their common slice can create an unbounded discrepancy at a specified primitive. The maximum comes from opposite ends of the same gap.

## A pair of distinct infinite primitives

Take L=9 and mark {0,1,3}. The new U₁ is the first R-syzygy of U₀ and crosses the cut defining B. The ordinary extension has dimension 172 by summing Hom on the 18 old and three new summands. For the new labels (0,1,3) the right E-injective projective dimensions are (∞,2,6), and on the opposite they are (6,∞,2). The finite entries follow from the explicit forward and backward chains in the preceding proof. Only right U₀ and opposite U₁ encounter the exceptional pair of adjacent marks. The Cartan test below proves infinity.

There is a particularly natural targeted repair. Let W be the kernel of the right approximation

    P₂ ⊕ U₁ → U₂,

given by the ordinary projective cover and the top-to-socle map U₁→U₂. Projecting to U₁ identifies W as a nonsplit extension 0→U₃→W→U₁→0. In ordinary exterior degree give the U₃ submodule generator degree 1 and the U₁ quotient generator degree 2. The y,z arrows are the regular exterior actions on the two respective blocks; x sends the top of the U₁ block to the socle of the U₃ block, up to a nonzero sign. This follows by lifting the socle image yz to the free cover: multiplying it by x gives the free socle xyz. Each of the eight supporting vertices has dimension one. The nonzero arrows connect the support, so End_R(W)=Q.

This is the classical almost-split middle term for U₁. In the symmetric stable category Serre duality is Ω. Every nonzero map U₁→ΩU₁ represents the trace functional on its one-dimensional stable endomorphism algebra. It is therefore the almost-vanishing map concluding its almost-split triangle. For the finite tests one can dispense with this identification. Applying stable Hom to the triangle U₃→W→U₁→U₂ gives

    stable Hom(W,U_k)≠0 exactly at k=1,4;
    stable Hom(U_k,W)≠0 exactly at k=0,3,

all four spaces of dimension one. For the first calculation, the identity maps at k=2 and k=3 give isomorphisms onto the nonzero top-to-socle spaces, and all other terms follow from the orbit Hom rule. The second identity follows by symmetric Serre duality, or by applying the other Hom sequence.

Let E'=End_R(R⊕U₀⊕U₁⊕U₃⊕W). Its dimension is 192. All old injectives remain projective. For (U₀,U₁,U₃,W) the right E'-injective pds are (3,2,6,∞), and the corresponding opposite values are (6,∞,2,∞). For U₀ the above map onto U₂ stays a right approximation since W has zero stable Hom to U₂, and its kernel W is now marked. U₂ is unmarked, nonprojective, so the relative dimension is exactly one. For U₃ the unmarked targets are 5,6,7,8, on none of which W has a stable map. Opposite U₀ traverses 7,6,5,4 and none of these has a stable map to W. The two entries of value two have their second syzygies marked from the start. Thus the original opposite failure survives the correction, and only the newly introduced W obstructs the finite side.

## Completing the almost-split orbit

Translate W to obtain W_k, the middle term of the sequence 0→U_(k+2)→W_k→U_k→0. Then Ω W_k≅W_(k+1), by applying the stable equivalence Ω to the almost-split triangles and taking their indecomposable middle terms without projective summands. Add all W_k to the generator. Each W-indexed injective has projective dimension two, since its second syzygy is indexed by W_(k+2). For any unmarked U_k the surjection W_k→U_k is right almost split. Every map from the generator therefore factors through this surjection, and the relative syzygy is U_(k+2). In the opposite orientation one steps by −2. In either case the progression launched from a mark i returns to i or meets another mark first. Thus both regular injective dimensions are finite, with exact point degrees obtained by counting these steps starting at i±2. This applies for even L as well, regardless of the two orbits of addition by 2.

At L=9 with the three marks 0,1,3, the resulting ordinary algebra has dimension 388. The right point dimensions are (6,2,4) and their opposite dimensions are (4,6,2); the nine remaining proper primitives have dimension two in both orientations. This gives the endpoint of the specific repair. Completing the orbit removes the newly created obstruction and the original opposite obstruction together.

## The exact obstruction at 2

Use the graded Hom Cartan matrix C(t) whose row is the source summand and whose column is the target. A matrix entry is the sum of t^d weighted by dimensions of homogeneous maps of shift d. Its columns are graded dimensions of right E-projectives. The columns of C(t⁻¹)^T are those of right E-injectives. An ordinary finite projective dimension also gives a finite graded projective resolution: a graded projective cover is an ungraded projective cover because all primitive identities live in degree zero and the radical is homogeneous. This applies even when chosen shifts generate both positive and negative homogeneous map degrees. One can also use the semisimple quotient, concentrated in degree zero, to lift a basis for the top. Therefore every column of C(2)⁻¹ C(1/2)^T corresponding to finite pd belongs to Z[1/2] in every entry. On the opposite one replaces C by its transpose.

The old block is C_R(t)=∏_(v=x,y,z)(1+tP_v), with P_v the permutation matrix adding the grade of v. The old-to-new columns A(t) give the graded dimension vectors of the proper modules. By symmetric trace of degree three the new-to-old block is t³ A(t⁻¹)^T. The fourth block B(t) is the graded Hom between the proper summands. The verifier computes its coefficients by ordinary native QPA Hom bases grouped by homogeneous shift. All proper modules used in the two L=9 pole cases are thin on their supporting vertices; homogeneous projection is done separately in each degree.

For the dimension-172 case the new-by-new block of C(2)⁻¹ C(1/2)^T is

     8/7      0      8
       2      0      0
     1/7    1/2      0

and the corresponding block for the opposite algebra is

       0       2     0
       0     8/7   1/2
       8    16/7     0.

For dimension 192 the same two blocks are

       0      0     8    −144/7           0      2     0       0
       2      0     0         0           0      0   1/2       0
       0    1/2     0         0           8  144/7     0    36/7
    −1/2      0     0        −8           0    −32     0      −8.

In every claimed infinite column one entry has reduced denominator seven.

In this test there is a general restriction on retaining the opposite witness during a repair. For a finite square Laurent matrix C(t) over the integers with nonzero determinant, suppose C(t)⁻¹ C(t⁻¹)^T is integral Laurent. Its determinant is det C(t⁻¹)/det C(t); the numerator and denominator have the same width and reversed edge coefficients. A Laurent quotient is therefore a monomial, with coefficient ±1 by reciprocity. Its matrix inverse is integral Laurent too. Applying t↦t⁻¹ identifies that inverse with the opposite transition. An opposite non-Laurent entry thus forces a non-Laurent entry somewhere on the proposed finite side. The 192-dimensional construction relocates that failure while repairing the original exceptional primitive. The same image obstruction works even for singular graded Cartan matrices, by [stabilization of the column spans](2026-12-02-054400-the-two-graded-cartan-image-tests-are-equivalent-even-for-singular-matrices.md).

The supplied script reconstructs the ordinary bound algebras, points and W over Q and checks the finite relative data, dimensions, the degree-two visible Ext classes and the exact rational matrices. No depth cutoff is used to infer infinity.

[Exact calculation and reproduction commands](../../../results/gorenstein-symmetry-counterexample/exterior-beilinson-slice.md).

## All 512 partial repairs

Use the length-nine rational exterior cover R and the modules U_i, W_i defined above. Write

    E_J=End_R(R⊕U₀⊕U₁⊕U₃⊕⊕_(i∈J)W_i),  J⊆Z/9.

Exactly 361 choices have both regular injective dimensions infinite. For the other 151 choices both regular injective dimensions are finite, with the following complete distribution.

| Common regular dimension | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Number of choices | 2 | 46 | 44 | 29 | 14 | 13 | 1 | 1 | 1 |

Every infinite case already has a primitive injective on each side failing the graded Cartan test at t=2. On every choice which passes that test, we obtain the exact projective dimensions separately for every primitive injective on both sides, through finite terminating sequences of relative approximations. In this family an opposite infinite primitive cannot survive after all graded Cartan obstructions have disappeared. No bound on the initial depth of an unresolved resolution is used to assert infinity.

For the preliminary screening, grade the summands by their indicated exterior degrees and compute the 512 pairs of Cartan matrices by taking principal submatrices of the 30-by-30 matrix for all nine W_i. Its 18 old columns in the Cartan transition are 2⁻³ times the corresponding unit vectors. For the selected proper indices write D=B−C_no C_oo⁻¹ C_on for the Schur complement, with B the proper-by-proper block. The lower part of the proper columns is

    2⁻³ I + D⁻¹(B(1/2)^T−2⁻³ B(2)).

The upper part is −C_oo⁻¹ C_on times the second summand in this expression. The opposite computation transposes the input Cartan matrix before taking the Schur complement. A reduced denominator with an odd prime in a column proves infinite ordinary projective dimension of that injective. The machine-readable record contains one exact entry per side per infinite case.

For each arithmetic survivor, use the rational minimal right add(G)-approximation on each side. The initial targets for the proper marks are U_(i+2), W_(i+2), and are shifted by −2 after dualizing. We recognize actual kernels, and direct summands of kernels, by comparing with the following modules. Define M_i^h using h blocks U_i,U_(i+2),…,U_(i+2h−2), taking the y,z actions inside the blocks. The x-arrow sends the top generator of each block to the yz-socle of the next. The final x-arrow is zero. These choices give U_i=M_i^1 and W_i=M_i^2. Split summands are certified by ordinary QPA maps whose composite is an isomorphism. The inclusion's cokernel gives the complementary summand. Unidentified kernels, missing certificates and nonprojective cycles are program errors in the finite verification. Each walk of kernels reaches a chosen summand or a projective, proving termination. We only use finitely many shapes M_i^h in the computational test. Their adequacy for these cases is checked at every step.

There is a reason for the simple form of the kernels. In the parity-zero corner, where e is the sum of the nine even primitive idempotents, eRe has the basis 1,x,yz,xyz at each vertex. In terms of a=x and b=yz its quiver is the cycle with a_i:i→i+1 and b_i:i→i−1. Each aa and bb vanishes and the two length-two returns ab and ba agree. This is a Brauer graph algebra. Orbit points and their almost-split middle terms are free over the exterior subalgebra on y,z (taking the graded cover in this statement), and every free generator has even auxiliary parity. For a target of this form, the proper summands in a right approximation have the same property. Projective covers use only even vertices and are free over this subalgebra, with generators 1 and x. The approximation sequence splits after forgetting the action of x because its target is projective over the y,z subalgebra. Its kernel is therefore again free with homogeneous generators of even auxiliary parity. This includes minimal graded approximations by deleting redundant summands of a full approximation, with projective maps through a projective cover.

On a free module of this type x acts, with respect to the exterior sign on the two odd letters, by a homogeneous matrix with entries in the span of 1,yz. An invertible scalar entry in the action induced on free generators modulo (y,z) splits off a projective R-summand. Indeed the generator and its x-image then form two independent free generators over the exterior y,z subalgebra, giving an injective copy of the appropriate R-projective, which splits by self-injectivity. After all such cancellations every entry is a multiple of yz. The remaining matrix sends a free generator at i to yz times one at i+2. It lowers the ordinary exterior degree of the free generator by one, so is nilpotent. Its graded Jordan chains give the modules M_i^h above (choose homogeneous bases in the kernels and images of its powers). This explains why finite-length pieces can be recognized without decomposing arbitrary rational representations of a wild algebra. The terminating calculations use native module maps and do not require the general normal form.

The [verification commands](../../../results/gorenstein-symmetry-counterexample/exterior-beilinson-slice.md) include the full subset calculation under the option `--partial`. The compact JSON is ordered by the nine-bit mask of J. A finite row records the exact marked lists on both sides; an infinite row records two triples giving the row, marked-column position and reduced rational entry of the obstructions. Every old primitive has projective dimension zero as an injective.

## Adding modules on the other parity sheet


Take the length-nine exterior cover described above. For each of the 172- and 192-dimensional endomorphism constructions separately, adjoin one new indecomposable summand to its generator. The first 23 possibilities below all have infinite regular injective dimensions in both orientations.

1. Take one of the nine odd-sheet points U_(j,1), defined as the cyclic projective quotient by x.
2. Take a nonsplit extension between one of the three original points U_(i,0), i=0,1,3, and an odd-sheet point. In each of the two orders use either y or z as the value of x on the lifted generator. This gives twelve possibilities.
3. Take either of the two fork extensions joining two of the even points to one odd point by both a y and a z value. In the first construction the values of x on the even blocks (0,0) and (3,0) are respectively z and y in the odd block (3,1). In the second the odd block (0,1) maps by the ordered pair (y,z) to the even blocks (0,0),(3,0).

Here an arrow between blocks A and B with value l∈{y,z} sends the top of A by x to l in B. Give each block the regular right exterior action of y,z. Anticommutativity determines x on its radical: (u v)x=−(u x)v for v=y,z. All values of x on terminal blocks vanish. These formulas satisfy the bound quiver relations and realize the indicated ordinary module.

The cyclic and parity degrees force a y-value from a block at (i,w) to one at (i,1−w) and a z-value to one at (i+3,1−w). Consequently no fixed pair of source and target blocks in this cover supplies a two-dimensional scalar space. For a fixed common source or common target the two fork patterns above are exactly the ones involving two distinct original even marks and both letters. Scaling the two distinct arms normalizes the nonzero coefficients independently. Every resulting additional module has endomorphism algebra Q, checked from its Hom space.

For each of the 46 algebras, the degree-two specialization of the Hom Cartan transition has a reduced denominator with an odd factor in a marked injective column on each side. This proves both ordinary regular dimensions infinite without an indeterminate homological-depth search. The exact rational witnesses and primitive indices, separately for each case, are in the [computation record](../../../results/gorenstein-symmetry-counterexample/exterior-beilinson-slice.md). The check is limited to these single additions and common-source or common-target linear extensions. It leaves more general odd-sheet configurations open.
