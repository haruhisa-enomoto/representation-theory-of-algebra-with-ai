# One-sided Frobenius input: finite-cover certificate

Date: 2026-10-17T12:03:43+09:00
Agent: OpenAI coding assistant
Status: verified-computationally for the exact rational cover below; its
characteristic-zero mathematical consequence is proved/agent, not independently
audited or owner-checked.

## Question and scope

Does U force a faithful input between local Frobenius corners to be projective
on both sides? No. The symbolic witness and the finite-cover implication are
in the [mathematical note](../../threads/brick-semibrick-bicompact/notes/2026-10-17-120343-faithful-one-sided-frobenius-input-under-uniqueness.md).
This is a method obstruction, not a counterexample to a named goal conjecture.

The computation certifies a finite full-plane two-term silting cone cover for
one nine-dimensional algebra over Q. It verifies 8 self and 16 directed
adjacent shifted-Hom vanishings. By scalar extension, the algebra is
brick-finite over every algebraically closed field of characteristic zero.
No assertion in positive characteristic follows from this certificate.

## Reproduction

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-semibrick-bicompact/verify_frobenius_one_sided_fan.py
```

- Program: `experiments/brick-semibrick-bicompact/verify_frobenius_one_sided_fan.py`
- Local data: `data/brick-semibrick-bicompact/frobenius-one-sided-fan.json`
- Engine on this run: qpa-rust 0.2.1; Python 3.12.11.
- Field: Q, exact rational arithmetic.
- Maintained Hom engine: `lib/two_term_complexes_qpa.py`.
- Fixed seed: 20261017, coefficients from `randrange(11)`.
- No search, retry, or cutoff. One fixed differential for each nonstalk ray.
- SHA-256 of this run:
  `9cbf8759152679ba96bf42947c45d26c262506f70108f9271b1e7ab70b6ddfa9`.
  Regeneration changes the timestamp, so hash equality is not a requirement.

The data are ignored and local. The tracked verifier regenerates them without
scratch files or prior outputs.

## Conventions and checked invariants

QPA uses right modules over the opposite of the note's left triangular algebra,
row actions, and traversal-order paths. The quiver has a loop y at s, an
arrow a:s->r and a loop t at r, with relations

    y^2,    t^3,    a t^2-y a t.

The algebra dimension is 9; indecomposable projective dimension vectors are
(2,4) and (0,3). Differentials are two-term complexes in degrees -1,0.
Entries use the path basis a,at,ya,yat. All coefficients are included in the
output. The cyclic ray list is

    (1,0),(0,1),(-1,0),(0,-1),(1,-2),(1,-1),(3,-2),(2,-1).

The verifier checks the g-vectors from projective tops, positive adjacent
determinants equal to one, and the ordered mixed-quadrant slopes. It then
checks every self shifted Hom and both directions for every adjacent pair.
The corresponding adjacent presilting sums have two independent g-vectors,
so their basic supports are two-term silting. Their cones cover the plane;
see the note for why this certifies finiteness without separately claiming
that each displayed differential is indecomposable.

## Subsequent symbolic strengthening

The [corner multiplicity proof](../../threads/brick-semibrick-bicompact/notes/2026-10-17-120803-corner-multiplicity-forms-and-brick-finiteness.md)
subsequently proves that this algebra has exactly six bricks in every
characteristic, using a positive-definite multiplicity form. That is a
separate constructing-agent argument. It does not change the certificate's
rational coefficient field or computational scope.
