# Structured bounded unrolling closes by orientation or a local recurrence

Date: 2026-08-24T22:02:27+09:00
Agent: codex

## Status

The local finite censuses are `verified-computationally` over `GF(3)` in the
exact scopes stated below.  The Rickard--Schofield all-padding reduction is
`proved/agent`.  No Cartan determinant counterexample is obtained.

## 1. Why these are the relevant successors

Claim 108 leaves one genuine escape from the full-rank Euler-congruence gate:
take a proper self-orthogonal boundary rather than the full Chang--Tang
module.  The first radical-square-zero screen showed that negative proper
minors are plentiful, but every one retained a singular syzygy recurrence.
The next tests therefore used three structured sources rather than another
presentation box:

1. every two-term presilting object in a cluster-tilted `D5` category;
2. Liu--Zhou's directed noncompletable three-term complex; and
3. Rickard--Schofield's noncompletable exceptional simple over a
   finite-global-dimension cyclic algebra.

The exact computation record is
[`bounded-unrolling-structured-pathologies-gf3.md`](../../../results/cartan-determinant-counterexample/bounded-unrolling-structured-pathologies-gf3.md).

## 2. Cluster completion repairs orientation

For the 15-dimensional cluster-tilted `D5` algebra, the 20 indecomposable
modules and five shifted projectives give all 25 indecomposable two-term
presilting atoms.  Their compatibility graph has exactly 182 clusters.
Every full cluster, with every disk boundary, has determinant in
`{0,1,2,4}`.  Hence the complete cluster-tilting regime has no negative
orientation.

Proper faces do have 444 determinant-`-1` boundaries, but every associated
endomorphism algebra has a nonprojective simple-syzygy summand cycle.  This is
an exact finite closure, not a sampling statement.  It confirms in the
bounded-complex compiler the same dichotomy already visible in the partial
Auslander route: categorical completion repairs the sign; deletion recovers
the sign together with nontermination.

## 3. Noncompletion alone is not the missing defect

Liu--Zhou's algebra

```text
1 --x1,y1--> 2 --x2,y2--> 3,       (x1 x2,y1 y2)
```

has global dimension two.  Its noncompletable presilting complex is the
minimal resolution of the module with `x1=y2=1` and `y1=x2=0`.  All 120
nontrivial selections from its six compatible disks and the unrolled complex
have determinant `+1`.  The pathology is real, but its directed Euler
orientation never becomes negative.

## 4. Rickard--Schofield creates the sign but localizes the recurrence

Let

```text
A=k(1 --a--> 2 --b,c--> 3 --d--> 1)/(ab,cd,da).
```

This algebra has dimension nine and finite global dimension.  Its simple
`S_1` has projective dimension two and no positive self-extension, but cannot
be completed to a generalized tilting module.  Its minimal resolution placed
in a Chang--Tang line produces negative proper-boundary Hom determinants:
there are 6 at line length two, 36 at either one-sided length-three window,
and 216 in the universal four-layer interior window.

Every one has infinite global dimension.  More importantly, this finite
screen closes every longer padding.  Disk-projective Hom matrices are block
lower bidiagonal by line layer.  The diagonal layer block is

```text
[1 1 1]
[1 1 0]
[1 2 1],
```

whose principal minors are only zero and one.  Outside the disk indices
`s-1,s,s+1,s+2`, the three-term complex `X_s` is Hom-orthogonal to the disk
layer.  Exterior layers are therefore iterated triangular attachments.  A
negative determinant forces all their principal factors to be one and hence
already occurs in the local window.  Finite global dimension of an iterated
triangular algebra forces finite global dimension of each diagonal factor,
contradicting the certified recurrence in the local window.

Thus translating or padding this pathological complex cannot remove its
Cartan obstruction.  This is stronger than the individual finite censuses:
it closes the whole infinite Chang--Tang line family built from the
Rickard--Schofield object.

## 5. What the construction is teaching us

The relevant variable is not simply “noncompletable versus completable.”
The three tests separate two independent ingredients:

```text
directed noncompletion        -> termination possible, no negative sign;
cyclic noncompletion          -> negative sign, local recurrence;
cluster completion            -> full objects positive; negative faces recur.
```

The next input must change the local differential geometry, not merely add
more zero layers.  In particular, it should have both a genuine orientation
defect and higher relations or multi-term interactions capable of resolving
the local simple cycle.

## 6. Active Krah--Chang--Tang handoff

The actual geometric input of Chang--Tang is now the foreground structured
test.  On the blow-up of `P^2` at ten general points, Krah's presilting object
is

```text
O
plus O(D_i)[2] for 1<=i<=10
plus O(F)[4]
plus O(2F)[6],
```

where `D_i=-6H+2 sum_j E_j-E_i` and
`F=-19H+6 sum_j E_j`.  A full strong exceptional collection on the same
surface is

```text
O, O(E_1),...,O(E_10), O(H), O(2H).
```

Its direct sum gives an explicit 13-vertex finite-global-dimension algebra.
The canonical Chang--Tang presentation gives the projective class of a
complex `X` over `A tensor R_N`: if `x^j` is the projective multiplicity
vector of its term in degree `j`, then its coefficients at the disk layer
`i<N` and terminal layer are

```text
g_i(X) = sum_(j=0)^i (-1)^(i-j) x^j,
g_N(X) = sum_(j=0)^N (-1)^(N-j) x^j.
```

This formula follows by iterating Chang--Tang's canonical exact sequence
`0 -> rho X -> Q(X) -> X -> 0`.  Since the full transferred object is
self-orthogonal, its entire Hom matrix is then the Euler congruence
`G^T C(A tensor R_N)G`.  The remaining concrete task is to construct the
minimal projective complexes of Krah's thirteen shifted line bundles relative
to the displayed strong collection, then search structured proper disk
minors.  This is not an arbitrary-algebra census: the geometry fixes the
algebra, the 13 objects, their shifts, and the projective-class formula.

## Canonical implications

- Every bounded Chang--Tang unrolling of the Rickard--Schofield
  noncompletable complex, at every line length and placement, has infinite
  global dimension whenever its proper-boundary Cartan determinant is `-1`.
- The exhaustive two-term cluster-tilted `D5` boundary has 444 negative
  cases, all of infinite global dimension; no full cluster is negative.
- Liu--Zhou's directed noncompletable complex has no negative boundary in its
  minimal three-layer unrolling.
- The actual Krah geometric complex, not further zero-padding of the preceding
  atoms, is the active structured successor.
