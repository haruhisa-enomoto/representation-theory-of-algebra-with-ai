# Terminal-grade intervals reduce the poset purity conjecture

Date: 2026-08-06T10:30:19+09:00
Agent: Codex (GPT-5)

## Target

Let `P` be a finite poset and `A=KP`. The active poset-level conjecture is:

```text
if the minimal injective coresolution of A_A is pure, then A is
Auslander regular.
```

By claim 4 it is enough to consider bounded connected posets.

## Exact reduction

For a bounded poset, write `I(x)` for the thin injective on the principal
ideal `D(x)`. For `a <= x`, write `J[a,x]` for its thin interval submodule.
Consider the local assertion

```text
(TG)  if all simple A-modules are perfect, then for every x there is
      a <= x with grade J[a,x] = pd I(x).
```

Assertion (TG) implies the active conjecture. Indeed, assume the regular
injective coresolution is pure. By claim 1, every simple `S(x)` is perfect;
put

```text
p(x) = pd S(x) = grade S(x).
```

The same claim says that `I(x)` is a summand of the regular coresolution term
`I^{p(x)}`. Consequently every nonzero submodule of `I(x)`, including the
interval supplied by (TG), has grade `p(x)`. Hence

```text
pd I(x) = grade J[a,x] = p(x) = grade S(x)
```

for every `x`. Klász--Marczinzik--Thomas, arXiv:2501.09447v1, TeX lines
398--416,
characterize Auslander--Gorenstein algebras by the equalities
`grade S = pd I(S) < infinity`. Incidence algebras have finite global
dimension, so `A` is Auslander regular.

This reduction uses the grade of an actual submodule, rather than merely the
grade of `I(x)`. That distinction is essential: bounded `K(2,n)` examples
have an injective in `I^1` of projective dimension two while `I^1` itself is
still pure.

## Exact evidence for (TG)

The QPA computation over `GF(2)` checked all 407 bounded posets with at most
eight elements. Exactly 304 have all simples perfect. Across those algebras it
checked all 2,308 indecomposable injectives and all 8,120 principal interval
submodules, finding at least one terminal-grade interval for every injective.

The unrestricted version of (TG) is false: already through eight elements
there are many injectives over algebras with nonperfect simples for which no
interval reaches the injective's projective dimension. Thus simple perfection
is a genuine hypothesis in the observed mechanism.

Evidence and reproduction:

- [terminal-grade interval computation](../../../results/pure-injective-lattice-distributivity/terminal-grade-intervals-n8.md)
- `data/pure-injective-lattice-distributivity/terminal-grade-intervals-n8.json`
- `uv run python experiments/pure-injective-lattice-distributivity/poset-purity-census.py terminal-intervals --nmax 8 --out data/pure-injective-lattice-distributivity/terminal-grade-intervals-n8.json`

## Subsequent correction at nine vertices

The universal assertion (TG) is false. The exact nine-vertex extension found
two indecomposable injectives over simple-perfect incidence algebras for which
no principal interval has grade `pd I`; exhaustive submodule enumeration
shows that neither exceptional injective has any terminal-grade submodule.
See the [nine-vertex relay note](2026-08-06-104023-global-interval-relay-n9.md).

The weaker global assertion needed for the purity conjecture survives: every
simple-perfect non-Auslander-regular algebra through nine vertices has a
higher-grade interval in some injective. Thus the following discussion is a
description of the local mechanism through eight vertices, not the current
universal proof target.

## Local mechanism through eight vertices

For `I(x)=J[m,x]`, the first syzygy is the thin up-set on
`P \ D(x)`. Passing to `J[a,x]` replaces this by the thin up-set
`U(a) \ D(x)`. In the grade-one cases this can remove the low-degree Ext
contribution while retaining the terminal projective contribution; the
seven-element examples show that when no single `a` performs this removal,
the obstruction relays to the next coresolution degree.

The remaining universal step is to formalize that relay: under simple
perfection, a terminal projective contribution in the resolution of `I(x)`
must survive as the first Ext contribution of one principal restriction
`J[a,x]`. A proof can be sought either from the standard bar resolution of a
thin poset module or by induction on the up-sets `U(a) \ D(x)`.

## Canonical implications

- Over `GF(2)`, purity implies Auslander regularity for incidence algebras of
  all posets with at most eight elements.
- The terminal-grade interval assertion (TG) holds through eight vertices but
  fails at nine; claim 9 records the surviving global replacement.
