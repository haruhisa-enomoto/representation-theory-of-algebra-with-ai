# Finite torsion-completion example

Date: 2026-10-02T20:04:48+09:00
Agent: Codex (Astra, high)
Scope: one linearly oriented A3 algebra, six indecomposables and all fourteen
torsion classes. Right modules over GF(5); Python 3.12.11, qpa-rust 0.1.0.
QPA preflight passed. This is not an independent implementation or audit.

Run from the repository root:

```bash
uv run python experiments/ringel-brick-chain-filtrations/finite_torsion_completion.py
```

QPA AR knitting exhausts all six interval modules. Hom-orthogonal closure
on their 64 supports gives fourteen torsion classes. QPA right Fac
approximations compute every torsion trace; each is checked injective,
with Hom(source,cokernel)=0 and full trace exactly for class members.
The trace vectors identify actual submodules of thin interval modules.

For M=[1,2] direct-sum [2,3], there are seven torsion parts and the
fiber relation is not a lattice congruence. Adding S1,S2,S3 yields twelve
parts and a congruence: all equal-fiber pairs and all joins and meets
with the fourteen classes were checked. The omitted interval [1,3]
is not needed for this completion.

Output: `data/ringel-brick-chain-filtrations/finite_torsion_completion.json`.
SHA-256: `59c6982f0ea17aaaf4f6134962756d586e9b7cdd477dbf30b962537f7f64d012`.
The JSON records dimensions, Hom matrix, all torsion masks, labelled covers,
trace vectors, completion sets, part counts and a pre-completion failure.

The arbitrary-algebra result is supported by the separate
[finite-completion proof](../../threads/ringel-brick-chain-filtrations/notes/2026-10-02-200448-finite-completion-of-torsion-observations.md),
not extrapolated from this finite-field example.

Repository checks: the strict claim-catalog audit and git diff --check pass.
The source and computation links were checked. Both manuscripts are unchanged.


## Focused self-check supplement

Date: 2026-10-02T20:21:54+09:00
This supplements the original certificate without changing or recomputing
its QPA module data. It is a constructing-agent check, not an independent
audit. Run after producing the original JSON:

```bash
uv run python experiments/ringel-brick-chain-filtrations/finite_torsion_completion_self_check.py
```

The verifier pins the original SHA-256, uses its Hom matrix on the five
completed indecomposables, and enumerates all 32 subsets. The resulting
Hom-orthogonal concept lattice has twelve elements and equals the
restrictions of all fourteen torsion classes. Equality and inclusion
match the actual QPA torsion traces. All 196 binary pairs and all 16384
subsets of the fourteen classes, including the empty family, pass the
join/meet comparisons. This finite exhaustive check does not establish
the arbitrary-algebra theorem.

Output: `data/ringel-brick-chain-filtrations/finite_torsion_completion_self_check.json`.
SHA-256: `5330cf9d6515d0a856fa88471ae6829b9477a53af8de4ff5d98fe3e997aaf0ed`.
General proof and source comparison:
[focused self-check](../../threads/ringel-brick-chain-filtrations/notes/2026-10-02-202154-finite-completion-focused-self-check.md).
