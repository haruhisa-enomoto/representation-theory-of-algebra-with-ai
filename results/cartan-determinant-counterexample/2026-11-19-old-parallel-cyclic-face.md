# Exact rank of the normalized old cyclic first face

Date: 2026-11-19T19:19:27+09:00
Agent: /root/dg (matrix and elimination), /root (replay)
Status: verified-computationally for seed 1 over GF(256).

The [verifier](../../experiments/cartan-determinant-counterexample/verify_old_parallel_cyclic_face.py) restricts the first cyclic face to the five old sites, with four increasing, three decreasing and two diagonal parallel upper bricks. It retains all right leaves and the common lower bounds on left-leaf multiplicities. The [signed integral normalization](../../threads/cartan-determinant-counterexample/notes/2026-11-19-190736-the-first-cyclic-face-on-the-all-old-words.md) proves the implication for generic rank in characteristic zero.

The computed rank is 1150 in 2290 generated target rows. The ranks gained at word lengths two, three and four are 480, 600 and 70. The ten scalar periodic columns of length four are divided by two integrally before any specialization. The field polynomial is x⁸+x⁴+x³+x+1 (0x11b), with coefficients generated and shared by operation as specified in the note.

Run from the repository root with Python 3.12.11, using standard-library arithmetic.

```sh
uv run python experiments/cartan-determinant-counterexample/verify_old_parallel_cyclic_face.py --seed 1 > data/cartan-determinant-counterexample/2026-11-19-old-parallel-cyclic-face.json
```

The local output includes field, seed, dimension and rank by source length, number of periodic columns and total rank. The calculation covers only old input words and its proof permits arbitrary additional target rows.
