Date: 2026-07-12 14:45 JST
Agent: codex
Type: proof

# Cyclic APR does not make the exceptional boundary lemma inductive

## Outcome

Let a Hom-forward quotient word begin at a simple projective `S`:

```text
omega=s tau.                                                 (0.1)
```

There is an exact one-step factorization on both sides.

1. Armstrong sorted supports of `omega` are obtained by freely toggling the
   first position over the tail supports which are `tau`-sorted and on which
   `s` is a left ascent.
2. Quotient-deletion sets of the algebra are obtained by freely toggling `S`
   over the exceptional-boundary family in Proposition 5.1 of
   `2026-07-12-1405-codex-airt-projective-adapted-root-word.md`.

Consequently, the proposed local statement

```text
exceptional boundary = PDS left-ascent tail                    (0.2)
```

is **equivalent to the complete quotient-sorting theorem at that step**.
It is not a weaker lemma supplied merely by APR rotation.

There are also two precise obstructions to the naive cyclic induction.

- Even when a valid APR step turns the root word into a reduced tail-plus-one
  word, Armstrong's sorted supports do not move by cyclically rotating their
  positions.  In the valid five-point diamond-plus-leaf step, the symmetric
  difference is 1,488 states.
- Proposition 5.1 boundary sets are not the submodule-closed common sets on
  the reflected side.  This already fails statewise in hereditary `A2`.

An attractive weaker aggregate survives the `A2` and five-point tests:

```text
profile(E-boundary)=profile(submodule-closed common sets avoiding E).
                                                                  (0.3)
```

For the five-point test both sides have 768 states with identical graded
profile, despite statewise symmetric difference 1,440.  No permutation of
the common indecomposables sends one family to the other.  Thus (0.3), if it
is true in a class, requires a genuinely non-coordinate aggregate or braid
mechanism.  It remains open.

## 1. First-letter factorization of sorted supports

Let `(W,S)` be a Coxeter system, let `omega=s tau` be reduced, and number the
first position by `1`.  For a subword `D` of `tau`, write `u_D` for its
product and define

```text
P_s(tau)={D : D is tau-sorted and ell(s u_D)=ell(u_D)+1}.     (1.1)
```

### Lemma 1.1

The `omega`-sorted supports are exactly

```text
Sort(omega)
 = {D : D in P_s(tau)} disjoint-union
   {{1} union D : D in P_s(tau)}.                             (1.2)
```

Here a tail support is shifted to positions `2,...,N` on the right side.

### Proof

First suppose `D` is `tau`-sorted.  The subword `D`, viewed inside `omega`,
passes all skipped-position tests after the first position.  It passes the
first skipped-position test exactly when `s` is a left ascent of `u_D`.

The support `{1} union D` has word `sD`.  It is reduced exactly under the
same ascent condition.  Once reducedness holds, any lexicographically
earlier representative would either omit the first position and contradict
the first skipped-position test, or retain it and give a lexicographically
earlier representative of `u_D` inside `tau`.  Thus both supports in (1.2)
are sorted.

Conversely, remove the first position from an `omega`-sorted support.  Its
tail must be `tau`-sorted, since a lexicographically earlier tail
representative would also improve the full support.  If the first position
is absent, the sorting test at that position forces `s` to be a left ascent.
If it is present, reducedness of `sD` forces the same condition.  This proves
(1.2).  QED

The explicit reducedness clause is load-bearing.  Armstrong's convenient
skipped-descent recognition criterion is applied to reduced subwords; a
nonreduced subword such as positions 1 and 3 in `121` is not sorted merely
because its only skipped letter passes a descent test.  The primary source is
`references/items/papers/armstrong-the-sorting-order-on-a-coxeter-group/source/sorting_JCTA.tex:325-454`.

## 2. Proposition 5.1 gives the identical categorical shape

Let `A` satisfy the hypotheses of a valid APR/Bautista step at the simple
projective `S`, let `A#` be the reflected algebra, and let `E` be the new
simple injective.  Proposition 5.1 identifies quotient-closed sets avoiding
`S` with common sets `C'` satisfying

```text
(Q) C' union {E} is quotient closed in A#;

(B) 0 -> Y' -> Z' -> E^m -> 0 and Y' in add C'
    imply Z' in add C'.                                      (2.1)
```

Transport the common indecomposables to tail positions and let
`F_BE(A#)` be the family of their missing-position masks as `C'` runs over
the boundary sets (2.1).

Membership of the old simple projective `S` is a free quotient coordinate.
Therefore Proposition 5.1 gives the exact identity

```text
QDel(A)
 = {D : D in F_BE(A#)} disjoint-union
   {{1} union D : D in F_BE(A#)}.                             (2.2)
```

Comparing (1.2) and (2.2) proves:

### Theorem 2.1

For the fixed Hom-forward root word `omega=s tau`,

```text
QDel(A)=Sort(omega)
iff
F_BE(A#)=P_s(tau).                                           (2.3)
```

Thus the exceptional-boundary/PDS-ascent lemma is a sharp local formulation
of the trace-sorting theorem, but it is not an inductively weaker theorem.
APR supplies the left side of (2.1); Coxeter sorting supplies (1.1).  Their
identification (2.3) is exactly the missing content.

## 3. What a root-level cyclic move actually requires

Write the old inversion roots as

```text
alpha_i, s_i delta_1, ..., s_i delta_(N-1),                  (3.1)
```

where `delta_1,...,delta_(N-1)` is the root sequence of `tau`.  Under the
transported APR reflection, the common roots become the `delta_k`, while the
exceptional object has root `alpha_i`.  A tail-plus-one word in the same
simple system must therefore be

```text
tau s_j
```

with

```text
tau(alpha_j)=alpha_i,
equivalently tau^(-1)(alpha_i)=alpha_j.                       (3.2)
```

When (3.2) holds, `tau s_j` is reduced and has the same product as
`s_i tau`, because

```text
tau s_j tau^(-1)=s_i.                                        (3.3)
```

The appended generator is generally **not** the old generator `s_i`.
For the valid hereditary reflection

```text
1 -> 2  at S=S_2,
```

the old Hom word is `212`, while the reflected Hom word is `121`: the tail
`12` is completed by `1`, not by the old first letter `2`.

Hom-minimality alone does not force (3.2).  For example, the commutative
diamond has a Hom-adapted `D4` word

```text
23421432342=s_2 tau,
```

with product `w_0 s_1`.  Since `w_0=-1` in type `D4`,

```text
tau^(-1)(alpha_2)=-w^(-1)(alpha_2)
                      =s_1(alpha_2)=alpha_1+alpha_2,          (3.4)
```

which is not simple.  This diamond vertex is **not** a valid Bautista
Theorem 4.1 step (`Hom(Tr D S,A)` is nonzero), so (3.4) is only a warning
against deriving cyclic rotation from Hom-minimality or l-heredity.  It is
not an obstruction to a chain restricted to valid Bautista steps.

## 4. A valid APR step: root rotation works, support rotation fails

Use the five-point incidence poset with Hasse arrows

```text
0->1, 0->2, 0->4, 1->3, 2->3,
```

and the commutativity relation on the two paths from `0` to `3`.  The simple
projective at the leaf `4` is a valid APR/Bautista choice: fresh QPA gives

```text
Hom(Tr D S,P)=0
```

for all five indecomposable projectives.

The durable calculation is recorded in

```text
experiments/incidence-op/n5_apr_boundary_braid_certificate.py
data/incidence-op/n5_apr_boundary_braid_certificate.json
results/incidence-op/n5_apr_boundary_braid_certificate.md
threads/incidence-op/notes/2026-07-12-1440-codex-valid-apr-boundary-braid.md
```

In one Hom-compatible `D5` embedding the old and cyclic words are

```text
omega   =134532154325435423,
omega#  =345321543254354232.                                 (4.1)
```

Thus (3.2) holds: the old first generator is `1` and the appended generator
is `2`.  Sixteen explicit Coxeter braid moves transform `omega` to `omega#`.
Exact statewise checks give

```text
QDel(A)  =Sort(omega),
QDel(A#) =Sort(omega#),
SDel(A#) =Sort(reverse(omega#)),                              (4.2)
```

each with 1,536 states.

Nevertheless, cyclically moving the first **position** of every support to
the last position does not carry `Sort(omega)` to `Sort(omega#)`:

```text
|symmetric difference|=1,488.                               (4.3)
```

More sharply, 768 old sorted supports contain the first position, whereas
only 168 new sorted supports contain the last position; the transported
halves have symmetric difference 888.  Hence the valid root rotation is a
noncommuting braid change, not a cyclic coordinate isomorphism of sorting
antimatroids.

This is the precise obstruction to the proposed easy induction.  Knowing
the ordinary sorting model on `A#` does not identify which of its common
states satisfy the exceptional boundary (B).  That selection is still
exactly the ascent condition (2.3).

## 5. Boundary is not submodule closure, even in A2

Return to left modules for `1->2` and APR-reflect the simple projective
`S=S_2`.  The reflected quiver is `2->1`, its new simple injective is
`E=S_2`, and its two common indecomposables are `S_1,P_2`.

Proposition 5.1 boundary sets are

```text
empty, {P_2}, {S_1,P_2}.                                    (5.1)
```

Indeed these are the images of the old quotient-closed sets avoiding `S_2`.
In contrast, the submodule-closed common sets avoiding `E` are

```text
empty, {S_1}, {S_1,P_2},                                    (5.2)
```

because `S_1` is the proper nonzero submodule of `P_2`.  Equivalently, the
boundary sequence

```text
0 -> S_1 -> P_2 -> E -> 0                                   (5.3)
```

forces `P_2` from `S_1` in (B), while submodule closure forces `S_1` from
`P_2`.  Thus the two closure systems point in opposite directions.  Their
rank profiles both happen to be `[1,1,1]`.

## 6. The surviving aggregate and its limit

For the valid five-point step, exact enumeration gives

```text
|F_BE(A#)|=|SCommon(A#;E)|=768
```

and both selected-set rank profiles are

```text
[1,4,11,23,39,58,76,90,97,95,85,69,51,34,20,10,4,1,0].     (6.1)
```

But their statewise symmetric difference is 1,440, so they intersect in
only 48 states.  The common-module mask `{1,3}` in zero-based QPA order is
submodule closed but not boundary closed.  Coordinate-incidence rank
signatures rule out every permutation of the 17 common indecomposables as a
map between the two families.  In particular, ordinary AR translation on
module coordinates cannot be the required bijection.

Because `E` is simple injective, its membership is a free submodule
coordinate.  Proposition 5.1 and this observation give

```text
R_Q(A;q)  =(1+q) B_E^Q(A#;q),
R_S(A#;q)=(1+q) S_avoid_E(A#;q).                             (6.2)
```

Hence the aggregate identity suggested by (6.1) is exactly the cross-APR
identity

```text
R_Q(A;q)=R_S(A#;q).                                         (6.3)
```

Conditional on the sorting theorem, equality of the two half-polynomials is
formal: Bruhat lifting divides the interval polynomial by `1+q` at any left
descent, and inversion identifies the interval for `w` with that for
`w^(-1)`.  This explains (6.1) only after the missing trace/PDS theorem is
assumed.  It is not a categorical proof of (6.3).

Thus (6.3) is a clean weaker aggregate target for valid Bautista steps, with
positive evidence in `A2` and the five-point incidence example.  No
rank-preserving AR-coordinate involution exists in the latter example, and
no general proof or counterexample is claimed here.

## Proposed ledger changes

- Add `proved/agent`: the first-letter factorization (1.2) and the exact
  equivalence (2.3).  Record explicitly that the exceptional-boundary/PDS
  ascent lemma is target-equivalent at one APR step unless supplied with an
  independent proof.
- Record the valid five-point obstruction: root-level APR rotation is the
  noncommuting braid change (4.1), but cyclic position transport has
  statewise symmetric difference 1,488 and cannot provide the desired
  closure induction.
- Add `refuted`: E-boundary sets equal submodule-closed common sets, by the
  elementary valid `A2` witness (5.1)--(5.3); add the five-point statewise
  symmetric difference 1,440 and the no-coordinate-permutation audit.
- Add `verified-computationally` for the five-point valid `GF(2)` step: the
  three statewise sorting equalities (4.2) and the common profile (6.1),
  citing the paired durable certificate.
- Add the cross-APR profile identity (6.3) as an open aggregate target,
  verified in `A2` and the fixed five-point `GF(2)` example but not proved in
  the valid Bautista class.
