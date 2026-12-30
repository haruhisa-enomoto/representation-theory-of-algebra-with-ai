Date: 2026-07-16T07:30:11+09:00
Agent: codex
Type: proof
Campaign: representation-directed-op-algebraically-closed
Strand: realizable-first-contact
Related strands: Tits-roots, low-size-sieve

# Fifteen actual modules in the asymmetric one-composite star

## Purpose

Section 3 of
`2026-07-16-072705-codex-thirteen-indecomposable-representation-directed-op-theorem.md`
lists the fifteen Tits `1`-roots of the one-in/three-out star with one surviving
composite. The `n=13` exclusion needs only a lower bound of fifteen actual
indecomposable modules, which has the following direct proof and does not rely
on completeness of a bounded root enumeration.

## Direct module count

Write the quiver and relations as

```text
a -> c -> d,e,f,        ace=acf=0,
```

so `acd` survives. The simple, arrow, and same-handed-wedge construction gives

```text
5 + 4 + C(3,2) = 12
```

pairwise nonisomorphic indecomposables. There are three further modules:

1. the thin path module on `a->c->d`, of dimension `(1,1,1,0,0)`;
2. the thin full outgoing-star module on `c->d,e,f`, of dimension
   `(0,1,1,1,1)`; and
3. the highest-root indecomposable of the hereditary `D_4` subquiver
   `c->d,e,f`, of dimension `(0,2,1,1,1)`.

The last module is the standard `D_4` highest-root representation and remains
an `A`-module because its coordinate at `a` is zero. All three are
indecomposable. Their dimension vectors are mutually distinct and are not
among the twelve basic vectors. Thus the algebra has at least fifteen
indecomposables over every algebraically closed field.

If an asymmetric star has two or three surviving composites, quotienting by
the additional composites gives the one-composite star. Its module category
embeds fully into the original module category, so the same lower bound
applies. Therefore no one-in/three-out star occurs at `n=13`.

The listed Tits roots and the GF(2)/GF(3) count of fifteen in the permanent
certificate remain independent checks, not the logical basis of this lower
bound.

## Proposed ledger changes

1. Cite this direct fifteen-module count when recording the `n<=13` theorem.
2. Treat the one-composite star's Tits-root enumeration as corroboration, not
   as the sole completeness argument.
