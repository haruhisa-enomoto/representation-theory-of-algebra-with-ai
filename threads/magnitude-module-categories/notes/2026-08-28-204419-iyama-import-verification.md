# Verification of every Iyama import against the primary sources

Date: 2026-08-28T20:44:19+09:00
Agent: Claude (Opus 5)

Manuscript: `paper/magnitude-conjecture/main.tex`, base commit `b8f6c0fe`.

The three-range mathematical audit left the literature imports unverified;
every auditor reported them as out of reach.  The owner pointed out that
`IyamaHomological` is held in the repository as arXiv source.  All thirteen
Iyama citations have now been checked against the primary text.

Sources used:

- `references/items/arxiv/math0307392v1/source/TAU4new.tex` --- the LaTeX
  source of O. Iyama, *The relationship between homological properties and
  representation theoretic realization of artin algebras*, arXiv:math/0307392v1.
  Section numbers are macros (`\def\XAC{1.3}` and so on), so the numbering is
  exact rather than inferred.
- `references/derived/text/iyama-tau-categories-II.txt` --- OCR of
  *tau-categories II*, Algebr. Represent. Theory 8 (2005), 449--477.
- `references/derived/text/iyama-tau-categories-i.txt` --- OCR of
  *tau-categories I: Ladders*, Algebr. Represent. Theory 8 (2005), 297--321.

## Verdicts

| site | citation | verdict |
|---|---|---|
| definition of a strict tau-category | `[IyamaHomological, 1.3]` | correct, faithful clause for clause |
| uniqueness of tau-sequences | `[IyamaHomological, 1.3.1]` | **wrong section**, it is 1.3 |
| `mod A` is a strict tau-category | `[IyamaHomological, 1.3.2(1)]` | correct |
| `K = H^{-1}` for a strict tau-category | `[IyamaHomological, Theorem 4.3(1)]` | **in the proof, not the statement** |
| additive extension and `varphi^{pm}` | `[IyamaHomological, 1.3]` | **wrong section**, it is 1.3.1 |
| poset realization | `[IyamaHomological, Theorem 3.4 (3),(5); 3.2(2)]` | correct |
| Nakayama pairs | `[IyamaHomological, 1.4]` | correct |
| Nakayama bijection | `[IyamaHomological, Theorem 3.4(4)]` | correct |
| injective-resolution matching | `[IyamaHomological, 3.2(2)]` | correct |
| quotient is a strict tau-category | `[IyamaTauII, Theorem 6.1]` | correct |
| definition of two-sided rejective | (none given) | **weaker than Iyama's 5.1(1)** |
| definition of co-Artinian | `[IyamaTauII, Section 1(2)]` | correct |
| translation quiver of the quotient | `[IyamaTauII, Section 1.4(2)]` | correct |
| new mesh gives a Nakayama pair | `[IyamaTauII, Remark 6.3.3]` | correct, exact match |

## The four corrections applied

1. Uniqueness of tau-sequences is in Section 1.3, which contains both "Clearly
   a minimal weak-(co)kernel is unique up to isomorphism of complexes if it
   exists" and "the right tau-sequence with the right term X and left
   tau-sequence with the left term X are unique up to isomorphism of
   complexes".  Section 1.3.1 is about additive functions.  Corrected to 1.3.
2. The additive extension of a map on `ind C` and the definition
   `varphi^{pm} = 1 - theta^{pm} + tau^{pm}` are in Section 1.3.1, not 1.3.
   Corrected.  The two citations were simply swapped.
3. `K_C = H_C^{-1}` is not the statement of Theorem 4.3(1), which asserts
   `varphi^+(N ind C) contains N ind C` together with a classification of the
   right additive functions.  The identity is the first line of the proof:
   exactness of `0 -> C(X, tau^+ Y) -> C(X, theta^+ Y) -> J(X,Y) -> 0` gives
   `l_X(varphi^+ Y) = delta_{XY}`.  The hypotheses do apply --- Section 2.1 is
   stated for `C = pr Gamma`, and a finite strict tau-category is of that form
   with `Gamma = End(sum X_i)` --- so only the pointer was wrong.  Now cited as
   the proof of Theorem 4.3.
4. Iyama's Definition 5.1(1) requires more than the manuscript's definition of
   *two-sided rejective*: the right adjoint's counit must be a monomorphism and
   the left adjoint's unit an epimorphism.  Without those, Theorem 6.1 does not
   literally apply.  Both hold for `mod B` inside `mod A` --- the counit of `R`
   is the inclusion `R(X) subset X` and the unit of `L` is the projection
   `X ->> X/X(AeA)` --- so the manuscript's definition now carries the two
   conditions, cites 5.1(1), and verifies them at the point of use.

## Two findings worth recording, no change needed

- `[IyamaTauII, Theorem 6.1]` really does give the quotient statement, though
  not on its face.  Iyama's Section 6 preamble records that `C` is strict if
  and only if `S^+(C) subset ind^+_1 C` and `S^-(C) subset ind^-_1 C`.  Theorem
  6.1 condition (3) is exactly that pair of inclusions for the quotient, and
  (1) <=> (3) holds when the ambient category is strict.  Section 1.4(2)
  supplies, with no hypothesis at all, that the quotient by any subcategory is
  a tau-category.  Together these are the manuscript's specialization.
- `[IyamaTauII, Remark 6.3.3]` --- the import the auditors singled out as the
  most load-bearing unverified one --- matches the manuscript exactly,
  including the translation of the hypotheses.  Iyama's `A_2 != 0` is
  "`Z` is not tau-projective in `U`", and his `L != 0` is stated in the proof
  of 6.3.1(1) to mean precisely that "the complex `A_2 -> A_1 -> A` differs
  from `(A]`", which is the manuscript's "the right tau-sequence of `Z` in
  `U` differs from the one in `V`".  His conclusion `(tau^+ A, tau^- A_2)` is
  the manuscript's `(tau_V Z, tau_V^- tau_U Z)`, and his proof confirms both
  translates are taken in the ambient category.

## Not verifiable here

`[BorveHoriatakisKalck]`, `[RingelVossieck]`, `[RingelBook]`,
`[AdachiIyamaReiten]`, `[ButlerRingel]` and the remaining non-Iyama imports are
not held in `references/`.  Their consequences were confirmed computationally
during the three-range audit.

## Validation

Two runs of `pdflatex -interaction=nonstopmode -halt-on-error main.tex`
succeeded.  31 pages, no warnings, no undefined references, no overfull or
underfull boxes.  Manuscript SHA-256
`1b3df369b2c73d435d069da934626e67adfdf8a72582167363ead77edc94ec81`, PDF SHA-256
`3af98e693072d8de9d1e551620e99c4dac05c1a2b49f862647b1e2bc11de89d2`.
