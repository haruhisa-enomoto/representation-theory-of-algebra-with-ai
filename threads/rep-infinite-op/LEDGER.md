# Thread: rep-infinite-op

Status: resolved (cofinite corank-two target refuted over every field, `proved/agent`, 2026-07-29; dormant for broader cofinite theory)
Active mode: none
Last updated: 2026-12-30 (cross-thread sync with `op-invariance:38`)
Claim catalog: [`CLAIMS.md`](CLAIMS.md)
Campaign: [`CAMPAIGN.md`](CAMPAIGN.md)

## Owner direction

The owner created this thread and authorized a full-resolution campaign on
2026-07-29.  The first exact target is corank-two quotient/submodule symmetry
for every basic finite-dimensional representation-infinite algebra, over any
one suitable field regime.  Resolve it by proof or certified counterexample
before broad theory construction.

That campaign is resolved by a counterexample over every field (`qbar_2 = 5 != 6 = sbar_2` on `k(1 -a-> 2 -b,c-> 3)/(ac)`, Claim 2). This **cofinite** failure contrasts sharply with the positive **finite-size** equidistribution theorems subsequently proved in [`op-invariance:38`](../op-invariance/CLAIMS.md) (annihilator-preserving finite-size bijection in arbitrary representation type over every field, `proved/agent`, audited 2026-12-27) and [`relative-program:145`](../relative-program/CLAIMS.md) (AR–Serre extriangulated categories, `proved/agent`, 2026-12-29). No broader cofinite theory-development program has yet been authorized.

*(Historical note: the representation-finite OP campaign referenced below has since been resolved at `proved/agent` in `op-invariance:31`.)* Do not treat the parked universal representation-finite OP campaign as
resumed.  In particular, its separately parked covering and Coxeter routes
remain outside this campaign.

## Conventions

`A` is a basic finite-dimensional algebra over an algebraically closed field,
and modules are finite-dimensional right modules.  The set `ind A` may be
infinite.  For a finite omitted set `D`, the retained subcategory is

```text
C_D = add(ind A \ D).
```

Write `qbar_i(A)` and `sbar_i(A)` for the numbers of size-`i` omitted sets
whose retained subcategories are respectively quotient-closed and
submodule-closed.  These are cofinite counts, not coefficients of a rank
polynomial.

## Current theory map

The factor-ladder and trace criteria are local for finite `D` and therefore
remain available in actual module categories of infinite representation
type.  At `|D|=2`, the representation-type-free local classification gives

```text
qbar_2(A) = C(r,2) + beta_Q(A),
sbar_2(A) = C(r,2) + beta_S(A),
```

where `r` is the number of simple modules, `beta_Q` counts AR adjacencies
from an indecomposable projective to a nonprojective, and `beta_S` counts AR
adjacencies from a noninjective to an indecomposable injective.  Both boundary
counts are finite.

The naive equality is false.  Over every field,

```text
A = k(1 -a-> 2 -b,c-> 3)/(ac)
```

is representation-infinite because it has the Kronecker algebra as a
quotient, but its projective radical boundary has size `2` and its injective
co-socle boundary has size `3`.  Therefore

```text
qbar_2(A)=5 != 6=sbar_2(A).
```

This is the first failure: coranks zero and one are always equal.  The
finite-type proof of corank two subtracts two finite global AR-arrow counts;
in infinite type, one-sided mesh-rotation orbits prevent that cancellation.

## Durable claims

See [`CLAIMS.md`](CLAIMS.md).

## Current opportunities

These require renewed owner direction because the authorized corank-two
campaign is complete.

- Classify algebras for which the two finite boundary-support counts agree.
- Determine the smallest counterexamples under restrictions such as
  schurian, monomial, gentle, or finite global dimension.
- Develop the higher-corank factor-ladder theory in infinite representation
  type, now as a nonsymmetric pair of invariants.

## Corrections and durable obstructions

The finite valid-translation-quiver corank-two theorem in `op-invariance`
does not extend formally to infinite translation quivers: its orbit argument
uses two-ended finite mesh-rotation chains.
