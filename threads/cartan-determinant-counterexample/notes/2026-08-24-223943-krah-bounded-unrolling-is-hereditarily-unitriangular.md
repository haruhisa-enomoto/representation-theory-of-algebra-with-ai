# Krah's natural bounded unrolling is hereditarily unitriangular

Date: 2026-08-24T22:39:43+09:00
Agent: codex

## Status

The geometric resolution and its orientation implication are `proved/agent`.
The `91 x 91` matrix construction and its exact finite checks are
`verified-computationally` over the integers.  No Cartan determinant
counterexample is obtained.

## 1. Question left by the structured-atom screen

Claim 109 showed that the first smaller noncompletable and cluster-derived
inputs fail either by positive orientation or by an exact syzygy recurrence.
The unresolved test was the actual geometric input used by Chang--Tang:
Krah's thirteen-summand, full-rank, noncompletable presilting object on the
blow-up of `P^2` at ten general points.

This note closes the literal Krah construction relative to the natural full
strong collection.  It also closes every proper sum of the resulting disk
and pathological summands, not only Chang--Tang's full-rank module.

## 2. The natural finite-global-dimension model

Write

```text
T=(O,O(E_1),...,O(E_10),O(H),O(2H)).
```

Krah proves that this collection is full and strong.  Its Hom matrix `C_T`
is upper unitriangular, with nonzero off-diagonal entries

```text
O -> E_i: 1,    O -> H: 3,    O -> 2H: 6,
E_i -> H: 2,    E_i -> 2H: 5, H -> 2H: 3.
```

Thus `A=End(T)^op` is an explicit thirteen-simple algebra of finite global
dimension and determinant one.  Transposing `C_T` to switch module
conventions reverses every arrow below and changes none of the conclusions.

The right-dual collection can be written

```text
O,
O_{E_i}(-1),
(pi^* Omega^1(1) tensor O(sum E_i))[1],
O(sum E_i-H)[2].
```

The exceptional-divisor exact sequences and pulled-back Euler sequence give
the duality table directly.  Applying it to the four divisor types in
Krah's presilting object gives the normalized minimal Betti table

```text
O:       6: O
D_j[2]:  4: E_j+2 sum_(i!=j)E_i,  5:30H,   6:12(2H)
F[4]:    2: 6 sum_i E_i,           3:99H,   4:40(2H)
2F[6]:   0:12 sum_i E_i,           1:200H,  2:81(2H).
```

No adjacent term contains the same projective, so the resulting complexes
are minimal.  Their alternating terminal classes reproduce the expected
thirteen numerical-exceptional Euler vectors, providing an independent
integral check on the multiplicities.

## 3. Chang--Tang unrolling

The common support interval is `[0,6]`.  Put `B=A tensor R_6`.  Chang--Tang
adjoin the 78 disk projectives

```text
D_r(Ae_j),       0<=r<6, 1<=j<=13,
```

to the thirteen complexes.  Iteration of their canonical exact sequence
gives the projective class at layer `i` as

```text
g_i(X)=sum_(r<=i)(-1)^(i-r)x^r,
```

where `x^r` is the projective multiplicity vector in term `r`.
Self-orthogonality identifies the ordinary Hom matrix with the Euler
congruence formed from these columns and `C(B)`.

Exact integer construction gives a 91-vertex Hom graph with diagonal one and
932 nonzero off-diagonal edges.  The graph is acyclic.  One topological
order is obtained in blocks by placing `O` first, then descending disk
layers, inserting the ten `D_i` between layers 4 and 3, `F` between layers 2
and 1, and `2F` inside layer 0, with the `H` and `2H` disk vertices at the
corresponding block boundaries.  The verifier records the full labeled
order rather than relying on this abbreviation.

After this permutation the Hom matrix is unitriangular.  Every principal
submatrix remains unitriangular in its induced order.  Therefore

```text
det C(End_B(U)^op)=1
```

for every nonzero basic direct summand `U` of the full 91-summand
Chang--Tang module.  No global-dimension test is required: the construction
has no negative Cartan orientation anywhere in its subset lattice.

The exact computation record is
[`krah-bounded-unrolling-orientation.md`](../../../results/cartan-determinant-counterexample/krah-bounded-unrolling-orientation.md).

## 4. What is actually closed

This closes:

1. the literal Krah--Chang--Tang module built from the displayed natural
   strong collection;
2. every deletion of its disk projectives;
3. every deletion of any of the thirteen Krah summands; and
4. every combination of those deletions.

It does not prove that a derived-equivalent presentation of the same
presilting object must be unitriangular.  The bounded-unrolling construction
depends on the termwise minimal projective model, not only on the object's
Euler class.  Changing the tilting generator or applying a geometric
autoequivalence changes that Betti table and can introduce cycles even though
the full-rank determinant remains a square by Claim 108.

## 5. Active escape

Tensoring the whole Krah object by `O(tH)` while holding `T` fixed is the
first controlled change of derived equivalence.  A discovery scan through
`-5<=t<=45` shows that the Hom graph first becomes cyclic at `t=8`, so the
unitriangular mechanism is not derived-invariant.  Nevertheless, exhaustive
principal-minor censuses inside every strongly connected block found no
negative determinant in this range.  Those wider values currently use
expected/maximal-rank interpolation cohomology and are not canonical
evidence.

The next search should use the full Picard lattice, not only the `H`
direction: tensor by asymmetric combinations of the `E_i`, then, if needed,
mutate the tilting generator.  Both operations preserve the geometric
presilting pathology while changing the local disk interaction that controls
proper principal minors.

## Canonical implications

- Every nonzero direct summand of the natural 91-summand Krah--Chang--Tang
  pretilting module has Cartan determinant one.
- The original geometric construction cannot seed a Cartan determinant
  counterexample merely by deleting disk or pathological summands.
- The remaining geometric escape must change the derived-equivalence data,
  not the subset chosen from the natural output.
