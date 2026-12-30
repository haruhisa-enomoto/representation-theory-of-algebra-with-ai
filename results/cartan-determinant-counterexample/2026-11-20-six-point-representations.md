# Exceptional modules and Ext dimensions for two rational four-relation algebras

Date: 2026-11-20. Six-point calculation by /root. Marked-point normal calculation by /root/endomorphism.

The first algebra has three projectives with three arrows x and three arrows y at consecutive steps. The six evaluation pairs are the columns of [I | K], [−Kᵀ | I], where the rows of K are (1,1,1),(1,2,3),(1,4,9). The four relations annihilate these six tensors. The replay checks transverse rank four at all six points and constructs the three-term resolution on each of the twenty triple markings. The first-vertex ranks are 2 and 7; the second-vertex nonzero rank is 3. It constructs the point modules and the kernel modules M_J in QPA, checking Hom, Ext¹ and Ext² for the 36 point-point pairs, 120 triple-point pairs and 400 ordered pairs of triples. For the latter the results by intersection size are as follows. [General construction and proofs](../../threads/cartan-determinant-counterexample/notes/2026-11-20-033249-twenty-exceptional-modules-from-the-six-points-of-a-relation-plane.md)

| Shared labels | Pairs | Hom | Ext¹ | Ext² |
|---:|---:|---:|---:|---:|
| 0 | 20 | 0 | 2 | 3 |
| 1 | 180 | 0 | 1 | 2 |
| 2 | 180 | 0 | 0 | 1 |
| 3 | 20 | 1 | 0 | 0 |

The computation is over ℚ with qpa-rust 0.2.1 and SymPy 1.14.0. The first program uses QPA right modules on the opposite quiver 3→2→1, with traversal-order paths y_j x_i and the transposes of the column action matrices. It computes Ext² as Ext¹ from the first syzygy. From the repository root run

    uv run python experiments/cartan-determinant-counterexample/verify_gale_triples.py > data/cartan-determinant-counterexample/2026-11-20-gale-triples.json

The file has SHA-256 654932a8bac002f007d60404673fd63c36328a62671f6325d50a914cb4e8ac73.

The second calculation uses a different rational relation space with a distinguished point T at which x₀ and y₀ evaluate to 1. It computes on the dual modules, hence the QPA right-module quiver is 1→2→3 with traversal-order paths x_i y_j. The four input relation rows are in the output. For N=S_R T[−2], where S_R is the Serre functor, the three Ext dimensions from N to T are 0,1,5. The symbolic argument gives Hochschild cohomology dimensions 1,0,5,5 for the perpendicular at a general marked point in characteristic zero. [Marked-point calculation and proof](../../threads/cartan-determinant-counterexample/notes/2026-11-20-033249-the-hexagonal-perpendicular-of-a-point-module.md)

    uv run python experiments/cartan-determinant-counterexample/verify_point_perpendicular.py > data/cartan-determinant-counterexample/2026-11-20-point-perpendicular.json

The file has SHA-256 ac11865214b1d37d96abfb0948338b247c69825ef31a36a56b573bb238773829.
