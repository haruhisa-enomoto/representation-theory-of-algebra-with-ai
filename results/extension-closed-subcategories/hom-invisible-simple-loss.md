# A cover with simple loss through an intermediate module

Date: 2026-10-10T08:10:07+09:00
Agent: Codex /root
Status: verified-computationally for exact postprocessing of the specified
complete standard D₂ extension table over F₄. The
[proof note](../../threads/extension-closed-subcategories/notes/2026-10-10-081007-simple-loss-through-intermediate-modules.md)
explains the algebraically closed characteristic-two scope using the
earlier AR reconstruction theorem and certificate.

Program: `experiments/extension-closed-subcategories/verify_hom_invisible_simple_loss.py`.
Input: `data/extension-closed-subcategories/d2-extension-tables.json`.
Input SHA-256: `6c1ce30d30fb8a616e042bb8c21c5afb130084b8ad6bd6aec90771b537e70e62`.
Output: `data/extension-closed-subcategories/hom-invisible-simple-loss.json`.
Output SHA-256: `4ad3d8229023b224eb8e8ec298870c7b6fc9aef079e8d4073c3c3cea3f4fd86e`.

Regenerate and verify:

```text
uv run python experiments/extension-closed-subcategories/verify_hom_invisible_simple_loss.py --generate
```

Omit `--generate` to verify the saved certificate without rewriting it.
The maintained input program and full-table provenance are in
[the original report](ar-extension-realization.md); the transport to an
infinite split realization is in [the AR report](ar-defect-flats.md).

The verifier checks all 400 ordered pairs, dimension balance of all 790
middle entries, closure of {0,1,2,6,7,13,16}, its equality with both Ext
perpendiculars of module 13, the two simple families, and the absence of
Hom in either direction between lost simple 16 and new simple 3. It
checks thirteen explicit forcing chains, one from each missing
indecomposable to vertex simple 3, proving that the inclusion is a cover.
It also checks all cuts of module 16 and the four displayed exact sequences
used for the intermediate-module and approximation obstructions.

All operations here are exact integer and finite-table operations; no
module algebra is reimplemented. There is no randomized search, numerical
arithmetic, independent proof audit, or new full QPA census. QPA was used
in disposable discovery to identify concrete module matrices; the durable
verification reuses the already certified input table.
