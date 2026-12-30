Date: 2026-07-12 23:55 JST
Agent: codex
Type: proof

# Nakayama cancellation coordinates: the two rejective lattices are ranked-isomorphic, and D4 is the first nonlinear obstruction

## 0. Outcome

Let `A` be a basic finite-dimensional Nakayama algebra over an arbitrary
field.  Then the quotient-closed and submodule-closed subcategory lattices
are not merely equinumerous: they are isomorphic as ranked posets.  More
precisely, if `c_i=length(P_i)` are the lengths of the indecomposable
projectives and `d_j=length(I_j)` those of the indecomposable injectives,
then

```text
L_Q(A) = product_i [0,c_i],             L_S(A) = product_j [0,d_j],       (0.1)
```

with rank the sum of the coordinates, and the two multisets

```text
{c_i : i} = {d_j : j}.                                                   (0.2)
```

Consequently, after choosing any height-preserving matching of the two wall
sets, there is an explicit rank-preserving bijection

```text
L_Q(A) -> L_S(A),
```

and

```text
R_Q(A;q)=R_S(A;q)=product_i [c_i+1]_q.                                  (0.3)
```

This supplies a dedicated direct-sum-safe proof of the Nakayama row in the
OP ledger and strengthens it from equality of profiles to ranked-lattice
isomorphism.  The proof works over an arbitrary field; no splitness is used.

Iyama's cancellation language makes the mechanism particularly transparent:
right cancellations decrement independent top-cutoff coordinates, left
cancellations decrement independent socle-cutoff coordinates, and (0.2)
conjugates the two cancellation systems.  The hereditary D4 star shows
sharply why this mechanism does not extend by matching wall capacities once a
projective has a decomposable radical: its two wall-length multisets already
differ, and the missing mass is carried by the nonlinear multi-arm packet of
`2026-07-12-2333-codex-coxeter-star-slice-packet.md`.

## 1. Uniserial direct-sum lemma

We use two elementary facts in forms which explicitly handle the OP
direct-sum convention.

**Lemma 1.1.** Let `N` be a finite-length uniserial module.

1. If `f: direct-sum_(t=1)^r X_t -> N` is epic, then some component
   `f_t:X_t->N` is epic.
2. If `g:N -> direct-sum_(t=1)^r X_t` is monic, then some component
   `g_t:N->X_t` is monic.

**Proof.**  The images `Im(f_t)` are submodules of the uniserial module `N`,
so they are linearly ordered.  Their sum is therefore their largest member.
If the sum is `N`, one image equals `N`.

For the dual assertion, the kernels `Ker(g_t)` are linearly ordered
submodules of `N`.  If every kernel were nonzero, their finite intersection
would be the smallest of them and hence nonzero.  But that intersection is
`Ker(g)=0`.  Thus one kernel is zero.  QED.

Every indecomposable module over a Nakayama algebra is uniserial.  In
particular, Lemma 1.1 says that an indecomposable quotient of a direct sum is
already a quotient of one summand, and dually an indecomposable submodule of
a direct sum already embeds in one summand.  This is precisely the step which
fails in branching examples such as the hereditary A3 fork.

## 2. The two product-of-chains descriptions

Let the simple right modules be `S_1,...,S_r`, with projective covers `P_i`.
Put `c_i=length(P_i)`.  For `1<=ell<=c_i`, write

```text
M_i(ell)=P_i/rad^ell(P_i).
```

These are exactly the indecomposable modules with top `S_i`, one in each
length `1,...,c_i`.  A nonzero quotient of `M_i(ell)` is exactly one of
`M_i(t)` with `t<=ell`.

It follows from Lemma 1.1(1) that an additive subcategory `C` is
quotient-closed if and only if there are unique cutoffs

```text
0<=a_i<=c_i
```

such that

```text
ind C intersect {M_i(1),...,M_i(c_i)}
     = {M_i(1),...,M_i(a_i)}.                                             (2.1)
```

Thus the first isomorphism in (0.1) holds, with

```text
|ind C|=sum_i a_i.                                                        (2.2)
```

Dually, let `I_j` be the injective envelope of `S_j` and put
`d_j=length(I_j)`.  The uniserial module `I_j` has a unique submodule
`N_j(ell)` of each length `1<=ell<=d_j`; these are exactly the indecomposable
modules with socle `S_j`.  Lemma 1.1(2) gives

```text
C submodule-closed
iff ind C intersect {N_j(1),...,N_j(d_j)}
       = {N_j(1),...,N_j(b_j)}
    for unique 0<=b_j<=d_j.                                              (2.3)
```

This proves the second isomorphism in (0.1), again with rank `sum_j b_j`.

Notice that no assertion about quotients of a single chosen generator has
been substituted for the direct-sum closure condition: Lemma 1.1 is exactly
what makes the reduction legitimate in the serial case.

## 3. Wall-height conservation

The multiset identity (0.2) has a short intrinsic proof which is the serial
version of a Nakayama-wall conservation law.

Fix `ell>=1`.  Counting indecomposable modules of length `ell` by their tops
gives

```text
# {indecomposable modules of length ell} = # {i : c_i>=ell}.              (3.1)
```

Indeed, the modules are precisely the `M_i(ell)` for which that expression
is defined.  Counting the same modules by their socles gives

```text
# {indecomposable modules of length ell} = # {j : d_j>=ell},              (3.2)
```

because they are precisely the unique length-`ell` submodules `N_j(ell)` of
the corresponding injectives.  Hence

```text
# {i:c_i>=ell}=# {j:d_j>=ell}                 for every ell.              (3.3)
```

The distribution functions (3.3) determine a finite multiset: the number of
entries equal to `ell` is the difference of the values at `ell` and
`ell+1`.  This proves (0.2).

Equivalently, at every height `ell`, the actual length-`ell` indecomposables
give a bijection between the top chains which cross that height and the
socle chains which cross it.  This is the common layer which is invisible if
one looks only for a fixed vertexwise `tau` or Nakayama permutation.

## 4. Explicit ranked-lattice and cancellation bijection

Choose a bijection `pi` between the simple labels such that

```text
c_i=d_(pi(i));                                                            (4.1)
```

it exists by (0.2).  Ties may be matched arbitrarily.  For a quotient-closed
subcategory with cutoff vector `(a_i)`, define

```text
F_pi(C)=add{N_(pi(i))(ell) : 1<=ell<=a_i, 1<=i<=r}.                       (4.2)
```

Equation (2.3) makes this submodule-closed.  The inverse uses `pi^{-1}`, and
(2.2) gives

```text
|ind F_pi(C)|=sum_i a_i=|ind C|.                                         (4.3)
```

Moreover, coordinatewise inclusion of cutoff vectors is preserved.  Thus
`F_pi` is a ranked-poset isomorphism, not only a graded-set bijection.
Taking rank generating functions proves (0.3).

This is also an exact cancellation conjugacy.  Iyama identifies factor-
closed subcategories with right rejective subcategories and submodule-closed
ones with left rejective subcategories in
`references/items/arxiv/math-0311281v1/source/CHAIN.tex`, lines 519--538.
His cancellation functors and Theorem 2.3.3, lines 771--821, say that the
covers in saturated one-sided rejective chains are precisely successive
right or left cancellations.  In coordinates (2.1), a downward right cover
deletes the current longest module `M_i(a_i)` in one top chain; in (2.3), a
downward left cover deletes `N_j(b_j)` in one socle chain.  Formula (4.2)
sends the first move to the second move in coordinate `pi(i)`.  Therefore it
also identifies all saturated cancellation flags.

Iyama records a compatible two-sided peeling in the cyclic Nakayama case at
`CHAIN.tex`, lines 824--829: a maximal-length indecomposable is
projective-injective and can be removed by a simultaneous rejection, leaving
another cyclic Nakayama algebra.  The argument above explains the full
one-sided lattice around that canonical two-sided chain: all remaining
choices are commuting top/socle cutoff cancellations.

In the language of the factor boundary criterion, seriality has removed the
inter-coordinate leak: the `S+` and `S-` boundary conditions are already
encoded by the exposed ends of the independent cutoff chains.  The
height-matching (4.1), rather than a fixed map on indecomposable modules, is
the necessary wall datum.

## 5. Exact control and the first nonlinear obstruction

For the committed cyclic Nakayama control `nak2c3`, the two projective
lengths are `(3,3)`, so (0.3) gives

```text
[4]_q^2 = 1+2q+3q^2+4q^3+3q^4+2q^5+q^6,
```

exactly the profile in
`data/op-invariance/ar_principal_cone_probe.json`.

The same attempted mechanism fails sharply on the hereditary D4 star.  In
the labels of that certificate, the composition-length vector on the old
projective wall is

```text
{4,1,1,1},
```

whereas on the old injective wall it is

```text
{1,2,2,2}.                                                               (5.1)
```

Thus there is no capacity-preserving pairing like (4.1).  If one falsely
treated the four projective and injective wall objects as independent serial
cutoff chains, even the ungraded totals would be

```text
(4+1)(1+1)^3=40,                  (1+1)(2+1)^3=54,                        (5.2)
```

while the actual common total is `192` and the exact common profile is

```text
1,4,9,16,23,28,30,28,23,16,9,4,1.                                      (5.3)
```

The reason is structural: the length-four projective has a decomposable
three-arm radical, so quotient generation is no longer a disjoint union of
top chains.  On the complete transversal slice, the missing compensation is
the eight-state nonlinear packet proved in
`2026-07-12-2333-codex-coxeter-star-slice-packet.md`; its saturated all-mid
state must jump simultaneously to the bottom slice.

This gives a precise limit to the Nakayama/cancellation transform:

> Any extension which pairs old-wall characteristics independently, using
> only one cutoff capacity per projective/injective wall object, already
> fails on hereditary D4.  Beyond seriality the state must retain the
> decomposable mesh middle and allow a simultaneous multi-characteristic
> discharge.

This does not obstruct a genuine state-dependent Nakayama/toppling proof of
OP.  It says exactly which extra datum that proof must use: the coupling of
characteristics through a shared mesh middle, exemplified by the D4 terminal
packet, cannot be compressed to wall heights or independent cancellation
coordinates.

## Proposed ledger changes

None without owner instruction.  If the owner records this result, upgrade
the Nakayama row to the dedicated proof here and strengthen its statement to:

```text
For every basic finite-dimensional Nakayama algebra over any field,
L_Q(A) and L_S(A) are isomorphic as ranked posets; both are products of
chains determined by the common multiset of projective/injective lengths.
```

Record the hereditary D4 calculation only as the sharp obstruction to
extending the independent-chain cancellation mechanism, not as an
obstruction to OP or to state-dependent multi-packets.
