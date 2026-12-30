# Radical-square refinement of the top--socle sign quotient

Date: 2026-08-11T13:27:01+09:00

Agent: codex

Status: proved/agent

## Statement

Let `A` be a basic finite-dimensional algebra, let `J=rad A`, and assume
`J^3=0`.  Fix disjoint sets `T,S` of primitive vertices.  In addition to the
arrow ideal `I_(T,S)` from Claim 68, put

```text
K_(T,S) = direct-sum e_j J^2 e_i,
```

where the sum ranges over all ordered pairs `(i,j)` which do not satisfy
`i in T` and `j in S`.  Then every nonsimple brick `M` with

```text
supp(top M)=T,                 supp(soc M)=S
```

is annihilated by `I_(T,S)+K_(T,S)`.

Consequently radical-cube-zero brick-infinitude concentrates in a quotient
`C` having the following three-block form, for
`N=Q_0\(T union S)`:

- an arrow of `C` either starts in `T` or ends in `S`;
- `(rad C)^2=e_S(rad C)^2e_T`;
- the corner algebras `e_TCe_T` and `e_SC e_S` have radical square zero;
- the neutral corner `e_NCe_N` is semisimple.

If a minimal brick-infinite algebra with radical cube zero were a
counterexample to Enomoto's conjecture, it would itself have this form for
some nonempty disjoint pair `(T,S)`.

## The radical-square ideal

Because `J^3=0`, multiplication by `J` kills `J^2` on both sides.  Hence
`J^2` is a semisimple `A/J`-bimodule and decomposes as the direct sum of its
primitive components `e_jJ^2e_i`.  The sum `K_(T,S)` is therefore a
two-sided ideal.

Take `x in e_jJ^2e_i`.  If `i` is not in `T`, then

```text
e_iM subset JM,
```

so `x(e_iM)` is contained in `J^3M=0`.  If `j` is not in `S`, then

```text
xM subset e_jJ^2M subset e_j soc M=0.
```

Thus `xM` can be nonzero only when `i in T` and `j in S`.  This proves that
`K_(T,S)M=0`.  Claim 68 already gives `I_(T,S)M=0`.

## The refined quotient

Set

```text
C=A/(I_(T,S)+K_(T,S)).
```

The arrow assertion is precisely the definition of `I_(T,S)`.  The image of
`J^2` is the radical square of `C`, and all its primitive components except
those from `T` to `S` were killed.  Hence

```text
(rad C)^2=e_S(rad C)^2e_T.
```

Since `T` and `S` are disjoint, the radical squares of the two diagonal
corners vanish.  There are no arrows between neutral vertices, so the
neutral corner is semisimple.  In coarse block order, the only possible
arrows are

```text
T -> T,       T -> N,       T -> S,
                              N -> S,       S -> S,
```

and every nonzero product of two radical arrows runs from `T` to `S`.

## Concentration and minimality

Claim 68 supplies one pair `(T,S)` shared by infinitely many bricks.  All of
them descend further to `C`, so `C` is brick-infinite.  Inflation along the
quotient preserves bricks, Hom spaces, and semibricks.  Thus if the original
algebra is a counterexample, so is `C`.

If the original algebra is chosen minimal among its brick-infinite
quotients, the quotient map to `C` cannot be proper.  It follows that the
minimal algebra itself has the displayed three-block structure.

## Canonical implications

- In the higher-rank radical-cube-zero problem, arbitrary radical-square
  components are no longer part of the residue: only the `T`-to-`S`
  bimodule survives.
- The remaining problem is an off-diagonal gluing problem between two
  radical-square-zero corner algebras through a semisimple neutral block.
- Internal length-two paths in `T`, internal length-two paths in `S`, and
  every length-two path starting outside `T` or ending outside `S` can be
  discarded without losing the selected infinite brick family.
