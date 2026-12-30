Date: 2026-07-12 11:55 JST
Agent: codex
Type: computation

# The hard n6 deletion antimatroid is exactly a root-compatible affine-D5 sorting antimatroid

## Outcome

For the fixed six-point incidence algebra

```text
P = poset_n6_01_02_03_04_05_14_15_24_34
```

there is a braid-equivalent replacement of the affine-`D5` word in
`2026-07-12-1255-codex-affine-d5-bruhat-certificate.md` for which the
root-compatible **statewise** sorting model is exactly true.  In zero-based
simple-root indices, the corrected word is

```text
Omega = 15254313254132541403201542301423103421.              (0.1)
```

Match position `j` to the unique QPA indecomposable whose vertex dimension
vector is the `j`th inversion root, transformed through the fixed unimodular
affine-`D5` basis.  Then

```text
{transported Armstrong lex-leftmost supports of Omega}
 = {complements of quotient-closed indecomposable sets}.      (0.2)
```

Both sides of (0.2) have exactly `172800` masks, and their symmetric
difference has size zero.  Thus the earlier Bruhat rank-polynomial identity
now has an exact bijective refinement for this hard case.

The durable certificate is

```text
experiments/incidence-op/n6_affine_d5_sorting_certificate.py
data/incidence-op/n6_affine_d5_sorting_certificate.json
results/incidence-op/n6_affine_d5_sorting_certificate.md
```

Run from the repository root:

```text
bash tools/uv-run python experiments/incidence-op/n6_affine_d5_sorting_certificate.py
```

The run is exact integer arithmetic plus the fixed QPA computation over
`GF(2)`.

## 1. Independent root and word audit

The verifier does not import either earlier one-off incidence experiment.  It
implements the affine reflection representation directly and checks:

1. (0.1) has length `38` and all 38 roots in its inversion sequence are
   positive and distinct, hence the word is reduced;
2. its exact integral `6 by 6` Weyl matrix equals the matrix of the earlier
   reduced word
   `12131241231452012314120315201231412031`;
3. its inversion roots, transformed to the vertex basis, equal all 38 QPA
   dimension vectors as a set;
4. those dimension vectors are pairwise distinct, so root matching gives a
   unique position-to-module bijection.

The resulting zero-based position-to-QPA-module list is

```text
4,5,1,19,3,2,18,16,15,34,17,33,30,32,24,27,28,13,0,
14,25,12,37,10,29,36,31,26,35,23,21,22,20,11,8,9,7,6.       (1.1)
```

The QPA dimension-vector list has SHA-256 digest

```text
a7b204ea09384beb8598398fb4c87578396971acfd947e25bb74bb1db8075670.
```

The first occurrences of the six simple reflections in (0.1) occur at
zero-based positions `0,1,2,4,5,18`.  Under (1.1), they label respectively

```text
P4, P5, P1, P3, P2, P0,                                    (1.2)
```

with dimension vectors

```text
e4, e5, e1+e4+e5, e3+e4, e2+e4, (1,1,1,1,1,1).
```

Thus first occurrences are exactly the six indecomposable projectives, as
predicted by the projective-adapted AIRT construction in
`2026-07-12-1405-codex-airt-projective-adapted-root-word.md`.  In particular,
the first position is the simple projective at the maximal poset point `4`.

## 2. Direct sums are fully included

The script reruns the QPA AR-knitting calculation and reads every Hom-image.
For each target `Z` and source `X`, it forms the complete trace of all maps
`X -> Z`.  A Horn premise is a minimal collection of sources whose traces
**jointly** span `Z`.  This is exactly quotient closure under quotients of
arbitrary finite direct sums, not the invalid single-source approximation.

The regenerated FAC system has 279 rules.  Its premise-size distribution is

```text
size 1: 202,     size 2: 66,     size 3: 11.                 (2.1)
```

In particular, 77 nontrivial rules genuinely use two or three sources.  The
canonical Horn serialization has digest

```text
fd7d2df340bfbf1433ad6c82fb88ccd5dc3db80960b31c75f2a12fab0708aefe,
                                                                    (2.2)
```

exactly the digest of the independently produced dump from
`canonical_matrix_transpose_battery.py`.

## 3. Full-family equality, not profile matching

The two sides of (0.2) are generated independently.

On the Coxeter side, dynamic programming through (0.1) stores exact Weyl
matrices.  For every element in the principal Bruhat interval it retains the
lexicographically first reduced support.  This produces exactly 172800
Armstrong sorted supports.

On the representation side, an incremental Horn-closure reverse search
enumerates every FAC-closed mask.  This procedure uses only the closure
operator: every closed set is reached by successively adjoining elements and
taking closure, so deletion accessibility is not assumed.  It produces
exactly 172800 closed sets.  Their profile is the independently stored Q
profile in all 39 degrees.  The optimized Rust Horn-profile engine supplies a
second enumeration and agrees.

Transporting each sorted support by (1.1), then comparing the two Python sets
of 38-bit masks, gives

```text
cardinality(sorted)       = 172800,
cardinality(Q deletions)  = 172800,
cardinality(intersection) = 172800,
cardinality(symm. diff.)  = 0.                               (3.1)
```

The common QPA-coordinate mask-family digest is

```text
323ac2730397bda9f6364fbe3f792880422d2075a623f764dc771775423cd77b.
                                                                    (3.2)
```

The complete rules, position roots, dimension vectors, bijection (1.1), rank
profiles, source-file hashes, and family hashes are stored in the paired JSON.

## 4. Correction to the earlier obstruction

The obstruction in
`2026-07-12-1345-codex-n6-root-sorting-obstruction.md` remains correct for
the **earlier displayed reduced expression**.  Reverification is much
stronger than its singleton witness: after root transport only 6122 of that
word's 172800 sorted supports belong to the Q-deletion family, leaving 166678
masks on each side of the symmetric difference.

This does not obstruct the Weyl element.  The old word and (0.1) are reduced
expressions for the same exact Weyl-group matrix and have the same inversion
root set.  Armstrong's sorting antimatroid depends on the root **order**, and
the braid change to (0.1) is precisely what repairs it.  Therefore future
statements must assert existence of an adapted reduced expression, not use an
arbitrary expression for the correct inversion set.

## 5. The adapted word is exactly Hom-forward

There is a sharp structural diagnostic which was not used to infer (0.2).
The QPA output contains 490 ordered pairs of distinct indecomposables
`(X,Y)` with `Hom(X,Y) != 0`.  In the corrected position order (1.1), every
one satisfies

```text
position(X) < position(Y).                                  (5.1)
```

There are zero violations among all 490 Hom edges.  The earlier word has 121
violations.  Thus the successful braid representative is not accidental: its
root order is the Hom-forward total order of this representation-directed
category.  Together with (1.2), this points to a concrete construction target
for the class proof: choose the projective-adapted inversion word whose root
sequence is Hom-forward, and prove the trace/left-descent equivalence.

Equation (5.1) is recorded only as a verified diagnostic.  The proof of (0.2)
is the independent complete mask comparison in Section 3.

## Status and limit

This is a fixed-case computational theorem over `GF(2)`.  It decisively
repairs the hardest first-contact case and validates the root-compatible
sorting mechanism there, including all collective direct-sum trace rules.  It
does not prove that every representation-finite incidence algebra admits such
a Hom-forward adapted reduced expression, nor does it prove the general
trace/left-descent theorem.  Hence it is not yet the Incidence OP class
theorem.

## Proposed ledger changes

- Add `verified-computationally` for the fixed six-point `GF(2)` case: the
  corrected word (0.1), with inversion-root/QPA-dimension-vector labelling,
  identifies all 172800 Armstrong sorted supports exactly with all 172800 Q
  deletion masks; cite the paired certificate and digest (3.2).
- Refine the earlier n6 obstruction: it refutes the old reduced expression,
  not existence of a root-compatible adapted expression for the same Weyl
  element.
- Add the verified structural diagnostic that the corrected 38-position root
  order is Hom-forward on all 490 nonzero nonisomorphism Hom edges, with zero
  violations; the old word has 121.
- Add to Frontier: prove existence of a projective-adapted Hom-forward reduced
  inversion word for every representation-finite incidence algebra and prove
  that its Armstrong left-descent criterion is equivalent to collective trace
  generation.
