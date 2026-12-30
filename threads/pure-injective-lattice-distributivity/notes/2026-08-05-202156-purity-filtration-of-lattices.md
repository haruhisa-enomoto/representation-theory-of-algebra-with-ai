# The purity filtration of a finite lattice

Date: 2026-08-05T20:21:56+09:00
Agent: Claude (Fable 5)

## Setup

`L` is a finite lattice with minimum `m` and maximum `M`, `K` any field,
`A = KL` the incidence algebra with finitely generated right modules, and

```text
0 -> A -> I^0 -> I^1 -> ... -> I^d -> 0
```

the minimal injective coresolution of the regular module. Following
Gottesman--Klász--Kleinau--Marczinzik (arXiv:2511.03385v2, TeX lines
340--346) we say `I^i` is *pure of grade `i`* if every nonzero submodule of
`I^i` has grade `i`; a zero term is pure vacuously. Write `f(x) = |cov(x)|`
for the number of covers of `x` in `L`.

Define the **purity depth**

```text
pdep(KL) = sup { k >= 0 : I^i is pure of grade i for all i <= k },
```

so `pdep = infinity` exactly when the whole coresolution is pure.

## Theorem 1 (degree zero)

`I^0` is pure of grade `0` for every finite lattice.

Proof. For every `b in L` the socle of `P(b)` is `S(M)`, so its injective
envelope is `I(M) = P(m)`. Hence `I^0 = P(m)^{|L|}`, a projective module,
and it embeds in `A^{|L|}`. A nonzero submodule `X` then has a nonzero
coordinate projection to `A`, so `Hom_A(X,A) != 0` and `grade X = 0`. ∎

## Theorem 2 (degree one detects distributivity)

`I^1` is pure of grade `1` if and only if `L` is distributive.

Proof. If `L` is not distributive, the Claim 2 proof
([maximal-outside-filter note](2026-08-05-161327-maximal-outside-filter-proof.md))
produces a nonzero submodule `J[a,x]` of `I^1` with grade at least two; it
uses no term other than `I^1`. So `I^1` is not pure.

Conversely let `L` be distributive. By Iyama--Marczinzik
(arXiv:2009.07170v2, TeX lines 606--618), `A` is diagonal Auslander regular,
`I^i` is a direct sum of the `I(x)` with `f(x) = i`, and
`pd I(x) = f(x)`. For a summand `I(x)` of `I^1` we have `f(x) = 1`, so
`x != M`, and every `c <= x` satisfies `c != M`, hence `f(c) >= 1`. The
grade formula for interval modules in distributive lattices
(arXiv:2511.03385v2, TeX lines 599--608) gives

```text
grade I(x) = min { f(c) : c in [m,x] } = 1 = pd I(x),
```

so every summand of `I^1` is perfect of grade one. Therefore
`Ext_A^v(I^1, A) = 0` for all `v != 1` (below the grade and above the
projective dimension), so the double-Ext groups
`Ext_{A^op}^v(Ext_A^v(I^1,A),A)` vanish for `v != 1`. Since `A` is
Auslander regular, Björk's criterion as recorded at arXiv:2511.03385v2,
TeX lines 391--396, shows `I^1` is pure, and its grade is one. ∎

Remark. `I^1 = 0` happens only for `|L| = 1`, which is distributive; the
statement is vacuously consistent.

## Theorem 3 (per-degree criterion, distributive case)

Let `L` be distributive and `i >= 0`. Then `I^i` is pure of grade `i` if
and only if every `x in L` with `f(x) = i` satisfies
`min { f(c) : c <= x } = i`, that is, every summand `I(x)` of `I^i` is
perfect.

Proof. By the cited Iyama--Marczinzik theorem the summands of `I^i` are
exactly the `I(x)` with `f(x) = i`, and `pd I(x) = i`. If `I^i` is pure,
each such `I(x)` is a nonzero submodule of `I^i`, so
`grade I(x) = i = pd I(x)` and `I(x)` is perfect; by the grade formula this
is the displayed minimum condition. Conversely if all summands are perfect
of grade `i`, then `Ext_A^v(I^i,A) = 0` for `v != i` and Björk's criterion
applies as in Theorem 2. ∎

## Theorem 4 (trichotomy)

For every finite lattice `L`,

```text
pdep(KL) is 0, 1, or infinity,
```

and the three values are attained exactly as follows:

- `pdep = 0` iff `L` is not distributive;
- `pdep = infinity` iff `L` is distributive with all indecomposable
  injectives perfect, equivalently `L` is the lattice of order ideals of an
  upward-linear poset (a forest of rooted trees), equivalently `f` is
  order-reversing on covers (`a` covered by `b` implies `f(a) >= f(b)`);
- `pdep = 1` in every other case, that is, for every distributive `L` not
  of the above form.

Proof. Theorems 1 and 2 give: nondistributive lattices have depth exactly
`0`, and distributive lattices have depth at least `1`. The
`pdep = infinity` classification is Gottesman--Klász--Kleinau--Marczinzik,
arXiv:2511.03385v2, TeX lines 720--737, combined with Theorem 3 applied in
all degrees.

It remains to show that a distributive `L` whose poset `P` of
join-irreducibles is not upward-linear has `pdep <= 1`, i.e. some failure
already in degree two. Identify `L` with the order ideals of `P`
(Birkhoff). Choose `y in P` with two distinct covers `u_1 != u_2`. Set

```text
b'' = { z in P : u_1 is not <= z and u_2 is not <= z },
c'' = { z in P : y is not <= z }.
```

Both are order ideals, `y in b''`, and `c''` is contained in `b''` because
`u_i <= z` implies `y <= z`. The minimal elements of `P \ b''` are exactly
`u_1` and `u_2`: each is outside `b''`, everything strictly below `u_i`
lies in `b''` (an element `z < u_1` has `u_1` not `<= z`, and `u_2 <= z`
would force the two incomparable covers to be comparable), and any minimal
element of the complement lies above `u_1` or `u_2`, hence equals it. By
the standard bijection between covers of an ideal and minimal elements of
its complement (arXiv:2009.07170v2, TeX line 593), `f(b'') = 2`. The unique
minimal element of `P \ c''` is `y`, so `f(c'') = 1`. Now `c'' <= b''` in
`L`, so by the grade formula

```text
grade I(b'') <= f(c'') = 1 < 2 = f(b'') = pd I(b'').
```

Thus `I(b'')` is a non-perfect summand of `I^2`, and Theorem 3 shows `I^2`
is not pure. ∎

## Corollary 5 (sharpness and a two-term purity test)

For a finite lattice `L`, the full coresolution is pure as soon as `I^1`
and `I^2` are pure of their grades. In particular the
Gottesman--Klász--Kleinau--Marczinzik purity classification is detected in
homological degrees at most two.

## Corollary 6 (unconditional classification)

For a finite lattice `L` the following are equivalent, with no Auslander
regularity hypothesis:

1. `KL` has a pure minimal injective coresolution;
2. `L` is distributive and every indecomposable injective right
   `KL`-module is perfect;
3. `L` is the lattice of order ideals of an upward-linear poset;
4. for every cover relation `a` covered by `b` in `L`, `f(a) >= f(b)`.

Moreover `KL` and `(KL)^op` both have pure minimal injective coresolutions
if and only if `L` is a divisor lattice (a product of chains).

Proof. Claim 2 makes distributivity, hence Auslander regularity, a
consequence of (1), after which the equivalences are
Gottesman--Klász--Kleinau--Marczinzik, arXiv:2511.03385v2, TeX lines
720--737 and 745--754. Alternatively (1) iff (2)--(4) follows from
Theorems 2, 3, 4 directly. ∎

## Remarks

- Theorem 2 subsumes the original conjecture: it needs purity of only one
  term, and upgrades the implication to an equivalence.
- The trichotomy is a gap phenomenon: no lattice has purity depth strictly
  between `1` and `infinity`. Depth `1` examples include every
  nondistributive-free lattice with a "narrowing" cover, such as the
  six-element lattice of arXiv:2511.03385v2, TeX lines 795--813.
- All Boolean lattices and, more generally, all divisor lattices are
  cover-monotone, hence have two-sided pure coresolutions; this recovers
  and sharpens the positive examples of the source.

## Canonical implications

- New claims: purity depth is well-defined with values in `{0,1,infinity}`
  for lattice incidence algebras; `I^1`-purity characterizes
  distributivity; the pure classification for lattices is unconditional.
- These become the lattice-side backbone of the developing paper package.
