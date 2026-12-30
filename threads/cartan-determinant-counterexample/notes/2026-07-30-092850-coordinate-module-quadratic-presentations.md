# Coordinate modules have canonical quadratic minimal presentations

Date: 2026-07-30T09:28:50+09:00

Agent: codex, with an independent proof audit by an internal agent

Status: proved/agent

## Theorem

Let `A=kQ/I` be a finite-dimensional split-basic algebra over an arbitrary
field. Assume that `Q` is loopless and has vertices `0,1`, and use right
modules and left-to-right path multiplication. Choose arrow-space lifts

```text
V subset e0 J e1,       W subset e1 J e0,
```

fix a nonzero functional `ell in V^*`, and put `U=ker(ell)`. Let `M_ell` be
the coordinate module with one-dimensional vertex spaces, with `v in V`
acting by `ell(v)` and `W` acting by zero.

The projective cover

```text
epsilon:e0A -> M_ell
```

has kernel `K=Omega(M_ell)` satisfying

```text
K  = U A + e0 J^2,
KJ = U J + e0 J^3.                                      (1)
```

Consequently

```text
(K/KJ)e1 = U,
(K/KJ)e0 = E_A
          := e0 J^2 e0 / (U J e0 + e0 J^3 e0).          (2)
```

Choose a basis `u_1,...,u_r` of `U`, and choose
`g_1,...,g_s in e0J^2e0` whose classes form a basis of `E_A`. Then

```text
F:(e0A)^s direct_sum (e1A)^r -> e0A,

F((b_j),(c_i))
  = sum_j g_j b_j + sum_i u_i c_i                       (3)
```

is the minimal projective cover of `K`. In particular,

```text
ker(F)=Omega^2(M_ell).                                  (4)
```

There is no rank-one hypothesis on `U` or `E_A`.

## Proof

The module `M_ell` kills `J^2`. Using

```text
e0A = k e0 direct_sum V direct_sum e0J^2
```

as a vector-space decomposition, an element lies in `ker(epsilon)` precisely
when its scalar coefficient vanishes and its degree-one component lies in
`U`. This proves the first formula in (1). Multiplication by `J` gives the
second.

Because the quiver is loopless on two vertices, a path from `0` to `1` of
length at least two has length at least three. Hence

```text
e0J^2e1 subset e0J^3e1.
```

Modulo `KJ`, the vertex-`1` component of `K` is therefore exactly the
degree-one space `U`. At vertex `0` one has

```text
(UA)e0=UJ e0,
```

and the remaining quotient is exactly `E_A`. This proves (2).

The images in (3) lie in `K` and form a basis of `K/KJ`. Thus

```text
im(F)+KJ=K.
```

Nakayama's lemma gives `im(F)=K`. The induced map from the top of the source
to `K/KJ` is an isomorphism, so `F` is a projective cover. Its kernel is
therefore the second syzygy.

## Common filtered-family form

Let `(A_x)` be a flat family of finite-dimensional algebras with fixed
idempotents and arrow lifts, equipped with finite separated radical or
path-length filtrations, and suppose

```text
gr(A_x)=B
```

under common degree-one and degree-two coordinates. Keep `ell` and `U`
fixed. Modulo `J^3`, formula (2) reads

```text
E_A =
e0(J^2/J^3)e0 / U (J/J^2)e0.
```

Thus the common coordinates identify

```text
E_(A_x) isomorphic_to E_B
```

for every fiber. If homogeneous quadratic representatives `g_j` lift a
basis of `E_B`, their same literal path combinations lift a basis of every
`E_(A_x)`. Formula (3) is therefore a common fiberwise minimal presentation.

Give `M_ell` the quotient filtration induced by the cyclic cover. Then

```text
epsilon_x(e0J_x^p)=M_ell J_x^p,
```

so `epsilon_x` is strict and `gr(epsilon_x)=epsilon_B`. With the shifts

```text
(e0A_x<2>)^s direct_sum (e1A_x<1>)^r,
```

the symbol of `F_x` is the homogeneous presentation. In particular,
`gr K_x=K_B`. The inclusions

```text
im(gr F_x) subset gr(im F_x) subset gr K_x
```

have equal outer terms, and hence all three terms agree. Thus `F_x` is
strict and

```text
gr ker(F_x)=ker(F_B).
```

This supplies Claim 58's common-form minimal-presentation hypothesis from a
quadratic-top calculation. If the quadratic quotient has only a local
free basis, the same conclusion holds chart by chart.

This argument is special to the first syzygy of a coordinate module; it must
not be iterated formally for an arbitrary later syzygy. The saturation term
`e0J^2` in (1) is what makes higher-degree multiplication jumps disappear
inside `e0J^3` in `KJ`. A general syzygy need not have that term, so its top
can still jump in a filtered family.

## Why symbols alone do not prove minimality

The coordinate-top calculation is load-bearing. For a general filtered
module, a symbol-level minimal presentation can lift to a strict surjection
whose chosen generators cease to be minimal.

For example, take the loopless two-vertex quiver with

```text
u,a:0->1,       w,b:1->0,
```

put `h=ababa`, and quotient by all paths of length six together with

```text
uwa-h=0.
```

This is an admissible finite-dimensional filtered algebra: its ideal lies
between the sixth and second powers of the arrow ideal. Write `B=gr A`.
Then `B` has `uwa=0`, while the class of the length-five path `h` survives
(it contains no `uwa` and lies below the truncation length). For

```text
K=(u,h)A=(u)A
```

consider the filtered map from the shifted source

```text
(e1A<1>) direct_sum (e1A<5>) -> K.
```

Its associated graded target is

```text
gr K=(u,h)B,
```

and `h` does not lie in `uBJ_B`; hence the two symbols minimally generate
`gr K`. In the filtered algebra, however,

```text
h=uwa in uA,
```

so `h` is redundant, and `(-wa,1)` is a kernel vector outside the radical of
the displayed projective source. The lifted map is strict but nonminimal.

Under the preceding hypotheses that `gr K=K_B` and the chosen symbols
minimally generate `K_B`, the exact missing condition is top preservation,

```text
gr(K_x J_x)=(gr K_x)(gr J_x),
```

or equivalently a direct check that the lifted generators remain a basis of
`K_x/K_xJ_x`. Indeed, `(gr K)(gr J)` is contained in `gr(KJ)`, and a strict
enlargement lowers the top dimension. Formulas (1)--(2) prove precisely this
condition for coordinate modules: degree two is supplied by `U B_1`, while
all degrees at least three are already supplied by `e0J^3`.

## Canonical implications

- Record the coordinate presentation theorem as the standard way to
  construct `Omega^2(M_ell)` before applying Claim 57.
- Discharge Claim 58's common-presentation hypothesis by degree-two linear
  algebra whenever the quadratic quotient is fixed.
- Do not replace this top calculation by a general symbol-lifting assertion.
