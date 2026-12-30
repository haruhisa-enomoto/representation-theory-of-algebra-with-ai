# Top-support matching and the first exact strata

Date: 2026-08-05T17:26:06+09:00
Agent: Codex (GPT-5)

## Result

The general Gottesman--Klász--Kleinau--Marczinzik question has been reduced
to two sharper bridges.

First, purity stratifies the composition factors of every regular
coresolution term by the projective dimensions of the simples. Second, the
argument of arXiv:2608.03856 proves Auslander regularity under a strictly
weaker hypothesis than a well-defined grade bijection: it is enough for the
simple tops of the grade images to admit a system of distinct
representatives.

Exact `GF(2)` searches found no counterexample in either the complete
four-vertex simple-acyclic relation stratum or the 70 non-Auslander terminal
survivors from the earlier 356,751-presentation acyclic census. Every one of
the 70 latter cases already has a wrong-grade submodule inside a single
indecomposable injective summand of `I^1`; a mixed submodule is not needed in
this boundary.

## 1. Purity stratifies composition factors

Assume that the minimal injective coresolution of the regular right module is
pure. For a simple right module `S`, put

```text
p(S) = pd S = grade S.
```

The equality and the fact that `I(S)` occurs precisely in `I^{p(S)}` are
[`pure-injective-lattice-distributivity:1`](../../pure-injective-lattice-distributivity/CLAIMS.md).

### Lemma

If `M` is a pure finite-length module of grade `g` and every simple module is
perfect, then every composition factor `T` of `M` satisfies

```text
p(T) >= g.
```

### Proof

Choose a composition series

```text
0=M_0 subset M_1 subset ... subset M_l=M
```

with `M_k/M_{k-1}=T_k`. Every nonzero `M_k` is a submodule of the pure module
`M`, so it has grade `g`. Suppose `p=p(T_k)<g`. In the long exact sequence for

```text
0 -> M_{k-1} -> M_k -> T_k -> 0,
```

the segment

```text
Ext^{p-1}(M_{k-1},A) -> Ext^p(T_k,A) -> Ext^p(M_k,A)
```

has zero outside terms, whereas the middle term is nonzero because `T_k` is
perfect. This is impossible.

Apply the lemma to `I(S)`, a submodule of the pure term `I^{p(S)}`. Using the
standard Cartan duality between injectives and projectives gives

```text
[I(S):T] != 0  =>  p(T) >= p(S),
[P(T):S] != 0  =>  p(S) <= p(T).
```

Thus the Cartan composition pattern is triangular with respect to the grade
layers. This is necessary but does not yet prevent the cancellation of
`Ext^{p(S)}(-,A)` along a nonsimple submodule.

## 2. A top-support matching criterion

For every simple `S`, write `g_S=grade S` and

```text
E_S = Ext_A^{g_S}(S,A).
```

When all simples are perfect, `E_S` is the sole cohomology module of
`RHom_A(S,A)`. Form a bipartite graph with one copy of the simple isomorphism
classes on each side and an edge

```text
S -- U
```

when the simple right module `U` is a quotient of `D E_S`, equivalently when
`U` occurs in `top(D E_S)`.

### Proposition

Let `A` be a finite-dimensional algebra of finite global dimension and assume
that every simple right module is perfect. If the above bipartite graph has a
perfect matching, then `A` is Auslander regular.

### Proof

Let the matching be the permutation `h`, so `h(S)` is a simple quotient of
`D E_S`. Fix a simple `R`, let `I=I(R)`, put `d=pd I`, and let `P(U)` be an
indecomposable summand of the terminal term `P_d(I)`. Choose the unique `S`
with `h(S)=U`.

The proof of the corner lemma in arXiv:2608.03856v1, TeX lines 385--416, only
uses that `U` is a simple quotient of `D E_S`; it does not use uniqueness of
the simple top. The terminal occurrence gives

```text
Ext_A^d(I,U) != 0.
```

The epimorphism `D E_S -> U` and top-degree Ext surjectivity give
`Ext_A^d(I,D E_S) != 0`. The endpoint-evaluation lemma then forces

```text
d=g_S  and  Hom_A(S,I(R)) != 0,
```

so `S` is isomorphic to `R`. Hence every indecomposable summand of the terminal
term of `I(R)` is `P(h(R))`, and

```text
P_d(I(R)) = P(h(R))^{m_R}
```

for some positive integer `m_R`.

The multiplicity argument at TeX lines 430--444 of the same paper also needs
only the chosen quotient `D E_R -> h(R)`. It gives

```text
m_R dim_K End_A(h(R)) <= dim_K End_A(R).
```

Multiplying these inequalities around every cycle of the permutation `h`
cancels the division-algebra dimensions and gives a product of positive
integers at most one. Therefore every `m_R=1`. The Auslander--Reiten map is
well defined and bijective. By the main theorem of arXiv:2608.03856v1, TeX
lines 365--376, `A` is Auslander--Gorenstein; finite global dimension upgrades
this to Auslander regularity.

This proposition is stronger than directly invoking the paper's grade-map
criterion: no `top(D E_S)` is assumed simple. Hall's condition for their
supports is enough.

## 3. Exact finite evidence

The QPA preflight passed with the source-faithful Python binding at port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`. All calculations use right modules
over `GF(2)`.

### Every admissible ideal on four simple acyclic vertices

The generator enumerated every connected simple forward quiver on four
vertices and every subspace of paths of length at least two which is stable
under primitive idempotents and left and right arrow multiplication. Every
connected simple acyclic quiver admits such a topological labeling, and every
admissible ideal is obtained this way. Presentations are not quotiented by
isomorphism, so the census may overcount algebra isomorphism classes.

There are 190 stable presentation strata:

| outcome | count |
|---|---:|
| a simple is not perfect | 143 |
| a whole coresolution term has the wrong grade | 43 |
| an indecomposable injective summand has the wrong grade | 2 |
| Auslander regular by the simple/injective criterion | 2 |
| non-Auslander purity candidate | 0 |

No case reached the submodule-enumeration cap of dimension 18.

### The prior acyclic terminal survivors

The earlier AR-map census retained 70 non-Auslander cases past its necessary
one-Gorenstein gate: 55 with a terminal term that was not indecomposable and
15 with a nonbijective terminal assignment. Reconstructing all 70 exact
presentations gives:

| purity obstruction inside `I^1` | count |
|---|---:|
| an indecomposable injective summand itself has grade other than one | 60 |
| a proper submodule of one indecomposable injective summand has grade two | 10 |
| needs a mixed submodule from two summands | 0 |

Thus every terminal-map near miss in this finite boundary is already excluded
by the stronger local statement that each indecomposable injective in the
correct regular layer must itself be pure.

Commands, exact scope, engine information, and data filenames are recorded in
the [computation manifest](../../../results/pure-coresolution-auslander-regularity/first-exact-strata.md).

## Remaining bridge

The campaign target now follows from either of the following universal
statements:

1. every finite-projective-dimension indecomposable injective which is pure of
   grade `g` is perfect; or
2. purity of the regular coresolution forces Hall's condition in the
   top-support graph of the modules `D Ext_A^{g_S}(S,A)`.

The first exact strata favor the local pure-injective statement: none of the
70 closest terminal failures requires a genuinely mixed submodule.

## Canonical implications

- The broad GKKM question is reduced to a Hall matching condition strictly
  weaker than a well-defined grade bijection.
- The composition factors of `I(S)` can only move weakly upward in simple
  projective dimension from `p(S)`.
- The exact four-vertex simple-acyclic `GF(2)` stratum and the 70 inherited
  non-Auslander terminal survivors contain no counterexample.
