# Thin-support torus criterion for infinite semibricks

Date: 2026-08-11T14:24:54+09:00

Agent: codex

Status: proved/agent

## Criterion

Let `A=kQ/I` be a finite-dimensional basic algebra over an algebraically
closed field.  Choose a set `V` of vertices and a set `E` of arrows between
vertices of `V` whose underlying undirected graph is connected.  Consider
representations with

```text
dimension 1 at every vertex of V,
dimension 0 outside V,
a nonzero scalar on every arrow of E,
zero on every other arrow.
```

Let `Z_(V,E) subset (k^*)^E` be the locally closed locus on which all
relations in `I` hold.  If

```text
dim Z_(V,E) > |V|-1,                                      (1)
```

then `mod A` contains an infinite semibrick.

In particular, suppose `Z_(V,E)` is nonempty and its relation equations are
generated on the arrow torus by `r` Laurent polynomials.  Since every
irreducible component has dimension at least `|E|-r`, the numerical condition

```text
|E|-|V|+1 > r                                             (2)
```

implies (1) and hence an infinite semibrick.

## Every point is a brick

Let `M_x` be the representation associated to `x in Z_(V,E)`.  An
endomorphism is a scalar `c_v` at each one-dimensional vertex space.  For an
arrow `a:u->v` in `E`, commutation with its nonzero scalar gives

```text
c_v=c_u.
```

Connectedness of the underlying graph therefore makes all `c_v` equal.
Thus

```text
End_A(M_x)=k
```

for every `x`, so every point of `Z_(V,E)` is a brick.

## Gauge orbits and dimension

The base-change torus `(k^*)^V` acts on `Z_(V,E)`.  Its diagonal subgroup
acts trivially, and connectedness of `E` shows that this is the full
stabilizer of every point.  Consequently every isomorphism orbit has
dimension exactly

```text
|V|-1.
```

If (1) holds, `Z_(V,E)` cannot be a finite union of isomorphism orbits.
Hence it contains infinitely many pairwise nonisomorphic bricks with the one
fixed dimension vector `1_V`.  Claim 6's fixed-dimension theorem extracts an
infinite semibrick.

For the relation-count version, the coordinate ring of the arrow torus is a
Laurent polynomial ring of dimension `|E|`.  Krull's principal ideal theorem
gives codimension at most `r` for every nonempty component cut out by `r`
equations.  Thus `dim Z_(V,E)>=|E|-r`, and (2) implies (1).

## Application to the radical-cube-zero sign residue

In Claim 69's three-block quotient, every length-two path outside the
`T`-to-`S` component is individually zero; after taking those as monomial
generators, all remaining nonmonomial length-two relation equations run from
`T` to `S`.  The criterion can therefore be checked on any connected thin
support by:

1. deleting an arrow from every monomial-zero length-two path so that the
   arrow-torus locus is nonempty;
2. counting the remaining undirected cycle rank
   `|E|-|V|+1`;
3. comparing it with the number of independent `T`-to-`S` relation
   equations which survive on that torus.

If the cycle rank is larger, Enomoto's conjecture holds for the algebra.
Thus a radical-cube-zero counterexample in Claim 69's normal form must have
every connected cycle-bearing thin support either blocked by a monomial
zero path or relation-saturated:

```text
dim Z_(V,E) <= |V|-1.
```

This is the precise usable part of the non-simply-connected/fundamental-cycle
route.  Nontrivial topology alone is insufficient when every cycle is
destroyed on the nonzero-arrow torus by a monomial relation.

## Canonical implications

- Positive-dimensional thin moduli close Enomoto immediately, without an
  Auslander--Reiten component or projective framing.
- In the radical-cube-zero residue, a fundamental cycle can survive only if
  monomial zeros break its nonzero-arrow realization or enough independent
  off-diagonal relations consume its entire cycle rank.
- The remaining Claim 69 problem is therefore relation-saturated and
  multiplicity-free simultaneously; Claims 70 and 74 eliminate the two
  elementary sources of moduli, repeated endpoint layers and excess thin
  cycles.
