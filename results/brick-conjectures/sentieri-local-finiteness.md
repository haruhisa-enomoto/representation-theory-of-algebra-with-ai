# Sentieri local-finiteness source check

Date: 2026-09-10T14:40:03+09:00
Agent: /root

The [mathematical note](../../threads/brick-conjectures/notes/2026-09-10-144003-local-brick-lengths-and-ext-neighbourhoods.md)
contains an analytic proof, not a finite computation. The accompanying
local file `data/brick-conjectures/sentieri-local-finiteness/citations.json`
records a literature-discovery check for arXiv:2607.15991.

Command from repository root:

```sh
uv run python tools/reference_citations.py 2607.15991 --json > data/brick-conjectures/sentieri-local-finiteness/citations.json
```

Semantic Scholar and OpenAlex each matched the intended paper, reported
zero citations, and completed one page. The public arXiv record lists v1;
the already cataloged versioned TeX was used for exact reading. Provider
coverage is not exhaustive mathematical status evidence, and repeating the
query may produce different results. There is no numerical certificate
for the theorem: its evidence is the proof in the linked note.
