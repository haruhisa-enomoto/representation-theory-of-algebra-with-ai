# Three finite-global-dimension algebras with negative numerical orbit determinant

Date: 2026-11-20T04:14:39+09:00
Agent: /root

All three algebras have a Cartan matrix with determinant +1 and determinant −1 on the sums of vertices for the permutation exchanging vertices 0 and 1. Their ordinary multiplications at the tested points do not admit this permutation. The [constructions and resolutions](../../threads/cartan-determinant-counterexample/notes/2026-11-20-041439-deformation-components-and-smooth-algebras-with-a-negative-numerical-orbit.md) work over every field.

| Dimension | Right simple projective dimensions | First asymmetric radical layer |
|---:|---|---:|
| 23 | 5, 3, 4 | 1 |
| 1149 | 7, 9, 7, 8 | 2 |
| 2503 | 9, 9, 7, 8 | 2 |

The [verifier](../../experiments/cartan-determinant-counterexample/verify_ordered_orbit_hosts.py) constructs the monomial quiver presentations over GF(2) in qpa-rust 0.2.1 and checks the three path-count matrices against QPA. It also resolves the simples of the 23-dimensional algebra in QPA. For the two larger algebras the Betti matrices use the proved decreasing-chain resolutions and the four explicitly split cancellations. The integer computation in all three cases replays the normal-path dimensions degree by degree, the unimodular Cartan inverses, the orbit determinants, and the comparison with all simultaneous consecutive cancellations. The finite test field for the QPA assertions is GF(2).

    uv run python experiments/cartan-determinant-counterexample/verify_ordered_orbit_hosts.py > data/cartan-determinant-counterexample/2026-11-20-ordered-orbit-hosts.json

The local certificate has SHA-256 `c9a1e010e486d8e18c1dd0fee35892663a2c34f8eb8f48ab1008dd1649e80ef7`.
