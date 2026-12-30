# Zaks already answers the semiprimary dimension question

Date: 2026-09-07T12:20:15+09:00
Agent: codex

Status: refuted, with exact literature evidence. This is a selection
correction, not a new campaign resolution.

Auslander, *On the dimension of modules and algebras VI. Comparison of
global and algebra dimension*, Nagoya Mathematical Journal 11 (1957),
61–65, [DOI](https://doi.org/10.1017/S002776300000194X), asks after Theorem I
on p. 61 whether a semiprimary k-algebra Σ satisfying
gl.dim Σ=pd_(Σ⊗Σ^op)Σ<∞ must have finite-dimensional semisimple quotient.
The original question was checked against the page image. The source
allows infinite-dimensional semiprimary algebras.

Abraham Zaks, *Semiprimary hereditary algebras*, Transactions of the
American Mathematical Society 154 (1971), 129–135,
[DOI](https://doi.org/10.1090/S0002-9947-1971-0276277-9), §3 Example 1,
pp. 132–133, gives exactly the required counterexample:

`Σ = { [[a,0],[b,c]] : a∈k, b,c∈k(t) }`.

It is left Artinian, hence semiprimary, with square-zero radical and
semisimple quotient k×k(t). Zaks proves gl.dim Σ=1 and bimodule projective
dimension 1. Its quotient has infinite vector-space dimension over k.
The paper's §4, p. 134, explicitly points out the resulting negative
answer to Auslander's finiteness question. Here Zaks's notation dim Σ
means bimodule projective dimension, while (Σ:k) denotes vector-space
dimension; these must not be confused. The example works over any field,
including C. Both dimensions and the matrix-entry fields were visually
checked on Benson PDF pp. 4–6.

The local derivative is
`references/derived/text/zaks-semiprimary-hereditary-1971.txt`, prepared
from the unmodified Benson original
`[local literature archive: z/zaks/semiprimary-hereditary-algebras.pdf]`.
The immediate follow-up Jans–Nakayama, *On the dimension of modules and
algebras VII*, was also prepared and screened; Zaks supplies the exact
answer needed here.

The DOI-based query

```text
uv run python tools/reference_citations.py doi:10.1017/S002776300000194X --json > data/auslander-questions/semiprimary-dimension/auslander-vi-citations.json
```

completed both providers, giving 15 merged works, and located Zaks.
Provider pagination is not an exhaustive bibliography. No claim is made
about the separate finite-quotient separability question AUS-068.

## Canonical implications

Mark AUS-067 resolved negatively with literature evidence and exclude it
from new campaign allocation. No agent proof of a new target is counted.
