Date: 2026-08-07T17:49:26+09:00
Agent: codex

# Even-global-dimension quadratic monomial bases fail the fractional-CY route

## Targeted consequence

Let `Lambda` be a connected split basic finite-dimensional quadratic monomial
algebra whose quiver has two vertices, no loops, and arrows in both directions.
If `Lambda` has finite even global dimension, then

```text
Hom_Lambda(DLambda,Lambda) != 0.
```

In particular, no such algebra of global dimension four is twisted
`7/3`-Calabi--Yau.  Thus its ordinary trivial extension cannot solve the
rank-two self-injective depth-three target through the Darpö--Iyama
fractional-Calabi--Yau construction.

## Why a `7/3` base must have `Hom(DLambda,Lambda)=0`

Apply Darpö--Iyama, arXiv:1702.01866v3, Corollary `fracCY`, source lines
868--887, with

```text
d=4,       a=3,       b=7,       g=gcd(5,10)=5,       ell=1.
```

Then `n=ell(4a-b)/g=1`, so the ordinary trivial extension `T(Lambda)` is
self-injective and `4`-representation-finite.  Since the ordinary trivial
extension is symmetric, the displayed basic `4`-cluster-tilting module in the
corollary becomes

```text
T(Lambda) + Lambda + Omega^5(Lambda).
```

It follows in particular that

```text
Ext^1_T(Lambda,Lambda)=0.                         (1)
```

The projection of the trivial extension gives an exact sequence of right
`T=T(Lambda)`-modules

```text
0 -> DLambda -> T -> Lambda -> 0.
```

The restriction map

```text
Hom_T(T,Lambda) -> Hom_T(DLambda,Lambda)
```

is zero because the square-zero ideal `DLambda` acts trivially on the inflated
module `Lambda`.  The associated Hom--Ext sequence therefore gives

```text
Ext^1_T(Lambda,Lambda)
    = Hom_T(DLambda,Lambda)
    = Hom_Lambda(DLambda,Lambda).                 (2)
```

Equations (1)--(2) prove the necessary vanishing.

## Quadratic monomial parity obstruction

Let `E` and `F` be the arrows in the two directions.  Form the allowed
transition graph on `E union F`: an edge `alpha -> beta` means that the
composable quadratic path `alpha beta` survives.  Form the relation graph in
the same way using the quadratic monomial relations.

Finite dimensionality makes the allowed graph acyclic.  The quadratic
monomial chain resolution says that finite global dimension is equivalent to
acyclicity of the relation graph, and that the global dimension is the largest
number of graph vertices in a directed relation path.

For each pair `(e,f)` in `E x F`, the two possible transitions are `e -> f`
and `f -> e`.  They cannot both be allowed, since that would be an allowed
two-cycle.  They cannot both be relations, since that would be a relation
two-cycle.  Hence exactly one is allowed and the other is a relation.  The two
graphs are opposite orientations and have the same maximum directed-path
length.

Put `m=gldim(Lambda)` and reverse a longest relation path.  It gives a
surviving algebra path `w` consisting of exactly `m` arrows.  The path cannot
be extended on either side, so

```text
rad(Lambda) w = 0 = w rad(Lambda).
```

When `m` is even, the alternating path starts and ends at the same quiver
vertex, say `e`; thus `w` is a nonzero element of

```text
e Lambda e  intersect  soc(_Lambda Lambda)  intersect  soc(Lambda_Lambda).
```

It defines a nonzero right-module map

```text
F_w : D(Lambda e) -> e Lambda,
F_w(lambda) = lambda(w) w.
```

Indeed, for any `a in Lambda`, the two-sided socle condition gives
`aw=c_e(a)w=wa`, where `c_e(a)` is the coefficient of `e` in the semisimple
quotient.  Consequently

```text
F_w(lambda a)=lambda(aw)w=c_e(a)lambda(w)w=F_w(lambda)a.
```

Choosing `lambda(w)=1` shows that `F_w` is nonzero.  Therefore
`Hom_Lambda(DLambda,Lambda)` is nonzero, contradicting the necessary
fractional-CY vanishing.

## Computational sanity check and bounded screen

The Python-QPA probe over `GF(2)` enumerated all acyclic quadratic transition
types, modulo arrow permutations and vertex swap, with at most four arrows in
each direction.  It used QPA for the quotient algebras, Cartan matrices, and
Hom spaces, with the quadratic monomial chain formula for global dimension.
The six global-dimension-four Cartan survivors have

```text
(p,q)=(2,3): Hom(I_i,P_i) = [9,20] or [20,9];
(p,q)=(3,4): [36,224], [49,90], [90,49], or [224,36].
```

The smallest survivor has dimension `19`, Cartan matrix
`[[3,4],[5,7]]`, and relations

```text
a0b0, a0b1, a0b2, b0a1, b1a1, a1b2.
```

QPA independently built its `38`-dimensional symmetric trivial extension.
The two inflated indecomposable projectives have respectively
`dim Ext^1=9` and `20`, agreeing with (2).  These computations are sanity
checks for the uniform proof, not its scope.

Scratch programs:

```text
.research-scratch/yamdom-counterexample/2026-08-07-rank2-selfinjective/
  fractional_cy_quadratic_monomial_screen.py
  fractional_cy_candidate_trivext.py
```

Engine and conventions: Python `qpa` binding to the source-faithful Rust QPA
port; `GF(2)`; right modules; path products written left-to-right.

## Scope

The obstruction is uniform in the number of arrows and over every field in
the split basic setting.  It uses both quadraticity and monomiality.  A
nonmonomial two-simple algebra of global dimension four could still be twisted
`7/3`-Calabi--Yau, and a quadratic monomial trivial extension could still
contain some unrelated isolated module rigid through degree three.

## Canonical implications

- Close the entire quadratic monomial two-point base class for the
  `7/3`-fractional-CY trivial-extension construction.
- Any next base for this construction must be nonmonomial and must pass the
  cheap necessary screen `Hom_Lambda(DLambda,Lambda)=0` before derived or
  trivial-extension calculations.
