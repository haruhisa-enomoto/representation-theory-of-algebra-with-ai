# String-module hunt over deep-truncated string algebras

Research question: over string algebras (monomial special biserial), do
string modules supply all-degree self-orthogonal non-projective
non-injective modules — the BC-specific shape after claim 11 — at summand
dimensions beyond the enumeration wall?

Program: `experiments/boundedness-counterexample-claude/string-module-hunt-python-qpa.py`.
Engine: qpa-rust Python binding (`import qpa`), right modules, GF(2).
String modules are constructed directly from walk words (letters `a..`,
capitals for inverses, left-to-right action); every walk is validated
against the relation list, and every constructed module passed the
engine's relation check.  All-degree self-orthogonality is certified by
finite indecomposable syzygy closure (`lib/boundedness_qpa.py`), type
bound 80, dimension bound 600.

## Scopes and exact counts

Local alternating truncations
`A(m_a,m_b) = GF(2)<a,b>/(a^2, b^2, W_a(m_a), W_b(m_b))`, strings of
length <= 10 (module dimension <= 11), deduplicated under inversion
(`data/boundedness-counterexample-claude/string-local-truncations-len10.json`):

| algebra | dim | strings | Ext^1-rigid | certified non-proj non-inj |
|---------|-----|---------|-------------|-----------------------------|
| (3,3)   | 5   | 1002    | 2           | 0 |
| (3,4)   | 6   | 1122    | 2           | 0 |
| (4,4)   | 7   | 1198    | 16          | 0 |
| (4,5)   | 8   | 1419    | 3           | 0 |
| (5,5)   | 9   | 1664    | 6           | 0 |
| (5,6)   | 10  | 1774    | 2           | 0 |
| (6,6)   | 11  | 1886    | 2           | 0 |

Two-vertex loop-plus-cycle string hosts (arrows `a: v1->v1`,
`c: v1->v2`, `d: v2->v1`; masks kill the listed length-2 paths plus all
alive words of cutoff length), strings of length <= 9
(`data/boundedness-counterexample-claude/string-two-vertex-hosts-len9.json`):

| mask, cutoff | dim | proj-inj | strings | Ext^1-rigid | certified n-p n-i |
|--------------|-----|----------|---------|-------------|--------------------|
| aa,dc; L5    | 14  | 0/2      | 233     | 30          | 0 |
| aa,dc; L6    | 17  | 0/2      | 283     | 31          | 0 |
| aa,dc; L7    | 20  | 1/2      | 312     | 21          | 0 |
| ac,da; L5    | 14  | 1/2      | 270     | 12          | 0 |
| ac,da; L6    | 17  | 0/2      | 317     | 8           | 0 |
| ac,da; L7    | 20  | 1/2      | 348     | 6           | 0 |

## Result

In every scope, the only string modules certified all-degree
self-orthogonal are projective or injective (the biserial `P` and
`D(A)` at the local truncations; the biserial projectives, injectives,
and the projective-injective at the two-vertex hosts).  Every other
Ext^1-rigid string — 95 across the two-vertex hosts, 27 across the
truncations — is rejected at a higher syzygy stage; no closure was
unresolved.  No self-orthogonal pair and no witness exists among string
modules in these scopes.

Band modules were excluded a priori: an Omega-periodic module `M` has
`Ext^p(M,M) ⊇ stable-End(M) ∋ id ≠ 0`, so no periodic module is ever
self-orthogonal, and bands over special biserial algebras are periodic.

Empirical law worth a future proof attempt: over string algebras whose
arrows all lie in relation cycles (infinite global dimension,
deep-truncated), all-degree self-orthogonal string modules are exactly
the projective and injective ones.

Date: 2026-07-22T10:20:46+09:00
Agent: claude
