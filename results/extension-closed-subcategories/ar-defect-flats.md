# AR defect flats: exact support counts and middle-term verification

Date: 2026-09-16T08:37:57+09:00
Agent: /root

This record assumes familiarity with AR quivers, short exact sequences and
their Hom defects. The [proof](../../threads/extension-closed-subcategories/notes/2026-09-16-083757-defect-support-flats-from-ar-quotients.md)
shows that quotient τ-ladders determine the flat lattice of possible defect
zero sets. Over infinite split fields all flats occur; over F_q a Möbius
polynomial gives the number of extension classes with each zero set.
When a realized flat has a unique necessary middle-term candidate, that
candidate is certified. No standardness assumption is used.

## D₂: complete AR-only output on the preserved graph

Prediction takes only the marked theta/tau matrices. It recomputes Hom and
Ext dimensions, enumerates every flat with NextClosure, computes the
counting polynomials, and generates the full necessary candidate set.
The saved module presentation, QPA Hom/Ext values and actual middle tables
are used only for verification after prediction.

All 400 ordered pairs have singleton candidate sets at every flat. There
are 790 flats/entries in total, including 400 split entries. The flat test
rejects the 15 extra candidates left by the previous necessary tests.

| Field | Forms checked | Realized middle entries | Extension classes | Zero-count flats | Table differences |
|---|---|---:|---:|---:|---:|
| F₂ | standard D(2)', nonstandard D(2) | 760 each | 820 each | 30 each | 0 |
| F₄ | standard D(2)', nonstandard D(2) | 790 each | 2,308 each | 0 | 0 |

Over an infinite split-field realization of this same marked graph, all 790
entries are certified by the support theorem and finite candidate check.
This is a statement about the specified graph, not arbitrary representation-
finite algebras. The predictions include all 30 F₄ entries missed by both
approximation constructions. The thin-quotient sufficient condition gives
300 nonsplit entries, including 18 of those 30.

The field-dependent counts concern elements of Ext¹(V,U), with fixed end
identifications. They are not numbers of extension or middle-term orbits.

Input and program:

- Input: `data/extension-closed-subcategories/d2-extension-tables.json`.
  SHA-256: `6c1ce30d30fb8a616e042bb8c21c5afb130084b8ad6bd6aec90771b537e70e62`.
  Its algebra presentations, full QPA enumeration, right-module and
  traversal-order conventions are recorded in
  [the input report](ar-extension-realization.md).
- Program: `experiments/extension-closed-subcategories/ar_defect_flats.py`.
- Output: `data/extension-closed-subcategories/ar-defect-flats.json`.
  SHA-256: `88ad1b3fbfc603b2c8f274fd8ffcff987ca2da6d4b604295344a27719efe6ffc`.
- Exact invocation:

```bash
uv run python experiments/extension-closed-subcategories/ar_defect_flats.py --input data/extension-closed-subcategories/d2-extension-tables.json --out data/extension-closed-subcategories/ar-defect-flats.json
```

The completed run verifies H against the saved QPA dimensions, HB=I,
stable-quotient Ext dimensions against the saved Ext table, nonnegative
finite-field counts summing to q^(dim Ext), existence of a candidate for
every flat, and equality of the complete finite-field middle tables.
The prediction itself uses exact integer arithmetic and the maintained
finite AR library; it does not call QPA.

## E₇: a precise limitation of support reconstruction

There are two exact sequences over F₅ with the same indecomposable ends
and different middles whose defects have identical supports on all 63
indecomposables. The proof note gives the quiver and all dimension vectors.
Only one defect value changes, from 2 to 1. The example remains valid
over the algebraic closure of F₅. It refutes automatic uniqueness within
a flat, not AR-only reconstruction by other methods.

The certificate contains the arrow matrices of the 63 indecomposables,
the two end terms and middles, and explicit injection matrices. Its
verification reconstructs the modules, checks the injections and quotients,
checks the middles are not isomorphic, and computes both complete defect
vectors. The 63 catalog modules have distinct dimension vectors and
endomorphism ring F₅. Dynkin E₇ has 63 positive roots; hence they remain
an exhaustive indecomposable catalog after algebraic closure. This supplies
the base-change justification, rather than assuming field independence.

- Program: `experiments/extension-closed-subcategories/defect_support_ambiguity.py`.
- Certificate: `data/extension-closed-subcategories/defect-support-ambiguity.json`.
  SHA-256: `38fe1e75857cdae7d6350633210afe84e0b0b8781148f64e94e0fc8b94247820`.
- Engine: source-faithful QPA Rust port, Python package qpa-rust 0.1.0.
  The qpa preflight passed. All arithmetic is exact over F₅; modules are
  right modules with row-action matrices and paths in traversal order.
- Regenerate:

```bash
uv run python experiments/extension-closed-subcategories/defect_support_ambiguity.py --generate
```

- Verify the saved witnesses without searching for injections:

```bash
uv run python experiments/extension-closed-subcategories/defect_support_ambiguity.py
```

The certificate was generated by the same construction first in scratch;
the promoted verifier then passed on the saved matrices. Its verification
uses explicit exact sequences, not the rigid-endpoint criterion used to
discover the example. This is independent mathematical evidence for their
existence, although both computations use the same QPA engine.

The general higher-rank ambiguity remains open. The flat lattice supplies
exact support existence and counts, and sometimes complete middle-term
enumeration; it does not by itself settle every candidate on every graph.
