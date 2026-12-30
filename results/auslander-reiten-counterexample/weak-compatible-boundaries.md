# Computation: finite inputs for arbitrary compatible boundaries

Date: 2026-10-10T02:17:34+09:00
Agent: /root
Status: verified-computationally over Q in the stated finite scope

The [proof note](../../threads/auslander-reiten-counterexample/notes/2026-10-10-021734-all-compatible-boundaries-and-left-splitting.md)
proves that every embedding of the 1980-dimensional pushout D into F'
has an injective boundary and splits as a left R-module map. This program
checks its new finite inputs; the proof also uses the earlier
[boundary-rank certificate](compatible-boundary-ranks.md).

Run from the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/check_weak_compatible_boundaries.py
```

The input is `data/auslander-reiten-counterexample/arc-7708-quotient.json`,
with SHA-256
`68d19853477739a01cb43fc45ff73b2e985511c364f90cc8d22143c46131d9ee`.
Its [manifest](arc-7708-quotient.md) gives its regeneration command.

Backend: Python QPA (`qpa-rust` 0.1.0), Python 3.12.11. Modules are right
modules over Q and paths multiply in traversal order. QPA performs all
algebra and module operations. SymPy performs only the final rational
Cartan-matrix arithmetic. There are no random choices or GAP calls.

The program reconstructs A, R, J_r, Q, G_q and their specified
restrictions from the saved presentations and matrices. It checks:

- J_r has dimension vector (2,6,8,2), with simple top and socle at m.
- Its endomorphism space has dimension 5, and its subspace of maps
  factoring through projectives has dimension 4.
- Qh=L_r has dimension vector (14,10,16,6), while G_q h has twice that
  dimension vector.
- Hom_A(Q,G_q) and Hom_R(L_r,G_q h) both have dimension 26.
- Multiplication by a14 on the six-dimensional G_q e_q is injective.
- Subtracting the pushout corner matrix removes exactly 1980 dimensions,
  leaving 7328. The displayed left projective and J_l multiplicities in
  the proof reproduce that quotient corner matrix exactly.

The corrected exact-span run took 32.272 seconds and passed all assertions.
The [rank revalidation](span-rank-revalidation.md) explains the API correction;
all numerical conclusions are unchanged.
Output: `data/auslander-reiten-counterexample/weak-compatible-boundaries.json`.
It has 1226 bytes and SHA-256
`5d1fb0e607c35d8c7d35b15f067d166550e6b2101f4705576c2c692ebc1a21ef`.
It records versions, input hash, dimensions, the two output matrices,
timestamp and elapsed time. Timestamp and timing fields change on
regeneration. The all-embedding and splitting statements are consequences
of the proof, not a finite enumeration of embeddings.
