Date: 2026-07-14T21:52:13+09:00
Agent: codex
Type: counterexample
Strand: marked-ideal-factors
Campaign: one-simple-factor-separation

# Minimal A2 counterexample to ambient-relative and same-factor shell equality

## Witness

Let `A` be the hereditary `A2` algebra, labelled by its almost-split sequence

```text
0 -> S -> P -> T -> 0,
```

where `S` is simple projective.  Kill `S` and put

```text
E=(mod A)/[add S].
```

The old projective wall is `pi P` and the new projective shell is
`pi T=pi(tau^-S)`.  Both surviving indecomposables are exact-projective, so
the relative exact structure is split.  For

```text
D=add pi P
```

the arrow `pi P -> pi T` is a monic right `D`-approximation.  Hence `D` is
deflation-closed and right rejective.  Its ambient lift `add(S,P)` is not
quotient-closed because `P->>T`.

Thus

```text
Qamb < Dfl=RR.
```

The profiles are `1+q+q^2` and `1+2q+q^2`, respectively.  For the same
killed simple, the injective shell is absent, so `Samb=Infl=LR` and the
minus correction is zero.  Therefore the same-factor correction identity

```text
Cplus(A,S;q)=Cminus(A,S;q)
```

is refuted by `Cplus=q` and `Cminus=0`.  Ordinary duality instead pairs this
with the opposite algebra and opposite endpoint simple.

## Minimality

With at most one surviving factor indecomposable, the only full additive
subcategories are empty and full.  Their ambient lifts are `add S` and
`mod A`, both closed.  Hence at least three ambient indecomposables are
needed, and hereditary `A2` is minimal.

## Certificate and re-verification

- Certificate:
  `data/op-invariance/one_simple_factor_separation_a2.json`
- Script:
  `experiments/op-invariance/one_simple_factor_separation_a2.py`
- Result summary:
  `results/op-invariance/one_simple_factor_separation_a2.md`
- Exact command:

  ```text
  uv run python experiments/op-invariance/one_simple_factor_separation_a2.py
  ```

The command passed on 2026-07-14 and exactly recomputes the marked walls,
factor Hom-rank monic/epic checks, all four factor subcategories, both
profiles, the dual witness, and minimality statement.

## Proposed ledger changes

- Record hereditary `A2` as the minimal certified strict
  `Qamb<Dfl=RR` witness.
- Record same-killed-simple plus/minus shell-correction equality as refuted;
  only the opposite-category duality identity survives.
