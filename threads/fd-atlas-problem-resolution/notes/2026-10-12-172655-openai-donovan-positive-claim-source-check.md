# OpenAI claims a positive solution of Donovan's conjecture

Date: 2026-10-12T17:26:55+09:00
Agent: OpenAI coding assistant

## Correction and evidence boundary

The owner pointed out a possible OpenAI settlement after the October 12
three-catalog catch-up. The release does contain a full-scope Donovan result,
but it claims a **proof, not a refutation**. The earlier catch-up and subsequent
positive forecast omitted this source and should not have presented Donovan
as an ordinary untouched open target.

This is a source-identity and statement/scope check, not an independent proof
audit. Evidence for correctness is **unverified in this repository**; the
existence and content of the claimed theorem are source-checked. Do not attach
the independent audits of OpenAI families 198 and 199 to family 203.

## Sources and versions

Source repository: `https://github.com/openai/math`, commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`, available without modification at
`openai-math`.

A live GitHub commits query for the field manuscript's directory on October 12
returned that same commit, dated 2026-10-06T21:58:50Z, with message
`Initial commit`. The manuscript dates below are distinct from the repository
release date. Family 203 is identified in `CONTENTS.md`, lines 4659–4677.

1. OpenAI, **Donovan's Conjecture over Algebraically Closed Fields**,
   September 24, 2026. [Frozen source directory](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Donovans-Conjecture-over-Algebraic-Closures-of-Prime-Fields-September-24-2026).
   The older-looking directory name is narrower than the actual title and
   theorem. `build/sections/00_introduction.tex`, lines 27–42, states the
   full theorem. `build/sections/08_periodicity.tex`, lines 842–932, contains
   the coefficient-extension lemma and final theorem assembly.
2. OpenAI, **Integral Donovan Finiteness over Witt Vectors**,
   September 25, 2026. [Frozen source directory](https://github.com/openai/math/tree/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Integral-Donovan-Finiteness-over-Witt-Vectors-September-25-2026).
   `build/sections/01_introduction.tex`, lines 19–26, states the Witt-vector
   theorem; lines 38–49 state the fixed complete-DVR extension.

The catalog lookup found the older class theorems but not these two external
manuscripts. Their originals were already present in the frozen external clone.
The field and integral introductions and the field theorem's final assembly
were read. No full review of the geometric, finite-group, crossed-product or
integral proof dependencies was performed. A search of the frozen
`lean/formalization.yaml` found no Donovan entry; this is not a proof that no
formal artifact exists anywhere, and none was built or verified here. The
release README explicitly warns that some unformalized results could have issues.

## Exact match to FDA23-015

The field manuscript claims: for every prime p, every fixed algebraically
closed field K of characteristic p, and every positive integer M, blocks KGb
of finite groups whose defect groups have order at most M represent only
finitely many K-linear Morita equivalence classes.

This includes p=2, nonabelian defect groups, and nonprincipal blocks. Taking
M=|D| proves the exact Atlas assertion for a fixed finite p-group D, if the
claimed theorem is correct. Conversely the bounded-order formulation follows
from the fixed-group formulation because there are finitely many group
isomorphism types of bounded order. Thus there is no remaining arbitrary-
defect-group or algebraically-closed-field mismatch in the claimed statement.

The paper first works over the algebraic closure of F_p and explicitly
extends to every algebraically closed K of characteristic p by descending
block idempotents and extending Morita bimodules. It does not merely assert
the algebraic-closure-of-prime-field case suggested by the directory name.

The integral companion claims the analogous bounded-defect result over
W(algebraic closure of F_p), and over each fixed complete mixed-characteristic
DVR with algebraically closed residue field, including ramified rings.
This is additional scope, not needed to match the frozen Atlas question.

## Canonical implications

- FDA23-015 becomes **claimed full positive resolution; unverified here**,
  rather than an unqualified open/partial target or a refuted conjecture.
- Preserve the five independently cited class results in its dossier.
- Correct the earlier catch-up by an explicit pointer to this note.
- Do not increment the 30 certified Atlas resolutions on the basis of this
  bounded statement check. There are still 40 nonclosed records under that
  counting convention, but at least one now carries a full-scope proof claim
  rather than an ordinary open-status assessment.
- No proof audit, formal verification, new campaign, or manuscript work is
  claimed or initiated.
