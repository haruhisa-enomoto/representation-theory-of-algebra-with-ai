Date: 2026-08-06T00:20:37+09:00
Agent: codex
Type: proof

# Upper-link formula for incidence-projective injective coresolutions

## Statement

Let `P` be a finite bounded poset, with minimum `0` and maximum `1`, let
`A=KP`, and use finitely generated right `A`-modules.  For `x in P` put

```text
D_x = P minus {z : x <= z}.
```

For `y in D_x`, let

```text
L_(x,y) = Delta({z in D_x : y < z})
```

be the order complex of the strict upper set of `y` inside `D_x`.  Use the
convention that the empty complex has one-dimensional reduced cohomology in
degree `-1`.

If

```text
0 -> P(x) -> I^0(x) -> I^1(x) -> ...
```

is the minimal injective coresolution, then `I^0(x)=I(1)` and, for `i>=1`,

```text
[I(y):I^i(x)] = dim_K H_tilde^(i-2)(L_(x,y);K)       if y in D_x,
[I(y):I^i(x)] = 0                                    otherwise.
```

In particular, `P(0)=I(1)`.  If `x!=0`, then

```text
id P(x) = 2 + max{j : H_tilde^j(L_(x,y);K) != 0 for some y in D_x},
```

and the labels in the terminal injective term are exactly the `y in D_x`
whose reduced cohomology is nonzero in degree `id P(x)-2`.

For a linear-extension ordering and Coxeter matrix
`C=-transpose(omega) omega^(-1)`, the same calculation gives

```text
C_(x,y) = -1                              if y=1,
C_(x,y) = 0                               if x<=y<1,
C_(x,y) = -chi_tilde(L_(x,y))             if y in D_x.
```

All statements hold over an arbitrary field; the terminal support can depend
on its characteristic through the reduced cohomology.

## Proof

Fix `y`.  The standard simplicial projective resolution of the incidence
simple `S(y)` has degree-`q` term

```text
B_q(y) = direct sum P(y_q),
```

where the sum ranges over strict chains
`y=y_0<y_1<...<y_q`; its differential is the alternating face map.  For right
modules,

```text
Hom_A(P(z),P(x)) = K if x<=z, and 0 otherwise.
```

Suppose first that `y in D_x`.  In positive degree, applying
`Hom_A(-,P(x))` therefore leaves precisely those chains above `y` whose last
vertex, equivalently at least one vertex, lies outside `D_x`.  Thus the
positive-degree cochain complex is the relative simplicial cochain complex

```text
C^(q-1)(Delta(P_(>y)), L_(x,y);K),       q>=1.
```

The degree-zero Hom group vanishes because `x` is not below `y`.  The complex
`Delta(P_(>y))` is a cone with apex `1`.  Relative cohomology and the long
exact sequence of the pair consequently give, including the empty-complex
case,

```text
Ext_A^i(S(y),P(x)) = H_tilde^(i-2)(L_(x,y);K),       i>=1.
```

If `x<=y<1`, the Hom complex is instead the augmented cochain complex of the
cone `Delta(P_(>y))`, so it is exact.  For `y=1` it consists of one copy of
`K` in degree zero.  Hence

```text
Ext_A^i(S(y),P(x)) = K       if (i,y)=(0,1),
                         0   in the remaining cases outside y in D_x.
```

In a minimal injective coresolution, applying `Hom_A(S(y),-)` kills every
differential: the kernel of each differential is essential in its injective
term and therefore contains its socle.  Since the incidence simples have
endomorphism ring `K`, the dimension of `Ext_A^i(S(y),P(x))` is exactly the
multiplicity of `I(y)` in `I^i(x)`.  This proves the Bass-multiplicity formula.
It also gives `I^0(x)=I(1)`.  If `x!=0`, a maximal element of the nonempty
down-set `D_x` has empty strict upper link, so some positive-degree term is
nonzero and the asserted terminal-degree description follows.  For `x=0`,
`D_x` is empty and `P(0)=I(1)`.

Finally, arXiv:2604.02146v1, TeX lines 1215--1221 and 1285--1295 identify

```text
C_(x,y) = - sum_i (-1)^i dim_K Ext_A^i(S(y),P(x)).
```

For `y in D_x`, substituting the displayed Ext formula turns this alternating
sum into `-chi_tilde(L_(x,y))`; the two remaining cases were computed above.

## Computational cross-check

Before promotion, the formula was compared term by term with QPA minimal
injective coresolutions on ten independently generated seven-point bounded
posets satisfying the Coxeter condition.  Every injective multiplicity and
degree agreed.  This check is diagnostic support for the convention audit;
the proof above is the evidence for the arbitrary-field statement.

## Consequence for the converse

For `x!=0`, the leftmost nonzero entry in Coxeter row `x` is the earliest
label `y in D_x` for which `chi_tilde(L_(x,y))` is nonzero.  The terminal
injective labels of `P(x)` are those whose upper links carry cohomology in the
largest degree occurring anywhere in that row.  The missing converse is thus
the following purely topological cancellation problem: show that if the
earliest nonzero reduced-Euler labels form a permutation, then the
top-degree-cohomology labels cover all vertices.

## Canonical implications

- Add the upper-link Bass and Coxeter formulas to the claim catalog.
- Use upper-link cohomology as the exact interface for the active
  Coxeter-to-terminal-coverage bridge.
