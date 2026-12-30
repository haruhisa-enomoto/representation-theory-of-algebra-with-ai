# A counterexample to Ingalls--Paquette Conjecture 4.7

Date: 2026-08-09T23:10:58+09:00
Agent: codex
Status: proved/agent; exact QPA verification over `Q`, `GF(2)`, and `GF(5)`

## Target and literature status

Ingalls and Paquette, *Homological behavior of idempotent subalgebras and Ext
algebras*, state Conjecture 4.7 as follows: if `e` is acyclic and both `A` and
`Gamma=(1-e)A(1-e)` have finite global dimension, then the Yoneda ring

```text
Y(e)=Ext_A^*(S_e,S_e),    S_e=eA/e rad A,
```

has finite global dimension.  The definitions and conjecture are at
arXiv:1703.08725v2, source lines 253--261; the published paper is *Sci. China
Math.* 63 (2020), 309--320, DOI `10.1007/s11425-017-9308-1`.

A current-literature search on 2026-08-09 found no later resolution of this
exact conjecture.  Klapproth, *A method for constructing minimal projective
resolutions over idempotent subrings*, arXiv:2111.03311v3, explicitly says the
endpoint-only matter is not finally resolved at source lines 188--197.  His
Theorem at lines 620--673 proves the stronger-hypothesis case in which every
idempotent subring sandwiched between `Gamma` and `A` has finite global
dimension.

All modules below are right modules, as in Ingalls--Paquette.  Paths are
multiplied left-to-right.

## Counterexample

Let `k` be any field.  Let

```text
       a1       a2       a3       a4
  1 ------> 2 ------> 3 ------> 4 ------> 1
```

and put

```text
A = kQ/(a1 a2, a2 a3 a4),    e=e1+e3+e4.
```

This is the cyclic Nakayama algebra with Kupisch series `(2,3,4,3)`.  Write
`P_i=e_iA` and `S_i=P_i/rad P_i`.

The minimal projective resolutions of the four simples have projective terms

```text
0 -> P1 -> P3 -> P2 -> P1 -> S1 -> 0,
0 -> P1 -> P3 -> P2 -> S2 -> 0,
0 -> P4 -> P3 -> S3 -> 0,
0 -> P1 -> P4 -> S4 -> 0.
```

For example, the first three differentials in the resolution of `S1` send the
relevant projective generators to `a1`, `a2`, and `a3 a4`, respectively.  The
two defining monomial relations show exactness; all maps are radical, so the
resolutions are minimal.  Consequently

```text
gldim A = 3.
```

Every positive-length path from vertex `2` back to vertex `2` contains the
relation `a2 a3 a4`.  Hence

```text
Gamma=(1-e)A(1-e)=e2 A e2 is isomorphic to k,
```

so `gldim Gamma=0`.

The Ext-quiver `Q_e` is the full subquiver on vertices `1,3,4`, hence it is

```text
3 -> 4 -> 1.
```

Thus `e` is acyclic, exactly in the sense of Conjecture 4.7.

## The Yoneda ring

Applying `Hom_A(-,S_j)` to the minimal resolutions gives all nonzero positive
Ext groups between summands of `S_e=S1+S3+S4`:

```text
Ext_A^1(S3,S4) = k,    Ext_A^1(S4,S1) = k,
Ext_A^2(S1,S3) = k,    Ext_A^3(S1,S1) = k.
```

Every other such positive Ext group is zero.  All products of two
positive-degree classes vanish.  Indeed, the only composable pairs which can
have total degree at most `3` would land in

```text
Ext_A^2(S3,S1),  Ext_A^3(S4,S3),  or  Ext_A^3(S1,S4),
```

and all three groups vanish; products of total degree at least `4` vanish
because `gldim A=3`.

It follows that `Y(e)` is the radical-square-zero algebra whose vertices are
`S1,S3,S4` and whose arrows are the four displayed Ext classes.  In
particular, the degree-three class in `Ext_A^3(S1,S1)` is a loop in the
Gabriel quiver of `Y(e)`.  The radical of the corresponding indecomposable
projective `Y(e)`-module therefore contains its own simple top as a direct
summand.  Its syzygies never vanish, and

```text
gldim Y(e) = infinity.
```

Thus `e` is acyclic and both `A` and `Gamma` have finite global dimension, but
`Y(e)` does not.  This refutes Ingalls--Paquette Conjecture 4.7 over every
field.

## Compatibility with Klapproth's later theorem

The example does not contradict Klapproth's sandwiched-subring theorem.  For
`e'=e1+e3`, the sandwiched corner

```text
Gamma_{e'}=(1-e')A(1-e')=(e2+e4)A(e2+e4)
```

is the radical-square-zero algebra on a two-cycle, so it has infinite global
dimension.  Therefore the later theorem's additional hypothesis fails in the
predicted place.

## Computational verification

The exact QPA verifier reconstructs the algebra, all four simple resolutions,
the complement corner, all selected Ext dimensions, and QPA's minimal Yoneda
generators through degree `5`.  Over `Q`, `GF(2)`, and `GF(5)` it returns

```text
dim A = 12,  gldim A = 3,  gldim Gamma = 0,
dim Y(e)_0,...,dim Y(e)_5 = (3,2,1,1,0,0),
minimal-generator counts = (3,2,1,1,0,0),
gldim Y(e) = infinity.
```

The equality of the positive-degree generator counts and Ext dimensions is
QPA's independent check that the span of positive Yoneda products is zero.
The finite-field computations have only their stated scope; the elementary
resolution argument above proves the result over an arbitrary field.

Evidence:

- [`computation summary`](../../../results/paper-conjecture-resolutions/ingalls-paquette-conjecture-4-7-counterexample.md)
- [`verification program`](../../../experiments/paper-conjecture-resolutions/verify-ingalls-paquette-conjecture-4-7-counterexample.py)
- local certificate:
  `data/paper-conjecture-resolutions/ingalls-paquette-conjecture-4-7-counterexample.json`

## Canonical implications

- Ingalls--Paquette Conjecture 4.7 is refuted over every field by a
  12-dimensional cyclic Nakayama algebra.
- The conjecture is excluded from future target selection in the umbrella
  thread.
