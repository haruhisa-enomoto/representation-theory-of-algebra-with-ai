# Source boundary and initial determinant-negative strata

Date: 2026-07-23T02:09:20+09:00
Agent: codex

## Status and exact target

The campaign seeks a finite-dimensional algebra `A` over a field with
finite global dimension and `det C(A) != 1`.  No such algebra is established
here.  The Cartan determinant conjecture remains open: Chen--Xi explicitly
state both the conjecture and its current open status in
`references/items/arxiv/2603.20643v2/source/arx-02606.tex`, lines 235--245
and 1144--1162.

This note records the source-checked boundary used to choose searches and
three exact finite strata closed at campaign launch.  Detailed computational
encodings belong in `results/cartan-determinant-counterexample/`; machine
outputs belong in `data/cartan-determinant-counterexample/`.

## Necessary envelope

Let `A` be a hypothetical counterexample.

1. Its Cartan determinant is `-1`.  Finite global dimension makes the Cartan
   map unimodular, hence gives determinant `+1` or `-1`; see Eilenberg,
   Proposition 21, in
   `references/derived/text/eilenberg-cohomologically-finite-dimension.txt`,
   lines 546--576, and the modern Artin-algebra formulation in Chen--Xi,
   lines 1146--1150.
2. Its global dimension is at least three.  Zacharia's Theorem A proves
   determinant one for global dimension two; see
   `references/derived/text/zacharia-cartan-gldim-two.txt`, lines 99--115.
3. Its radical cube is nonzero.  Fuller--Huisgen-Zimmermann prove determinant
   one when `J^3=0` and global dimension is finite; see
   `references/derived/text/fuller-huisgen-zimmermann-gnc-cartan-1986.txt`,
   lines 580--603.  Thus its Loewy length is at least four.
4. In the split elementary setting, its ordinary quiver has no loops.  The
   strong no-loop theorem for one-dimensional simples is stated in
   `references/items/arxiv/1103.5361v1/source/arxiv-source.tex`, lines
   509--530.
5. It cannot carry the positive grading covered by Wilson's theorem.  The
   grading hypotheses and determinant-one conclusion are in
   `references/derived/text/wilson-cartan-graded-modules.txt`, lines
   194--200 and 545--569.  Saorín's broader strongly adequate monoid-graded
   version is in
   `references/derived/text/saorin-monoid-gradings-cartan.txt`, lines
   227--256.
6. Every associated monomial algebra in the sense of
   Green--Hille--Schroll must have infinite global dimension.  Their fixed-tip
   theorem gives the same normal basis and Cartan matrix and bounds the
   deformed algebra's global dimension by the monomial algebra's; see
   `references/items/arxiv/1707.07877v2/source/arxiv-source.tex`, lines
   716--745.

A rank-one Cartan matrix has one positive entry.  Unimodularity would force
that entry to be one, so a counterexample has at least two simple modules.
The smallest live general envelope is therefore rank at least two, global
dimension at least three, and Loewy length at least four.

Two reductions further guide minimal searches.  Zacharia's Lemma 2 and
Theorem B delete a simple of projective dimension one without increasing
global dimension or changing the determinant
(`zacharia-cartan-gldim-two.txt`, lines 138--192).  Han--Qin prove determinant
multiplicativity across suitable recollements, derived invariance, and a
reduction of the universal conjecture to 1-derived-simple algebras in
`references/items/arxiv/1410.3223v2/source/arxiv-source.tex`, lines 630--635,
782--789, and 811--852.  Thus a counterexample minimal in simple rank has no
projective-dimension-one simple and must evade these decompositions.

## Closed initial strata

The QPA Python preflight passed with `qpa-rust` version `0.1.0`.  All module
computations below use right modules; path products are read left to right.

### Homogeneous double-Kronecker relation spaces

For the quiver `a,b:v0->v1`, `c,d:v1->v0` over `GF(2)`, every pair of
quadratic relation subspaces was checked with truncations `J^4` and `J^5`.
The 8,978 raw presentations reduce to 476 coupled arrow-basis orbits.  There
are 32 determinant-`-1` orbits, and every one has a simple right module as a
direct summand of its second syzygy.  Hence all 32 have infinite global
dimension.  The exact record is
[`two-vertex-quadratic-subspaces-gf2.md`](../../../results/cartan-determinant-counterexample/two-vertex-quadratic-subspaces-gf2.md).

### Three-vertex one-binomial truncations

For connected simple directed three-vertex quivers with an oriented cycle,
all algebras `GF(2)Q/(J^L,p+q)` with `L=3,4` and distinct parallel paths
`p,q` of allowed lengths were reduced by vertex symmetry and opposite
algebra.  None of the 24 resulting classes has unimodular Cartan matrix, so
none can have finite global dimension.  The exact record is
[`three-vertex-one-binomial-gf2.md`](../../../results/cartan-determinant-counterexample/three-vertex-one-binomial-gf2.md).

### First inhomogeneous fixed-tip variety

The monomial tips

```text
ac, cb, da, db, bcad
```

on the double-Kronecker quiver give dimension 12 and Cartan matrix
`[[4,3],[3,2]]`, of determinant `-1`.  Under QPA's default admissible order,
the admissible reduced coefficient box has six parameters:

```text
ac,
cb+u ca,
da+v ca,
db+w ca,
bcad+p ad+q bc+r bd.
```

Critical-overlap reduction gives

```text
p=ru,  q=rv,  r(w+uv)=0.
```

Exactly 12 `GF(2)` points satisfy these equations; four have a genuinely
inhomogeneous quartic relation.  QPA independently verifies the prescribed
reduced tips and nontips at all 12 points.  Every point has

```text
Omega^2(S0) = S0 direct-sum M,
```

where the dimension vectors are `(3,1)=(1,0)+(2,1)`.  The summand is checked
by module isomorphism, not merely by dimension.  Therefore `pd(S0)=infinity`
throughout the variety.  See
[`double-kronecker-fixed-tip-gf2.md`](../../../results/cartan-determinant-counterexample/double-kronecker-fixed-tip-gf2.md).

An exploratory 512-point box initially allowed tails on `ac`.  That was not
one fixed-tip variety: with QPA's path order, any nonzero such tail changes
the leading tip, and incompatible inequalities show that the advertised
coordinates cannot all coexist under an admissible multiplicative order.
The durable computation uses the corrected 64-point ambient box and checks
actual completely reduced Gröbner tips.  Dimension or Cartan agreement alone
must not be used as a fixed-tip membership test.

## Present obstruction and next discriminator

The first source-backed deformation route does produce small, genuinely
inhomogeneous determinant-negative algebras, but all retain the same short
homological obstruction: a simple recurs in its second syzygy.  The next
fixed-tip strata should therefore be chosen not only for determinant `-1`
and nonhomogeneous tails, but also for a monomial seed whose early simple
syzygies do not already force this recurrence.

## Canonical implications

- Claims 1--5 in [`CLAIMS.md`](../CLAIMS.md) record the open status, the
  source-checked envelope, and the three exact closed computational scopes.
- The campaign remains active.  No finite-global-dimension
  determinant-negative candidate survives these strata.
