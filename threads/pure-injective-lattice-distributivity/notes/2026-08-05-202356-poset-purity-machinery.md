# Purity machinery for poset incidence algebras

Date: 2026-08-05T20:23:56+09:00
Agent: Claude (Fable 5)

## Setup

`P` is a finite poset, `K` any field, `A = KP` the incidence algebra with
finitely generated right modules. For `y in P` write `D(y) = {z : z <= y}`
and `U(y) = {z : z >= y}`. The projective `P(b) = e_b A` is the thin module
on `U(b)`; the injective `I(y) = D(Ae_y)` is the thin module on `D(y)`.
Submodules of a thin module are spanned by up-closed subsets of its
support. This note develops the degree-zero and degree-one purity theory
of `KP`, generalizing the lattice results. Everything is field-independent.

## Lemma 1 (Hom between injectives and projectives)

For `y, b in P`:

```text
Hom_A(I(y), P(b)) != 0
   <=>  the connected component containing y is bounded
        with maximum y and minimum b,
```

and in that case `I(y) = P(b)` is the thin module on that component and
the Hom space is one-dimensional.

Proof. Let `phi: I(y) -> P(b)` be nonzero and let
`T = { z : phi_z != 0 }`, a nonempty subset of `D(y) ∩ U(b)`. For a cover
`z <| w` with `z in T`: if `w` were outside `D(y)`, the square at `z <| w`
forces `(identity of P(b) on [b,·)) ∘ phi_z = 0` (note `w >= z >= b`), so
`phi_z = 0`, a contradiction; hence `w in D(y)`, and then both arrow maps
in the square are identities, so `phi_w = phi_z != 0` and `w in T`. Dually,
for a cocover `w <| z` with `z in T`: if `w` were outside `U(b)`, the
square gives `phi_z ∘ (identity of I(y)) = 0` (note `w <= z <= y`), a
contradiction; hence `w in U(b)` and `w in T`. So `T` is closed under
covers and cocovers and therefore contains the whole connected component
`C` of any of its points, giving `C ⊆ D(y) ∩ U(b)`. Since `y` and `b` are
comparable to points of `T`, both lie in `C`; every element of `C` is
`<= y` and `>= b`, so `C` is bounded with maximum `y` and minimum `b`, and
`D(y) = C = U(b)`. Conversely in that case `I(y)` and `P(b)` are the same
thin module on `C` and the identity is a nonzero map. ∎

Corollary. For `y` maximal in `P`: `Hom_A(I(y), A) != 0` iff the component
of `y` is bounded (with maximum `y`), iff `I(y)` is projective.

## Theorem 2 (degree zero for posets)

`I^0` is pure of grade `0` if and only if every connected component of `P`
is bounded (has a unique minimal and a unique maximal element). In that
case `I^0` is projective.

Proof. The socle of `P(b)` is the sum of the `S(y)` over the maximal
elements `y >= b` (these are exactly the maximal elements of `U(b)`), so

```text
I^0 = E(A) = direct-sum_b direct-sum_{y in Max(P), y >= b} I(y).
```

If every component is bounded, each occurring `I(y)` has `y` the maximum
of its bounded component, so `I(y)` is projective by Lemma 1, `I^0` is
projective, embeds in a power of `A`, and every nonzero submodule has a
nonzero projection to `A`, hence grade `0`.

If some component `C` is unbounded, pick a maximal element `y in C`
(taking `b = y` shows `I(y)` is a summand of `I^0`). By Lemma 1,
`Hom_A(I(y), A) = 0`, so the nonzero submodule `I(y)` of `I^0` has grade
at least one, and `I^0` is not pure of grade `0`. ∎

Remark (reduction to bounded posets). `KP` is the product of the incidence
algebras of the components, and modules, coresolutions, grades, and purity
all decompose accordingly. So `KP` has a pure minimal injective
coresolution iff each component algebra does, and by Theorem 2 the
classification problem of arXiv:2511.03385v2 (TeX lines 464--466) reduces
to bounded posets.

## The first coresolution term of a bounded poset

Let `P` be bounded with minimum `m` and maximum `M`. Then
`P(m) = I(M)` is projective-injective, `E(P(b)) = P(m)` for every `b`, and
the first cosyzygy of `P(b)` is the thin module on the order ideal
`D_b = { y : b is not <= y }` (zero for `b = m`). Hence

```text
I^1 = direct-sum_{b in P} direct-sum_{x in Max D_b} I(x),
```

so the indecomposable summands of `I^1` are exactly the `I(x)` where `x`
is maximal subject to `b` not being below `x`, for some `b`. If `x` has a
unique cover `w`, then `b = w` works, so every such `I(x)` occurs. (In a
lattice, conversely, every occurring `x` has a unique cover: two covers
`w_1 != w_2` of `x` satisfy `w_1 ∧ w_2 = x`, forcing `b <= x`. In a
non-lattice poset an `x` with several covers can occur.)

## Lemma 3 (exit-graph criterion for interval grades)

Let `P` be any finite poset, `a <= x` in `P`, and let `J[a,x]` be the thin
module on `[a,x]` (a submodule of `I(x)`). Set

```text
C = Min { y in P : a <= y and y is not <= x },      C_z = { c in C : z <= c },
```

and let `G` be the graph on `C` joining `c, d` when they have a common
upper bound in `P`. Then:

- `Hom_A(J[a,x], A) = 0` iff `C` is nonempty;
- `Ext_A^1(J[a,x], A) = 0` iff (1) `G` is connected, and (2) for every
  `z in P` with `z` not `<= a` and `C_z` nonempty, every connected
  component of the induced subgraph `G|C_z` contains a vertex having a
  common upper bound with some element of `C \ C_z`.

In particular `grade J[a,x] >= 2` iff `C != 0`, (1), and (2) hold.
Condition (2) forces every common lower bound of `C` to lie below `a`
(otherwise `C_z = C` for some `z` not below `a` and no exit exists).

Proof. `J[a,x]` is the quotient of `P(a)` by the submodule spanned by
`{ y : y >= a, y not <= x }`, which is generated by the paths from `a` to
`C`; this gives the exact sequence

```text
direct-sum_{c in C} P(c) --f--> P(a) -> J[a,x] -> 0.
```

At a vertex `u`, `f` is the sum map `direct-sum_{c <= u} K -> K`, so
`(ker f)_u` is the zero-sum hyperplane in coordinates `{c in C : c <= u}`.

Apply `Hom_A(-, P(z))`. The space `Hom(direct-sum_c P(c), P(z))` has basis
indexed by `C_z`; a vector `v = (v_c)` acts at each vertex `u >= z` by
`p_u^c |-> v_c p_u^z` for `c in C_z` and by `0` for `c` outside `C_z`.

Degree zero: the map `Hom(P(a),P(z)) -> direct-sum Hom(P(c),P(z))` is the
diagonal on `C_z`; for `z <= a` it is injective iff `C != 0` (then
`C_z = C`), giving the Hom statement.

Degree one: `Ext^1(J, P(z))` is the space of `v` vanishing on `ker f`,
modulo the diagonal image (present only for `z <= a`). The vector `v`
kills `(ker f)_u` iff the functional `w |-> sum_{c in C_z, c <= u} v_c w_c`
vanishes on the zero-sum hyperplane of `K^{ {c : c <= u} }`, iff the
extended vector `(v_c [c in C_z])_{c <= u}` is constant. Running over all
`u`: for `c, d in C_z` with a common upper bound `u` (automatically
`u >= z` since `u >= c >= z`) this forces `v_c = v_d`; for `c in C_z` and
`d in C \ C_z` with a common upper bound it forces `v_c = 0`; there are no
other constraints. So the kernel consists of vectors constant on the
components of `G|C_z` and zero on components adjacent to `C \ C_z`.

For `z <= a`: `C_z = C`, no vertex is killed, and the diagonal must be
quotiented out; `Ext^1(J,P(z)) = 0` iff `G` is connected (or `C` empty).
For `z` not `<= a`: the image is zero and `Ext^1(J,P(z)) = 0` iff every
component of `G|C_z` is killed, which is (2). Summing over `z` (as
`A = direct-sum_z P(z)`) gives the statement. ∎

Consistency check. In a lattice, `G` is complete (`c ∨ d` is a common
upper bound), giving (1); and if every common lower bound of `C` lies
below `a` (the `meet C = a` hypothesis of the Claim 2 lemma), then for
`z` not `<= a` some `d in C` has `z` not `<= d`, and `c ∨ d` kills every
`c in C_z`, giving (2). So Lemma 3 restricts to the lattice
interval-grade lemma of the
[Claim 2 note](2026-08-05-161327-maximal-outside-filter-proof.md).

Scope remark (relative antichain modules). The proof of Lemma 3 uses only
the presentation of `J[a,x]` as `P(a)` modulo the up-set generated by the
antichain `C`, never that the quotient support is an interval. Lemma 3
therefore holds verbatim for every module `Q = P(a)/N_C` with `C` an
antichain in `U(a) \ {a}` and `N_C` the submodule generated by the paths
from `a` to `C`, with `C` in place of `C(a,x)`. For `a = m` these are
exactly the antichain modules of Iyama--Marczinzik; for general `a` they
are their relative versions.

## Lemma 3' (bounded form)

If `P` is bounded, the maximum `M` is a common upper bound of every pair,
so the graph `G` is complete and every vertex of `C_z` has a common upper
bound with every element of `C \ C_z`. Conditions (1) and (2) of Lemma 3
therefore collapse, and for `a <= x` in a bounded poset:

```text
grade J[a,x] >= 2  <=>  C(a,x) != 0 and every common lower bound
                        of C(a,x) lies below a.
```

This is verbatim the `meet C = a` hypothesis of the lattice interval-grade
lemma, now for arbitrary bounded posets. Specializing to `a = m`, where
`I(x) = J[m,x]`:

```text
grade I(x) >= 2  <=>  x != M and the only common lower bound
                      of Min(P \ D(x)) is m.
```

The full graph-theoretic form of Lemma 3 is only needed for unbounded
posets, where purity anyway fails at `I^0` by Theorem 2.

## Theorem 3'' (higher Ext vanishing below `a`)

Let `P` be a bounded finite poset, `a <= x`, and `z <= a`. Then

```text
Ext_A^i(J[a,x], P(z)) = 0 for all i >= 1.
```

Hence all Ext groups `Ext^i(J[a,x], A)` in degrees `i >= 1` are carried by
the projectives `P(z)` with `z` not below `a`.

Proof. Let `W` be the up-set generated by `C = C(a,x)`; from the standard
exact sequence it suffices to show `Ext^q(thin(W'), P(z)) = 0` for `q >= 1`
and `Hom(thin(W'), P(z)) = K` for every nonempty up-set `W'` of `P`
(applied to `W' = W`; the Hom statements then give `Ext^1(J,P(z)) = 0` as
the diagonal `K -> K` is onto). Induct on `|W'|`. If `W'` is a principal
filter `U(u)`, then `thin(W') = P(u)` is projective and `z <= a <= u`
gives `Hom = K`. In general let `C'` be the set of minimal elements of
`W'` and consider the Čech complex of the cover of `W'` by the filters
`U(c)`, `c in C'`:

```text
0 <- thin(W') <- ⊕_{|S|=1} thin(V_S) <- ⊕_{|S|=2} thin(V_S) <- ...,
V_S = intersection of the U(c) for c in S = thin module on ub(S).
```

At each vertex `u in W'` this is the augmented simplicial chain complex of
the full simplex on `{c in C' : c <= u}`, which is nonempty, so the
complex is exact: it resolves `thin(W')` by the modules `thin(V_S)`. In a
bounded poset every `V_S = ub(S)` contains `M`, is nonempty, and each
`V_S` is an up-set of strictly smaller cardinality than `W'` when
`|C'| >= 2`. By induction the hyper-Ext spectral sequence
`E_1^{p,q} = ⊕_{|S|=p+1} Ext^q(thin(V_S), P(z))` has `E_1^{p,q} = 0` for
`q >= 1`, and its `q = 0` row is the unreduced cochain complex of the full
simplex on `C'` with coefficients `K`, whose cohomology is `K` in degree
`0` and zero elsewhere. The spectral sequence collapses and gives
`Hom(thin(W'), P(z)) = K` and `Ext^q(thin(W'), P(z)) = 0` for `q >= 1`. ∎

The statement was additionally verified computationally against QPA on all
571 triples `(a <= x, z <= a)` over all bounded posets with at most six
elements, over `GF(2)`.

## Theorem 4 (degree-one obstruction for bounded posets)

Let `P` be a bounded finite poset. Suppose there exist `b in P`, an
element `x` maximal in `D_b = { y : b not <= y }`, and `a <= x` such that
`C(a,x)` satisfies the three conditions of Lemma 3. Then `I^1` has the
nonzero submodule `J[a,x]` of grade at least two, so `KP` does not have a
pure minimal injective coresolution, over any field.

Proof. `I(x)` is a direct summand of `I^1` by the structure formula above,
`J[a,x]` is a nonzero submodule of `I(x)`, and Lemma 3 gives
`grade J[a,x] >= 2 != 1`. ∎

## Theorem 5 (Auslander regularity makes the first term pure)

Let `P` be a bounded finite poset such that `A = KP` is Auslander regular.
Then `I^1` is pure of grade `1`.

Proof. Every indecomposable summand of `I^1` is an `I(x)` with
`x != M` by the structure formula above. The Auslander condition gives
`pd I(x) <= 1`, so `grade I(x) <= 1`; and `grade I(x) = 0` would make
`I(x)` projective, which by Lemma 1 forces `x = M`. So every summand is
perfect of grade one, `Ext_A^v(I^1, A) = 0` for `v != 1`, and Björk's
criterion (arXiv:2511.03385v2, TeX lines 391--396, applicable since `A`
is Auslander regular) shows `I^1` is pure of grade `1`. ∎

Together with `I^0` purity (Theorem 2), an Auslander regular bounded poset
algebra can first fail purity only at `I^2`. For lattices, where Auslander
regularity is distributivity, Theorem 5 recovers the distributive half of
the lattice `I^1`-theorem.

## Lemma 6 (cosyzygy detection)

Let `P` be a bounded finite poset and `N` a module with `N e_M = 0`
(for example any submodule of `I^i` for `i >= 1`). Then for every `b`:

```text
Hom_A(N, P(b)) = 0   and   Ext_A^1(N, P(b)) ≅ Hom_A(N, P(m)/P(b)).
```

Proof. Nonzero submodules of `P(b)` contain its socle `S(M)`, so a
nonzero map `N -> P(b)` would force `N e_M != 0`; hence
`Hom(N, P(b)) = 0`, and likewise `Hom(N, P(m)) = D(N e_M) = 0`. Apply
`Hom(N, -)` to `0 -> P(b) -> P(m) -> P(m)/P(b) -> 0` and use that `P(m)`
is injective. ∎

Consequences. Every nonzero submodule of `I^1` automatically has grade at
least one, and

```text
grade N >= 2  <=>  Hom_A(N, P(m)/P(b)) = 0 for every b in P.
```

Since `I^1` is the injective envelope of `⊕_b P(m)/P(b)`, purity of `I^1`
is exactly the statement that every nonzero submodule of this envelope
still admits a nonzero map to one of the cosyzygies `P(m)/P(b)`.

## Lemma 7 (simple submodules of the first term are innocent)

Let `P` be bounded. Every simple submodule of `I^1` has grade exactly
one, and more generally every nonzero semisimple submodule of `I^1` does.
Consequently a submodule of `I^1` of grade at least two is never
semisimple; in the interval certificates of Theorem 4 this is why `a < x`
is forced.

Proof. A simple inside `I^1` lies in
`soc I^1 = ⊕_b ⊕_{x in Max D_b} S(x)`, so it is an `S(x)` with
`x in Max D_b` for some `b`; then `S(x)` embeds into `soc U_b`, giving a
nonzero map to the cosyzygy `U_b = P(m)/P(b)`, so `Ext^1(S(x), P(b)) != 0`
by Lemma 6 and the grade is at most one; it is at least one since
`S(x) e_M = 0`. A nonzero semisimple `N` splits off such a copy, and
projection followed by the embedding is a nonzero map `N -> U_b`. ∎

## Canonical implications

- The classification problem for pure poset incidence algebras reduces to
  bounded posets (Theorem 2).
- Lemma 3 and Theorem 4 give a purely combinatorial impurity certificate
  for bounded posets, replacing the lattice diamond/pentagon argument.
- Open next steps: decide whether these degree-one certificates (plus
  degree-zero) detect all impure bounded posets, and whether pure implies
  Auslander regular for poset incidence algebras; both are census targets.
