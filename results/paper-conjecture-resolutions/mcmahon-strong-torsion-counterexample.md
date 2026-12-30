# Computation: McMahon strong-torsion counterexample

Date: 2026-08-17T21:58:52+09:00
Agent: Codex (GPT-5)
Status: verified-computationally

## Question and scope

For McMahon's `2`-Auslander algebra of linearly oriented type `A_3`, over
`GF(2)`, verify the finite data used to compare `2`-strong torsion classes in
the displayed `2`-cluster-tilting subcategory `C` with maximal support
pre-`2`-tilting modules.  The computation establishes a lower bound of `64`
on the former set and an upper bound of `59` on the latter, including the
support-quotient interpretation of the paper's undefined phrase.

## Conventions and encoding

The paper uses left modules.  The verifier uses QPA right modules over the
opposite bound quiver.  The opposite quiver has arrows

```text
2-a->1, 4-b->2, 3-c->2, 5-d->4, 5-e->3, 6-f->5
```

and relations

```text
ba=0, fd=0, db=ec.
```

QPA paths multiply left-to-right.  With vertices ordered `(1,...,6)`, the ten
indecomposable objects are the six projectives, `I4,I5,I6`, and `S4`; their
dimension vectors agree exactly with the paper's displayed module catalog.
Basic modules are represented by subsets of these ten objects.

## Implementation

- Program:
  `experiments/paper-conjecture-resolutions/verify-mcmahon-strong-torsion-counterexample.py`
- Backend: repository `qpa` Python binding; the QPA preflight passed at the
  incidental Rust-port commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.
- Exact command from the repository root:

  ```text
  UV_CACHE_DIR=/tmp/uv-cache-paper-conj uv run python experiments/paper-conjecture-resolutions/verify-mcmahon-strong-torsion-counterexample.py
  ```

- Deterministic; no seed or randomized choice.

## Output

- Local ignored certificate:
  `data/paper-conjecture-resolutions/mcmahon-strong-torsion-counterexample.json`
- Verifier:
  [`verify-mcmahon-strong-torsion-counterexample.py`](../../experiments/paper-conjecture-resolutions/verify-mcmahon-strong-torsion-counterexample.py)
- Decisive invariants over `GF(2)`:

  ```text
  dim A = 15
  simple projective dimensions = (0,1,1,2,2,2)
  indecomposable objects in C = 10
  nonzero Ext^1 pairs in C = 0
  nonzero Ext^2 pairs in C = 7
  pre-2-tilting subsets of C = 232
  support-maximal A-pre-2-tilting subsets relative to C = 40
  support-quotient pre-2-tilting subsets = 171
  support-quotient maximal subsets relative to C = 59
  exposed dimension-vector faces generated = 154
  quotient-closed exposed faces = 64
  certified strong-class lower bound = 64
  ```

The program starts with twelve recorded integral functionals that are
nonnegative on all ten dimension vectors.  Intersections of their zero sets
give `154` explicitly exposed faces.  It tests quotient closure by constructing
the full evaluation map from a basis of all homomorphisms from each proposed
generator to every indecomposable target in `C`; exactly `64` of these faces
are quotient closed.

For the pre-tilting upper bound, it checks both natural meanings of the phrase
that the paper leaves undefined.  Computing `Ext` over `A` gives `40`
support-maximal candidates.  Computing projective dimensions, annihilators,
and self-Ext over every vertex-support quotient `A/<e>` gives `171`
support-quotient pre-`2`-tilting subsets and `59` support-maximal candidates.
Maximality against all indecomposable `A`-modules, or an additional
proper-support condition, can only reduce these relative-to-`C` counts.

## Result

The finite data supporting the counterexample are verified exactly over
`GF(2)`.  The structural proof that the `64` quotient-closed classes satisfy
the `2`-exact closure axiom is in
[`2026-08-17-215852-mcmahon-strong-torsion-counterexample.md`](../../threads/paper-conjecture-resolutions/notes/2026-08-17-215852-mcmahon-strong-torsion-counterexample.md).

## Canonical implications

McMahon's formal conjecture at arXiv:1808.05184v1, TeX lines 535--537, is
false already for the paper's own `d=2`, type-`A_3` example over `GF(2)`:
`64>59` even under the broader support-quotient interpretation.
