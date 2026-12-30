# Higher-endpoint looped quadratic encodings: fixed verification

Date: 2026-10-11T00:19:36+09:00
Agent: pi / openai / gpt-6-astra
Status: verified-computationally at the finite scope below

## Question and scope

Check the displayed looped quadratic encoding with brick dimension (2,3,1),
its quotient generator C plus S_0, and the finite upper-label fixtures that
expose the quotient obstruction to bicompactness.

The [proof note](../../threads/brick-semibrick-bicompact/notes/2026-10-11-001936-higher-endpoint-encodings-and-their-quotient-obstruction.md)
establishes the arbitrary-field category equivalence and noncocompactness
separately. These fixed checks are not an exhaustive search, an independent
mathematical audit, or a counterexample to a source conjecture.

## Program and invocation

Program:
`experiments/brick-semibrick-bicompact/verify_looped_quadratic_encodings.py`

Run from the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_looped_quadratic_encodings.py \
  --output data/brick-semibrick-bicompact/looped-quadratic-encodings.json
```

Backend: **qpa-rust 0.2.0**, using its Python binding and runtime package
metadata. The qpa preflight passed. Python constructs deterministic
presentations and matrices; QPA performs the quotient-algebra, Hom, Ext,
kernel, cokernel, top, socle and isomorphism calculations. Coefficients are
exact over Q,F_2,F_3. All modules are right modules; path products and
matrix actions use traversal and row-action order. No randomness is used.

The pilot corrected a mistaken expected quotient in the verifier: a scalar
upper module modulo its socle is a sum of copies of the thin arrow brick
E=(1,1;a=1), not a sum of source simples. E itself is a quotient of C,
so the required membership in T(C) remains valid. The corrected pilot and
complete run passed. This correction was made before canonical use.

## Presentations checked

For m degree-one generators and r independent quadratic relations, the
middle local algebra is the degree-two truncation of S tensor k[j].
The source and sink framing relations are a j c=a x_i c=0. The predicted
ambient dimension is 4m^2+7m+13-4r.

| S input | m | r | Ambient dimension | Quotient Lambda_m dimension |
|---|---:|---:|---:|---:|
| one free generator | 1 | 0 | 24 | 7 |
| k[x]/(x^2) | 1 | 1 | 20 | 7 |
| two free generators | 2 | 0 | 43 | 9 |
| xy-yx=0 | 2 | 1 | 39 | 9 |
| all four products of two generators zero | 2 | 4 | 27 | 9 |
| yz+2zy+3x^2, zx+2xz+3y^2, xy+2yx+3z^2 | 3 | 3 | 58 | 11 |

All six specifications passed over all three fields, eighteen field-specific
specifications in total. The last input is a fixed matrix fixture only:
no infinite-order Sklyanin assertion is made for parameters (1,2,3), and
its reductions modulo 2 and 3 are not asserted to satisfy the geometric
Sklyanin hypotheses.

## Checked modules and invariants

For every specification and field:

- The ambient algebra dimension matches the table.
- B has dimension vector (2,3,1), End dimension one, self-Ext-one dimension m,
  top S_0^2 and simple socle S_infinity.
- Ext^1_A(B,S_infinity) has dimension one. Thus this candidate is not
  dismissed by incorrectly calling the sink simple an upper label.
- The explicit epimorphism from B to the dimension-(2,2,0) quotient has
  kernel (0,1,1), with c=1 and zero loops.
- That quotient is isomorphic to C plus S_0, with C=(1,2,0), a=(1,0),
  j the two-dimensional nilpotent Jordan matrix, and all x_i zero.
- For each of the m generator directions, the encoded two-dimensional
  augmentation extension has End dimension two and one-dimensional Hom
  both from and to B. There are **33** such fixtures across the run.
- For the two-free-generator specification, the noncommuting operators
  E_12,E_21 on k^2 encode a dimension-(4,6,2) brick with self-Ext-one
  dimension five. This is checked over each of the three fields.

The quotient Lambda_m has one framing arrow and m+1 square-zero local
loops. Its brick C is checked to have scalar endomorphisms. For each
specification, the upper-label parameters 0 and the m coordinate unit
vectors are tested. Each resulting U has:

- dimension vector (m,m+1), scalar endomorphisms and self-Ext-one dimension m;
- Hom(C,U)=Ext^1(C,U)=0;
- simple middle socle and socle quotient E^m;
- zero cross-Hom with the other scalar samples.

There are **51 scalar upper fixtures**. A degree-two fixture is also tested
for every specification, giving **18** more. It uses multiplication by t
on k[t]/(f) in the first operator and zero in the others, where

- f=t^2+t+1 over Q and F_2;
- f=t^2+1 over F_3.

Each has dimension (2m,2m+2), End dimension two, self-Ext-one dimension
4(m-1)+2, the required Hom/Ext vanishing from C, and zero Hom in both
directions with every scalar sample. The proof identifies its endomorphism
ring with the quadratic field; the dimension test alone is not used to
certify a division ring.

In total the run verifies **69 quotient upper modules**. Their extension
to infinitely many closed points, and the exact free-algebra upper-boundary
classification, are separate proofs in the note.

## Local output manifest

Output, intentionally untracked:
`data/brick-semibrick-bicompact/looped-quadratic-encodings.json`

The JSON records backend/version and program hash, all quadratic input
relations, dimensions, all displayed module arrow matrices, the quotient
and kernel checks, the encoded extensions and noncommuting fixture, and
the upper-module Hom matrices and Ext dimensions. The exact command above
regenerates it if the local output is unavailable.

- Output SHA-256:
  `882bac5b52a1ce2fb116e33a1abc52c9092c81d9d38e56bdd86216ff0687575c`
- Program SHA-256:
  `b51c1be9887eb607c36e687277a271a88d9ccb56521dfb36f35aec0a50b855a2`
