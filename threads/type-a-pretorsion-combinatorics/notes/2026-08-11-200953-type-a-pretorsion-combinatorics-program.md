Date: 2026-08-11T20:09:53+09:00
Agent: codex
Type: theory

# Type-A image-closed and pretorsion combinatorics program

## Scope

The owner authorized this new theory-development program in conversation on
2026-08-11. Its territory is the publication-oriented combinatorics of
image-closed subcategories and pretorsion theories for all orientations of
`A_n`, with the equioriented and bipartite paths as the first anchors.

The purpose is not to accumulate larger tables. Type A is the proving ground
for natural invariants and exact all-rank theorems which expose a
representation-theoretic mechanism. A result may be type-A-specific when its
interval, permutation, or word model is itself conceptual and publication
worthy. Questions formulated for arbitrary representation-finite algebras or
Dynkin trees should be tested outside A before being advertised as general.

## Publication standard

A central result should meet at least one of the following standards:

1. identify a natural module-theoretic enumerator with a classical polynomial
   family by an exact statistic-preserving bijection or recurrence;
2. prove an all-orientation inequality or extremal theorem by an injection,
   transfer, or reflection/local-move mechanism;
3. give a uniform orientation-word model which specializes to the known
   Genocchi, median-Genocchi, Bell, or coloured-involution endpoints;
4. prove a rank-shape theorem whose validity is not formal for abstract convex
   geometries.

An OEIS match, interpolation, or finite orientation census is a discriminator,
not a paper theorem. An equivalent reformulation without a new mechanism is
progress, not resolution.

## Mathematical starting point

For the equioriented `A_n`, current primary records give

```text
#PT(kA_n)    = |G_(2n+4)|,
|L_I(kA_n)| = A005439(n+1),
|im phi|    = B_(n+1),
```

with the exact evidence statuses and conditionalities at `enumeration:1` and
`pretorsion-partner:46`. The proposed `n!` count of distinct minimum middles
is open at `enumeration:14`. For all orientations through `A_6` over `GF(2)`,
`enumeration:3` records linear minima and bipartite maxima for `#PT` and
`|L_I|`, reverse extrema for `|im phi|`, and disagreement of the two middle
orientation orders. The bipartite `|im phi|` column agrees through `A_6` with
two-coloured involutions (`enumeration:11`).

Two pieces of unused structure motivate the program.

First, for

```text
H_Q(q)=sum_((T,F) in PT(kQ)) q^|T intersect F|,
```

one has `H_Q(1)=#PT(kQ)`, while its coefficient at `q^r` is the total size of
the fixed-middle fibers over rank-`r` image-closed subcategories. The scalar
equioriented proof is already governed by a Gandhi recurrence, but no exact
classical polynomial or module statistic has been identified for `H_Q`.

Second, direct comparison of the existing rank-polynomial tables gives the
open candidate

```text
R_I(Q;q) <=_coeff R_I(Q_bip;q).
```

The exact computed scope is every orientation of `A_n` for `n<=5`, every
orientation of `D_4`, and every orientation of `D_5`, all over `GF(2)`. The
underlying deterministic records and regeneration commands are:

```text
uv run python experiments/enumeration/li_rank_and_growth.py
uv run python experiments/enumeration/dynkin_d_li_census.py D5

data/enumeration/li_rank_and_growth_v1.json
data/enumeration/dynkin_d_li_census_v1.json
results/enumeration/li_rank_and_growth_v1.md
results/enumeration/dynkin_d_li_census_v1.md
```

The type-D rows serve only as a closed non-A discriminator. They do not
enlarge this program into a Dynkin census.

## Initial program axes

1. **GEN-q:** compute the first exact middle-graded and, if useful,
   multigraded pretorsion polynomials from the alpha/beta partner model;
   compare their recurrences with classical Gandhi, q-Genocchi, and
   Dumont--Foata families; then identify the statistic rather than matching
   coefficient lists.
2. **BIP-I:** seek a size-preserving injection or controlled local orientation
   move proving coefficientwise bipartite maximality; abandon monotone-flip
   language if the first exact local discriminator fails.
3. **ORI-SP:** build an orientation-word transfer or decorated-partition model
   which explains the linear and bipartite endpoints and the nonmonotone
   middle spectrum.
4. **MIN:** resolve the remaining two-descent obstruction in the `n!`
   minimum-middle conjecture and seek the actual permutation bijection.
5. **RANK:** use any resulting recurrence or transfer to test and prove rank
   shape, rather than starting a separate broad Sperner census.

These are entrances, not a task queue. The program may pivot to a better
in-scope invariant when the data or a proof mechanism warrants it.

## Routing and limits

- This thread owns the type-A conceptual synthesis and eventual paper target.
- `enumeration` retains reusable counting engines, non-type-A families, and
  primary ownership of its existing claims and datasets.
- `image-closed` retains general `L_I` structure and half-cancellation theory.
- `pretorsion-partner` retains general `PT(A)`, partner fibers, AR seeds,
  irreducibles, and congruence forcing.
- New computations use closed orientation strata and the existing validated
  interval/source-cover machinery. No new GAP/QPA computation is permitted.
- Literature and OEIS checks precede novelty claims; competing q-Genocchi
  normalizations must be matched by exact recurrence and statistic.
- Live paper editing begins only on a separate owner instruction.

## Return contract

Return to the owner when an all-rank theorem or certified refutation settles a
central axis, when a polynomial identification yields a credible paper spine,
when the leading routes face a precise obstruction requiring a taste decision,
or when further work has clearly diminishing value. The program itself does
not end merely because one conjecture fails.

## Canonical implications

Create and register the active thread `type-a-pretorsion-combinatorics`.
Route type-A q-refinements, orientation-spectrum theory, and the minimum-middle
`n!` problem here, while preserving existing source claims in their current
primary threads.
