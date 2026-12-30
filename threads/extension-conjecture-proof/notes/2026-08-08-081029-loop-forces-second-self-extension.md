# A loop forces a second self-extension

Date: 2026-08-08T08:10:29+09:00
Agent: codex

## Statement

Let `A` be a finite-dimensional split basic algebra, let `p` be a primitive
idempotent, and let `S=pA/pJ` be the corresponding simple right module. Then

```text
Ext_A^1(S,S) != 0  =>  Ext_A^2(S,S) != 0.              (1)
```

More precisely, every loop arrow at `p` occurs with nonzero pure-loop
coefficient in at least one minimal relation from `p` to `p`.

If there is exactly one loop and

```text
B=A/A(1-p)A ~= k[x]/(x^d),       d>=2,
```

then after tensoring the minimal resolution of `S` with `B`, its first two
positive differentials contain the rank-one chain

```text
B  --x^(d-1)-->  B  --x-->  B.                         (2)
```

Thus a hypothetical Extension-Conjecture counterexample cannot escape at
degree two. Its first possible escape is the next overlap of the marked
minimal relation.

## Proof of (1)

Choose a bound-quiver presentation

```text
A ~= kQ/I
```

with arrow ideal `R_Q` and admissible `I`. Let `alpha` be a loop at the
vertex `p`. Choose a minimal relation space `mathcal R` whose images form a
basis of

```text
I/(R_Q I + I R_Q).
```

The elements of `mathcal R` generate `I` as a two-sided ideal.

Define an algebra homomorphism

```text
epsilon_alpha:kQ -> k[t]
```

by sending `p` to `1`, every other vertex idempotent to `0`, `alpha` to
`t`, and every other arrow to `0`. Since `A` is finite-dimensional, the
class of `alpha` is nilpotent, so `alpha^N in I` for some `N`. Therefore

```text
t^N in epsilon_alpha(I).                               (3)
```

If `epsilon_alpha(rho)=0` for every `rho in mathcal R`, then the two-sided
generation of `I` by `mathcal R` would give `epsilon_alpha(I)=0`, contrary
to (3). Hence some minimal relation `rho` has a nonzero pure `alpha`-power
coefficient. Such a relation necessarily starts and ends at `p`.

For right modules, the first two terms of the standard minimal resolution
of `S` are indexed respectively by arrows starting at `p` and minimal
relations starting at `p`:

```text
P_1 = direct-sum_(a:p->q) qA,
P_2 = direct-sum_(rho:p->q) qA.
```

The relation `rho:p->p` therefore supplies a summand `pA` of `P_2`.
Minimality identifies the multiplicity of `pA` in `P_2` with
`dim_k Ext_A^2(S,S)`, proving (1).

## The one-loop initial normal form

Put `f=1-p`. The map `epsilon_alpha` identifies

```text
A/AfA ~= k[t]/epsilon_alpha(I).
```

Under the one-loop hypothesis this quotient is `k[t]/(t^d)`. Consequently
the smallest `t`-adic order among the nonzero polynomials
`epsilon_alpha(rho)`, for minimal relations `rho:p->p`, is exactly `d`.
Choose one with order `d`.

In the right-simple resolution, the component of its relation vector in
the `alpha`-summand of `P_1` is obtained by deleting the initial `alpha`
from its pure-loop terms. After tensoring on the right with `B`, every
projective away from `p` and every excursion term vanishes. The selected
component becomes

```text
u x^(d-1),       u in B^times,
```

while all other marked-relation components are scalar multiples of
`x^(d-1)`. A change of basis in the degree-two free `B`-module therefore
puts the marked row into the form

```text
[x^(d-1),0,...,0].
```

The degree-one differential is multiplication by `x`, giving (2).

## Boundary exposed

The two maps in (2) are the beginning of the standard two-periodic
resolution of the residue field over `k[x]/(x^d)`. The ambient algebra can
avoid the next marked projective only by resolving the kernel of
`x^(d-1)` through projectives supported on `f`. Equivalently, the first
genuinely open datum is a degree-three syzygy which absorbs the standard
next multiplication-by-`x` map through complementary vertices.

For `d=2`, claim 3 shows that strict ambient square-zero prevents this
absorption in every degree. The remaining first-excursion case has
`x^2!=0` in `A` but `x^2 in pAfAp`; the relation is necessarily visible in
`P_2`, and only its self-overlap can escape.

The degree-three escape really occurs, even in characteristic zero. As a
bounded falsification test, take the two-vertex algebra with loops `x,y`,
arrows `a:1->2`, `b:2->1`, and relations

```text
x^2+ab,       xa+ay,       y^2,       ba,       rad^4.
```

Exact QPA computation over `Q`, `GF(2)`, and `GF(5)` gives dimension `12`,

```text
dim Ext^i(S_1,S_1), i=0,...,8:
1,1,1,0,1,1,1,0,1,
```

and `Omega^4(S_1)~=S_1`. The rational calculation persists after scalar
extension to every characteristic-zero field. Thus the tempting strengthening
`Ext^1!=0 => Ext^3!=0` is false; this example escapes at the first overlap
but returns one degree later. The calculation is a diagnostic boundary, not
a counterexample to the Extension Conjecture. Its verifier and result are
[`verify_degree_three_escape.py`](../../../experiments/extension-conjecture-proof/verify_degree_three_escape.py)
and [`degree-three-escape.json`](../../../results/extension-conjecture-proof/degree-three-escape.json).

## Canonical implications

- The Extension Conjecture is universally true through degree two over
  split finite-dimensional algebras: a loop forces both the first and the
  second self-extension.
- In the one-loop derived-quotient reduction, the first two local maps are
  forced to be the standard truncated-polynomial pair. Any counterexample
  must transfer their next overlap, not the original relation, to the
  complementary corner.
