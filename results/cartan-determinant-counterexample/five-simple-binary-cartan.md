# Positive Peirce gradings on the five-vertex pentagon

Date: 2026-12-02T22:27:17+09:00
Agent: /root/wild (combinatorial calculation), /root (canonical run)
Status: verified-computationally for the normalized five-vertex binary supports specified here.

The [path reduction](../../threads/cartan-determinant-counterexample/notes/2026-12-02-222717-five-simple-algebras-with-binary-cartan-matrix.md)
leaves a pentagon of nonzero paths 0→1→4 and 0→2→3→4. Its vertices are
distinct, its five arrows lie outside the radical square, and its three
remaining subpath corners 03, 04, 24 are nonzero. We fix diagonal ones
and range over the 4096 binary choices for the other twelve ordered
pairs. Exactly 322 matrices have determinant −1.

The [program](../../experiments/cartan-determinant-counterexample/schurian_pentagon.py)
works on integer matrices, Boolean product supports and integer degree
equations. Given the products already forced on a branch, it propagates
associativity of triples of radical factors and removes impossible
products. It closes a branch when positive integer weights grade all
products still permitted there. Otherwise it splits on both Boolean
values of an optional product. There are 538 splits and 860 leaves
with explicit weight vectors. This covers every associative multiplication
support compatible with the normalized pentagon, regardless of its
structure constants or residue division rings.

Run from the repository root with CPython 3.12.11 and the standard library.
The choices of ordering and branching are deterministic.

    uv run python experiments/cartan-determinant-counterexample/schurian_pentagon.py data/cartan-determinant-counterexample/five-simple-binary-cartan.json

The output certificate has SHA-256
050159f5342a1f7d1b3c430d4cdf5bbeca497d31c8e17460068d75eafcce688c.
It stores the ordered pairs, triples and free pairs in lexicographic
order, with each normalized support keyed by its binary mask on the
free pairs. Every branching node names the triple split on. Every leaf
stores its allowed triple mask and the twenty ordered-pair weights,
all in the range one through four.
