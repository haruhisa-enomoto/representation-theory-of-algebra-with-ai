# The first nonselfinjective negative host still has positive quotient orientation

Date: 2026-08-10T10:56:02+09:00

Agent: codex

## Status

The host identification is proved/agent from the cited quiver-with-potential
mutation theorem.  The complete partial-generator census and all relative
factorizations are verified-computationally over `GF(3)`.  No Cartan
counterexample is obtained.

## 1. Why this host is the right boundary test

Claims 77, 81, and 82 now apply to every split representation-finite host, not
only to a selfinjective algebra.  The smallest serial and cluster-tilted
boundaries tested in scratch work had no negative principal AR-relation
minor.  Type `D5` is the first cluster-tilted example in this lane that keeps
both a cyclic core and a genuine projective boundary.

Start with the acyclic quiver

```text
x -> c <- y,   c -> z -> t
```

of type `D5`, with zero potential, and mutate at `c`.  The resulting quiver
has arrows

```text
a:c->x, b:x->z, d:c->y, e:y->z, f:z->c, g:z->t
```

and potential `W=abf+def`.  Its Jacobian algebra is

```text
A=kQ/(bf,fa,ef,fd,ab+de).
```

Quiver-with-potential mutation preserves the generalized cluster category
and mutates its canonical cluster-tilting object, so `A` is cluster-tilted of
type `D5`.  The precise literature input is Amiot--Oppermann,
arXiv:1003.4916v2, source lines 979--1005 and 1114--1123.  The finite-type
module-category equivalence and indecomposable-count corollary are in
Buan--Marsh--Reiten, arXiv:math/0402075v2, source lines 425--439 and
658--674.  Since type `D5` has 20 positive roots, the QPA catalog of 20
pairwise nonisomorphic indecomposables is complete.

## 2. Complete complementary-minor census

Over `GF(3)`, `A` has dimension 15, five indecomposable projectives, and 15
nonprojective indecomposables.  Let `G` be the sum of all 20 indecomposables,
let `H` be its Hom matrix, and put `R=H^(-1)`.  The verifier checks `det H=1`
and enumerates all `2^15-1=32767` nonempty omitted subsets `J`.  The principal
minor distribution is

```text
det R[J,J] = -2:     2
det R[J,J] = -1:    34
det R[J,J] =  0:   482
det R[J,J] = +1: 31481
det R[J,J] = +2:   724
det R[J,J] = +3:    44.
```

The determinant-`-1` sets have sizes `8,9,10,11,12`, with respective counts
`6,14,10,3,1`.  By Claim 77 these are exactly the only partial generators of
this host that can still be Cartan counterexamples.

## 3. Every negative orientation is forced into the transition matrix

For each of the 34 determinant-`-1` sets, the verifier constructs every
minimal right `add(N)` approximation with QPA, decomposes its kernel in the
complete catalog, and obtains the nonnegative transition matrix `F`.  It also
computes the quotient Hom matrix `D` directly from the approximation defects,
not by solving for it, and checks

```text
I+F=R[J,J]D
```

entry by entry.  In all 34 cases,

```text
det R[J,J]=-1,
det D=+1,
det(I+F)=-1,
F is nonnilpotent.
```

An explicit directed support cycle is stored for each `F`.  Claim 81 therefore
gives infinite global dimension for every one of the 34 corresponding
endomorphism algebras.  Since every other partial generator has Cartan
determinant different from `-1` or equal to `+1`, this excludes the host
completely.

The detailed matrices and cycles are in the ignored JSON output; the durable
verifier and result summary are
[`cluster-tilted-d5-relative-minor-screen-gf3.md`](../../../results/cartan-determinant-counterexample/cluster-tilted-d5-relative-minor-screen-gf3.md).

## 4. Theoretical consequence

This is the first tested nonselfinjective representation-finite host in which
the projective boundary does *not* erase every negative AR orientation.  It
therefore validates the broadened compiler as a genuine construction lane.
But it also separates two notions of pathology:

```text
negative principal AR orientation      present,
negative complementary quotient        absent.
```

Because `det D=+1`, Claim 82 forces `det(I+F)=-1`, so the directed cycle is
not an accident of a poor approximation choice.  Merely shortening the
existing resolutions cannot work while the quotient orientation stays
positive.  A successful successor must deform the exact category or the
projective boundary so that at least one negative AR subset has `det D=-1`;
only then can acyclicity become compatible with the determinant identity.

The natural next structured family is a higher-Gorenstein or nonstandard
deformation of this `D5` cyclic-core geometry.  Serial Nakayama and gentle
type-`A` boundaries are too orientation-positive, while the present
1-Gorenstein cluster-tilted host creates negative AR minors only through the
transition cycle.  This agrees with Claim 75's independent warning that a
CM-Auslander counterexample requires Gorenstein dimension at least three.

## Canonical implications

- The nonselfinjective partial-generator compiler has a concrete negative
  orientation source already in cluster-tilted type `D5`.
- Every basic partial generator of this explicit host is excluded: all 34
  determinant-`-1` choices have a directed relative cycle.
- Every negative choice has quotient determinant `+1`, so the next
  construction must change quotient orientation before cycle-breaking can
  succeed.
- Higher-Gorenstein or nonstandard deformations of the `D5` cyclic-core
  boundary are now preferable to larger serial or type-`A` searches.
