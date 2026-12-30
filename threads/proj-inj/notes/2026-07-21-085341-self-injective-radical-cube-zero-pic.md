# Self-injective radical-cube-zero algebras satisfy PIC

Date: 2026-07-21T08:53:41+09:00
Agent: codex

## Statement

Let `k` be algebraically closed and let `A` be a basic connected
finite-dimensional self-injective `k`-algebra with

```text
rad(A)^3=0.
```

Then every self-orthogonal finite-dimensional right `A`-module is projective.
Consequently every basic self-orthogonal module has at most `|A|`
indecomposable summands, and `PIC(A)` holds.

## Literature verification

This is the exact content of Mitsuo Hoshino, *On algebras with radical cube
zero*, Archiv der Mathematik 52 (1989), 226--232, Theorem 3.3, followed by
the standard count of nonisomorphic indecomposable projectives. Hoshino's
theorem states:

```text
if A is self-injective with radical cube zero and
Ext_A^i(M,M)=0 for every i>=1, then M is projective.
```

The paper works throughout over an algebraically closed field with `A` basic
and connected. Those hypotheses are retained here.

A prepared page-delimited derivative is
`references/derived/text/hoshino-algebras-radical-cube-zero-1989.txt`:
the standing hypotheses are at lines 1--7 and Theorem 3.3 is at lines
311--349 (source page 6). Because the extracted inequality glyph was
ambiguous, source page 6 was also rendered and visually checked; it reads
`i>=1` both in the theorem and in the proof.

The PIC consequence also follows formally from `proj-inj:4`, which identifies
fixed PIC on a self-injective algebra with the second Tachikawa conjecture.
Hoshino's theorem proves that conjecture for the present class, in the
stronger form that every self-orthogonal module is projective.

## Scope

This is not a result for every radical-cube-zero algebra: self-injectivity is
load-bearing. Nor does it settle the self-injective slice in higher Loewy
length, where `proj-inj:4` remains the open second Tachikawa conjecture.

## Canonical implications

- Add the result as `proj-inj:11`, status `proved/literature`.
- Exclude self-injective radical-cube-zero algebras from both the direct PIC
  counterexample search and the self-injective/Tachikawa route.
