Date: 2026-07-16T23:09:21+09:00
Agent: codex
Type: synthesis
Campaign: merged-op-mechanism-selection
Strand: LCP-literature
Related strands: canonical-D4, valid-mesh-reciprocity

# LCP/principal-pivot literature strike: exact fit and sign obstruction

## Verdict

The complementary-basis formulation in claim 92 is genuinely in the language
of linear complementarity and principal pivot transforms, but the standard
duality theorems found in that literature do not prove the required graded
transpose reciprocity.  More sharply, the direct attempt to place the actual
OP matrix in the standard sufficient/P/hidden-Z--P classes is blocked by a
one-entry sign obstruction: the standard LCP convention must use `-K`, whose
diagonal entries are `-1`.

This is a mechanism kill for those standard class theorems, not a claim that
no theorem from linear complementarity can ever apply.

## 1. Exact translation into LCP coordinates

Let `K=H^(-1)` be the unit-diagonal mesh matrix and, for a deleted set `D`,
let

```text
M_D=[e_i : i notin D | K e_j : j in D]
```

in coordinate order.  Claim 92 identifies quotient closure with
`M_D^(-1)>=0`; submodule closure is the identical predicate after replacing
`K` by `K^T`.  Thus the desired statement counts, by `|D|`, the accepted
complementary bases of `[I|K]` and `[I|K^T]`.

The standard LCP `w=Az+b`, `w,z>=0`, `w^Tz=0` uses the paired columns of
`[-A|I]`, equivalently `[I|-A]` after swapping the two blocks.  Fukuda--Terlaky
write the LCP explicitly in this convention and realize its sign vectors in
the kernel of `[-b|-A|I]`; see
`references/derived/text/fukuda-terlaky-linear-complementarity-oriented-matroids.txt`,
lines 23--27 and 85--103.  Therefore the OP complementary configuration
`[I|K]` corresponds to the LCP matrix

```text
A=-K,                                                       (1.1)
```

not to `A=K`.  Taking `A=K` gives `[I|-K]`, the wrong reorientation.  This is
the same Gale-sign mismatch already isolated in
`2026-07-16-130852-codex-marked-sink-recurrence-and-gale-sign-audit.md`.

The individual complementary changes of basis are indeed principal-pivot
operations.  Tsatsomeros defines the principal pivot transform by the usual
four block formulas in
`references/items/arxiv/math-9807132v1/source/arxiv-source.tex`, lines 233--251,
and proves its domain--range exchange property at lines 284--313.  His
factorization and complementary-column relation occur at lines 361--420.
This validates the vocabulary but does not supply a transpose enumeration.

## 2. Why the standard sufficient/P-matrix route cannot start

Fukuda--Terlaky define column sufficiency by excluding a strictly
sign-reversing pair `(Az,z)`, row sufficiency dually, and sufficiency as both;
see the extracted paper, lines 162--176.  Put `A=-K` as required by (1.1) and
take `z=e_i`.  Since `K_ii=1`,

```text
z_j(Az)_j = 0  for j != i,
z_i(Az)_i = -1.
```

Hence `(Az,z)` is strictly sign-reversing, so `-K` is not column sufficient
and therefore is not sufficient.  The same negative `1 x 1` principal minors
also show immediately that `-K` is not a P-matrix.

Consequently the following standard bridges do not apply to the correctly
oriented OP matrix:

- Fukuda--Terlaky's primal/dual complementarity theorem under weak
  sufficiency.  The linear statement is an existence alternative---exactly
  one of a primal and dual complementary solution exists---under the sign
  hypotheses at lines 124--156, and sufficient matrices are the uniform
  matrix class at lines 162--176.  Our `-K` fails the first required class
  condition.
- P-matrix invariance under principal pivots.  Tsatsomeros gives the
  P-matrix definition and the preservation/equivalence theorem at lines
  667--741.  The matrix `-K` is not a P-matrix before any pivot.
- The familiar hidden-Z route through hidden-Z **and P** matrices.
  Tsatsomeros records precisely this intersection and its preservation at
  lines 750--770.  The P condition already fails.  This does not decide
  whether `-K` can be hidden Z in isolated examples, nor whether a different
  hidden-Z theorem could be useful.

The foundational source for row/column sufficiency is R. W. Cottle,
J.-S. Pang, and V. Venkateswaran, *Sufficient matrices and the linear
complementarity problem*, Linear Algebra Appl. 114/115 (1989), 231--249,
DOI `10.1016/0024-3795(89)90463-1`.  Its exact definitions and the relevant
duality are also reproduced in the freely available primary Fukuda--Terlaky
paper checked above.

## 3. What the duality theorem actually says

Fukuda--Terlaky's oriented-matroid duality theorem asserts that, under weak
sufficiency, exactly one of the primal and dual systems has a nonnegative
complementary vector; see lines 300--320 for the oriented-matroid statement
and lines 124--156 for its linear specialization.  It is not an equality of
the numbers of all accepted complementary bases, and it does not preserve the
number `|D|` of columns chosen from the second block.  The later basis-pivot
algorithm produces a terminal primal or dual basis; it does not pair all
accepted bases grade by grade.

The targeted search also checked the standard principal-pivot, P-matrix,
row/column-sufficient, hidden-Z, oriented-matroid complementarity, and total-
positivity interfaces.  No exact theorem was found asserting

```text
sum_(D : M_D(K)^(-1)>=0) q^|D|
 =
sum_(D : M_D(K^T)^(-1)>=0) q^|D|                         (3.1)
```

for mesh matrices, or even for a standard LCP class containing the correctly
reoriented matrices `-K`.

## 4. Campaign consequence

Linear-complementarity terminology remains useful for stating the cells and
pivots, but the cheap hoped-for import is exhausted: standard sufficient,
P-matrix, and hidden-Z--P theorems cannot subsume mesh reciprocity with the
required sign.  Any future LCP return should begin with a theorem whose
hypotheses are checked directly on `[I|K]` (including its reorientation) and
whose conclusion is a graded count, not merely existence of one primal or
dual solution.

## Proposed ledger changes

- Record the LCP/principal-pivot search as a checked negative mechanism result:
  the OP complementary bases use the standard LCP matrix `-K`, which is never
  column sufficient and never a P-matrix because its diagonal is `-1`.
- Record that the checked Fukuda--Terlaky duality is an existence alternative,
  not the required graded transpose equinumeration.
- Do not record a general exclusion of LCP methods; only the standard
  sufficient/P/hidden-Z--P bridges have been ruled out.
