# Non-realizable finite torsion quotient

Date: 2026-10-02T21:24:58+09:00
Agent: Codex (Astra, high).
Backend: source-faithful qpa-rust 0.1.0; preflight passed.
Right modules over Q, with identical checks over GF(5).
This is a constructing-agent certificate, not an independent audit.

The algebra has vertices a,b, arrows x:a->b and y,z:b->a, and relations
yx=xz=0, with paths in traversal order. It has dimension eight.
Eight explicitly specified uniserials form a finite subquotient-closed
family. Their Hom context has nine shadows. Identifying the single
cover {Sa} < {Sa,Cx} gives an eight-element complete quotient.

Its retained length-four brick B changes from its length-one to its
length-three torsion submodule on this fiber. The symbolic proof shows
that any module constant on that fiber must be annihilated by x, and
therefore cannot detect the B-cover retained by the quotient.
No arbitrary finite module can realize the exact kernel.

Run from the repository root:

    uv run python experiments/ringel-brick-chain-filtrations/nonrealizable_finite_quotient.py
    uv run python experiments/ringel-brick-chain-filtrations/verify_nonrealizable_finite_quotient.py

The first program constructs and checks all eight modules through QPA:
relations, dimensions, Hom matrices, endomorphism dimensions, radical
layers, all nonzero prefix inclusions and quotients, solidity, and
P=e_a A. It computes all 256 Hom-context subsets, nine shadows, all
729 congruence triples, and all 32 retained-brick supports.

The second program pins and reads that saved certificate, checks all
64 label-contraction choices (13 distinct congruences), and all 256
supports of sums of the eight modules. The other twelve quotients
have explicit realizations, including actual-inclusion order checks.
Only the stated eight-element quotient fails. Non-realizability by
arbitrary modules comes from the proof, not from this bounded support
enumeration.

Outputs (ignored):
- data/ringel-brick-chain-filtrations/nonrealizable_finite_quotient.json
  SHA-256 f082a3418b9c12b737722391c609da0ffa7fb5d9d06875517161e454bec627a1.
- data/ringel-brick-chain-filtrations/nonrealizable_finite_quotient_verification.json
  SHA-256 591a0e5d5659b8c40161bf70beda4d578bf993ebf4c97e3071401a6e8df23419.

The quotient is smallest among those retaining this B and among the
non-realizable quotients of the nine-element lattice. The proof also
shows that length four is the smallest possible length of an
incompatible retained brick. No all-algebra minimum is asserted.

[Full proof and primary-source locators](../../threads/ringel-brick-chain-filtrations/notes/2026-10-02-212458-nonrealizable-finite-torsion-quotient.md).
The explicit 0/1 matrix equations give the any-field scope; agreement
over two fields alone does not establish it.
