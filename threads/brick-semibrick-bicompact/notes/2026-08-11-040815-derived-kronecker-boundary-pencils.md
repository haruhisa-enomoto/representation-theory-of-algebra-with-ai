# Derived Kronecker pencils force unique boundary maps

Date: 2026-08-11T04:08:15+09:00
Agent: codex

## A pencil lemma for a two-term simple-minded collection

Let `A` be a finite-dimensional algebra over an algebraically closed field.
Suppose a two-term simple-minded collection contains a positive module `D`
and a negative module `U[1]`.  These are respectively a lower and an upper
brick label for the corresponding functorially finite torsion class.  Assume

```text
dim_k Hom_A(U,D) >= 2.                                      (1)
```

Then `mod A` contains an infinite semibrick.

To see this, let `H` be the length heart whose simple objects form the
two-term simple-minded collection, and identify `H` with `mod Gamma` using
the projective generator coming from the corresponding two-term silting
object.  Under this heart equivalence and the inclusion `H subset D^b(mod
A)`, two simple `Gamma`-modules `S_D,S_U` are sent to

```text
S_D |-> D,                    S_U |-> U[1].                 (2)
```

Consequently

```text
Ext^1_Gamma(S_U,S_D) = Hom_A(U,D).                          (3)
```

Choose a two-dimensional subspace in (3).  Quotient `Gamma` by the square
of its radical, all other vertices, all other arrow spaces, and a complement
of the chosen subspace.  The resulting quotient is the Kronecker algebra.
Its regular simple modules of dimension vector `(1,1)`, parametrized by
`P^1(k)`, inflate to an infinite semibrick `{R_[lambda]}` in `mod Gamma`.

The exact embedding of the heart sends the defining nonsplit extension of
`R_[lambda]` to a triangle

```text
D -> F(R_[lambda]) -> U[1] -> D[1].                         (4)
```

After rotation, `F(R_[lambda])` is the cone of a nonzero map

```text
f_[lambda]: U -> D                                         (5)
```

whose class runs through a projective line in `Hom_A(U,D)`.
Every nonzero boundary map `U -> D` in a canonical maximal semibrick pair is
monic or epic.  Since `U` and `D` are nonisomorphic bricks, all the maps in
(5) have the same type: if their dimensions were equal, any monic or epic
map would be an isomorphism; if the dimensions are unequal, only one of the
two types is possible.  Hence the objects in (4) are either all the modules

```text
coker(f_[lambda])
```

or all the shifts `ker(f_[lambda])[1]`.  The heart is a full subcategory of
the derived category, so its equivalence with `mod Gamma` preserves their
pairwise degree-zero Hom spaces and endomorphism rings.  Removing the common
shift in the second case therefore gives an infinite semibrick in `mod A`.

This argument is stronger than the elementary morphism-pencil criterion of
claim 35 in the present setting: no self-extension vanishing at either
endpoint is needed.  The missing ingredient there is supplied here by the
Kronecker quotient of the tilted heart.

## Consequence for the rank-two boundary chain

Retain the notation of claims 37 and 39.  The two-term simple-minded
collection at the edge `T_i direct-sum T_(i-1)` is

```text
{B_i, B_(i+1)[1]}.
```

The mutation map

```text
B_(i+1) -> E_i,                 E_i in Filt(B_i),           (6)
```

is nonzero.  A nonzero map from `B_(i+1)` to some factor `B_i` of a
`B_i`-filtration of `E_i` is obtained by taking the first filtration layer
on which (6) is nonzero.  Thus

```text
Hom_A(B_(i+1),B_i) != 0.                                  (7)
```

The pencil lemma shows that a counterexample must have

```text
dim_k Hom_A(B_(i+1),B_i)=1                                (8)
```

for every edge of the chain.

If `Ext^1_A(B_i,B_i)=0`, then `Filt(B_i)=add(B_i)`, so the
mutation sequence of claim 39 has

```text
E_i=B_i^(a_i),
a_i=dim_k Hom_A(B_(i+1),B_i)=1.                            (9)
```

Therefore two adjacent boundary labels cannot both be self-extension-free.
Indeed rigidity at `i` and `i-1` would give, from the two Grothendieck-group
mutation relations,

```text
[B_i]=[B_(i+1)]+[B_(i-1)],
[B_(i-1)]=[B_i]+[B_(i-2)],
```

which is impossible for nonzero positive dimension vectors.  Thus a
surviving rank-two counterexample has a self-extending nonperfect boundary
brick in every two consecutive positions, improving the previous
one-in-three bound.

The finite-global-dimension corollary of claim 39 is unchanged: the strong
no-loop theorem makes every boundary simple self-extension-free, which is
now already incompatible with a single adjacent pair.

## Canonical implications

- A two-dimensional reverse-Hom space across the positive/negative boundary
  of a two-term simple-minded collection produces a heart-theoretic
  Kronecker pencil
  whose cones are an infinite semibrick of modules.
- Consecutive cover bricks in a rank-two Enomoto counterexample have exactly
  one reverse map, up to scalar.
- The residual rank-two chain has a genuine self-extension at least once in
  every two consecutive boundary labels; the rigid density bound improves
  from `1/3` to `1/2`.
- The next obstruction is no longer multiple boundary maps.  It is the
  possibility that the unique map has a long minimal approximation inside
  the one-simple wide category `Filt(B_i)`.
