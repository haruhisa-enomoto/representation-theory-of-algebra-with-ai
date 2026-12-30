# Three-level quivers with at most three middle vertices

The finite calculation closes the monomial part of the proof of Démonet's conjecture for a split quiver with consecutive levels S→M→T and |M|≤3. The two outer sets have arbitrary size. The [proof](../../threads/brick-semibrick-bicompact/notes/2026-11-27-211100-three-level-algebras-outer-roots-and-middle-factorizations.md) reduces a quotient-minimal counterexample to the labelled tables tested here, including the bound of thirteen vertices. It treats nonmonomial relations and the smaller cycle ranks separately and explains why the integer calculations apply in every characteristic.

The generator enumerates the possible two path cores, their Dynkin leaves, and all admissible monomial multiplication tables in the remaining case. There were 1,245,888 tables. Tests on corners, projectives and injectives, string algebras and outer semibricks left 1,682. The eight possible choices of imposing injectivity or surjectivity at the three middle vertices, together with node and socle reductions in those choices, left 96. Orthogonal extension witnesses removed 80. Exact rational positivity estimates closed all sixteen remaining tables.

The deterministic replay on November 27, 2026 used Python 3.12.11, qpa-rust 0.2.1 and g++ 11.4.0 in C++17 mode. The boundary discovery agent supplied the programs and proof. The lead ran the replay from the canonical checkout. QPA checked 1,014 injective-to-projective witnesses and 80 extension witnesses over ℚ. The proof establishes the field independence of the corresponding graph and matrix tests. The final positivity checks use integer and rational arithmetic.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_three_middle_tables.py --output data/brick-semibrick-bicompact/three-middle-table-replay.json
```

The machine-readable output is `data/brick-semibrick-bicompact/three-middle-table-replay.json`, SHA-256 `a64d2b3a6ca96f73df38081339f149e54232b753273d2ee709dec9963cb228c6`. It records the surviving counts, the QPA version and field, and the sixteen labelled tables and middle choices checked at the last step. [Enumerator](../../experiments/brick-semibrick-bicompact/three_middle_table_search.cpp) and [replay program](../../experiments/brick-semibrick-bicompact/verify_three_middle_tables.py).
