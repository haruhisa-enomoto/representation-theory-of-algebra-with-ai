# Current-status literature audit

Date: 2026-08-01T23:07:45+09:00
Agent: codex

> **Correction (2026-08-02).** The negative search result for `P10` was
> wrong. Smalø--Venås, *Archiv der Mathematik* 70 (1998), 182--186, prove the
> full Artin-algebra self-module-length statement; the ground-ring alternative
> follows immediately. See the
> [`P10` resolution note](../../bounded-endomorphism-rings/notes/2026-08-02-000011-p10-full-literature-resolution.md)
> and the corrected [`STATUS.md`](../STATUS.md). The remainder of this note
> records the original audit boundary.

## Scope

The owner asked for a literature-only status check of all 13 conjectures and
11 open problems imported from Auslander--Reiten--Smalø, together with their
relation to existing repository threads and foundations. No proof attempt,
counterexample search, or new research campaign was authorized or undertaken.

The source-faithful statements remain in [`../QUESTIONS.md`](../QUESTIONS.md).
The owner-facing result of this audit is [`../STATUS.md`](../STATUS.md).

## Method and evidence boundary

The audit began with the repository source catalog and the existing durable
claims for the homological conjectures. Discovery then used targeted searches
by exact wording, established modern name, author, citation chain, arXiv,
journal and publisher. Versioned arXiv sources were fetched with the repository
helper and read from TeX where available.

The audit distinguishes three levels that must not be collapsed:

1. a theorem in the full Artin-algebra scope of the book;
2. a theorem for a narrower field or algebra class; and
3. failure to locate a general solution in a targeted search.

The third is negative search evidence, not a proof that a problem remains
open. Accordingly `P4` and `P6`--`P11` are labeled “no general resolution
located” unless an explicit primary status statement was found.

## Disposition

All 13 conjectures remain unresolved in the full scope printed by the book.
Six have substantial narrower-scope theorems in the checked sources:
`C1`--`C5` and `C7`. In particular, Chang--Tang,
arXiv:2607.24466v1, prove `C3` for finite-dimensional algebras over perfect
fields, and hence prove `C2` in the same scope. Because v1 was submitted on
2026-07-27, the report labels this a fresh preprint rather than silently
treating it as an established general theorem.

The remaining conjectures have the following repository ownership:

- `C6`: Cartan determinant, open; Cartan-determinant threads and
  `homological-implications` Claim 45.
- `C7`: strong no-loop; `homological-implications` Claim 36.
- `C8`: Nakayama conjecture `NC`.
- `C9`: generalized Nakayama conjecture `GNC`.
- `C10`: module Auslander--Reiten conjecture `ARC`, distinct from the
  stable-equivalence conjecture `C5`.
- `C11`: little finitistic-dimension conjecture `FDC`; Claim 40.
- `C12`: strong Nakayama conjecture `SNC`; Claims 24 and 25.
- `C13`: Gorenstein symmetry `GSC`; the dedicated proof, counterexample and
  paper-review threads, plus Claims 50, 62 and 63.

The `C9`--`C10` equivalence is universal, not fixed-algebra. The
finitistic-dimension implications used around `C11`--`C13` are side-sensitive.
These two corrections are inherited from the repository foundations and
homological implication census, not re-proved here.

The 11 problems divide as follows:

- `P5`: solved in the finite-dimensional field-algebra setting by
  Bardzell--Green's invariant characterization of monomial algebras.
- `P1`, `P2`: algorithmic split-basic solutions in the field scopes stated in
  the report; arbitrary-Artin scope not closed by those sources.
- `P3`: explicitly still open in the 2020 D'Este--Kaynarca--Keskin Tütüncü
  paper, which supplies partial structure results.
- `P4`, `P6`--`P11`: no general resolution located. The report records the
  strongest partial or special-class evidence and labels the negative-search
  boundary explicitly.

Two terminology checks were load-bearing. The “almost projective” modules in
`P6` use the book's projective-cover/subsplit definition. Modern endolength in
Brauer--Thrall theory is the length of `M` over `End_A(M)^op`; it is not the
length of `End_A(M)` asked about in `P10`.

## Principal source checks

- `C2`, `C3`: arXiv:2607.24466v1, source lines 121--127 and 151--168.
- `C4`: arXiv:2504.18021v1, source lines 142--164.
- `C5`: arXiv:2207.10848v4, source lines 135--144 and 186--193.
- `C7`: arXiv:1103.5361v1, source lines 509--530.
- `P1`: arXiv:1407.2384v1, source lines 83--101 and 1201--1207;
  arbitrary-ring boundary in arXiv:1910.06173v1, lines 63--104.
- `P2`: arXiv:1407.2385v1, source lines 72--120, 1173--1207 and
  2028--2065.
- `P3`: D'Este--Kaynarca--Keskin Tütüncü, Rend. Sem. Mat. Univ. Padova
  144 (2020), 73--86, doi:10.4171/rsmup/57.
- `P5`: Bardzell--Green, Comm. Algebra 27 (1999), 2331--2344,
  doi:10.1080/00927879908826567.
- `P6`: Kaynarca--D'Este--Keskin Tütüncü, Contemporary Mathematics 785
  (2023), 167--177, doi:10.1090/conm/785/15784.
- `P11`: arXiv:1005.1150v1, source lines 798--810.
- `C1` and the `P10` terminology boundary: arXiv:1611.02017v4,
  arXiv:2406.19952v2, and arXiv:2406.03370v2, with exact locators in the
  report.

The exact homological evidence remains in the already canonical source-audited
claims rather than being copied into this note.

## Search-sensitive items

- `P9`: an author's current publication list announces a submitted 2025
  manuscript titled *Some Algebras With Finitely Many Modules Having Proper
  Waists*. No public manuscript was found, so no theorem from it was used.
- `C2`, `C3`: recheck arXiv:2607.24466 when a revision or publication appears.
- `P4`, `P7`, `P8`, `P10`: exact-wording and conceptual searches found nearby
  work but no post-book source claiming a general answer.

## Canonical implications

- Add `STATUS.md` as the current owner-facing literature snapshot for all 24
  imported handles.
- Keep `QUESTIONS.md` as the historical source transcription and remove its
  obsolete “present status not checked” wording.
- Update the thread ledger and thread index to show that the first complete
  status audit is finished.
- Do not add a second claim catalog or change project foundations: the
  homological claims retain their existing owners, and the newly audited
  representation-theoretic statuses do not yet have repeated project-wide boot
  value.
