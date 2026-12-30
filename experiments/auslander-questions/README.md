# Auslander corpus import and question-catalog evidence

Run from the repository root with `uv run`. These are one-off source/catalog programs, not algebra computations or a reusable library.

The initial import command was:

```sh
uv run python experiments/auslander-questions/import_benson_corpus.py --prepare-native
```

It scanned Benson's depth-two Auslander author directories, copied the identified Maurice-related files, verified copy identity and recorded `threads/auslander-questions/CORPUS.json`. It now refuses to overwrite an existing enriched manifest. The archive originals are never mutated. New archive additions should be reconciled with the present corpus rather than regenerating all source coordinates.

Missing text and the page-cue reading aid were prepared with:

```sh
uv run python experiments/auslander-questions/prepare_corpus.py
uv run python experiments/auslander-questions/describe_corpus.py
uv run python experiments/auslander-questions/scan_corpus.py
```

`prepare_corpus.py` delegates extraction/OCR to repository helpers and checkpoints the manifest. `describe_corpus.py` records manually checked authorship exceptions and duplicate-work identities; it should be reviewed before reuse after corpus changes. `scan_corpus.py` produces `data/auslander-questions/source-cues.json`. Cue hits are not automatically open questions, and missing hits do not prove absence of questions.

The first status catalog was materialized with:

```sh
uv run python experiments/auslander-questions/build_initial_catalog.py
```

That program contains the initial source-based seed and refuses to overwrite current question dossiers. Subsequent research should update the current QUESTIONS.json, QUESTIONS.md, STATUS.md and affected dossiers together, not rerun the initial seed.

Forward-citation discovery used:

```sh
uv run python experiments/auslander-questions/citation_audit.py
```

Its 21 provider reports and summary are under `data/auslander-questions/citations/`. Incomplete requests are retried on repetition. Most initial requests did not complete both providers; one apparently complete title match identifies the wrong Semantic Scholar work. The target audit and its implications are in the thread's SOURCES.md and READING-AUDIT.md. These files cannot certify current openness or publication novelty.

After new items and derivatives were filed, the reference catalog was refreshed with:

```sh
uv run python tools/reference_metadata.py
```

The exact imported paths, file identities, derivative paths and page scopes are in CORPUS.json. The human inventory and status dossiers link them. Sources and derived reference files remain ignored; the manifest and mathematical records are committed. No QPA computation was needed for this bibliographic import or its elementary representation-equivalence proof.
