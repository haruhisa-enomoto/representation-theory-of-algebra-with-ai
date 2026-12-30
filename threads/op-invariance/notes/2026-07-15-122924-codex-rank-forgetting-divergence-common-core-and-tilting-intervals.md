Date: 2026-07-15T12:29:24+09:00
Agent: codex
Type: theory
Campaign: universal-op-algebraically-closed
Strand: weak-op-rank-free-full-hulls
Related strands: full-hull-contraction, image-closed-lattice, hereditary-tilting

# Rank-forgetting divergence, common-core Möbius localization, and tilting intervals

## Outcome

For the rank-free full-hull quotient there is a general finite-closure
divergence theorem.  It writes the weak boundary defect as a signed sum over
realized hull pairs and then localizes each boundary state at the least common
fixed point of the two wall-closure operators.  Möbius inversion on the poset
of common fixed points turns fiberwise cancellation into cumulative interval
identities.

The cumulative identities are not merely the existing annihilator
localization.  A common coordinate core `K` normally does not give one
ordinary bi-closed subcategory `mod(B/I)`.  It gives two different
image-closed walls

```text
I_K=add(Inj B union K),
P_K=add(Proj B union tau^-K),
```

and a hereditary relative exact structure `E_K`.  The two cumulative counts
are exactly the cardinalities of the truncated intervals

```text
[Fac(Inj B), I_K]  and  [Sub(Proj B), P_K]
```

inside the common matrix-image-closed lattice.  Their two top walls are
linked by the classical one-tilting module

```text
T_K=Hom_B(P_K,I_K).
```

This is a genuine tool-bearing strengthening: the maximal-core interval
identity is weak Boundary OP, while the smaller cores supply additional
restriction data and a tilting bridge.  It is not an OP proof.  The missing
statement is equality of these paired truncated intervals for every common
coordinate core.

On the fixed battery of five long-pivot and seven active-defect records, all
`181` common cores have balanced Q/S predecessor counts and balanced rank
profiles.  The two coordinate wall closures also commute in every record,
certified through all `372+372` Q/S fixed states.  These are computational
observations in the exact fixed scope, not universal theorems.

Two tempting pointwise mechanisms are sharply refuted.  Swapping the two hull
coordinates fails in ten of the twelve records, and the raw cross-closure maps
are noninjective in the same ten.  Thus a proof must compare whole predecessor
intervals or fibers, not individual hulls or boundary states through either
naive map.

## 1. The two coordinate closure operators

Put

```text
Omega=ind B-Inj B.
```

For every coordinate subset `R subset Omega`, without assuming heredity, set

```text
c(R)=Fac(Inj B union R) intersect Omega,
d(R)=tau(Sub(Proj B union tau^-R)-Proj B).               (1.1)
```

Both are closure operators on the Boolean lattice `2^Omega`: they are
extensive and monotone because ambient Fac/Sub closure is, and idempotence
follows because the first application already produces the relevant closed
wall.  Their fixed points have the exact boundary meanings

```text
c(R)=R  iff  I_R=Inj B union R is quotient-closed,
d(R)=R  iff  P_R=Proj B union tau^-R is submodule-closed. (1.2)
```

By the boundary-closure lemma in
`2026-07-15-121815-codex-boundary-closure-implies-hereditary-scope-addendum.md`,
every fixed point of either operator is automatically a hereditary coordinate
state.  Thus passing to the hereditary locus discards no boundary state.

The rank-free full hull of `R` is equivalently the pair `(cR,dR)`, after
reattaching the fixed injective/projective walls.  The Boolean-interval
theorem of
`2026-07-15-113539-codex-full-hull-boolean-interval-and-relative-syzygy-relay-gates.md`
and the boundary-uniqueness theorem of
`2026-07-15-121342-codex-rank-free-hull-boundary-uniqueness-and-bi-top-refutation.md`
are the categorical instance of the closure theorem below.

## 2. Abstract rank-free divergence theorem

### Theorem 2.1

Let `c,d` be closure operators on a finite Boolean lattice `2^X`.  For every
realized pair

```text
H=(A,B)=(cR,dR),
```

the following hold.

1. `H` has a `c`-fixed representative if and only if `A subset B`; it is then
   unique and equals `A`.
2. `H` has a `d`-fixed representative if and only if `B subset A`; it is then
   unique and equals `B`.
3. With

   ```text
   delta(H)=1[A subset B]-1[B subset A],                 (2.1)
   ```

   one has

   ```text
   #Fix(c)-#Fix(d)=sum_(realized H) delta(H).             (2.2)
   ```

### Proof

Suppose `X_0` is a `c`-fixed representative of `(A,B)`.  Then

```text
X_0=cX_0=A,
```

and extensivity of `d` gives `A=X_0 subset dX_0=B`.

Conversely, suppose `A subset B`.  Since `A=cR`, idempotence gives `cA=A`.
The inclusions `R subset A` and `A subset B=dR` give, by monotonicity and
idempotence,

```text
B=dR subset dA subset dB=B.
```

Thus `dA=B`, so `A` is the unique `c`-fixed representative of the pair.  The
dual proof gives Part 2.  Summing the two existence indicators over realized
pairs gives (2.2).  QED

In the coordinate application, a pair realized only by nonhereditary states
cannot contribute nonzero divergence: either comparability condition would
produce its unique boundary representative, which is automatically
hereditary.  Hence summing over the hereditary realized hulls is exact for the
boundary defect.

## 3. Common-core and Möbius localization

Let

```text
E=Fix(c) intersect Fix(d).
```

For every `R`, let `j(R)` be the least element of `E` containing `R`.  It is
obtained by alternating `c` and `d` until stabilization; equivalently it is
the join closure `c join d`.  For `K in E`, define

```text
a_Q(K)=#{A in Fix(c): j(A)=K},
a_S(K)=#{A in Fix(d): j(A)=K}.                            (3.1)
```

Partitioning the fixed points by their common core gives

```text
#Fix(c)-#Fix(d)=sum_(K in E)(a_Q(K)-a_S(K)).             (3.2)
```

Now define the cumulative counts

```text
N_Q(K)=#{A in Fix(c): A subset K},
N_S(K)=#{A in Fix(d): A subset K}.                       (3.3)
```

Because `K` is common fixed,

```text
j(A) subset K  iff  A subset K.                         (3.4)
```

Therefore the zeta identities on the inclusion poset `E` are

```text
N_epsilon(K)=sum_(L subset K, L in E) a_epsilon(L).     (3.5)
```

Möbius inversion gives

```text
a_epsilon(K)=sum_(L subset K) mu_E(L,K)N_epsilon(L).    (3.6)
```

Consequently

```text
a_Q(K)=a_S(K) for every K
```

is equivalent to

```text
N_Q(K)=N_S(K) for every K.                              (3.7)
```

This fiberwise balance is a sufficient refinement of weak OP, not something
deduced from equality of the total counts.  The maximal coordinate core is
`Omega`, for which (3.7) is exactly the weak boundary identity; the other
members of (3.7) are extra local conditions.

## 4. Image-closed interval and tilting interpretation

Let `ImCl(B)` be the finite lattice of full additive subcategories closed
under images of maps between finite direct sums.  Fix a common coordinate
core `K`, so both `I_K` and `P_K` are boundary closed and therefore
image-closed.

### Proposition 4.1

There are canonical bijections

```text
{A in Fix(c): A subset K}
  <-> [Fac(Inj B),I_K]_(ImCl(B)),

{A in Fix(d): A subset K}
  <-> [Sub(Proj B),P_K]_(ImCl(B)).                       (4.1)
```

Hence

```text
N_Q(K)=|[Fac(Inj B),I_K]_(ImCl(B))|,
N_S(K)=|[Sub(Proj B),P_K]_(ImCl(B))|.                   (4.2)
```

### Proof

For `A subset K`, send `A` to `I_A=Inj B union A`.  By the matrix-image
lemma, `cA=A` if and only if `I_A` is image-closed.  Every image-closed
subcategory containing the injectives contains `Fac(Inj B)`, and containment
in `I_K=Inj B union K` recovers a unique coordinate subset `A subset K`.
This proves the first bijection.  The second is its dual after using
`P_A=Proj B union tau^-A`.  QED

The relative exact structure `E_K` is hereditary by either boundary closure.
The audited hereditary-tilting theorem then gives a classical one-tilting
module

```text
T_K=Hom_B(P_K,I_K)
```

of projective dimension at most one, with the opposite endomorphism algebra
of `I_K` on the other side.  Thus (3.7) asks the tilting bridge to compare two
truncated intervals in one common image-closed lattice.  This is more
structured than the raw boundary count, but coordinate/image-closed interval
preservation under the tilting equivalence is still unproved.  The latter is
the exact live gate; tilting alone does not supply the desired bijection.

The graded version weights an interval element `C` by
`|ind C|-|ind Inj B|` on the Q side and the analogous projective offset on
the S side.  Its survival in the controls is evidence as strong as graded OP
and is not used to claim weak OP.

## 5. Why this is not annihilator localization

Ledger row 11 concerns the ordinary closure operators on one common subset
`C subset ind B`:

```text
cl_Q(C)=Fac(C),             cl_S(C)=Sub(C).
```

Their common fixed sets are precisely `mod(B/I)`, and ordinary Q/S closures
commute.  The coordinate operators (1.1) instead use two different wall
embeddings:

```text
R |-> Inj B union R,
R |-> Proj B union tau^-R.                               (5.1)
```

A common coordinate core therefore says separately that `I_K` is
quotient/image closed and `P_K` is submodule/image closed.  It does not say
that `K`, `I_K`, or `P_K` is one ordinary bi-closed support, nor that
`I_K=P_K`.

The active `A3_zigzag` control gives an exact minimal separation.  Coordinate
mask

```text
K=1
```

is fixed by both `c` and `d`, but

```text
I_K=57,                 P_K=39,
ordinary bi-closure(K)=11,
ordinary bi-closure(I_K)=ordinary bi-closure(P_K)=63.   (5.2)
```

Thus the walls differ, and the core and both walls fail ordinary bi-closure.
All seven active QPA records contain such a strict separation.  The crossing
witness is similarly

```text
K=6168, I_K=6398, P_K=1759,
ordinary bi-closure(K)=6648,
ordinary bi-closure(I_K)=ordinary bi-closure(P_K)=8191. (5.3)
```

Therefore (4.2) is not literally weak OP for a factor `B/I`.  Any eventual
identification with a smaller category would require a new construction,
most naturally the relative exact/tilting data of `E_K`, not the old
annihilator support theorem.

## 6. Coordinate-closure commutation candidate

For arbitrary closure operators, the following are equivalent:

```text
c(dA)=dA for every A in Fix(c),
d(cA)=cA for every A in Fix(d),                         (6.1)
```

and the statement that both one-step cross closures land in `E`.  Under
(6.1), `dcR` and `cdR` are each the least common fixed point above `R`, so

```text
cd=dc=j.                                                (6.2)
```

The permanent verifier checks (6.1) on every Q/S fixed point in the exact
battery.  There are no failures among `372` Q and `372` S fixed states, so
(6.2) holds on the full Boolean coordinate ground of each record.  Fixed
points suffice even though the stored source records enumerate hereditary
states: every closure fixed point is automatically hereditary by Section 1.

This suggests the following reusable categorical target.

> **Coordinate wall-closure commutation conjecture.**  For every finite
> representation-finite module category `B`, the transported fixed-wall
> closure operators (1.1) commute.

This is formally analogous to ordinary annihilator bi-closure but is not a
consequence of it, as Section 5 shows.  A proof would make the common core
one-step canonical and may be approachable through the hereditary tilting
bridge.  It would not by itself prove interval balance or weak OP.

## 7. Permanent certificate and exact observations

The paired artifacts are

```text
experiments/op-invariance/full_hull_rank_forgetting_divergence.py
data/op-invariance/full_hull_rank_forgetting_divergence.json
results/op-invariance/full_hull_rank_forgetting_divergence.md.
```

They are regenerated by

```bash
uv run python experiments/op-invariance/full_hull_rank_forgetting_divergence.py
```

The sources are the five records in
`long_approximation_pivot_audit.json`, the seven records in
`active_defect_corner_exchange_probe.json`, and the rank-free top/boundary
certificate `full_hull_top_boundary_discriminator.json`.  Pipeline duplicates
leave nine algebra configurations.  Exact aggregate scope:

```text
12 records, 9 configurations,
869 hereditary states,
780 rank-free hereditary hulls,
372 Q fixed states, 372 S fixed states,
181 common coordinate cores.                             (7.1)
```

Within this scope:

1. every closure law and the divergence/Möbius formula passes;
2. every common-core count and rank profile balances;
3. one-step cross absorption, hence coordinate commutation, has no failure;
4. hull-coordinate swap fails in ten records;
5. raw cross closure is noninjective in ten records;
6. all seven active records separate common coordinate cores from ordinary
   annihilator bi-closure cores.

The smallest stored no-go witnesses occur in `asymmetric_nakayama`:

```text
realized hull pair (U_Q,U_S)=(64,192), delta=+1,
swapped pair (192,64) absent;                             (7.2)

d(64)=d(192)=192
for the two distinct Q-fixed states 64 and 192.           (7.3)
```

Thus neither coordinate swapping nor raw cross closure can pair the signed
hulls or boundary states.  The collision is not an artifact of rank
forgetting: its two sources have coordinate ranks `1` and `2`.

## Status and open gate

- `proved/agent`: Theorem 2.1, common-core decomposition (3.2), Möbius
  formulas (3.5)--(3.7), and the image-closed interval identification
  (4.1)--(4.2).
- `verified-computationally` in (7.1): common-core count/rank balance,
  one-step absorption and coordinate closure commutation, and the ordinary
  bi-closure separation.
- `refuted` as universal pointwise mechanisms: hull-coordinate swap and raw
  cross-closure bijection, by (7.2)--(7.3).
- `open`: universal coordinate wall-closure commutation; equality of the two
  image-closed intervals (4.2) for every common core; a tilting/HRS map that
  preserves coordinate image-closed intervals; weak OP; and graded OP.

## Proposed ledger changes

1. Add the abstract rank-free divergence/common-core/Möbius theorem and the
   image-closed interval identification as `proved/agent`, explicitly as a
   sufficient refined route rather than an OP proof.
2. Record the coordinate wall-closure commutation conjecture and its exact
   `12`-record, `372+372`-fixed-point verification as a live tool-bearing
   target.
3. Distinguish this coordinate common core from row 11's annihilator core,
   citing (5.2) and the seven-record separation.
4. Record the hull-swap and raw-cross-map no-gos (7.2)--(7.3); any common-core
   proof must compare whole truncated intervals or predecessor fibers.
5. Keep weak OP and graded OP open.
