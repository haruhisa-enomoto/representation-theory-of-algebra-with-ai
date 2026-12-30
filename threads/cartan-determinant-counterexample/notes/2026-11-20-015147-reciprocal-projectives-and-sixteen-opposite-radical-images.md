# Six-simple negative units with 32 and 24 ordinary fourth cyclic classes

Date: 2026-11-20T01:51:47+09:00
Agent: /root, /root/dg, /root/transport and /root/endomorphism
Status: proved/agent over ℚ, unaudited. The stated matrix ranks and determinants are verified-computationally at the specified finite points.

Two split basic rational algebras with six simples and Cartan determinant −1 have vanishing reduced cyclic homology in degrees zero through three. The first has dimension 1,517,251 and precisely 32 dimensions of its old fourth cyclic homology lift at a generic compatible class. The second has dimension 2,400,533 and the corresponding number is 24. These are dimensions of the images in the ordinary five-site algebra. They give lower bounds on the fourth cyclic homology of the full algebras. In particular both have infinite global dimension.

## Ordinary source and conventions

Use the doubled five-site algebra B with vertex algebra E. Indices are taken modulo five. A pair of like-signed arrows is legal when their colors differ. Every positive-negative pair is legal, every negative-positive pair is forbidden, and all paths of length three vanish. For a two-stage source D on B and a coefficient bimodule K[1], let L denote the kernel of projection of its reduced E-relative cyclic chains onto those of B. Write C=3I+2J for the ordinary Cartan matrix, where J is the five-by-five all-ones matrix. Use R_xy=S_x⊗e_yB and L_xy=Be_x⊗S_y. Multiplicity matrices X,Y of such right- and left-projective factors contribute XC and CY to the coefficient dimension matrix.

The starting physical coefficient core has 138 tops and 206 radical image lines. The old fourth cyclic group has 344 dimensions, distributed over expanded lengths five, six and seven in dimensions 4, 100 and 240. The original comparisons have ranks 60 and 120 in the two lower degrees. In degree three there are 240 single-coefficient targets and 64 further targets coming from pairs of diagonal tops at roots 2 and 3. The 64 pairs lift to actual dual cycles relative to B, and their ordinary differentials are explicitly known. Three coefficients first occur in degree five. [Split core and its far partners](2026-11-20-012306-eight-far-partners-and-splitting-their-action-images.md) · [Single-coefficient comparison](2026-11-20-012306-the-two-hundred-and-forty-single-coefficient-classes.md) · [Secondary pairs and scalar realization](2026-11-20-012306-a-negative-ordinary-algebra-with-four-vanishing-cyclic-groups.md)

The openings below are those of the physical +++−−− six-words. A and D designate the original word and its rotation by three arrows, while R and L designate the side of the action. Each group of four is in color order 00,01,10,11.

| Root | Layout 15 | Layout 6 |
|---:|---|---|
| 0 | AL AL AL AL | AL AL AL AL |
| 1 | AR AR AR AR | AR AR AR AR |
| 2 | DL AL AL DL | AL AR DL AL |
| 3 | AL AL AL AR | AL AL AL AL |
| 4 | AR DL DL AR | DL AR DL DL |

Each designated six-word retains its low evaluation under these rotations. In either model all low-rank and degree-three minor conditions used below define nonempty opens on the same affine space of compatible rational cochains. Their intersection contains rational points.

## One reciprocal projective factor on layout 15

Start with the original layout-15 core K₀ and adjoin

    10R₁₀ + 16R₁₂ + R₄₂ + 2L₁₀ + 5L₁₂ + 58L₁₃.

The eight new cyclic readings are due to /root/endomorphism. Only R₄₂ has a nonzero reverse fiber in the core. For a right factor the triangle e_yK₀[1]→e_yD₀→e_yB identifies the first possible relative degree-three contribution with e_yK₀⊗_B S_x. Use the opposite triangle for a left factor. At (2,4) there are eight double-run tops and no radical image. There is no degree-three trace of two external factors: no pair of right slots is reciprocal, no pair of left slots is reciprocal, and the right sources {1,4} miss the left targets {0,2,3}. Thus the eight pairings with the reciprocal tops give at most eight additional degree-three targets. The projective factors contribute nothing in lower degrees.

Write a for a primitive cobar letter, y_ab for the degree-one letter of a legal dimer with d y_ab=ab, and h_abc=y_ab c+a y_bc for a legal triple. At the R₄₂ top and its two radical layers choose letters Z,Z_a,Z_ab with

    dZ=0,        dZ_a=Z a,        dZ_ab=Z_a b−Z y_ab+t_ab.

Here we choose the projective class to have only second-radical ordinary readings t_ab. For the two positive-positive dimers starting at 2 of colors (p,1−p), let t_ab be the sum of the normalized ordinary ++−− quartet classes starting at 4 in the following list. All coefficients are +1 and all other t_ab vanish.

| p | Quartet color strings |
|---:|---|
| 0 | 0111, 1000, 1110 |
| 1 | 0100, 0101, 1011, 1110 |

For a quartet the normalized representative has its dimer at either of the first two consecutive legal bond positions, with coefficient +1 at both. These cochains are closed. If U is a reciprocal core top with ordinary third cochain f_U, correct ZU by the one-projective-letter primitives for Z f_U. For a term a h_bcd its primitive is Z_a h_bcd. For h_abc d use (Z_a y_bc−Z_ab c)d. For an all-primitive cubic abc use Z_a b c. Expanding their differentials leaves only ordinary terms. With the indicated choice of t, a summand whose first letter is y_ab contributes t_ab times its remaining two ordinary blocks, up to a common sign. Summands beginning with an arrow contribute zero. This gives eight explicit cyclic readings lifting the eight distinct projective/core pairs. [Projective lift identities](2026-11-20-012306-degree-four-ext-loops-from-reciprocal-projective-coefficients.md)

Modulo 65521 the eight rows raise the joint rank on the 344 old columns from 304 to 312. The chosen cochains are actual integral specializations of the same signed coefficient parameters as the old comparison, with rational primitives allowed in the other images. Hence the full rational connecting map onto H₃(L) is surjective generically. Its kernel has dimension 344−312=32. The long exact sequence of the full cyclic projection identifies this kernel with the image of HC₄(D,E) in HC₄(B,E).

The signed matrix C−[K₀]−XC−CY has leading minors −13, 997, 1449, 53901, −1. The full coefficient dimension is 1540 and its largest vertex-pair dimension is 354. The scalar realization gives the 1,517,251-dimensional six-simple algebra of the first assertion. [Scalar-vertex construction](2026-11-19-234613-an-ordinary-scalar-vertex-for-every-two-degree-postnikov-class.md)

## Opposite positive and negative actions

In the second construction adjoin eight private images at (1,4) and eight at (3,0). For a right-open double-run top U:1→3 with dU=h A ending in the positive arrow A, attach a right positive arrow e of the other color. Its image S has dS=Ue−h y_Ae. For a left-open double-run top H:2→0 with dH=A h beginning in the negative arrow A, attach a left negative arrow e of the other color and put dS=eH+y_eA h. These formulas square to zero and preserve the previously specified lower readings. A new far image has no primitive reciprocal trace. The earlier low relations use negative right or positive left actions, and those actions retain their earlier targets. [Physical positive and negative actions](2026-11-20-012641-exponential-simple-ext-and-positive-and-negative-action-repairs.md)

Let I be the radical image of the modified core and T its semisimple top. The connecting map HH₃(B,T)→HH₂(B,I) has rank 872 in a target of dimension 888. Indeed each original adjacent image has four legal-triple returns, and their variables are eliminated in the prior one-sided action calculation. Each new far image has two alternating three-arrow returns and two equal-color forbidden two-arrow returns. Multiplying either triple reading by the acting arrow gives a nonzero open quartet class. Multiplying a forbidden pair produces a nonzero cubic exactly when the meeting bond is also forbidden. The acting arrow occurs at a distinct color or sign on its top, so its equations do not mix with the prior ones. Exactly one two-arrow coordinate per new image survives. Also HH₁(B,I) acquires no coordinate at a far image. Hence the one-coefficient target has dimension 240+16=256.

Let r₀r₁ be the surviving equal-color return at S. On the right its color agrees with A and differs from e. The relative dual cycle is

    S r₀r₁ − U y_(e r₀) r₁.

On the left the corresponding cycle is

    S r₀r₁ + H r₀ y_(r₁ e).

The two original right-negative actions and the new positive action force every permitted f_U on a right top to be a sum of h A, with the terminal A of the specified color. The dual condition on a left top forces the form A h. These assertions can be checked on each cubic and quartet: multiplying by an acted arrow whose new bond is forbidden keeps a nonzero open class; for a quartet the surviving class has its adjacent legal dimer positions on the side away from the acting arrow. The verifier checks these conditions for every permitted word. Normalize each such representative to its factored form. In addition to a free ordinary third cochain ζ_S times r₀r₁, the right cycle has forced ordinary differential −Σ h h_(A e r₀) r₁. The left cycle has forced differential Σ h r₀ h_(r₁ e A). Both forced terms are included in the joint comparison.

The ordinary cyclic square has one coordinate for each unordered pair of reciprocal coefficient letters, with ordinary relations [Ue,V]=[U,eV]. The following ranks compare all coefficient pairs, including pairs with an image. Their difference is the number of top-top pairs. These latter pairs are independent modulo balancing because every relation contains an image. Appending the top-top first-obstruction rows to the image-action equations then leaves precisely 64 secondary directions in each layout. They are the same independently lifted diagonal pairs as in the original core.

| Layout with sixteen images | Reciprocal pairs | Rank of balancing | Top-top quotient | Rank of first obstruction on that quotient | Secondary directions |
|---|---:|---:|---:|---:|---:|
| 15 | 1484 | 990 | 494 | 430 | 64 |
| 6 | 1540 | 1025 | 515 | 451 | 64 |

On both layouts the signed evaluation at a single compatible point modulo 65521 has rank 256 on the one-coefficient targets and joint rank 320 after the 64 secondary rows. This attains the full rational target dimension. The low projection sequence therefore gives HC̃_j(D,E)=0 for 0≤j≤3 and old fourth image of dimension 344−320=24 on a nonempty rational open.

## The second signed unit and two further action tests

For layout 6, /root/transport's integer adjustment begins with the following core after the sixteen added images, in source-row order:

    14   0   3   4   0
    38  10  37  12   8
    16   0   8  34   9
    17   0  11  12  37
    45  13   2  14  16.

Add 4R₁₀+4R₄₀+4L₁₀+6L₁₂+108L₁₃. Each reverse core fiber at an added slot is zero. The right and left incidences separately have no reciprocal pair, and the right sources {1,4} are disjoint from the left targets {0,2,3}. The relative cyclic complex of these external factors consequently has zero homology through degree three. Projection to the core induces isomorphisms through degree three and a surjection in degree four. Thus all 24 old directions still lift.

The leading minors of C−[K]−XC−CY are −17, 373, 829, 73635, −1. The complete coefficient has dimension 1998 and its largest vertex-pair dimension is 560. In the ordinary scalar realization the upper-left block is the signed matrix plus 169·560 J, the last column above the diagonal is constant 13, the last row left of the diagonal is constant 13·560, and the last diagonal entry is 1. The sum of its entries gives the stated ordinary dimension 2,400,533. Cyclic homology is additive across the scalar and dg blocks of the perfect category, so the reduced groups are those already computed for D. Upper semicontinuity of finite-degree cyclic homology also gives the absolute fourth lower bounds throughout each fixed coefficient family, including special cochains.

On layout 15, add the same kind of positive right action to the eight right-open double-run tops starting at 4, with new images at (4,2). A further four can be added on the private right-open tops starting at 2 with initial positive color p=1, producing images at (2,0). Each new image contributes one radical return as above. In both cases the single-coefficient comparison is surjective. Jointly with the original 64 independent secondary rows the first change has rank 326 on 328 coordinates, and the further change has rank 326 on 332. For all compatible cochains a set of 226 target coordinates in the first layout can receive only 224 ordinary donor columns; the corresponding numbers after the second change are 238 and 232. The modular ranks attain these support upper bounds. Thus the reduced third group has dimension at least two or six, respectively. At the sampled 28-image point 68 square directions survive the first obstruction. The six-dimensional lower bound uses only the 64 with explicit lifts.

The [canonical verifier](../../../experiments/cartan-determinant-counterexample/verify_five_site_rotated_units.py) accepts `--reciprocal-arm`, `--opposite-images 16`, and `--opposite-images 16 --layout 6` for the first unit, the layout-15 comparison, and the second unit, respectively. The options `--opposite-images 24` and `--opposite-images 28` reproduce the two Hall bounds.
