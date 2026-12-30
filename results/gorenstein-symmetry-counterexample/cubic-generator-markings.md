# Bulk and cyclotomic modules on the cubic square-zero extension

Among all 4,096 subsets of twelve specified inflated modules, 1,152 endomorphism algebras have finite global dimension and the remaining 2,944 have two infinite regular injective dimensions. The [proof and precise modules](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-134349-all-4096-bulk-and-orbit-markings-of-the-cubic-extension.md) identify the deciding three local blocks.

The [verifier](../../experiments/gorenstein-symmetry-counterexample/verify_cubic_generator_markings.py) constructs the coefficient as a bound quiver over ℚ. It represents the modules by row actions and computes strict module Hom over qpa-rust 0.2.1, Python 3.12.11, on Linux x86_64. Degree-two monomials use the normal form xᵃtᵇ with tx=x²t. Removing the two terminal basis vectors outside the incoming arrow images gives the two additional bulk modules, whose decompositions are checked by ordinary module isomorphism. The local certificate gives the dimension vectors, the whole Hom table, the maps into the three cubic images and the ordered blocks. The finite/global classification uses the accompanying ideal and determinant proof.

    uv run python experiments/gorenstein-symmetry-counterexample/verify_cubic_generator_markings.py --output data/gorenstein-symmetry-counterexample/cubic-generator-markings.json

Constructing agents direct_entrance and Codex, December 2, 2026. Independent audit deferred.

## Submodule flags on the two-vertex algebra

For the two-vertex square-zero algebra with the cubic arrow and the identity arrow, every subset of the specified eighteen monomial flags gives two infinite sides. The proof uses a common eigenvalue of the Cartan matrices. Its finite input consists of eighteen rational QPA Hom profiles. The same replay checks the Hom dimensions 14, 2, 0 for the three-generator relation module used in the two-arrow classification. [Proof for the monomial flags](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-141628-connected-monomial-submodules-of-the-cubic-projectives.md) · [Proof with the relation module](../../threads/gorenstein-symmetry-counterexample/notes/2026-12-02-141628-adding-both-relation-labels-to-the-two-arrow-cubic-family.md) · Local certificate.

    uv run python experiments/gorenstein-symmetry-counterexample/verify_cubic_generator_markings.py --flag-profiles --output data/gorenstein-symmetry-counterexample/cubic-flag-profiles.json
