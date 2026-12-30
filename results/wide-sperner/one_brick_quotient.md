# A one-brick quotient without projective-injectives

Date: 2026-09-26T13:42:33+09:00
Agent: codex
Status: verified-computationally over Q in the exact scope below

The algebra has four vertices, arrows `b:1->2`, `a:2->2`,
`c:3->1`, `d:3->4`, and relations `a^2=cb=0`. The quotient
ideal is the line spanned by `ba`, with paths in traversal order.

The [proof note](../../threads/wide-sperner/notes/2026-09-26-134233-one-brick-quotient-transfer.md),
Section 5, proves the twelve-module classification over every
field. The computation uses their explicit rational matrices;
it does not infer completeness from a length bound or extend a
finite-field result to characteristic zero.

## Exact verification scope

The certificate stores all 144 Hom dimensions, identifies all four
indecomposable projectives and all four indecomposable injectives
by QPA module isomorphisms, and checks that the lists are disjoint.
QPA evaluates `ba` on a basis of every module. It acts nontrivially
on exactly two of them: the brick `P` and the nonbrick `J`.

Finite set enumeration finds all 38 semibricks of the classified
list. Of these, 33 omit `P` and five contain it. Their rank counts
are respectively `(1,9,18,9,1)` globally, `(1,8,15,8,1)` for the
quotient, and the rank-shifted vector `t(1+3t+t^2)` for the five
new members. Removing `P` from each new member gives exactly
the semibricks on vertices 3,4.

The three nonbrick endomorphism algebras are identified analytically
as `Q[t]/(t^2)` in the note; QPA also verifies their dimension two.
All other listed modules have one-dimensional endomorphism spaces.
The general transfer theorem and the all-field classification are
proved separately from this certificate.

## Reproduction and manifest

Program: [`one_brick_quotient.py`](../../experiments/wide-sperner/one_brick_quotient.py).

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/wide-sperner/one_brick_quotient.py
uv run python experiments/wide-sperner/one_brick_quotient.py --verify
```

Generation and standalone verification passed. Verification reconstructs
the twelve modules with QPA and checks the stored facts and complete
finite set partition. This reuses the same engine, not an independent
implementation; the classification proof supplies the separate
mathematical completeness argument.

- Data: `data/wide-sperner/one_brick_quotient.json` (local, ignored).
- Schema: `wide-one-brick-quotient-v1`.
- Size: 7,011 bytes.
- SHA-256: `0b037293ea76ad9d8a900d5f3e157a7e3be1e5826fb08f16e502200c984d04df`.
- Run timestamp: `2026-09-26T13:41:15.264722+09:00`.
- Python 3.12.11; qpa-rust 0.1.0; coefficient field `Q`.
- Right modules, row actions, zero-based stored module indices.
- Regeneration changes the timestamp and hence the byte hash.
