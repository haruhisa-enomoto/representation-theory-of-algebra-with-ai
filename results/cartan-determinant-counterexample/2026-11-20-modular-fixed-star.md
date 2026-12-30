# A negative fixed algebra over GF(2) and GF(3)

Date: 2026-11-20. Construction by /root/dg, computations by /root.

The host quiver has center c, with four and three incoming arrows from the two outer vertices, and three and eight outgoing arrows to them. All paths from c of length two vanish. The cyclic generator acts by unipotent Jordan blocks of sizes (2,2) and (3) on incoming arrows, and (3) and (2,2,2,2) on outgoing arrows. It has order four in characteristic two and order three in characteristic three. Products of arrows are in traversal order. [Construction and obstruction](../../threads/cartan-determinant-counterexample/notes/2026-11-20-033839-negative-fixed-algebras-and-composition-through-heredity-centers.md)

In both cases the host has dimension 98. QPA computes right simple projective dimensions (2,1,1) in vertex order (c,1,2). In the four spaces of returning paths the invariant dimensions are the rows (4,16),(3,8). Products of individually fixed arrows leave a complement of dimensions (2,8),(2,4). Those complementary paths are annihilated by every positive-length path on either side. The fixed algebra therefore has the presentation on the fixed arrows plus one arrow for each complementary basis element; all length-two products touching a complementary arrow vanish, as do the old relations at c. Its dimension is 42. Its path dimension matrix in source rows is

    [1  1   4]
    [2  5  16]
    [1  3   9].

This has determinant −1. Each complementary loop supplies a simple direct summand of the radical of its own right projective: all products starting with that loop vanish and the other path-basis components span a complementary submodule. Thus that simple recurs in its first syzygy and has infinite projective dimension. This last statement is a direct proof; no resolution cutoff is used to infer infinitude.

The [replay](../../experiments/cartan-determinant-counterexample/verify_modular_fixed_star.py) computes the invariant dimensions as kernels over the two prime fields, constructs both quiver quotients in qpa-rust 0.2.1, checks their dimensions and Cartan matrices, and resolves the three old right simples. It uses SymPy 1.14.0. In the conventional simples-by-projectives ordering for right modules the Cartan matrices transpose the path matrices; the determinants agree.

    uv run python experiments/cartan-determinant-counterexample/verify_modular_fixed_star.py > data/cartan-determinant-counterexample/2026-11-20-modular-fixed-star.json

The recorded output has SHA-256 be2ec69f696c55a2a79bf46a79f19b06babe893b3c2fd927818252aac1aa5fba.
