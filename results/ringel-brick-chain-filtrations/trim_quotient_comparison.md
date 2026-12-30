# Trimness of the existing finite torsion quotients

Date: 2026-10-02T21:49:40+09:00
Status: verified-computationally on the two existing finite lattices.
Constructing-agent check; no new module calculation or independent audit.

Run:

    uv run python experiments/ringel-brick-chain-filtrations/trim_quotient_comparison.py

Input: data/ringel-brick-chain-filtrations/nonrealizable_finite_quotient.json
Pinned SHA-256: f082a3418b9c12b737722391c609da0ffa7fb5d9d06875517161e454bec627a1.

The realizable nine-element lattice has six join-irreducibles and six
meet-irreducibles, but maximum chain length five, so is not trim.
Its only left modular elements are bottom and top.

The non-realizable eight-element quotient has five join-irreducibles,
five meet-irreducibles and the length-five maximal chain
0<2<18<50<58<63. Every chain element is left modular, checked against
all applicable pairs in the lattice. Thus this quotient is trim.

Output: data/ringel-brick-chain-filtrations/trim_quotient_comparison.json
SHA-256: 58cdc937dff7442879a731d93a08c76c6e8f95bcb3cb63333adf6aa197f8379a.

[Interpretation and source comparison](../../threads/ringel-brick-chain-filtrations/notes/2026-10-02-214940-trim-lattices-and-torsion-observations.md).
The non-realizability statement concerns the specified quotient map/kernel,
not every possible presentation of the abstract eight-element lattice.
