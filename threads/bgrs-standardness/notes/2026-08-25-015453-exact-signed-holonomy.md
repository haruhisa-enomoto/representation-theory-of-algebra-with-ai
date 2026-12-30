Date: 2026-08-25T01:54:53+09:00
Agent: codex
Type: theory

# Exact integration of signed unipotent holonomy

## The graph equation

Let `U` be an abelian group in which the square map is bijective.  Let
`Gamma` be a finite connected graph, with loops and multiple edges allowed,
and attach an element `a_e in U` to every edge.  Consider the equations

```text
x_v x_w = a_e                                               (1)
```

for an edge `e` with endpoints `v,w`; a loop at `v` gives `x_v^2=a_e`.

For an even closed walk

```text
v_0 -e_1- v_1 -e_2- ... -e_(2n)- v_0,
```

define its alternating holonomy by

```text
Hol(e_1,...,e_(2n))
   = a_(e_1) a_(e_3) ... a_(e_(2n-1))
     / (a_(e_2) a_(e_4) ... a_(e_(2n))).                  (2)
```

### Lemma

System (1) has a solution if and only if every even closed walk has
alternating holonomy one.  When `Gamma` is bipartite, solutions, if they
exist, form a torsor under `U`: one may multiply the variables in one color
class by `g` and those in the other by `g^(-1)`.  When `Gamma` is not
bipartite, the solution is unique.

### Proof

Choose a spanning tree `T`, a root `o`, and an arbitrary value `x_o`.  The
tree equations determine every other variable recursively.  Explicitly,

```text
x_v = b_v x_o^((-1)^d(v)),                                  (3)
```

where `d(v)` is the distance from the root and `b_v` is an alternating
product of the edge labels along the tree path.

For an edge outside `T`, substitution of (3) has two forms.  If its endpoints
have opposite tree parity, the powers of `x_o` cancel and the equation is
exactly the condition that the resulting even fundamental cycle has
holonomy one.  If the endpoints have the same parity, the equation determines
`x_o^2` (or its inverse).  Any two such odd fundamental cycles determine the
same square precisely when the even closed walk obtained by taking their
symmetric difference has holonomy one.  Thus all even holonomies being one
is sufficient, and bijectivity of the square map gives the required unique
root in the nonbipartite case.  Necessity follows immediately by alternating
the equations around an even closed walk.  The asserted freedom in the
bipartite case is evident from (1), and the tree recursion shows that it is
all the freedom.

Evidence status: **proved/agent**.

## The local unit groups in a distributive category

For an object `x` of a basic distributive category, the local endomorphism
ring is a truncated polynomial algebra

```text
A(x,x) = k[rho_x]/(rho_x^N).                                (4)
```

Indeed its ideals are linearly ordered, `rad/rad^2` has dimension at most
one, and a radical generator supplies every successive one-dimensional
layer.  Hence its normalized unit group

```text
U_x = 1+rad A(x,x)                                          (5)
```

is abelian.  If `2` is invertible in `k`, squaring is a bijection on `U_x`.
Existence and uniqueness follow recursively along the radical filtration:
modulo the next layer the derivative of squaring is multiplication by `2`.
The same argument shows that the `q`-th power map is bijective whenever `q`
is invertible in `k`.

Consequently the graph lemma applies exactly, not just on the associated
graded.  Once stable-ray transport has identified the active local unit
groups along a component, equations asking that the two endpoint gauges on a
critical wall multiply to its absorbing unit `1-theta` have the form (1).

## Meaning for the standardness campaign

The graph lemma separates the remaining proof into two independent parts.

1. **Even holonomy.**  A balanced return imposes the alternating product
   condition (2).  This is the compatibility which must be obtained from
   associativity together with Roiter's scalar cohomology vanishing after the
   transport component has been unfolded.
2. **Orientation reversal.**  An unbalanced return does not impose a new
   compatibility.  It determines one square, and the unique square root in
   `U_x` solves it when `char(k)!=2`.  The centered critical-pair
   normalization is the one-edge instance of this calculation.

If a return identifies `q` occurrences of one correction variable rather
than merely reversing the two sides of an edge, its terminal equation is
`x^q=a`.  This is the exact power-fold/bicycle block.  Higher bicycles have
already been excluded from the representation-finite target for `q>=3`; the
remaining `q=2` fold is covered by the lemma.

Thus no further formal deformation or convergence argument is needed after
the signed reduction.  The still-unproved load-bearing assertion is purely
geometric:

> After factorization chords and unit gates are contracted, stable-contour
> transport is a graph of isomorphisms of the groups (5); any failure of this
> signed-graph description gives a closed ray chain, a cleaving affine fork,
> or an order-`q` bicycle return.

## Canonical implications

- Upgrade the signed-incidence Smith calculation from a first-layer test to
  an exact nonlinear integration lemma.
- Balanced/even holonomy is the only compatibility still needing a global
  proof; orientation reversal is harmless whenever two is invertible.
- Once the transport/fold assembly theorem is proved, finite filtered
  conjugacy can be replaced on each component by the exact finite graph
  solution above.
