Date: 2026-07-12 11:03 JST
Agent: codex
Type: computation

# Paired dual deformation cubes: complete A2/A3 and chiral lollipop verification

## Result

Over `GF(2)`, graded relative OP holds at every vertex of each of the following
exact-structure cubes:

1. `mod kQ` for every orientation of `A2`;
2. `mod kQ` for every orientation of `A3`;
3. the chiral lollipop

   ```
   A = k(1 -a-> 2, x:2->2)/(a*x, x^3)
   ```

   and its opposite.

The verification is paired exactly as required by
`2026-07-12-1030-codex-relative-op-formalities.md` (6)--(8): a wall ending at
`Z` is not compared with the wall carrying the same name in the opposite
presentation, but with the wall ending at `D_k(tau Z)`.  In total there are 50
source-to-opposite comparisons: 2 for `A2`, 8+8 for the two `A3` source
orientations, and 32 for the lollipop.  The displayed opposite cubes cover the
other `A2` orientation and the other two `A3` orientations.  All 50 graded
profiles agree, so weak relative OP also holds at all these vertices.

This is a complete-cube computational theorem in the stated scope, not a
general exact-category OP theorem.  No OP or weak-OP counterexample appeared.

The lollipop case is genuinely nonformal from algebra self-duality: its Gabriel
quiver has a unique looped vertex, so any quiver automorphism fixes both
vertices, whereas opposition reverses the unique nonloop arrow.  Thus the
basic algebra is not isomorphic to its opposite.  Nevertheless its complete
32-vertex paired cube has zero OP defect.

## Wall transport

The certified type-A maps `Z -> tau Z`, followed by `D_k`, are:

```text
A2 R:   M[1,1] -> D(M[2,2])

A3 RR:  M[1,1] -> D(M[2,2])
        M[1,2] -> D(M[2,3])
        M[2,2] -> D(M[3,3])

A3 RL:  M[1,1] -> D(M[2,3])
        M[1,3] -> D(M[2,2])
        M[3,3] -> D(M[1,2])
```

For the lollipop they are:

```text
U1 -> D(W1),   U2 -> D(W2),   W0 -> D(U3),
W2 -> D(U1),   W3 -> D(U2).
```

In particular, the lollipop comparison is not a silent reuse of its source
wall labels.  For example the vertex `{U1,W0,W3}` is compared with
`{D(U2),D(U3),D(W1)}`, and both have profile

```text
[1, 5, 11, 15, 14, 9, 4, 1].
```

## Computation and certification boundary

The durable verifier is

```text
experiments/relative-program/paired_dual_deformation_op.py
```

run by

```text
bash tools/uv-run experiments/relative-program/paired_dual_deformation_op.py
```

It newly computes, on both the original and transpose-dual presentations:

- every QPA Hom basis;
- every joint image space used for `Fac(add C)`;
- every composite space used to test factorization through `add C`;
- every trace-defect deflation closure, closed family, and rank profile;
- all 50 transported profile comparisons.

It uses the ledger's trace-defect criterion

```text
z in cl_D(C)
iff z in Fac(add C)
and every V -> z factors through add C for each nonprojective V outside D.
```

Thus arbitrary finite direct sums are accounted for collectively; this is not
an indecomposable-source shortcut.

Only the nonprojective wall sets and `tau` labels are imported.  The type-A
rows are the singleton-defect AR rows in
`data/exact_structure_interpolation_small.json`, SHA-256
`4e3e1969d088aa0f1fbc7ceeccd5df5ab1cfdfda5eb95aff7dcf0b915f61bffe`.
The lollipop rows are the original/opposite QPA AR maps in
`data/faithful-coefficient/faithful_defect_hypergraph.json`, SHA-256
`74171c239c13264e9d8d527e741511d85d2f3e24b6d31c01e038cc6e6db258ab`.
Before using the lollipop rows, the verifier matches all seven original and
all seven transpose-dual dimension/top/socle triples, both projective sets,
and every identity

```text
tau_{A^op}(D_k(tau_A Z)) = D_k Z.
```

No live `DTr`, almost-split-sequence, or projectivity routine is used: those
QPA calls are anomalously slow for this lollipop.  Hom/image/composite
recomputation is independent of that imported AR step and takes about five
seconds.

The machine-readable certificate and human table are:

```text
data/relative-program/paired_dual_deformation_op_v1.json
results/relative-program/paired_dual_deformation_op_v1.md
```

Anchors checked at every relevant vertex are:

- the split profile is `(1+q)^n`;
- profiles decrease coefficientwise when a wall is added;
- `[q^(n-1)] R_def(E_D;q) = n-|D|`;
- every computed family passes the convex-geometry checks.

## Associated profile properties

Among the 100 separately computed profiles (source and opposite for each of
the 50 pairs):

```text
unimodality failures:       0
bottom-heaviness failures:  0
palindromic profiles:      56 / 100
```

Here bottom-heavy follows the repository convention
`a_k >= a_{n-k}` below the middle.  An unrecorded first draft of the verifier
had this inequality reversed; the sign was corrected before either durable
artifact was generated.  Palindromicity therefore separates sharply from
graded relative OP in these cubes: OP compares deflation with inflation after
dual wall transport, but does not force either common profile to be
palindromic.

## Adversarial audit

1. The exponent is the number of present indecomposable isoclasses; no
   missing-set reversal is used.
2. `A^op`, vector-space duality, and a self-duality of `A` are kept distinct.
   The lollipop is chiral.
3. Every subset `D` is transported pointwise by `Z -> D_k(tau Z)`; no source
   wall name is silently reused on the opposite side.
4. The type-A symmetry reduction loses no orientation: opposition pairs
   `R/L`, `RR/LL`, and `RL/LR`, and the transported map is a bijection of wall
   sets.
5. The imported AR data are hashed and structurally validated; all rank data
   are recomputed by the durable command.
6. The certified scope is exactly `GF(2)`.  The calculation is not promoted
   here to an all-field or arbitrary-Dynkin theorem.
7. Equality is checked coefficientwise before weak equality at `q=1`; no
   equality of totals is presented as graded OP.

## Proposed ledger changes

- Add as `verified-computationally (GF(2), complete stated cubes)`: every
  exact structure on every orientation of hereditary `A2` and `A3` satisfies
  graded relative OP after the mandatory dual transport
  `D^vee={D_k(tau Z):Z in D}`.
- Add as `verified-computationally (GF(2), all 32 vertices)`: the chiral
  lollipop `k(1->2, x:2->2)/(ax,x^3)` satisfies graded relative OP throughout
  its exact-structure cube.  This shows algebra self-oppositeness is not
  necessary in this example.
- Add the associated bounded observation: all 100 source/opposite profiles are
  unimodal and bottom-heavy, while only 56 are palindromic; hence
  palindromicity does not follow from relative OP.
