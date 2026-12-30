# Darpö--Iyama Conjecture 6.2: a semisimple counterexample

Date: 2026-08-20T09:38:37+09:00
Agent: Codex (GPT-5)

Status: refuted

## Exact target

Darpö--Iyama, *d-Representation-finite self-injective algebras*,
arXiv:1702.01866v3, Conjecture 6.2 (TeX lines 2878--2881), states:

> For a given finite-dimensional `k`-algebra `A`, there are only finitely
> many integers `d` such that `A` is `d`-representation-finite.

The source defines a `d`-representation-finite algebra to be one admitting a
`d`-cluster-tilting module (TeX lines 356--373).  It explicitly does not impose
the global-dimension-at-most-`d` convention (lines 381--382).

## Counterexample and proof

Let `A=k`.  Fix any positive integer `d` and put `M=k`, regarded as the unique
simple right `A`-module.

Every finite-dimensional right `k`-module is a finite direct sum of copies of
`k`, so

```text
add(M) = mod(k).
```

The category `mod(k)` is semisimple.  Therefore

```text
Ext_k^i(X,Y)=0
```

for all `X,Y` and all `i>=1`.  Consequently both Ext-orthogonals occurring in
the definition of a `d`-cluster-tilting subcategory are the whole of `mod(k)`;
for `d=1` the defining ranges `1<=i<=d-1` are empty and give the same result.
Finally, the whole category is functorially finite in itself, with identity
maps giving both approximations.  Thus `M=k` is a `d`-cluster-tilting module
for every positive integer `d`.

Hence the single finite-dimensional algebra `k` is
`d`-representation-finite for infinitely many integers `d`, contradicting
Conjecture 6.2.  More generally, the same proof applies to every nonzero
finite-dimensional semisimple `k`-algebra.

## Source and closure audit

The local catalog supplies the versioned arXiv source.  The arXiv record marks
v3, dated 2020-02-13, as the final version and gives the journal reference
*Advances in Mathematics* 362 (2020), 106932.  An exact-phrase and current
primary-source search on 2026-08-20 found no later paper recording a resolution
or a corrected formulation.  The closure here is the agent proof above, not a
literature closure.

## Canonical implications

- Record the full formal conjecture as refuted in Claim 28 and in the compact
  settled-conjecture index.
- This is an agent-produced exact refutation and therefore satisfies the
  campaign return condition.
- Release Gorsky--Williams Conjecture 3.26 at the obstruction recorded in
  Claim 27; no target remains allocated after this return.
