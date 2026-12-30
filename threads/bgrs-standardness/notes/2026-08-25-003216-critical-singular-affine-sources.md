Date: 2026-08-25T00:32:16+09:00
Agent: codex
Type: theory

# Critical singular paths have isolated length-two cores

## Scope

This note supplies an independent fixed-diagram proof of the singular-path
geometry used by the positive-gauge route.  It does not use the classification
or disjointness of non-deep contours, nor a two-point list.  It uses only the
uniserial Hom flags, Roiter's transit lemma, the elementary cleaving criterion,
and direct representation-variety dimension counts for three displayed
sources.

Composition is written from left to right.  A path

```text
x_0 -alpha_1-> x_1 -> ... -alpha_n-> x_n
```

is **critical** if it is singular while the path obtained by deleting either
end arrow is stable.  Thus some choices of arrow representatives make its
product zero and some make it nonzero.

## Three representation-infinite sources

Let `D` be the path category of the tree with two adjacent trivalent vertices
`c_0,d_0` and four leaves:

```text
             c_1 -> d_0 -> a
                    |
                    v
             b -> c_0 -> d_1
```

where the middle edge is oriented `d_0 -> c_0`; there are no relations.  Put
dimension `2` at `c_0,d_0` and dimension `1` at the four leaves.  The five
arrow spaces and the base-change group both have dimension

```text
4 + 4*2 = 12.
```

The common scalar subgroup fixes every representation, so every orbit has
dimension at most `11`.  Hence `D` is representation-infinite.

Let `E` have vertices

```text
b_0 -> c_0 -> d_0 -> a_0,
       c_0 -> c_1 <- b_1,
       d_1 -> d_0,
       d_1 -> a_1,
```

and the one zero relation on the long path
`b_0 -> c_0 -> d_0 -> a_0`.  Give `c_0,d_0` dimension `3`, give `c_1,d_1`
dimension `2`, and give the four outer vertices dimension `1`.  The seven
arrow spaces have total dimension

```text
3+9+3+6+2+6+2 = 31.
```

The one scalar relation cuts dimension by at most one, whereas the
base-change group has dimension

```text
2*3^2 + 2*2^2 + 4 = 30.
```

Thus every component of the representation variety has dimension at least
`30`, while every orbit has dimension at most `29`.  Hence `E` is
representation-infinite.

Finally, let `F` be the path category of the double star with adjacent central
vertices `m_0,m_1`, two outer leaves at each central vertex, and no relations.
The same dimension vector `2` at the centers and `1` at the leaves gives the
same `12` versus `11` count.  Hence `F` is representation-infinite.

These are respectively the abstract sources underlying BGRS Figures 14, 15,
and 16.  The dimension counts above replace every appeal to a critical or
two-point list.

## Length two

We first recall the short propagation consequence of Roiter's transit lemma.
For a critical path of length at least three, choose representatives whose
full product is zero.  If an internal cut is the cut at which a radical
automorphism changes the product, the transit lemma propagates this condition
through all internal cuts.  Consequently:

- every internal arrow allows bitransit;
- if `c=x_1`, `d=x_(n-1)`, and
  `delta=alpha_2 ... alpha_(n-1)`, then `delta` generates the Hom bimodule
  from `c` to `d` and does not factor through either outer endpoint; and
- the radical generators `sigma` at `c` and `rho` at `d` are nonzero and the
  two outer arrows prohibit cotransit and transit, respectively.

For completeness, the propagation is one line at each cut.  If the left
partial product prohibits transit and the next arrow prohibited cotransit,
Roiter's lemma would force the square of the middle radical to annihilate one
side; that contradicts stability of the two end truncations.  Hence the next
arrow allows cotransit, the radical factor moves across it, and the same
condition holds at the next cut.  The dual argument propagates from the other
end.  Uniseriality then gives the generator assertions.

Suppose now that `n>=3`.  There are two possibilities.

1. If `sigma` factors through the reverse Hom from `d` to `c`, write
   `sigma=delta lambda`.  After killing the two extreme radical multiples,
   the six rays

   ```text
   alpha_1, delta, lambda, delta, alpha_n
   ```

   give a diagram from `D`: the two copies of `c` and of `d` map to the same
   objects.  The only possible wrong-arm factorizations would make `delta`
   factor through an outer endpoint, make an outer Hom generator divisible
   by a local radical, or restore one of the killed extreme multiples.  The
   three alternatives are excluded by the preceding generator and transit
   assertions.  Thus the diagram is cleaving.

2. If `sigma` does not factor through that reverse Hom, kill `delta rho` and
   use the two local radical arrows to obtain the diagram `E`.  Its one source
   relation maps to the chosen zero product of the critical path.  The
   possible wrong-arm factorizations are exactly

   ```text
   alpha_1 sigma in rad(b,b) alpha_1,
   alpha_1 delta in Hom(b,d) rho,
   sigma in delta Hom(d,c),
   ```

   and their duals.  The first is excluded because the first arrow prohibits
   cotransit, the second because `alpha_1 delta` generates its Hom flag and
   `delta rho` was killed, and the third is the case assumption.  Thus this
   diagram is cleaving as well.

In either case a representation-infinite category cleaves into a residue of
the original representation-finite category, a contradiction.  Therefore
every critical path has length two.

Evidence status: **proved/agent**, using Roiter's transit lemma as an
established local input.

## Isolation of critical pairs

Suppose two different critical paths share an arrow.  Up to duality they have
the form

```text
a -alpha-> m -beta-> b,
a -alpha-> m -gamma-> c.
```

Choose representatives with `alpha beta=0=alpha gamma`, and let `tau`
generate the radical endomorphisms at `m`.  The transit behavior of a critical
pair lets us suppose that `alpha` allows transit.

The ray `gamma` cannot be a left factor of `tau beta`.  Otherwise
`gamma u=(a_0+a_1 tau+...)tau beta`, with `a_0!=0`, for some `u:c->b`.
Multiplication by `alpha` gives `alpha tau beta=0`; Roiter's transit lemma then
forces `alpha tau^j beta=0` for every `j`, contradicting that `alpha beta` is
singular rather than a zero path.  Dually, `beta` is not a left factor of
`tau gamma`.

After killing the two extreme products `alpha tau beta` and
`alpha tau gamma`, the rays `tau,beta,gamma` define a diagram from `F`, with
the two central source vertices both mapping to `m`.  The two nonfactorization
statements are precisely the only possible wrong-arm factorizations, so the
diagram is cleaving.  Since `F` is representation-infinite, this contradicts
representation-finiteness.  Hence distinct critical length-two paths do not
share an arrow.

Every singular path contains a critical subpath.  The length-two result shows
that it contains a critical adjacent pair.  Two such pairs cannot occur in
one singular path.  Indeed, suppose they occur at positions `i<j`.  Choose
representatives for which the first critical product vanishes while the
intervening product through `alpha_j` is nonzero.  The subpath from
`alpha_i` through `alpha_j` is then singular.  Multiplying it on the right by
the radical at `x_j` gives zero for every choice of representatives (the
endpoint-radical annihilation consequence of the transit lemma).  For the
second critical pair, however,

```text
alpha_j alpha_(j+1)
    lies in alpha_j rad(x_j,x_j) alpha_(j+1).
```

Associativity therefore makes the full representative product zero.  This
contradicts the defining existence of a nonzero product for the original
singular path.  Thus every singular path has exactly one critical adjacent
pair.

Evidence status: **proved/agent**.

## Consequence for the positive gauge

For the normed multiplicative base category `L`, every product which is
nonzero in `L` but zero in `P=vec(kL)` is supported on one isolated critical
arrow pair.  At its middle object there is an absorbing nilpotent element
`theta` in the radical such that its base product has the form

```text
alpha beta = alpha theta beta != 0.
```

Thus either exact finite difference

```text
alpha -> alpha-alpha theta,
beta  -> beta-theta beta
```

annihilates the singular product.  Distinct critical pairs use disjoint
arrows.  The unresolved issue is no longer overlap of singular pairs: it is
the propagation of one such finite difference through stable path equalities.
A propagation tree is contractible; a noncontractible return must still be
shown uniformly to give a closed chain, a cleaving fork, or a bicycle power
fold.

## Canonical implications

- Singular base products have isolated length-two arrow cores without using
  the non-deep-contour classification.
- The remaining assembly graph may take critical pairs, rather than arbitrary
  singular paths, as its ports.
- Any proof still has to control how the lower term of a finite difference
  travels through stable contours; singular-pair isolation alone does not
  prove standardness.

The precision that `theta` need not be the chosen radical generator, and the
centered square-root normalization available when `2` is invertible, are
recorded in
[the centered singular normalization note](2026-08-25-005813-centered-singular-square-root.md).
