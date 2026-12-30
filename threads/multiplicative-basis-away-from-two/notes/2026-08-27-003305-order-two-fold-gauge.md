# The order-two fold gauge

Date: 2026-08-27T00:33:05+09:00
Agent: codex
Status: proved/agent

## Result

Let `k` be algebraically closed with `char(k)≠2`, and let

```text
R=k[r]/(r⁴).
```

Every element

```text
U=A r²+B r³,                 A≠0,                    (G.1)
```

is the exact square of a generator of `rad R`.  More precisely, choose
`a∈k×` with `a²=A` and set

```text
r'=a r+(B/(2a))r².                                    (G.2)
```

Then

```text
(r')²=U,          (r')³=a³r³,          (r')⁴=0.       (G.3)
```

The change `r↦r'` is upper triangular for the radical filtration and preserves
the ray of `r`.  Thus a lifted order-two fold return can be normalized exactly
without disturbing its radical layers.

## Proof

For arbitrary `a,b,c∈k`, with `a≠0`, put

```text
s=a r+b r²+c r³.
```

Since every term of degree at least four vanishes,

```text
s²=a²r²+2ab r³,              s³=a³r³.                (1.1)
```

The cubic coefficient `c` does not enter the square.  Taking

```text
a²=A,                 b=B/(2a)
```

in `(1.1)` gives `(G.2)`--`(G.3)`.  Because the coefficient of `r` in `r'`
is nonzero,

```text
r'=r(a+(B/(2a))r)
```

is `r` times a corner unit.  Hence it generates the same radical, represents
the same ray, and the transition from

```text
1,r,r²,r³       to       1,r',(r')²,(r')³
```

is triangular with nonzero diagonal.

## The characteristic boundary

The exact transformation of the cubic coefficient is

```text
(A,B) ↦ (a²A, a³B+2abA)                                (2.1)
```

after allowing an initial return `Ar²+Br³` and a generator change with linear
coefficient `a`.  The translation term in the cubic coordinate is a multiple
of `2`.  Thus:

- when `2≠0`, every cubic coefficient clears;
- when `2=0`, the quadratic correction `br²` cannot change it.

No sign convention, contour classification, or global form theorem is hidden
in this calculation.  Once the structural proof shows that the only repeated
input is an order-two corner return, `(1.1)` is the whole characteristic
dependence.

## Canonical implications

- The characteristic-not-two fold correction is an exact one-line generator
  change, not an iterative formal-power-series argument.
- Any remaining characteristic dependence in the campaign must be traced to
  the structural assertion that repeated correction inputs occur only in this
  square block.
