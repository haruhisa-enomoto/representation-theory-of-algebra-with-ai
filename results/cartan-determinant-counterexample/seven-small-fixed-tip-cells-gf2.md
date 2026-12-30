# Computation: seven small determinant-negative fixed-tip cells

Date: 2026-07-23T02:21:23+09:00
Agent: codex
Status: verified-computationally

## Question and scope

This computation exhausts seven explicit coefficient boxes over `GF(2)`
around two-vertex monomial algebras of dimension at most 13 and Cartan
determinant `-1`.  Each seed has a minimal tip of length at least three with a
strictly shorter parallel nontip.  The seven boxes contain 76 raw coefficient
assignments.

For every assignment, QPA computes the completely reduced Gröbner basis.
Only assignments with exactly the seed tips and nontips are counted as
fixed-tip points, and only admissible quotients are subjected to the Cartan
and syzygy tests.  This is an exact statement for the seven displayed boxes,
not for every deformation of the seeds or every two-point algebra.

## Conventions and encoding

Path products are read left to right.  QPA uses right modules and its default
length-left-lexicographic path order.  The coefficient boxes are:

1. `a:0->1`, `b,c,d,e:1->0`, tips
   `ab,ac,ba,ca,aea,dad,dae,ead`, with `aea+epsilon ada`.
2. `a,b:0->1`, `c,d:1->0`, tips
   `ac,ad,bc,ca,cb,bdb`, with `bdb+epsilon bda`.
3. `a:0->1`, `b,c,d:1->0`, tips
   `ab,ba,ada,cac,cad,daca`, with
   `ada+epsilon aca` and `daca+lambda ca+mu da`.
4. `a:0->1`, `b,c:1->0`, tips `aca,bab,abac,caba`, with
   `aca+epsilon aba`, `abac+lambda ab+mu ac`, and
   `caba+nu ba+xi ca`.
5. `a,b:0->1`, `c,d:1->0`, tips
   `ac,ad,bc,cb,bdb,dbda`, with `dbda+x ca+y da+z db`.
6. The same quiver, tips `ac,ad,bc,cb,bda,bdbd,dbdb`, with
   `bdbd+alpha bd` and `dbdb+beta ca+gamma da+delta db`.
7. The same quiver, tips `ac,ad,bc,ca,bdb,dbd,cbda`, with
   `cbda+x cb+y da+z db`.

All coefficients range independently over `GF(2)` in the ambient box.  The
machine-readable artifact lists every assignment, its reduced tips,
admissibility, dimension, and selection status.

For each admissible fixed-tip point, the verifier computes and decomposes the
second syzygy of both simple right modules.  A QPA isomorphism test, rather
than equality of dimension vectors, detects a recurring simple summand.

## Implementation

- Program:
  [`seven-small-fixed-tip-cells-gf2-python-qpa.py`](../../experiments/cartan-determinant-counterexample/seven-small-fixed-tip-cells-gf2-python-qpa.py)
- Backend and version: `qpa-rust` Python binding `0.1.0`
- Field and module side: `GF(2)`, right modules
- Exact command:

```text
uv run python -u experiments/cartan-determinant-counterexample/seven-small-fixed-tip-cells-gf2-python-qpa.py --output data/cartan-determinant-counterexample/seven-small-fixed-tip-cells-gf2.json
```

- Nondeterminism: none

## Output

- Machine-readable artifact:
  `seven-small-fixed-tip-cells-gf2.json`
- The program is the verifier.  Assertions check per-cell and total point
  counts, dimension, Cartan matrix, determinant, and the existence of a
  recurring-simple certificate.

## Result

| Cell | Ambient | Same tips/nontips | Admissible | Inhomogeneous |
|---|---:|---:|---:|---:|
| one-by-four `aea` | 2 | 2 | 2 | 1 |
| double-Kronecker `bdb` | 2 | 2 | 2 | 1 |
| one-by-three `ada` | 8 | 2 | 2 | 1 |
| one-by-two `aca` | 32 | 2 | 2 | 1 |
| double-Kronecker `dbda` | 8 | 2 | 2 | 1 |
| double-Kronecker two diamonds | 16 | 8 | 4 | 3 |
| double-Kronecker `cbda` | 8 | 2 | 2 | 1 |
| **Total** | **76** | **20** | **16** | **9** |

The four same-tip but nonadmissible points in the two-diamond box are not
bound-quiver algebras in the campaign stratum and are excluded before Cartan
computation.

Every one of the 16 admissible fixed-tip points has dimension 12 or 13 and
Cartan matrix either

```text
[[2,3], [3,4]]  or  [[3,2], [5,3]],
```

both of determinant `-1`.  In every case one of the two simples occurs as a
direct summand of its second syzygy.  Therefore that simple has infinite
projective dimension, every algebra has infinite global dimension, and no
case is unresolved.  The seven cells contain no counterexample.

## Canonical implications

Nine additional genuinely inhomogeneous determinant-negative algebras are
excluded.  Across all eight fixed-tip cells now recorded in the thread, the
decisive obstruction remains a same-simple direct summand in the second
syzygy.
