Date: 2026-07-15T14:25:36+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: weak-op-rank-free-full-hulls
Related strands: auslander-coordinates, common-core-tilting, marked-ideal-factors

# Full-colon packet minors and the loop obstruction to termwise recursion

## Outcome

The full-colon model gives an exact deletion--contraction law after one keeps
track of coordinates that have been declared ineligible.  It also identifies
each exact common-core fiber with a quotient-annihilator flag, including the
handedness and equality of the full ideals.  These are genuine algebraic
reformulations of the common-core problem and remain potentially useful.

They do not, however, give the hoped-for strict termwise recursion.  In the
maximal `loop_two_exits` interval there is no weak singleton pivot and no
adaptive singleton deletion--contraction tree.  More strongly, even a very
permissive matching of packet branches by their rank polynomials first matches
at the whole seven-coordinate residual ground.  This last match is
target-strength: it restates the rank-profile identity and is not discarded as
useless merely because it is equivalent in strength.  What is ruled out is the
specific mechanism of proving it by matching smaller packet minors term by
term.  A signed or linear coupling of the branches, or a nonfunctorial use of
the quotient-annihilator flags, remains open.

## 1. Exact marked packet-minor law

Let `H` be a ring with a fixed finite family of orthogonal coordinate
idempotents.  For a coordinate set `R`, write

```text
J_R = H e_R H.
```

Let `U` be a two-sided ideal, let `Y` be the eligible coordinate ground, and
define the marked left-fixed polynomial

```text
F^ell(H,U;Y;q)
  = sum_{R subset Y, (J_R :_ell U)=J_R} q^{|R|},
(J :_ell U) = {x in H : Ux subset J}.
```

The word *marked* matters: coordinates outside `Y` may still survive as
idempotents of `H`, but they are not enumerated.  There is a right-handed
version with `(J :_r V)={x:xV subset J}`.

### Proposition 1 (packet minor)

For every packet `P subset Y`, condition on `R intersect P=T`.  Put

```text
bar H_T = H/J_T,
bar U_T = (U+J_T)/J_T.
```

Then, for `R'=R-T subset Y-P`,

```text
J_R/J_T = bar H_T e_(R') bar H_T                         (1.1)
((J_R/J_T) :_ell bar U_T) = (J_R :_ell U)/J_T.          (1.2)
```

Consequently

```text
F^ell(H,U;Y;q)
  = sum_{T subset P} q^{|T|}
      F^ell(H/J_T,(U+J_T)/J_T;Y-P;q).                   (1.3)
```

In the summand indexed by `T`, the unselected coordinates `P-T` remain in the
quotient ring but are marked ineligible.  Dually, for a two-sided ideal `V`,

```text
((J_R/J_T) :_r (V+J_T)/J_T) = (J_R :_r V)/J_T,         (1.4)
```

and the same packet formula holds for the right-fixed polynomial.

### Proof

Since `T subset R`, `J_T subset J_R`, and additivity of coordinate ideals
gives (1.1).  An element `x+J_T` belongs to the left side of (1.2) exactly
when

```text
((U+J_T)/J_T)(x+J_T) subset J_R/J_T.
```

Its inverse-image condition in `H` is `(U+J_T)x subset J_R`.  The term
`J_T x` is already contained in the two-sided ideal `J_T subset J_R`, so this
is equivalent to `Ux subset J_R`.  This proves (1.2).  Partitioning the
defining sum by `T=R intersect P`, and using `|R|=|T|+|R'|`, proves (1.3).
The proof of (1.4) is the left--right dual, using `xJ_T subset J_T`.  QED

For a singleton packet `{e}`, (1.3) is the exact marked
deletion--contraction identity

```text
F(H,U;Y;q)
 = F(H,U;Y-{e};q)
   + q F(H/HeH,(U+HeH)/HeH;Y-{e};q).                   (1.5)
```

Thus recursion on either shore is automatic.  The comparison problem is to
match or otherwise couple the two resulting child states.

## 2. Exact quotient-annihilator flags

Return to the costable-Auslander ring `H` and the two boundary ideals from
`2026-07-15-132705-codex-coordinate-wall-cross-absorption-by-full-colons.md`:

```text
U=A_0,                 V=B_0,
L(J)=(J :_ell U),      D(J)=(J :_r V).
```

For a coordinate ideal `J=J_R`, let `K` be a common core above `R`, and put

```text
A_J = H/J,
M   = J_K/J,
bar U = (U+J)/J,
bar V = (V+J)/J.
```

Here `M` is a full two-sided ideal of `A_J`, not merely a set of primitive
supports.

### Proposition 2 (annihilator flag theorem)

With

```text
Ann_r^A(X)={a in A:Xa=0},
Ann_l^A(X)={a in A:aX=0},
```

one has the handed equalities

```text
L(J)/J = Ann_r^(A_J)(bar U),                            (2.1)
D(J)/J = Ann_l^(A_J)(bar V).                            (2.2)
```

Therefore the exact Q fiber over `K` is characterized by

```text
Ann_r^(A_J)(bar U)=0,
Ann_l^(A_J)(bar V)=M,                                   (2.3Q)
```

whereas the exact S fiber over `K` is characterized by

```text
Ann_l^(A_J)(bar V)=0,
Ann_r^(A_J)(bar U)=M.                                   (2.3S)
```

Every equality in (2.3Q)--(2.3S) is an equality of full ideals.

### Proof

Because `J` is two-sided, it is contained in both colons.  Now
`x+J` is in `Ann_r(bar U)` precisely when `(U+J)x subset J`.  Since
`Jx subset J`, this is equivalent to `Ux subset J`, proving (2.1).  Likewise
`x+J` is in `Ann_l(bar V)` precisely when `x(V+J) subset J`; the term
`xJ` is already in `J`, proving (2.2).

It remains to justify that the fiber conditions use the full ideal `J_K`.
On the Q side, exact membership over `K` means `c(R)=R` and `d(R)=K`.
Full-colon fixedness gives `L(J_R)=J_R`.  The ideal-recovery step (4.1)--(4.5)
of the cited full-colon note then gives the stronger equality

```text
D(J_R)=J_(dR)=J_K,
```

not only equality of primitive support.  Conversely these two full-colon
equalities recover `c(R)=R` and `d(R)=K` by the fixedness and support
identities.  Quotienting by `J` and applying (2.1)--(2.2) gives (2.3Q).
The left--right dual ideal-recovery argument gives (2.3S).  QED

This reformulates the desired comparison as a count of coordinate quotients
whose two boundary images have complementary zero/full annihilator flags.
It does not yet construct a correspondence between those quotients.

## 3. What double annihilators do and do not supply

For every two-sided ideal `M` of a ring `A`,

```text
M subset Ann_l^A(Ann_r^A(M)).                           (3.1)
```

Indeed every `m in M` kills every element of `Ann_r(M)` on the left.  The two
annihilator operations form an order-reversing Galois connection, so

```text
C(M)=Ann_l(Ann_r(M))
```

is an extensive, monotone, idempotent closure on two-sided ideals.  The
right--left composite is dual.  Thus naive double-annihilator iteration is
stationary after one step: it either fixes `M` or enlarges it, and the enlarged
ideal need not be coordinate.  By itself it is not a strict inward recursion
through coordinate ideals.

This is only a limitation of that literal iteration, not a claim that every
annihilator transform is impossible.  In particular, (2.3Q)--(2.3S) may still
support a nonfunctorial count, a signed transform, or a useful module-theoretic
filtration.

There is also a precise limitation on a literal functorial duality.  Any
bijection between all Q and S coordinate quotients in a fixed exact fiber that
functorially carries canonical inclusions to inclusions (respectively
quotients) would induce an isomorphism (respectively anti-isomorphism) of the
inclusion posets, and hence preserve their number of covers.  The separate
exact-fiber certificate
`2026-07-15-140730-codex-exact-common-core-fiber-transport-obstruction.md`
has a maximal D5 core whose two 312-state fibers have the same rank profile
but `1156` versus `1126` covers.  That certificate therefore refutes this
literal functorial realization, while saying nothing against the more flexible
possibilities just listed.

## 4. Exact loop obstruction to termwise packet recursion

The paired permanent artifacts are

```text
experiments/op-invariance/full_colon_packet_minor_obstruction.py
data/op-invariance/full_colon_packet_minor_obstruction.json
results/op-invariance/full_colon_packet_minor_obstruction.md
```

Run them by

```text
uv run python experiments/op-invariance/full_colon_packet_minor_obstruction.py
```

They use the fixed exact GF(2) certificate
`data/op-invariance/full_hull_rank_forgetting_divergence.json` and test the
maximal common-core intervals in inward hereditary `A3`, `lollipop_r3`,
`crossing`, and `loop_two_exits`.  This is a four-control mechanism test, not a
census and not an OP counterexample.

For the loop core `K=1991`, every Q predecessor contains coordinate `6`, and
every S predecessor contains coordinate `7`.  After contracting these
mandatory lower walls, the residual grounds are

```text
Q: [0,1,2,7,8,9,10],
S: [0,1,2,6,8,9,10].
```

Both have 52 states and rank profile

```text
1 + 6q + 12q^2 + 13q^3 + 10q^4 + 6q^5 + 3q^6 + q^7.
```

Their coordinate occurrence counts are

```text
Q: {0:4, 1:26, 2:26, 7:36, 8:24, 9:24, 10:24},
S: {0:8, 1:32, 2:32, 6:32, 8:20, 9:20, 10:20}.
```

The two multisets are disjoint.  Hence there is no singleton pivot even after
allowing an arbitrary pairing of a Q coordinate with an S coordinate and
remembering only the two branch cardinalities.  In particular there is no
graded singleton pivot.  Exhaustive dynamic programming further certifies
that no adaptive singleton pivot tree exists, either weakly or graded.

The packet test is deliberately more permissive than a categorical minor
comparison.  It allows different nonempty Q and S packets, forgets the packet
pattern labels, and pairs the nonempty branches arbitrarily whenever their
cardinalities (weak test) or full rank polynomials (graded test) agree.  The
first weak match has maximum packet size six.  The first graded match has
maximum packet size seven and is uniquely the pair of full residual grounds.
Thus no proper packet supports even this weakened termwise graded recursion.
The whole-ground match is retained as the exact target-strength identity.

The weak size-six phenomenon is also recorded rather than discarded.  The
equal-size examples are partitions by all but one coordinate; each shore has
a direction with 20 toggle edges, hence 20 two-state fibers and 12 singleton
fibers.  This supplies neither a branch map nor a graded lift, but it could be
useful input for a later signed construction.

The first three controls all have graded singleton pivots and adaptive
singleton trees.  They confirm that the test detects genuine recursive
behavior where it exists; the loop is the exact obstruction to universality.

## Status and remaining route

- `proved/agent`: the marked packet-minor law, the quotient-annihilator flag
  theorem, and the double-annihilator Galois-closure limitation.
- `verified-computationally`: for the four fixed GF2 controls, the singleton,
  adaptive-tree, and permissive packet tests stated above.
- `refuted` as universal mechanisms: termwise singleton recursion, adaptive
  singleton recursion, and proper termwise graded packet recursion.
- `open`: a signed or linear coupling across packet branches, a useful
  nonfunctorial annihilator transform, exact-core aggregate count/rank balance,
  and weak Boundary OP.

## Proposed ledger changes

- Add the exact marked full-colon packet-minor law and quotient-annihilator
  flags to the common-core package at `proved/agent`.
- Record the fixed loop certificate as refuting singleton/adaptive singleton
  recursion and every proper termwise graded packet-minor recursion, even under
  arbitrary branch relabelling and unequal packet sizes.
- Keep the full-ground target-strength reformulation, signed/linear packet
  coupling, nonfunctorial annihilator methods, and aggregate balance open.
