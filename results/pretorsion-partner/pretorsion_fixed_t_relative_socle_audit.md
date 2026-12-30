# Fixed-`T` relative-socle audit

Status: `verified-computationally`

## Scope and command

This is an exact read-only analysis of the complete pretorsion-pair data in:

- `data/pretorsion_residual_qpa.json`;
- `data/pretorsion_residual_qpa_a5_linear.json`;
- `data/pretorsion-partner/pretorsion_census_dynkin_d.json`.

It covers all `2,108` quotient-closed first halves occurring in those files,
over `GF(2)`.  No new algebra, module category, closed subcategory, or
pretorsion pair is enumerated.  Reproduce it from the repository root with:

```text
bash tools/uv-run python experiments/pretorsion-partner/pretorsion_fixed_t_relative_socle_audit.py
```

The machine-readable output is
`data/pretorsion-partner/pretorsion_fixed_t_relative_socle_audit.json`.

## Test

For each fixed first half `T`, the script obtains the complete realized-middle
family from the stored pretorsion pairs and sets

```text
Z₀ = intersection of all realized middles.
```

Write `B` for a basic additive generator of `Z₀`.  For
`X∈ind(T\Z₀)`, it computes `soc r_B(X)`.  This is the same as
`soc r_W(X)` for `W=t_T(τM)`: `W∈add B`, while every object of `B`
embeds into a finite sum of copies of `W`, so `r_B=r_W`.

The explicit `GF(2)` module models were checked against every stored
dimension, top, and socle vector.  For every fixed `T`, their `Cogen B` base
and every singleton-seed closure were also checked mask-for-mask against the
closure recovered from the complete stored middle family.

The two properties compared are:

```text
(D) the natural fixed-T partner lattice is distributive;
(S) soc r_W(X) is simple for every X∈ind(T\Z₀).
```

Distributivity is tested exactly by union closure of the complete middle
family after contraction at `Z₀`.

## Result

```text
fixed first halves tested                         2,108
distributive fixed-T lattices                    1,840
first halves satisfying (S)                     1,840
agreement                                        2,108
mismatches                                           0
```

The agreement is exact in every stored case, including all orientations in
the stored hereditary `D₄` census.  This is bounded evidence, not a proof
that `(D)⇒(S)` holds for every representation-finite algebra.

## Alternating-`A₄` base-contraction witness

For the hereditary quiver

```text
1→2←3→4,
```

take

```text
T=Gen(P₃⊕S₁),
Z₀=add M₃₂,
W basic-equivalent to M₃₂.
```

Although `soc P₃=S₂⊕S₄`, direct Hom-kernel calculation gives

```text
r_W(P₃)=S₄,
r_M₃₄(P₃)=S₂,
r_(W⊕M₃₄)(P₃)=0.
```

Thus the ordinary socle is too coarse: the automatic base absorbs the `S₂`
branch and leaves the simple relative socle `S₄`.  The contracted seed ground
is

```text
{S₃,M₃₄,P₃,S₁},
```

with the sole strict seed-order relation

```text
P₃ ≼_T M₃₄.
```

Its `12` order ideals agree exactly with the `12` realized middles after
removing `Z₀`.

## Interpretation

The proved relative-socle theorem makes `(S)⇒(D)` unconditional.  Its exact
criterion is weaker: for every possible root `X`, all nonzero submodules

```text
soc r_W(X) ∩ r_Y(X)
```

must have nonzero total intersection.  Claim 61's nonsplit `F₄/F₂` species
realizes this with `soc r_W(P)=S²`, so `(D)⇒(S)` is false over arbitrary
fields.  The present computation remains evidence for the narrower split
representation-finite refinement, which is unresolved.
