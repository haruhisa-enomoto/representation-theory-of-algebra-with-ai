# Two transverse curves through the moving rational point

Let p=[1:1:1] and σ=diag(1,2,3). Fix the 30-dimensional rational twisted Beilinson Frobenius algebra F, whose ordinary projectives are included in the generator. The point mark S has Beilinson dimension vector (1,1,1), and all three homogeneous coordinates act as the identity between consecutive fibres.

First take L={Y=X} and M={Z=X}, each marked by its twists 1 and 2. On L use binary coordinates [s:s:t], and on M use [s:t:s]. The Beilinson fibre at i=0,1,2 of a line mark of degree a is the space of binary forms of degree a+i−2, with a negative degree giving zero. Its arrow actions are multiplication by the indicated coordinates. Thus each of the two pairs has dimension vectors (0,1,2) and (1,2,3). The tested twists have no higher cohomology in these fibres. The two lines meet transversely at p. A nonzero iterate σⁿp lies on neither line since 2ⁿ and 3ⁿ differ from one.

For the endomorphism algebra of F, S and these four curve marks, summing the complete ordinary native Hom table gives dimension 85. The proper right injectives at S,L(1),L(2),M(1),M(2) have projective dimensions (4,3,3,3,3). Using the ordinary vector-space duals of those five representatives, the five opposite dimensions are (4,4,4,4,4). The original projective vertices have injective projective dimension zero. Both regular injective dimensions are exactly four.

Now keep L and its twists and replace M by the smooth conic C=[s²:st:t²], with intrinsic O(3),O(4). Its fibre degrees are a+2i−4 and coordinate action increases degree by two. The dimensions are (0,2,4) and (1,3,5). All three fibres have vanishing higher cohomology. A nonzero point iterate cannot lie on the conic since 4ⁿ≠3ⁿ. The conic and L meet transversely at p and at [0:0:1].

This endomorphism algebra has dimension 97. Each of the four proper curve injectives has infinite projective dimension on both sides. For Hᵢⱼ(t)=Σ_d dim Hom^d(Mᵢ,Mⱼ)tᵈ, the following are entries in the P₀ row of the indicated reciprocal transitions. The primitive order is the displayed order of the columns.

| reciprocal transition | L(1) | L(2) | C(3) | C(4) |
|---|---:|---:|---:|---:|
| H(2)⁻¹ H(1/2)ᵀ | −1/3 | 1/6 | −1/3 | 1/6 |
| H(2)⁻ᵀ H(1/2) | 11/3 | 14/3 | 20/3 | 23/3 |

Every coefficient of a finite graded projective resolution at this parameter lies in ℤ[1/2], whereas each displayed entry has odd denominator. A finite ordinary resolution of a graded injective would lift by taking minimal graded projective covers, proving the assertions. The native computation on the point and its ordinary dual produces projective dimension four in each case. Thus this variant has regular injective dimension infinite on both sides although its marked point injective has the same finite dimension as for the two lines.

The verifiers build the ordinary algebra and its five-sheet cover over ℚ, and each pairwise sum of graded Hom dimensions is checked against its native ordinary Hom dimension. The proper modules are concentrated on sheet zero, while the old projectives are concentrated in degrees 0,1, so the cover separates all occurring Hom degrees. The finite primitive calculations use native Auslander–Reiten translation and minimal right-approximation kernels on the actual modules (or their plain duals); the certificates record Hom ranks, projective multiplicities, all dimension vectors and the terminal tests. Replay the calculations from the repository root.

    uv run --with python-flint python experiments/gorenstein-symmetry-counterexample/verify_transverse_curves.py lines --verify data/gorenstein-symmetry-counterexample/transverse-line-certificate.json
    uv run --with python-flint python experiments/gorenstein-symmetry-counterexample/verify_transverse_curves.py conic --verify data/gorenstein-symmetry-counterexample/transverse-conic-certificate.json

[Native verifier](../../experiments/gorenstein-symmetry-counterexample/verify_transverse_curves.py) · Two-line certificate · Line and conic certificate

## Three or more lines through the same point

Use the rational point p=[1:1:1], σ=diag(1,2,3), and the 30-dimensional rational twisted trivial extension F of the Beilinson algebra. Mark the height-one and height-two point modules S,E₂ and the twists O(1),O(2) of each of the three lines

    L: Y=X,     M: Z=X,     N: X+Y=2Z.

All pairwise intersections are transverse and equal p. For k≠0 the orbit point [1:2^k:3^k] lies on none of the lines. For N, if k≥1 then 1+2^k<2·3^k; if k≤−1 then its left side exceeds 1 while the right is at most 2/3.

Write G for the sum of the three original projectives and these eight proper marks, with H=End_F(G). The native 11×11 ordinary Hom table gives dim H=145. In the order S,E₂ followed by the two twists on L, then M, then N, the projective dimensions of the eight right injectives are

    3, 4, 3, 3, 3, 3, 3, 3.

Each of the eight left injectives has projective dimension 4. The three old injectives on either side are projective. Both regular injective dimensions are exactly 4.

For each line use binary coordinates s,t, with the restrictions of X,Y,Z respectively (s,s,t), (s,t,s), and (s,2t−s,t). The three Beilinson fibres of a line mark of twist a are the binary forms in degrees a−2,a−1,a, omitting negative degree. These sheaves have no higher cohomology at the indicated twists. Thus the line dimensions are (0,1,2) and (1,2,3). Arrow matrices are ordinary multiplication by the displayed linear forms. The height-two point module has three equal fibres of dimension 3, with the two coordinate actions obtained from the dual degree-less-than-two local algebra. These choices are fixed in the replay.

The verifier constructs F and its five-sheet cover exactly with native QPA. Sums of the five homogeneous Hom dimensions reproduce every ordinary Hom dimension. At t=2,3,5 both reciprocal graded Cartan tests have no denominator witness. The finite primitive dimensions come from complete minimal relative resolutions on the original right modules and on their ordinary vector-space duals. All proper and projective multiplicities, the Hom/radical ranks, and the kernel dimension vectors are included in the certificate. The point and line resolutions reach their terminal direct sums by degree four on each side. Replay both the Cartan tests and all sixteen proper primitive computations with

    uv run --with python-flint python experiments/gorenstein-symmetry-counterexample/verify_transverse_curves.py three-lines --verify data/gorenstein-symmetry-counterexample/three-lines-certificate.json

At heights three and four, every one of the eleven and fourteen proper opposite injectives, respectively, has projective dimension four. The generator in each case contains all h point truncations and both twists on h+1 lines. The algebras have dimensions 251 and 425. Each certificate records every relative kernel. Three-line certificate · Height three · Height four

    uv run --with python-flint python experiments/gorenstein-symmetry-counterexample/verify_transverse_curves.py pencil --height 3 --jobs 4 --verify data/gorenstein-symmetry-counterexample/balanced-pencil-h3.json
    uv run --with python-flint python experiments/gorenstein-symmetry-counterexample/verify_transverse_curves.py pencil --height 4 --jobs 4 --verify data/gorenstein-symmetry-counterexample/balanced-pencil-h4.json

The [uniform proof](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-085119-resolving-all-injectives-with-lines-through-the-moving-point.md) applies at every height. For the twists 1 and 2 the [Cartan calculation](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-085119-the-number-of-lines-and-the-graded-cartan-obstruction.md) also gives infinite global dimension. Run the nine finite symbolic checks with `uv run python experiments/gorenstein-symmetry-counterexample/verify_pencil_line_count.py`.

## Computational records for the moving-point search

The following local JSON files contain the exact inputs and output of the computations reported alongside the moving-point construction.

- Point tower and local resolutions — moving-point-tower.json, point-adr.json.
- Pencil in the exterior corner — singular-pencil.json.
- Nine bundle and shift choices — phased-repairs.json.
- Shifted triple and its ordinary dual — shifted-triple-resolutions.json, direct-dual-triple.json.
- Three ideal sheaves — ideal-point-repair.json.
- Periodic point modules — periodic-point-jets.json.
- Line and conic resolutions — transverse-line-certificate.json, transverse-conic-certificate.json, three-lines-certificate.json.
- Opposite resolutions in the line pencil — balanced-pencil-h3.json, balanced-pencil-h4.json.
