# Ordered radical layers and two-sided polynomial kernels

Date: 2026-11-20. Algorithms by /root/endomorphism and /root/transport. Replayed by /root with CPython 3.12.11 and SymPy 1.14.0. Both computations are deterministic.

The first replay concerns two explicitly listed deformations of the ordered four-vertex algebra. It counts increasing paths using source rows, reduces all descending triples with a formal parameter and computes radical depth from the longest nonzero expansion. There are 604 and 636 critical triples. Every diamond resolves at zero. The dimensions are 2,503 and 3,252, and the longest descending chains give global-dimension bounds of nine. In the first nonzero fiber the dimensions of the two diagonal second layers are both four. In the second example the full first and second layers respect the leaf transposition but its third-layer diagonal entries are eight and four. The replay also checks the interval restrictions on linear outputs in the 39-letter presentation. These are integer word and dimension computations, valid after specialization over any field by the normal-basis proof.

The second replay concerns the fully doubled eight-return path model. It works over the integer polynomial ring in y=−t. All 29 right and 41 left ordered elementary operations have positive integral multiplicities. Both null lines have the specified characters at all six roots. Their product in the complementary line is −1/8 modulo 1−2y². The first radical layer commutes with the exchange. Two entries of the second are zero and two. The program uses exact polynomial arithmetic and does not sample roots.

From the repository root run

```sh
uv run python experiments/cartan-determinant-counterexample/ordered_radical_layer_deformations.py > data/cartan-determinant-counterexample/2026-11-20-ordered-radical-layer-deformations.json
uv run python experiments/cartan-determinant-counterexample/two_sided_kernel_packets.py > data/cartan-determinant-counterexample/2026-11-20-two-sided-kernel-packets.txt
```

The respective SHA-256 digests are `29ebdf8cd6325696757755dbec3c2b93ae1a5d23f18c798993ad8332f595066c` and `bbbcf4bcd8535dd1ce1303719be54990e58ac028ff881d694454a8279d659627`.
