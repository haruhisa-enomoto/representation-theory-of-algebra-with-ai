# Two connecting classes on the special fibre of the seven-relation pencil

Date: 2026-12-02T19:44:03+09:00
Agent: Codex

The [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_singular_phantom_pencil.py) constructs the rational special fibre with third relation b₅a₄ and uses QPA right row matrices for the opposite of the left algebra. It checks the dimension 25 and simple projective dimensions 2,1,0. For the fifteen listed source–target pairs it computes Hom and Ext¹ in qpa-rust 0.2.1. Ext² follows from the projective Cartan matrix and the verified global dimension. The exact class action is the inverse Serre matrix and the middle rank-one summand has nonzero eigenvalue 53. It also computes the three-term inverse Serre image of the (0,1,4) module used for the indecomposable realization. Its only nonzero cohomology is the degree-two module of dimension (24,77,221). The finite calculation checks the two parameters z=0,1. The pencil, lifting and cone arguments are given in the [construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-194403-an-ordinary-transfer-detects-which-cone-lifts-across-a-singular-fibre.md).

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_singular_phantom_pencil.py > data/gorenstein-symmetry-counterexample/singular-phantom-pencil.json
```

Expected output SHA-256 with qpa-rust 0.2.1 is `b7942870eaa61bb67305df82ed08233028f0519e64d0b466232d57cd029db7ad`.

The same verifier checks the 24 Hom/Ext¹ pairs for a second hyperplane and edge, including their nonsplit (3,2,1) extension. Its endomorphism ring is Q and its first self-Ext is one-dimensional. For the two further constructions run

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_rank_three_pencil_detector.py > data/gorenstein-symmetry-counterexample/rank-three-pencil-detector.txt
uv run python experiments/gorenstein-symmetry-counterexample/verify_three_layer_pencil_brick.py > data/gorenstein-symmetry-counterexample/three-layer-pencil-brick.json
```

The [rank-three calculation](../../experiments/gorenstein-symmetry-counterexample/verify_rank_three_pencil_detector.py) finds two ten-minor determinants −384 and −42024960 by rational linear algebra. It constructs the (9,3,0) source and its nonsplit extension of dimension (9,4,1) and computes their Hom and Ext groups with qpa-rust 0.2.1. The output SHA-256 is `84fb5617e6d642903e7e4702cc1d718f8ca04bce319d317992e23aebd9ec8934`. [Construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-201602-a-nine-dimensional-source-that-joins-the-fixed-edge.md).

The [three-layer calculation](../../experiments/gorenstein-symmetry-counterexample/verify_three_layer_pencil_brick.py) builds both ordinary bricks with the specified off-diagonal action. The two individual Yoneda products have rank three, and their combined image still has rank three. On the selective brick N of dimension (4,5,4) it verifies dimensions 1,24,12 for Hom, Ext¹, Ext² into itself. Both thin X modules have just one Ext² into N. The proof determines the induced maps on these one-dimensional spaces. The rational output SHA-256 is `2961870790829946f67d7818254712d48f8f97d2ea5a7421f2dac235061995a5`. [The product cancellation and the chosen maps](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-201941-a-selective-three-layer-brick-by-cancellation-of-two-yoneda-products.md).

The four additional rational minors for the [adjoint and its two replacements](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-04-131154-the-adjoint-for-all-actions-on-the-three-layer-table-and-two-replacements.md) are −4, 432, 357437214720 and −315/2, in the order of the path, plane, E-to-F and N-to-F tests. Their computation uses the fixed special fibre above, Python 3.12.11, SymPy 1.14.0 and qpa-rust 0.2.1. The matrices, row and column selections and their uses in the Hom bounds are given in the note. Codex replayed this finite calculation on 2026-12-04.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_rank_three_pencil_detector.py --brick-action > data/gorenstein-symmetry-counterexample/brick-action-minors.txt
```

The output SHA-256 is `bf314abf026133325d9c5be2b154d5d6245a9b7e8d18db62255c7e2ed274d68b`.

The [experiment with one, two and three input arrows](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-04-140035-one-and-two-arrow-factorizations-and-three-arrow-returns.md) uses four further pairs of minors on the same rational special fibre. In label order their values are (−4,4), (24,−24), (−96,96) and (−96,112). A polynomial relation gives the constant pairing 6. The verifier also checks the specific projective presentation with kernel (0,0,1), quotient (2,5,12), image (1,1,1), and kernel (1,4,11) for the induced map to X₁. The two endomorphism dimensions are one and the Hom and first Ext from the quotient to L vanish. The implementation constructs modules as QPA right quiver representations with the previously fixed traversal-order paths. The run used Python 3.12.11, SymPy 1.14.0 and qpa-rust 0.2.1 over ℚ.

```sh
uv run python experiments/gorenstein-symmetry-counterexample/verify_rank_three_pencil_detector.py --selector-checks > data/gorenstein-symmetry-counterexample/selector-arrow-tests.txt
```

The output SHA-256 is `decaed825355e4f87abb27c89f0c1b36aa611dc8b88283e47f97e5cf3b05a1f3`.
