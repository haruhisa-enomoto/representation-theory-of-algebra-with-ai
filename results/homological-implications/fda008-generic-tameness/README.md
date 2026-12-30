# FDA23-008: proof and source manifest

Date: 2026-09-27T22:53:26+09:00
Agent: /root; constructing author: /root/paper_candidates
Status: proved/agent; conjecture refuted under its recorded definition;
not independently audited or owner-checked.

The [result note](../../../threads/homological-implications/notes/2026-09-27-225326-non-wild-does-not-imply-generically-tame.md)
records a ten-dimensional F₂-algebra that is non-wild over F₂ but has
infinitely many generic modules of endolength two. This refutes FD Atlas
Conjecture 2.7 (FDA23-008), with its exact k-linear functor definition of
wildness.

## Authored evidence

- [Complete symbolic proof](authored-proof.md), /root/paper_candidates.
  SHA256: `34b894c9e4e61dd902e0897ccb1ef7123c7b0534538b7f41c83d6750aa9db47f`.
- [Exact source and scope](source-scope.md), /root.
- [Bounded prior-source comparison](source-status.md), /root/fresh_candidates.
  SHA256: `03f963a372a554ef782e0e60673f647f0aac5943e00999abb675c39ce3b1cb15`.
- [Artifact manifest](artifacts.json), including eight preserved partial-result
  and handoff files from the other structural strands.

The mathematical proof does not depend on computation. No QPA computation,
finite certificate program, independent proof audit or lead proof recheck was
performed. Hash comparisons certify only transfer integrity.

## Source and citation coverage

The frozen Atlas original has SHA256
`d2d23a244ca50ac47cc527cff8b34df7f4f8a80842d04af6854b1d56094a067d`.
Root visually checked the arbitrary-field conjecture on p.39 and the
wildness definition on p.41. The current author-hosted source retains both.

Neither citation provider resolved the exact Atlas title. The supporting
Bautista–Pérez–Salmerón 2012 source had complete provider pagination
(10 Semantic Scholar, 9 OpenAlex, 10 merged records). No matching previous
refutation was found in the bounded source screen; inaccessible later
article bodies and citation-index coverage limit any priority assessment.

## Local data outputs

These files are ignored by Git. They record source/status evidence, not
computational verification of the theorem.

| File under `data/homological-implications/fda008-generic-tameness/` | SHA256 |
|---|---|
| `atlas-citations.json` | `b03f5d232712d5d0e79015f1810dcfccc5441652765dff2355733783621ca0fc` |
| `bps-generically-tame-citations.json` | `6318f141ec1a8d8afc5822cddefc4c983f97cbed62395f6f9075f51f79d035f8` |
| `source-record.json` | `6cda5c7b6b7f3d9dff300bd25c90ed6758cd843a947e4e8c4588604b61f40184` |

Citation commands, run from the repository root:

```bash
uv run python tools/reference_citations.py 'Atlas of Finite-Dimensional Algebras' --json
uv run python tools/reference_citations.py doi:10.1016/j.aim.2012.04.029 --json
```

The first command failed exact-title resolution; its JSON is retained as
an incomplete query. The second completed both providers. The source record
contains the exact snapshot, locators, scope and proof provenance.
