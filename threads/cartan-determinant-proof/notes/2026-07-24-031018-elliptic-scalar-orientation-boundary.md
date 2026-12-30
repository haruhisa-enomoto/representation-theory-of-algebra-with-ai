# Scalar elliptic inequalities fail for finite minimal tensor models

Date: 2026-07-24T03:10:18+09:00
Agent: codex, incorporating a bounded attack by internal agent
`elliptic_minimal_dga_orientation`

## Status

The Cartan determinant conjecture is not proved here.  The
Friedlander--Halperin/Sullivan elliptic-generator inequality has no direct
scalar associative analogue, even for a finite ordinary minimal tensor-DG
model of an actual finite-global-dimension algebra.  The surviving problem
is genuinely matrix-valued.

## 1. The matrix invariant

Let `A` be split basic of finite global dimension, put `S=A/rad(A)`, and
write

```text
B_d(i,j)=dim e_i Ext_A^d(S,S)e_j.
```

For the minimal tensor model `Gamma=T_S(V)`, a generator dual to `Ext^d`
has cohomological degree `1-d`.  Hence

```text
chi(V)=sum_(d>=1)(-1)^(d-1)B_d,
I-chi(V)=P_A(1)=C(A)^(-1)                            (1.1)
```

up to the fixed transpose convention.  The required statement is

```text
det(I-chi(V))>0.
```

Replacing the matrix by either `tr chi(V)` or the sum of all its entries
loses essential vertex-incidence information.

## 2. Exact finite minimal-model countertest

Over `Q`, let `N` be the cyclic Nakayama algebra on arrows

```text
a_i:i->i+1 (mod 5)
```

with relations, in path order,

```text
u=a0 a1 a2,       v=a2 a3 a4.
```

This is the Kupisch-series `(3,4,3,5,4)` algebra from claim 10.  Its two
relations have the unique overlap

```text
w=a0 a1 a2 a3 a4,
```

and there are no higher Anick chains.  Tamaroff's quiver-monomial minimal
model theorem gives the ordinary, noncompleted tensor DGA

```text
Gamma=T_S(a0,a1,a2,a3,a4,r0,r2,s),

|a_i|=0,       |r0|=|r2|=-1,       |s|=-2,

d(a_i)=0,
d(r0)=a0 a1 a2,
d(r2)=a2 a3 a4,
d(s)=r0 a3 a4-a0 a1 r2.                              (2.1)
```

The differential is triangular and decomposable, and `d^2=0` follows
directly from the overlap equality.  Tamaroff's theorem proves that

```text
H^0(Gamma)=N,       H^p(Gamma)=0 for p<0.              (2.2)
```

Thus (2.1) is a finite-generator, noncompleted minimal model with finite
homology concentrated in degree zero; completion is not responsible for
the scalar obstruction.

The source theorem for monomial quiver algebras is
`references/items/arxiv/1804.01435v3/source/arxiv-source.tex`, lines
1986--2054; the underlying monomial minimal-model formula and signs are at
lines 1898--1932.

The generator Euler matrix is

```text
chi(V)=B_1-B_2+B_3
 =
[[ 1,0,-1,0,1],
 [ 1,0, 0,0,0],
 [ 0,1, 0,0,0],
 [-1,0, 1,0,0],
 [ 0,0, 0,1,0]].
```

Consequently

```text
tr chi(V)=1,
sum_(i,j)chi(V)_(ij)=4,                               (2.3)

det(I-chi(V))=1.                                      (2.4)
```

Both natural scalarizations in (2.3) have the opposite sign from the
commutative elliptic inequality and do not vanish, even though (2.2) is the
exact finite degree-zero homology hypothesis.  The full matrix still has
the required positive determinant.

The exact calculation is reproduced by

```text
uv run python \
  .research-scratch/cartan-determinant-proof/\
  elliptic-minimal-dga-orientation/\
  verify_scalar_ellipticity_obstruction.py
```

and the simple resolutions are independently checked by the verifier cited
in claim 10.

## 3. Why the commutative proof does not transfer

For a minimal Sullivan algebra on an even space `Q` and odd space `P`, the
underlying algebra is

```text
Sym(Q) tensor Lambda(P).
```

Halperin's elliptic theorem uses three load-bearing facts:

1. the odd filtration is bounded because `Lambda(P)` is finite-dimensional;
2. `Sym(Q)` is a commutative noetherian polynomial algebra; and
3. regular-sequence length is bounded by Krull dimension.

It proves `dim Q-dim P<=0`, with equality when cohomology is concentrated in
even degrees.  The proof and its pure-tower reduction are in
`references/derived/text/halperin-finiteness-minimal-sullivan.txt`, lines
377--445 and 537--620.

None of these mechanisms survives for `T_S(V)`.  An odd tensor generator can
repeat arbitrarily, so the analogous filtration is unbounded.  Anick's
strongly-free analogue of a regular sequence has depth only

```text
0, 1, or infinity,
```

and its exact Hilbert formula naturally produces a positive real root rather
than excluding one.  See
`references/derived/text/anick-noncommutative-graded-hilbert.txt`, lines
453--490, 531--683, 975--1077.

Nor does a final triangular cell layer automatically become inert.  A
filtration by occurrences of the terminal cells can have higher
spectral-sequence differentials obtained by alternating a lower-stage
homotopy with the attachment differential.  Final concentration of homology
in degree zero therefore does not imply that each attachment is strongly
free stage by stage.  Under an additional collapse/formality hypothesis one
recovers the already known graded/formal positive class, not the general
case.

## Canonical implications

- Scalar Sullivan-style generator inequalities fail inside the exact class
  of finite minimal tensor models with finite degree-zero homology.
- Completion, Perron contraction, total generator count, trace, and
  stagewise inertness cannot supply the missing orientation.
- A viable elliptic theorem must retain the full vertex matrix and control
  orientation across non-inert higher attachments.
