# A bounded loop forces a cyclic complementary bridge edge

Date: 2026-08-09T10:32:19+09:00
Agent: codex
Type: proof and class theorem

## Statement

Let `A` be a finite-dimensional split basic algebra in the current field
scope, let `p` be primitive, put `f=1-p`, and let `S_p` be the marked simple.
Choose the complementary primitive idempotents `e_x`, and put

```text
R=f rad(A) f,                 H=fApAf subseteq R^2.
```

Define a directed graph `G_p` on the complementary vertices by

```text
x -> y       iff e_x R e_y != 0,
```

and mark such an edge when

```text
e_x H e_y=e_x A p A e_y != 0.                              (1)
```

If

```text
Ext_A^1(S_p,S_p) != 0,
dim_k Ext_A^*(S_p,S_p) < infinity,                          (2)
```

then some marked edge of `G_p` lies on a directed cycle. Equivalently, some
surviving two-step excursion through `p` has both endpoints in one strongly
connected component of the complementary radical-support graph.

Consequently the Extension Conjecture holds at `p` whenever no marked edge
lies on a directed cycle of `G_p`. This is an ungraded, non-Koszul class
theorem. In particular, it applies when the complementary radical-support
graph is acyclic.

## Products in the normalized strict model

Use claim 30's normalized strict model

```text
C^0=pAp,
C^(-n)=U tensor_(K_f) R^(tensor_(K_f)(n-1)) tensor_(K_f) V,
U=pAf,                       V=fAp.                         (3)
```

Write `I=ker(C->k)`. The compactness proof of claim 32 applies verbatim to
this normalized strict model, which is augmented and quasi-isomorphic to the
same nonproper derived quotient. Hence `I^r!=0` for every `r` under (2).

A pure negative word has complementary vertex components of the form

```text
u | r_1 | ... | r_(n-1) | v,

u in pAe_(x_0),
r_i in e_(x_(i-1)) R e_(x_i),
v in e_(x_(n-1))Ap.                                        (4)
```

Multiplication concatenates two such words. If a block

```text
b in pAp
```

of degree-zero factors occurs between them, the new junction coefficient is

```text
v b u' in f A p A f=H.                                    (5)
```

Thus every nonzero product of `q` negative homogeneous factors of the
augmentation ideal expands to a nonzero pure bar word whose complementary
vertex walk contains at least `q-1` marked edges: one for every junction
between consecutive negative factors. Internal `R` coefficients give the
unmarked or marked edges between these junctions.

## Condensation bounds the number of negative factors

Assume that no marked edge lies on a directed cycle. Pass from `G_p` to its
condensation graph of strongly connected components. This is a finite
directed acyclic graph. The assumption says that every marked edge crosses
strictly from one component to another, since every edge internal to a
strongly connected component lies on a directed cycle.

Let `s` be the number of strongly connected components. A directed walk in
the condensation graph crosses at most `s-1` edges. Hence a nonzero product
of `q` negative factors in `I=ker(C->k)` has

```text
q-1 <= s-1,                 so q<=s.                        (6)
```

Let `rad(A)^ell=0`. In an arbitrary product of homogeneous elements of `I`,
the degree-zero factors occur in the `q+1` blocks before, between, and after
the negative factors. Since

```text
I intersect C^0=p rad(A) p,
```

any block of `ell` degree-zero factors vanishes. A nonzero product therefore
has at most `(q+1)(ell-1)` degree-zero factors. Together with (6), its total
number `r` of factors satisfies

```text
r <= q+(q+1)(ell-1)
  = (q+1)ell-1
  <= (s+1)ell-1.                                            (7)
```

It follows that

```text
I^((s+1)ell)=0.                                             (8)
```

But (2) makes `C` the strict model of a bounded-loop counterexample, and the
claim 32 argument says that every power of `I` is nonzero. Equation (8) is
the desired contradiction.

If there are no complementary vertices, then `C=C^0=pAp` and its
augmentation ideal is nilpotent outright, giving the same contradiction.

## Meaning of the forced cycle

The result does not say that the products around the complementary return
path survive after multiplication in `A`. The return portion is a bar tensor
of nonzero radical components and may be killed by the bar differential.
What is forced is more precise than an arbitrary oriented cycle but weaker
than a surviving cycle in `A`:

```text
nonzero excursion through p
    + complementary radical-support return path.
```

This is the first chain-level bridge between claim 32's strict
multiplication tower and claims 25--26's dense bridge-Tor ladders. The
remaining task is homological survival: prevent all such repeated marked
cycles from being removed by the higher prefix differentials.

## Canonical implications

- Every bounded one-loop counterexample contains a bridge-marked directed
  cycle in the complementary radical-support graph.
- Extension holds whenever the bridge ideal `fApAf` has support only on
  edges which strictly increase the strongly connected-component order of
  `f rad(A)f`.
- The universal problem is reduced further to repeated marked cycles whose
  bar classes can still cancel homologically; mere existence of an arbitrary
  complementary oriented cycle is insufficient.
