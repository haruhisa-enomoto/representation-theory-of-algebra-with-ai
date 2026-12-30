Date: 2026-08-05T15:27:09+09:00
Agent: codex
Type: reduction and obstruction

# Purity reduction and boundary audit

## Literature boundary

Gottesman--Klász--Kleinau--Marczinzik, *Pure minimal injective resolutions and
perfect modules for lattices*, arXiv:2511.03385v2, conjecture at TeX lines
473--477, asks whether a finite lattice `L` must be distributive when `KL` has
a pure minimal injective coresolution. The authors report verification through
ten elements. Exact phrase, title, author, and citation searches on 2026-08-05
found the current v2 but no later proof or refutation.

The superficially related echelon-independence conjecture is not an eligible
alternative target: Klász--Kleinau--Marczinzik, arXiv:2604.02146v1, TeX lines
1319--1369, had already proved it in the stronger scope of every acyclic
Auslander-regular algebra.

## Consequence of purity

Let

```text
0 -> A -> I^0 -> I^1 -> ... -> I^d -> 0
```

be the minimal injective coresolution, with every `I^r` pure of grade `r`, and
let `S` be simple with `p = pd S`. Standard top-Ext nonvanishing gives
`Ext_A^p(S,A) != 0`. Minimality identifies this nonvanishing with an embedding
of `S` into `I^p`; equivalently, `I(S)` is a direct summand of `I^p`.

Both `S` and `I(S)` are nonzero submodules of the pure module `I^p`, so

```text
grade S = p = grade I(S).
```

If `I(S)` also occurred in `I^r`, its socle `S` would be a nonzero submodule
of the pure module `I^r`, forcing `grade S = r`. Hence `r=p`. Thus every
simple is perfect and each injective type is confined to one regular
coresolution degree.

This does not prove that `I(S)` is perfect: the unproved inequality is
`pd I(S) <= p`.

## Terminal-coverage reduction

Incidence algebras have finite global dimension. The dual form of
`bounded-poset-coxeter-converse:1` says that `A` is Auslander regular as soon
as every indecomposable injective occurs in the terminal term of the minimal
injective coresolution of some indecomposable projective. Once this coverage
is known, arXiv:2608.03856v1, TeX lines 523--581, implies that `L` is
distributive.

Purity supplies unique-degree occurrence but not yet terminal occurrence. The
precise remaining possibility is that all projective coresolutions containing
a fixed `I(S)` in degree `p` continue beyond degree `p`.

## Minimal nondistributive boundary

QPA over `GF(2)` gives the following exact diagnostics.

- For `M3`, every simple is perfect. The bottom simple has projective
  dimension and grade two; each atom simple has projective dimension and
  grade one; the top simple has both zero. Nevertheless, each atom's
  injective envelope has grade and projective dimension two, not one.
- For `N5`, again every simple is perfect. One vertex has a simple of
  projective dimension and grade one whose injective envelope has grade and
  projective dimension two.

Thus simple perfection is not the missing theorem. Purity must be used through
its control of injective envelopes or all submodules of a regular
coresolution term.

## Canonical implications

- Open a separate watch strand for the pure-injective lattice conjecture.
- Record the purity consequence as claim 1.
- Keep terminal-injective coverage, rather than injective perfection, as the
  first bridge to test.
