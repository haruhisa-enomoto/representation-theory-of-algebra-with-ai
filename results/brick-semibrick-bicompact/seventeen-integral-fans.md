# Integral finite covers for the dimension-17 models

Date: 2026-10-17T16:57:20+09:00
Agent: OpenAI coding assistant
Status: verified-computationally at the stated integral scope

## Question and exact scope

Verify finite two-term presilting covers for the four integral models
covering the dimension-17 family in
[the constructing proof](../../threads/brick-semibrick-bicompact/notes/2026-10-17-165720-seventeen-dimensional-models-and-integral-cone-covers.md).
Each has projective dimensions (5,8),(0,4) and algebra dimension 17.
The models are `poly 0`, `poly 1`, `soc 0`, and `split 0` in the verifier.
Their presentations and coefficient normalization are stated in the note.

The finite calculation consists of 188 integer composition maps:
47 for each model, comprising 37 common checks and two sets of five
checks involving one changed differential. The all-characteristic conclusion
uses the note's free integral algebra and projective base-change argument.
It is not inferred from finitely many fields or parameter values.

## Regeneration

```bash
uv run --script experiments/brick-semibrick-bicompact/verify_seventeen_integral_fans.py
```

- Program: `experiments/brick-semibrick-bicompact/verify_seventeen_integral_fans.py`.
- Output: `data/brick-semibrick-bicompact/seventeen-integral-fans.json`.
- Script metadata declares `qpa-rust==0.2.1` and `python-flint==0.9.0`, with
  Python >=3.12. The recorded run used Python 3.12.11.
- QPA computes algebras, projectives, Hom maps, compositions and coordinates
  over QQ. FLINT computes integer Smith normal forms only.
- No random seed, search, retries or scratch inputs occur in the verifier.
- The root `pyproject.toml` and `uv.lock` were not changed. Per-script
  dependencies avoid disturbing pre-existing shared manifest edits.

## Conventions and universal bases

Right modules over the opposite algebra; row actions; traversal-order paths;
complex degrees -1,0. Source loops are y, and k in the nonmonogenic models.
Old loops are x,w,z, whose pairwise products vanish. The connecting arrow
is a from source to old. The three cross relations are

    y a x=a w,       y a w=a z+k a,       y a z=-y k a.

The explicit integral path bases are recorded in the note and in the JSON.
Their determinants relative to the QPA projective bases are [1,1] in each
model. The program checks integral projective actions, basic Hom matrices,
and composition coordinates. All Hom bases for direct sums are assembled
from the appropriate endpoint pieces of these universal projective bases.

## Checked covers and invariants

The cyclic g-vector list is

```
(1,0),(0,1),(-1,0),(0,-1),
(1,-3),(1,-2),(2,-3),(3,-4),(4,-5),
(1,-1),(4,-3),(3,-2),(5,-3),(2,-1)
```

All fourteen adjacent determinants equal one. Both choices of the
(5,-3) differential are recorded explicitly in the program and output.
They differ by adding ax in row four, column one.

For every model:

- 37 common integer maps have cokernel index one;
- in the base profile, the self map at (5,-3) and the directed maps
  (3,-2)->(5,-3), (5,-3)->(2,-1) have index three;
- the two reverse directed maps have index one;
- in the alternate profile those three nonunit indices are two instead.

Therefore the base profile gives all 14 self and 28 directed adjacent
vanishings outside characteristic three, and the alternate profile gives
those vanishings in characteristic three. Their applicable sectors cover
the real plane and lie in actual silting cones. No individual displayed
complex is assumed indecomposable.

As targeted encoding checks, the verifier also recomputes all 42 shifted
Hom dimensions over F2 with the base profile and over F3 with the alternate
profile, for each model. All 336 values are zero. These checks supplement,
but do not replace, the integral base-change proof.

## Output and evidence boundary

The JSON contains versions, presentations by model identifier, integral
path bases, all differential coefficients, adjacent determinants, every
integer map's source/target ranks, Smith index and nonunit entries, hashes
of the integer composition matrices, and the finite-field sanity results.
It records `all_checks_passed: true` and `all_characteristics_covered: true`.
The program regenerates every matrix and Smith computation without needing
the ignored JSON to exist.

Completeness of the coefficient normalization and the universal integral
base-change argument are constructing-agent proofs in the note. Structural
checks and the finite-field sanity checks are not independent mathematical
audits. No unrestricted conjecture is resolved by this certificate.
