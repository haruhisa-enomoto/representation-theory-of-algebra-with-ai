# A rational positive-gap module and its scalar recurrence certificate

Date: 2026-10-28
Agent: /root
Status: verified-computationally for the exact identities and finite
module data listed below. The all-degree theorem is proved/agent in
the linked note, not inferred from a finite Ext window.

The [proof note](../../threads/commutative-auslander-reiten/notes/2026-10-28-051808-rational-positive-gap-inputs.md)
proves that the positive-gap presentation works over Q for every
rational parameter a with 19-adic valuation at most −3. Its induction
uses a closed valuation region for the two-step scalar recurrence.

The standalone program
[initial_gap_rational_specialization.py](../../experiments/commutative-auslander-reiten/initial_gap_rational_specialization.py)
checks the following exact scalar ingredients with SymPy:

- the four normalized invariants obtained from two cyclic chart steps;
- the two nonzero coordinates used to normalize the next matrix;
- divisibility of the c increment by h;
- divisibility by 19 of the p-error numerator in the specified region;
- the h=0 defect formula and three exact first-step formulas;
- the full nine-element residue cycle, avoiding the three forbidden residues;
- rejection of the p-map formula after adding one.

These are scalar rational-function and polynomial calculations. All
algebra and module operations use native qpa-rust 0.2.1 over Q.
The native part constructs the coefficient algebra B and N(a) at
a=1/6859, with the column presentation from the note encoded as a
right module over the commutative quotient. It verifies:

| Invariant | Value |
| --- | --- |
| Dimension of B | 8 |
| Dimension of N | 20 |
| Radical layers of N | (4,13,3) |
| Dimension of End_B(N) | 60 |
| Dimension of Ext_B¹(N,N) | 19 |
| Betti numbers in degrees 0–3 | (4,3,3,3) |
| Regular-target Ext dimensions in degrees 1–3 | (0,0,0) |

The module is therefore explicitly nonrigid. Its all-degree
regular-target vanishing comes from the proof, not these three
computed degrees. There is no finite-field module calculation.

The session's QPA preflight passed. Generation and replay commands:

```bash
uv run python experiments/commutative-auslander-reiten/initial_gap_rational_specialization.py --generate data/commutative-auslander-reiten/initial-gap-rational-specialization.json
uv run python experiments/commutative-auslander-reiten/initial_gap_rational_specialization.py --verify data/commutative-auslander-reiten/initial-gap-rational-specialization.json
```

Both passed in under one second each. The replay compares every
mathematical field, treating package versions as provenance rather
than a compatibility gate. It is a consistency replay with the same
software, not an independent audit.

The local, Git-ignored certificate is
`data/commutative-auslander-reiten/initial-gap-rational-specialization.json`,
5,935 bytes, SHA-256
`31639ebaa1931c70d63096c5e046b7df5733f05eafe4fbb7d236dc24e36fe915`.
It stores the exact rational maps, the valuation-control identities,
the residue cycle, native action matrices and finite invariants.
The SymPy and qpa-rust versions are read at runtime and stored there.
