# Statewise E7 Hom-sorting certificate

Date: 2026-07-12T14:31:44+09:00

Command: `bash tools/uv-run python experiments/incidence-op/e7_grid_hom_sorting_certificate.py`

A fresh QPA run over `GF(2)` gives 47 indecomposables and 712
nonidentity Hom edges. The deterministic Hom-forward order reconstructs
the E7 simple chamber and reduced word

```text
12345123645123645127364512345612345612346123163
```

whose inversion sequence is exactly the ordered module dimension-vector
list. Independent enumeration gives:

- `516` FAC rules (`469` nontrivial);
- `1,059,840` quotient-deletion masks;
- `1,059,840` lex-leftmost reduced-subword supports; and
- statewise symmetric difference `0` after dimension-vector labeling.

Thus, for this fixed algebra, the quotient-deletion antimatroid is
exactly the sorting antimatroid of the Hom-adapted word—not merely equal
in rank profile. This is a fixed `GF(2)` certificate, not a proof of the
trace-sorting circuit lemma for all incidence algebras.
