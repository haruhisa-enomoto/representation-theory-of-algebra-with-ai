# The second diamond return has one crossed obstruction

Date: 2026-08-26T02:35:31+09:00
Agent: codex
Status: proved/agent

## Result

Continue in the no-target-loop orientation of claim 50.  Thus

```text
μ=ab=gd,             p=λb,             q=bλ,
```

where `λ:x→y` is an arrow, `p,q` are the first corner parameters at `x,y`,
and `b,d` allow transit while `b` is bitransit.  Then exactly one of the
following factorization alternatives must occur:

```text
q=κa             for some κ:y→t,                    (151.1)
```

or

```text
dλ=ma            for some m:z→t.                    (151.2)
```

The first is the desired second return.  The second is the sole crossed-return
obstruction.  In particular there are no further factorization branches.

This result replaces the first case split in BGRS Lemma 7.3(c) by one
five-entry factor table and an integral affine `D̃₅` certificate.  Products
are written left-to-right.

## 1. The cross path `dλ` is full

We first prove that `dλ` is the full generator of `M(z,y)`.  It is nonzero,
because

```text
gdλb=μp≠0.                                         (151.3)
```

Suppose it is a proper endpoint-radical descendant of a full generator `e`.
There are two orientations.

If

```text
dλ=rⁱe,             i≥1,
```

then `eb≠0`.  This composite is a proper descendant of the full generator
`d` of `M(z,x)`: it cannot have the same ray as the arrow `d`, since that
would factor `d` through the two nonidentity morphisms `e,b`.  Transit of
`d` moves all surviving source-radical factors to positive powers of `p`.
Consequently `(dλ)b=rⁱeb` belongs to `d p²M(x,x)`, contradicting
`(dλ)b=dp`.

If

```text
dλ=eqⁱ,             i≥1,
```

bitransit transport through `b` gives `qⁱb=bpⁱ`, up to a unit.  Again `eb`
is a proper descendant of `d`, so `eqⁱb` belongs to `dp²M(x,x)`, contrary
to `(151.3)`.  Thus `dλ` is full.

## 2. The five-entry affine table

Pass to the quotient by `μp` and take the six occurrence vertices

```text
             t --a→ yᶜ --b→ xᵒ
                    ↑
                    λ
                    |
             yᵇ--b→xᶜ←d--zᵇ.                       (151.4)
```

The two central vertices are `xᶜ,yᶜ`; the four leaves are the two outer
occurrences in the top row and `yᵇ,zᵇ`.  The underlying graph is affine
`D̃₅`.

The complete source/sink factorization table has five entries:

```text
a through λ,        b through d,        d through b,
bλ through a,       dλ through a.                        (151.5)
```

The first three are impossible because `a,b,d` are distinct quiver arrows.
The last two are precisely the negations of `(151.1)` and `(151.2)`.  The
fullness of `dλ` from Section 1 and the already known corner-generator
property of `bλ=q` make the selected coefficient sub-bifunctor
factor-closed.  Therefore, if neither `(151.1)` nor `(151.2)` held,
`(151.4)` would be a cleaving affine occurrence.  That contradicts
representation-finiteness and proves the dichotomy.

## 3. Exact certificate

The exact checker is

```text
experiments/normalization-form-theory/
  simple_side_second_return_dichotomy.py
```

and uses the shared integral verifier in

```text
lib/normalization_form/exact_cleaving.py.
```

Running

```text
uv run python \
  experiments/normalization-form-theory/simple_side_second_return_dichotomy.py
```

reports

```text
QPA {'field': 'GF(5)', 'dimension': 17}
second-return-affine-D5 {
  'target_dimension': 17,
  'source_hom_dimension': 17,
  'naturality_equations': 76,
  'affine_vertices': 6,
  'cleaving_factorization_checks': 5,
  'length_four_zero_words': 5}
```

The normal-form, affine-Cartan, factor-table, and Hom-retraction calculations
are integral.  The `GF(5)` QPA calculation is only the independent
presentation-dimension cross-check; the session preflight used the
source-faithful Rust port at commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.

## Canonical implications

- Forcing the second return is now exactly the exclusion of the crossed
  factorization `dλ=ma`.
- Once the crossed branch is excluded, `q=κa` supplies the second reverse
  morphism.  Its irreducibility and the remaining quiver/relations still
  have to be proved.
