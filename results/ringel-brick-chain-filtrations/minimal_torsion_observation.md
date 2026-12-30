# Canonical quotients in the saved nine-element torsion shadow

Date: 2026-10-02T23:41:27+09:00
Status: verified-computationally for the explicitly recorded finite family.
Constructing-agent check; no new module calculation or independent audit.

Run:

    uv run python experiments/ringel-brick-chain-filtrations/minimal_torsion_observation.py

Input: data/ringel-brick-chain-filtrations/nonrealizable_finite_quotient.json
SHA-256: f082a3418b9c12b737722391c609da0ffa7fb5d9d06875517161e454bec627a1.

The input contains QPA computations over QQ and GF(5). This verifier
performs exact finite lattice and integer trace-length arithmetic.
Actual trace submodules are distinguished and ordered by length
because each individual test module is uniserial. The general
field-independent proof remains in the source counterexample note.

All 13 lattice congruences are enumerated through the 64 brick-label
contraction subsets. For each of 256 module supports, the script
enumerates all congruences refining its trace partition and verifies
a unique greatest one. It verifies its forcing-label characterization,
compares with recursive brick-filtration closure, and exhausts the
64 possible added-brick supports with actual-order checks.

Every canonical quotient is realized by adding bricks. Exactly
12 distinct canonical congruences occur, namely the 12 realizable
ones; the previously non-realizable eight-element quotient never
occurs. All 65,536 ordered support pairs satisfy the direct-sum law.
For every support the recursive filtration-label closure already
equals the canonical retained-brick set.

| Module | Raw parts | Canonical quotient size | Minimum added brick support in the six recorded bricks |
|---|---:|---:|---|
| Sa | 2 | 2 | empty |
| Sb | 2 | 2 | empty |
| Cx | 3 | 5 | Sa,Sb |
| Dy | 3 | 5 | Sa,Sb |
| Dz | 3 | 5 | Sa,Sb |
| B | 5 | 9 | Sa,Sb,Dy,Dz |
| P | 4 | 6 | Sa,Sb |
| Z | 4 | 6 | Sa,Sb |

The counts of supports by canonical quotient size are
1:1, 2:2, 4:1, 5:12, 6:40, 7:4, 8:68, 9:128.
The realizable size-eight quotients are different congruences from
the non-realizable q_8. This is not a classification of all modules
over the ambient algebra.

Output: data/ringel-brick-chain-filtrations/minimal_torsion_observation.json
SHA-256: 80ccd3c51d027ed97697aec117ebdfe9be34e76c92ff0500c2dffd357cfa67f1.

[Proofs, prior art and unresolved realization question](../../threads/ringel-brick-chain-filtrations/notes/2026-10-02-234127-canonical-minimal-torsion-observations.md).
