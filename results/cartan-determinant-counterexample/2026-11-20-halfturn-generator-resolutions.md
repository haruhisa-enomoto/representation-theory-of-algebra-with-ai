# Cartan matrices, simple syzygies and graded covers of the four-axis generators

Date: 2026-11-20. Finite-scope QPA certification by /root/endomorphism. Graded integer systems and the three-sheet QPA calculation by /root/dg. Replayed by /root with CPython 3.12.11, qpa-rust 0.2.1 and SymPy 1.14.0.

The first program uses ordinary right modules over the commutative four-loop algebra over GF(2). It constructs the eleven-summand generator, both thirteen-summand generators, both fourteen-summand kernel additions, and the asymmetric and paired branch additions on the independent-square model. It computes the Hom matrix in source rows and integer determinants on the full and permutation-invariant lattices wherever defined. For the first three generators it also computes all ordinary primitive arrow multiplicities and the quotient of the diagonal endomorphism spaces by commutators. Their quivers have no loops and the zeroth Hochschild homology dimensions are 11, 13 and 13. The replay checks the kernels of module maps; its Hom-rank and splitting tests certify the recurring summands and their multiplicities. The GF(2) asymmetric fifteen-summand algebra has determinant −1 and simple projective dimensions three and infinity at the two specified branches. The paired sixteen-summand algebra has both of these dimensions three and all three determinants +1.

The second replay computes homogeneous maps for the independent-square family after deleting the regular T₄, with twelve summands, then with the additional kernel K, one further branch Y, both branches Y,gY, and the two fixed summands of the unique sign-preserving pullback. In each coefficient field it uses QPA on the three-sheet quiver. Separately, all 843 distinct degree-specific integer linear systems are reduced to zero residual equations using unit pivots. The integral calculation proves that the ranks agree over every field. On the twelve-summand algebra the ordinary determinant is 1 and the determinant at a primitive complex cube root is −2, giving cover determinant 4. With K the three values are 1, 4 and 16. Adjoining Y alone gives values −1, 2 and −4, so this ordinary negative unit has infinite global dimension over every field. Adjoining both Y and gY gives values 1, 1 and 1. Adjoining the two fixed pullback summands instead gives 1, 4 and 16.

From the repository root run

```sh
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/cartan-determinant-counterexample/halfturn_generator_resolutions.py > data/cartan-determinant-counterexample/2026-11-20-halfturn-generator-resolutions.json
uv run python experiments/cartan-determinant-counterexample/halfturn_cubic_cover.py > data/cartan-determinant-counterexample/2026-11-20-halfturn-cubic-cover-rational.txt
uv run python experiments/cartan-determinant-counterexample/halfturn_cubic_cover.py gf2 > data/cartan-determinant-counterexample/2026-11-20-halfturn-cubic-cover-gf2.txt
```

The three output SHA-256 digests in order are `6c9f0163675f57cff41ad26624470607b2cd9ea222da24f11c9c378605d20a13`, `a1008e164a1a419a41d5ce51624d5a8dbf8a5b85d0b4a135ab07afaad0fe2df8`, and `db6406e33ef88364b74ccd73ac73259bbed99afafe91a4dc9f336c6f791b77b7`. The inputs are deterministic. The splitting arguments use actual maps between the displayed modules; a bounded syzygy dimension alone is never used to infer infinite projective dimension.

## Seven pullbacks over GF(2)

For the independent-square fourteen-summand generator take every nonzero map Y→k, pair it with its half-turn, and add the distinct indecomposable constituents of the common kernel. The targeted QPA replay by /root/transport, using the same relative-cover routines, checks all seven cases and the exact paths in the [case table](../../threads/cartan-determinant-counterexample/notes/2026-11-20-050742-seven-conjugate-pullbacks-of-the-returning-branch.md). All seven break the original two-step return. Six give a different cycle from Y back to Y and leave both branch simples of infinite projective dimension. The third case gives exact projective dimension six for both branch simples and changes all three signs to +1. Only the sixth keeps ordinary determinant +1 and both sector determinants −1. Its new intermediate module has radical layers (2,5,2).

    uv run python experiments/cartan-determinant-counterexample/halfturn_generator_resolutions.py --pullbacks > data/cartan-determinant-counterexample/2026-11-20-seven-equivariant-pullbacks.json

The output SHA-256 is `317fb023b44531eaea7569900fae5b13cf09a3dc07a73fb15822df317e78fc73`. The cubic-cover replay above checks this sixth pullback over every field using its [integral direct-sum decomposition](../../threads/cartan-determinant-counterexample/notes/2026-11-20-050742-graded-covers-of-the-asymmetric-branch-and-the-fixed-pullback.md).
