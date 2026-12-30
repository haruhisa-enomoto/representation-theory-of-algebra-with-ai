# Radical layers for mixed relations on two forward paths

Date: 2026-11-20T04:23:02+09:00
Agent: /root and /root/endomorphism

The quiver has a single arrow C and a longer path P from u to v, and r private paths Fᵢ from v back to u. Products are in traversal order. The relations are FᵢC=0 and PFᵢ=CFᵢ. The [path-basis calculation](../../threads/cartan-determinant-counterexample/notes/2026-11-20-042302-orbit-girth-and-equal-polynomial-cokernels-for-smooth-and-singular-path-algebras.md) gives global dimension three over every field, including all independent return and forward lengths in the stated family.

| Field | Returns | Length of P | Length of Fᵢ | Dimension | Radical-layer determinant |
|---|---:|---:|---:|---:|---|
| ℚ and GF(2) | 1 | 2 | 1 | 16 | 1−t²+t³ |
| GF(2) | 7 | 2 | 1 | 70 | 1−7t²+7t³ |
| GF(2) | 4 | 3 | 1 | 75 | (1−2t²)² |
| GF(2) | 4 | 4 | 2 | 424 | (1−2t³)² |

The [verifier](../../experiments/cartan-determinant-counterexample/verify_mixed_radical_layers.py) constructs each quiver quotient in qpa-rust 0.2.1, computes the radical composition series of each right projective, and checks its matrix polynomial and determinant. In each case the right simples have a nonzero third syzygy and all fourth syzygies vanish. The local certificate includes every layer, the ordinary Cartan matrix and the syzygy dimensions. Its SHA-256 is `2b02effbef7d696e22703f5ebb9227528a27b458741e23491e9d536d5d615050`.

    uv run python experiments/cartan-determinant-counterexample/verify_mixed_radical_layers.py > data/cartan-determinant-counterexample/2026-11-20-mixed-radical-layers.json
