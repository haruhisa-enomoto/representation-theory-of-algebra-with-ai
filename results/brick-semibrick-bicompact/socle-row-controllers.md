# Fixed verification of scalar-projective socle-row controllers

Date: 2026-10-11T01:15:13+09:00
Agent: pi / openai / gpt-6-astra
Status: verified-computationally for the finite scope below

## Research question and evidence boundary

Test the finite objects used in the
[socle-row criterion](../../threads/brick-semibrick-bicompact/notes/2026-10-11-011102-socle-row-controllers-over-cyclic-algebras.md).
The criterion itself is proved/agent over arbitrary fields, not inferred
from these checks. It is not independently audited or owner-checked.

For a projective P=e_0 A with End(P)=k, choose p_j independent S_j-socle
maps into P and form their row cokernel M_j. The computations check:

- the chosen projective's scalar endomorphisms, its complete socle, and
  the controller semibrick's diagonal Hom matrix and simple syzygies;
- Hom(M,N)=0 for N=P plus all ordinary simples except S_0;
- in the full-socle cases, the universal quotient generator Q from the
  proof, Hom(Q,N)=0, and surjective add(Q)-approximations onto each M_j;
- in each partial case, two scalar upper modules and one degree-two
  closed-point upper module, the Hom matrix diag(1,1,2), and vanishing
  Hom(M,U), Ext^1(M,U), and Hom(U,N);
- two omitted-vertex examples, where the original selected socle
  multiplicity is one but the corresponding corner multiplicity is two.

The tests do not enumerate arbitrary modules, certify an infinite family
by finite sampling, or discover a counterexample to Asai. The general
proof supplies the torsion-class equalities, upper-label property and
arbitrary-degree/field assertions. In particular, an endomorphism space
of dimension two alone would not certify a division ring; here the
endomorphism-field identification is the proof's closed-point argument.

## Backend, conventions, and regeneration

- Python 3.12.11; `qpa-rust` 0.2.0, imported as `qpa`. The release is read
  from package metadata at runtime, not used as a revision allowlist.
- Exact fields Q, F_2, F_3; no floating-point calculations.
- Right matrix modules, row vectors, path products in traversal order.
- Vertices are named `0`, `1`, etc.; arrays retain this vertex order.
- Deterministic fixed inputs; no random seed or bounded enumeration.
- Quotients, projectives, injectives, socles, Hom, syzygies, Ext-one,
  pushouts, retractions, images, cokernels, and approximations all use
  QPA. Python supplies presentations and fixed coefficient matrices.
- The QPA preflight passed its exact GF(5) smoke computation. The initial
  pilot checked the double-middle cycle over Q. One subsequent complete
  three-field run succeeded; the pilot is not the certificate.

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_socle_row_controllers.py \
  --output data/brick-semibrick-bicompact/socle-row-controllers.json
```

The program is
[`experiments/brick-semibrick-bicompact/verify_socle_row_controllers.py`](../../experiments/brick-semibrick-bicompact/verify_socle_row_controllers.py).
The local, deliberately untracked output is
`data/brick-semibrick-bicompact/socle-row-controllers.json`.
It contains the runtime version, source hash, projective, controller and
opposite-generator matrices, full-case quotient generators, partial-case
pencil maps and upper-module matrices, Hom dimensions and self-Ext-one
dimensions. Its matrices follow the arrow order of the presentations below.

Source SHA-256:
`bfe72968b39322c8cc0b2e730e5007a30d1938c2b1eac0771f43ca86e3c7e248`.

Output SHA-256:
`9d97d19a4959d0177c85e3ebffee95db2def3f00a09fbda76de01679567ad32b`.

These hashes identify this local run, not an engine compatibility gate.

## Exact fixed presentations

In the table, `rad^3=0` means that every composable length-three path is
included among the relations. Each listed algebra is used over all three
fields. In every case P=e_0 A. A row type `j:p` selects the first p maps
of QPA's ordered basis of Hom(S_j,P).

| Name | Ordered arrows | Relations | dim A | Selected row types |
|---|---|---|---:|---|
| two-cycle-one-return-zero | a:0->1, b:1->0 | ab=0 | 5 | 1:1 |
| three-cycle-cube-zero | a:0->1, b:1->2, c:2->0 | rad^3=0 | 9 | 2:1 |
| double-middle-cycle | a,d:0->1, b:1->2, c:2->0 | rad^3=0 | 12 | 2:2; separately 2:1 |
| two-loop-cyclic | a:0->1, b:1->0, x,y:1->1 | rad^3=0, ab=0 | 15 | 1:2; separately 1:1 |
| commuting-loop-cyclic | a:0->1, b:1->0, x,y:1->1 | rad^3=0, ab=0, xy-yx=0 | 14 | 1:2; separately 1:1 |
| commutative-diamond-cycle | a:0->1, b:1->3, d:0->2, h:2->3, c:3->0 | rad^3=0, ab-dh=0 | 14 | 3:1 |
| two-socle-types-cycle | a:0->1, b:1->2, d:1->3, c:2->0, h:3->0 | rad^3=0 | 15 | 2:1 and 3:1 together |
| three-arrow-Kronecker-control | a,b,c:0->1 | none | 5 | 1:3; separately 1:1 and 1:2 |

Thus there are 13 base row specifications per field: eight full and five
partial. Seven of the eight base algebras have oriented cycles.

For the omitted-vertex specifications the original arrows are
`a,b:0->1, c:1->2`, with `ac=0`; the cyclic variant adds `d:2->0` and
all length-three relations. Their dimensions are respectively 7 and 11.
The original controller has dimension vector (1,1,1), with b,c acting by
one and all other arrows zero; the program checks it against the socle-row
cokernel. Hom and Ext-one to the omitted S_2 vanish.

The corners on vertices 0,1 are respectively the two-arrow Kronecker
algebra and the radical-square-zero algebra with arrows a,b:0->1 and
t:1->0, where t represents cd. Their dimensions are 4 and 5. The program
pins the first chosen socle vector to the action of a, rather than relying
on basis order for this comparison. Both corners have d_1=2 and p_1=1.
These add two partial specifications per field.

## Partial-row parameters and expected finite invariants

The injective extension of each prescribed socle map is obtained by a QPA
pushout followed by a QPA retraction. The program checks the retraction
identity and the restriction of the resulting map back to the entire
socle. No host-language module-category solver is used.

The three parameter matrices are 0, 1, and

    T = [[0,1],[-1,-c]],

with c=1 over Q and F_2 and c=0 over F_3. The last is multiplication by t
on k[t]/(t^2+c t+1); these polynomials are irreducible over the indicated
fields. Each upper module is the image of b_0 tensor I+b_1 tensor T.

The successful complete run has:

- **45 specifications:** 15 over each field;
- **24 full-socle compatible pairs:** eight over each field;
- **21 partial-row specifications:** seven over each field;
- **48 controllers** in the primary specifications, plus six original
  controllers used by the omitted-vertex comparisons;
- **63 upper modules:** 42 scalar and 21 degree-two modules;
- for each triple, upper Hom matrix `diag(1,1,2)` and the three stated
  vanishing conditions;
- in all 24 full cases, the computed universal quotient generator covers
  every lower brick and has zero Hom into the proposed opposite generator.

The universal proof allows arbitrary socle multiplicities, Loewy length,
relations and cycles subject to its scalar-corner hypothesis. Those are
not additional computed scopes of this manifest.
