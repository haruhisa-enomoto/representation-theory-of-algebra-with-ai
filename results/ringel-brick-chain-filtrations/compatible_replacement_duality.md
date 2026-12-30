# Compatible replacements: self-check and duality

Date: 2026-10-03T01:22:14+09:00
Status: verified-computationally on the saved finite certificate.
Constructing-agent self-check, not independent audit.

Run:

    uv run python experiments/ringel-brick-chain-filtrations/compatible_replacement_duality.py

Input:
data/ringel-brick-chain-filtrations/canonical_nonbrick_substitute.json
SHA-256: 7a95765ab8fb8dda4930b0cd71932e4fe2a0daa915c9ad843523c18d6206e377.

Checks:

- Original and dual exact realizations: 100 kernel/order pairs each.
- Every compatible brick is individually constant on the retained
  B-cover; direct-sum additivity extends this identity to arbitrary
  finite multiplicities.
- Every non-order pair has a retained label full on the first side
  and zero on the second.
- All 64 choices between full-status and nonzero-status tests retain
  the quotient order: 6400 pair checks.
- The torsion-free quotient of N at left-perp(B) is B+Dy+Sa^2 and
  is incompatible on the Cx fiber. Its dual is the incompatible
  right torsion approximation used in the proof.

Within the fifteen-module family, F(B) contains B,Sa,Dy,P and only
Sa,Dy are compatible. This finite observation is supporting data;
the proof excludes ALL compatible generators of F(B), not just
members of the saved family.

Output:
data/ringel-brick-chain-filtrations/compatible_replacement_duality.json
SHA-256: 7eb3521109e04f06bec86e627e129ab32a66e6bb32fd04375921b63b86007965.

[Self-check, global obstruction, mixed criterion and literature boundary](../../threads/ringel-brick-chain-filtrations/notes/2026-10-03-012214-compatible-replacements-need-both-torsion-sides.md).
