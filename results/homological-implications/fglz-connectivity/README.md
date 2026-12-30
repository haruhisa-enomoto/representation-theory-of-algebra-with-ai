# Endpoint connectivity: proof and source manifest

Date: 2026-09-28T06:38:27+09:00
Agent: /root
Constructing authors: /root/fresh_candidates and /root/homological_candidates
Status: proved/agent; conjecture refuted over C;
not independently audited or owner-checked.

The [result note](../../../threads/homological-implications/notes/2026-09-28-063827-fglz-endpoint-connectivity-counterexample.md)
records a connected 15-dimensional complex algebra with a disconnected
support τ-tilting graph in which A and 0 are two mutations apart.

## Preserved evidence

- [Complete algebra and graph proof](authored-proof.md),
  /root/fresh_candidates.
- [Complete infinite matrix construction](rigid-matrix-proof.md),
  /root/homological_candidates. This is a complementary constructing
  contribution, not an independent audit of the first proof.
- [Exact target and source routing](source-routing.md), /root.
- [Bounded current follow-up screen](followup-source-screen.md),
  /root/paper_candidates.
- [Exploratory probe scope](probe-status.md), /root/fresh_candidates.
- [Other-strand handoff](../../../threads/homological-implications/notes/2026-09-28-063827-other-strand-handoff.md).
- [Artifact manifest](artifacts.json), with original paths, authors,
  byte counts and SHA256 hashes for all eight authored records and two
  citation-data outputs.

The author files are copied byte-for-byte. Their original scratch-path
references identify provenance; the links above identify the durable
counterparts. Hash comparisons certify transfer integrity only. No lead
proof recheck or independent mathematical audit was performed.

The final proof is symbolic and does not depend on the finite QPA probes.
No experiment or finite certificate is promoted as evidence for the
unrestricted graph statement.

## Local data outputs

Both files are ignored by Git and contain citation-provider results,
not computational verification of a theorem:

- `data/homological-implications/fglz-connectivity/fu-geng-liu-zhou-citations.json`
- `data/homological-implications/fglz-connectivity/elagin-lunts-citations.json`

Their hashes and source scratch files are in `artifacts.json`. They were
generated from the repository root with:

```bash
uv run python tools/reference_citations.py arxiv:2108.01925v4 --json
uv run python tools/reference_citations.py arxiv:1901.09461v2 --json
```

Both queries completed resolution and pagination in Semantic Scholar and
OpenAlex. The first merged 24 records (22 and 13 retrieved); the second
merged 35 (32 and 24 retrieved). Complete provider pagination does not
mean complete coverage of all scholarly literature. The source notes
state which follow-ups were actually screened and identify access limits.
