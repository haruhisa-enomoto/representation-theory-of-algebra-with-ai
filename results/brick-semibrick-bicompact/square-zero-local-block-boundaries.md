# Finite verification of square-zero local-block boundaries

Date: 2026-10-10T22:38:45+09:00
Agent: pi / openai / gpt-6-astra
Status: verified-computationally, at the exact finite scope below

## Question and scope

Verify the presentations, distinguished thin brick B, and displayed upper
boundary modules in the
[local-block theorem](../../threads/brick-semibrick-bicompact/notes/2026-10-10-223845-square-zero-local-blocks-have-free-algebra-boundaries.md).
The unrestricted normal-form theorem, classification of all upper labels,
and open-orbit obstruction have separate constructing-agent proofs. This
program neither searches for an Asai counterexample nor certifies a full
indecomposable census.

There are ten presentations, each checked over Q, F_2 and F_3. Thus the
run covers 30 field-specific algebra presentations. It checks 27 boundary
modules per field, 81 in total, in addition to the thin brick B for each
presentation. All calculations use the source-faithful Python QPA engine.

## Reproduction and provenance

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_square_zero_local_block_boundaries.py \
  --output data/brick-semibrick-bicompact/square-zero-local-block-boundaries.json
```

Program:
`experiments/brick-semibrick-bicompact/verify_square_zero_local_block_boundaries.py`.
SHA-256 at the recorded run:
`e16a33d4a473abe15c64a7a689a1b6343f43b9f37a37d35e6fc4a09f41ac7f1e`.

Local untracked output:
`data/brick-semibrick-bicompact/square-zero-local-block-boundaries.json`.
The output records the source hash, coefficient-independent input relation
rows, coefficient-space bases, and runtime backend release.

Backend: `qpa-rust` 0.2.0, Python binding. The qpa preflight passed.
Coefficients are exact over Q, F_2 and F_3. Modules are right modules,
matrices act on rows, and paths multiply in traversal order. No random
choices are made.

## Presentations

The quiver has p loops x_i at u, q loops y_j at v, and t:u->v. All
products of two source loops and all products of two target loops vanish.
The additional relations are linear combinations of x_i t y_j. The
coefficient order is row-major (i,j), and the table uses one-based indices.
The variable h is the dimension of the surviving cubic path space.

| Case | p,q | Additional cubic relations | h | dim A |
|---|---|---|---|---|
| free-1-1 | 1,1 | none | 1 | 8 |
| free-2-1 | 2,1 | none | 2 | 11 |
| free-1-2 | 1,2 | none | 2 | 11 |
| free-2-2 | 2,2 | none | 4 | 15 |
| kill-all-1-1 | 1,1 | all cubic paths | 0 | 7 |
| kill-all-2-2 | 2,2 | all cubic paths | 0 | 11 |
| one-monomial-2-2 | 2,2 | x_1 t y_1 | 3 | 14 |
| diagonal-sum-2-2 | 2,2 | x_1 t y_1+x_2 t y_2 | 3 | 14 |
| identify-paths-2-1 | 2,1 | x_1 t y_1-x_2 t y_1 | 1 | 10 |
| one-diagonal-path-space-2-2 | 2,2 | x_1 t y_2, x_2 t y_1, x_1 t y_1-x_2 t y_2 | 1 | 12 |

The program uses zero-based arrow names internally; this does not change
the displayed presentations. All coefficients, including signs, are reduced
in the selected field. The input relation and coefficient-space bases have
the asserted ranks in each of the three fields, also confirmed by the
quotient dimension 2p+2q+3+h.

## Verified module data

For every presentation, B has dimensions (1,1), t=1 and zero loops. The
program checks

    dim End(B)=1,              dim Ext^1(B,B)=p+q.

Fix the displayed basis of the h-dimensional coefficient space. The tested
normal forms N_Z use Z=0 and each of its h standard coordinate vectors.
For h=0 only Z=0 is used. For every one of these 81 modules it checks

    dimvec N_Z=(h+q,q+1),
    dim End(N_Z)=1,            dim Ext^1(N_Z,N_Z)=h,
    Hom(B,N_Z)=0,             Ext^1(B,N_Z)=0.

For each presentation the full cross-Hom matrix of these distinct inputs
is the identity matrix. Hom(N_Z,B) is also computed and recorded; it is
not asserted to vanish in every case.

The program checks the explicit injection of the second simple S_2 into
N_Z, computes its cokernel, and identifies that cokernel with the displayed
normal form fitting into

    0 -> B^q -> N_Z/S_2 -> S_1^h -> 0.

The second injection, its zero kernel, and its cokernel are checked by QPA.
When h=0 the latter cokernel is checked to be zero rather than treated as
an empty direct sum object.

## Outcome and limits

All assertions passed. These fixed checks support the stated formulas and
path/matrix conventions, including nonmonomial cubic relations. They do
not prove the arbitrary-p,q result, the existence of infinitely many closed
points, or the absence of open companion orbits; those are proved in the
linked note. No conjecture refutation or independent proof audit is claimed.
