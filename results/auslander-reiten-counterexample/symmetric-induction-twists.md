# Finite checks for the symmetric core and signed-interchange twist

Date: 2026-10-10T13:23:55+09:00
Agent: /root
Status: verified-computationally, with the scope below

The [construction and cancellation argument](../../threads/auslander-reiten-counterexample/notes/2026-10-10-132151-symmetric-core-and-permuting-induction-twists.md)
uses the ordinary symmetric core E=(C⊗C)⋉D(C⊗C) over Q and places a sign
automorphism in derived induction. These computations determine the four
small rows of its relative kernel and exclude a proposed projective
cancellation after a twist exchanging ef and fe. They do not materialize
a final ARC algebra/module or establish all-degree Ext vanishing by a
finite window.

## Engine and conventions

Python 3.12.11; native Python QPA (`qpa-rust` package 0.1.0); exact Q.
The `qpa` research preflight passed. No GAP or Lean was run. Paths multiply
in traversal order, modules are right modules with row-vector actions, and
vertices are ordered ee,ef,fe,ff. The note states the left-module translation.
All quotient, module, cover, kernel, cokernel and socle operations use QPA.

## Reproduction

From the repository root, with the existing tensor-first core input present:

```bash
uv run python experiments/auslander-reiten-counterexample/check_symmetric_tensor_first_core.py --output data/auslander-reiten-counterexample/symmetric-tensor-first-core.json
uv run python experiments/auslander-reiten-counterexample/check_periodic_quotient_arc.py --generate --finite-only --core-certificate data/auslander-reiten-counterexample/symmetric-tensor-first-core.json --output data/auslander-reiten-counterexample/symmetric-periodic-quotient-rows.json
uv run python experiments/auslander-reiten-counterexample/check_permuting_induction_twist.py --output data/auslander-reiten-counterexample/permuting-induction-twist.json
```

The second command generates and then verifies the saved maps. To verify
that row certificate without regenerating its projective-resolution choices:

```bash
uv run python experiments/auslander-reiten-counterexample/check_periodic_quotient_arc.py --verify --finite-only --core-certificate data/auslander-reiten-counterexample/symmetric-tensor-first-core.json --output data/auslander-reiten-counterexample/symmetric-periodic-quotient-rows.json
```

The new `--finite-only` flag omits the old interchange-trace and corner
formulas. Those formulas are not consequences of a row-dimension check.
The original default path and its final ARC-dimension output remain intact.

## Exact finite scope and results

The core generator transforms the recorded graded presentation, constructs
the resulting quotient in QPA, and checks dimension 200, Loewy length 10,
100 degree-zero plus 100 degree-one basis paths, and projective dimensions
(72,48,48,32). The note identifies it with the ordinary trivial extension
by an explicit change of graded multiplication; symmetry is not inferred
from its Cartan matrix alone.

The row certificate checks minimal projective prefixes over C⊗C through
degrees 6,7,7,8, their induced cokernels, and five minimal cosyzygies per
row. Its verifier checks composition zero, image/kernel dimensions,
minimality, injectivity and essentiality of the saved embeddings, and the
final arrow actions. It gives:

| Row | Dimension vector | Total | Socle |
| --- | --- | ---: | --- |
| ee | (2,2,2,2) | 8 | (0,0,0,1) |
| ef | (16,14,16,14) | 60 | (0,0,1,2) |
| fe | (16,16,14,14) | 60 | (0,1,0,2) |
| ff | (48,32,32,18) | 130 | (1,2,2,0) |

The note's side-projective row argument yields kernel dimension 10496
and extension dimension 10896. These are deductions from the finite rows,
not direct construction of the large bimodules. Generation and verification
together took approximately 386 seconds.

For ρ=(β⊗1)∘s, the final program reconstructs each twisted mixed row using
the checked module constructor. On arrows ρ sends coordinate-one arrows to
coordinate two, and coordinate-two arrows to coordinate one with a minus
sign on x and t; it fixes w. It computes an essential injective embedding
and its cokernel, then checks that the entire socle-to-top map is zero.

| Twisted row | Cosyzygy dimension vector | Socle→top rank vector |
| --- | --- | --- |
| ef | (16,16,10,10) | (0,0,0,0) |
| fe | (16,10,16,10) | (0,0,0,0) |

This took approximately 18 seconds. Zero rank excludes simple direct
summands of these cosyzygies. The note's extension lemma then excludes
projective summands for every pair of branch extension classes; that
universal conclusion is a proof using the finite calculation, not a
sample of branch maps. The proposed 6688-dimensional cancellation route
does not produce a counterexample.

## Local outputs and provenance

The input `data/auslander-reiten-counterexample/tensor-first-core.json` has
SHA-256 `2929e40f2f5deb468eadec1f1dea1f8ae60ea5e044359cd789046c3eb7bbcfc0`.
The three new local outputs, all with `verification_status: passed`, are:

| File under data/auslander-reiten-counterexample/ | Bytes | SHA-256 |
| --- | ---: | --- |
| symmetric-tensor-first-core.json | 2439 | `59a1ceb60e244cdb1ac7e6e5282485acc39fcfa800ceee39a41233ecfe1c1766` |
| symmetric-periodic-quotient-rows.json | 480191 | `3731fa502b92e15e347fc60b260757d98dc5cad6719d81634ed7524d3f7588d0` |
| permuting-induction-twist.json | 70844 | `14454f3a745b10e10466f61f0bb8afc511209ec42a5bf9b5921d8289c7a2a43a` |

The hashes identify this run; timestamps make regenerated bytes differ.
The row output stores sparse projective and injective maps and final module
actions. The permutation output stores the injective targets, essential
embeddings, cosyzygy actions and rank vectors, and hashes its two inputs.
These outputs remain local and ignored by Git. No existing certificate was
overwritten, and no independent engine or proof audit is claimed.
