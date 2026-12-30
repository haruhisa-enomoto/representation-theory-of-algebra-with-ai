# Coupled host extensions with independently prescribed defects

Date: 2026-10-24T12:43:28+09:00
Agent: /root/geometric_orientation (constructing agent); /root (recording and synthesis)
Provenance: preserved constructing-agent argument; not independently audited or owner-checked.

Status: `proved/agent` for the construction, Hom formulas, determinant
formula, and the loop and persistent-tail gates. No independent audit and
no new computation. No finite-global-dimension counterexample is claimed.
This architecture is separate from the frozen host-transport obstruction
note and does not require retaining the multiplication of the 60-dimensional
host.

The operation below builds actual finite-dimensional modules, with all
actions specified. It separates the module controlling maps from the old
generator from the module controlling maps back to that generator. Their
coupling then determines the new Cartan Schur factor. Its useful remaining
target is a delayed stable interaction, described in Section 7.

## 1. Old multiplication may be changed first

Let `H` be the Hom-Cartan matrix of any split basic algebra, in source-row
convention. Thus `H_ij≥δ_ij`. There is a radical-square-zero algebra with
the same matrix: take `E=k^n`, choose an `E`-bimodule `J` with
`dim e_j J e_i=H_ij-δ_ij`, and set `R=E⋉J` with `J²=0`.
Indeed `Hom_R(e_iR,e_jR)≅e_jRe_i`, fixing the convention explicitly.

Its indecomposable projectives have exactly the prescribed Peirce
dimensions. Hence its Cartan determinant is `det H`. This operation
preserves the required negative orientation while allowing the old
multiplication and projective-resolution growth to change. It does not
improve global dimension by itself. The construction below also applies
to any other finite-dimensional split basic algebra `R`; no radical-square-
zero hypothesis is needed.

## 2. Inputs and actual bimodule actions

Let `R` be a finite-dimensional split basic algebra over a field `k`.
Choose:

```
0 → K → V --f→ D → 0,       V projective, D≠0,
0 → I → U → L → 0,          U projective, I≠0.
```

The map `f` may be taken to be a projective cover, so `K=Ω_R D`.
The modules `D` and `L` can be arbitrarily large. Choose a `k`-basis
`θ_1,...,θ_s` of `Hom_k(D,I)`. Put

```
M = ⊕_(h=1)^s (R⊗_k R),
B = R⋉M,        M²=0.
```

The left and right `R`-actions on each copy of `R⊗_kR` are on the
outer factors. Inflate `P=R` to a right `B`-module with zero `M`-action.
Define a right `B`-module `E=U⊕V`, with its given diagonal `R`-action,
by

```
(u,v)·(a⊗b)_h = ( θ_h(f(v)a)b, 0 ).                 (1)
```

This is well-defined. Balancing on the left follows from
`f(vc)=f(v)c`; balancing on the right follows from right multiplication
by `b` in `I⊂U`. Applying two elements of `M` gives zero, since the
first image lies in `U` and `M` acts as zero there. Thus (1), together
with the diagonal `R`-action, is an associative `B`-action.

The action has image exactly `I⊕0`. Indeed every image in (1) lies
there, and the images of all linear maps `D→I` span `I` since `D≠0`.
Its common annihilator is

```
ann_M(E)=U⊕K.                                       (2)
```

If `f(v)≠0`, some linear map `D→I` is nonzero on `f(v)`, and hence
some basis map or linear combination of the actions in (1), evaluated
at `a=b=1`, detects `v`. This proves (2).

There is an actual source extension

```
0 → U → E → V → 0                                  (3)
```

of inflated `B`-modules. It is split after restriction to `R`, but
need not be split over `B`.

## 3. The two defects are prescribed separately

The old endomorphism algebra is unchanged:

```
End_B(P)=R.
```

Right-module precomposition identifies

```
Hom_B(P,E)=U⊕K.                                     (4)
```

A map `E→P` factors uniquely through `E/EM=V⊕L`. Therefore, as a
left `R`-module,

```
Hom_B(E,P)=V*⊕L*,       X*=Hom_R(X,R).               (5)
```

In particular, one can separately arrange infinite projective dimension
on the two restriction bimodules required for a singular-corner repair.
For the right side choose `D` of infinite projective dimension. For the
left side take a left module `W` of infinite projective dimension with
a projective presentation `Q_1 --d→ Q_0→W→0`, and choose

```
U=Q_1*,        I=im(d*),        L=coker(d*)=Tr(W).
```

The standard double-dual identification on finite projectives gives
`L*=ker(d)=Ω²W`, of infinite projective dimension. If necessary the
presentation starts after a nonzero syzygy; for an infinite-projective-
dimension module the relevant nonzero minimal differential makes `I≠0`.
This is an actual two-sided coupling, not a direct-product duplication.
It does not yet imply that its endomorphism algebra has finite global
dimension.

## 4. Endomorphisms and the unique new summand

Write an `R`-linear endomorphism of `E=U⊕V` as

```
(u,v) ↦ (a(u)+b(v), c(u)+d(v)).
```

Commuting with every action (1) is equivalent to:

```
b ∈ Hom_R(V,U) arbitrary;
c(I)=0 and im(c)⊂K;
a|_I=λ id_I and f d=λ f for a common scalar λ∈k.
```

To prove the last assertion, commutation first forces `d(K)⊂K`
and `a(I)⊂I`. On the induced maps `a_I:I→I` and `d_D:D→D`, it says

```
a_I θ = θ d_D       for every k-linear map θ:D→I.
```

Since `D` and `I` are nonzero finite vector spaces, rank-one maps show
that both endomorphisms are multiplication by the same scalar. Conversely,
these conditions plainly imply commutation for every tensor in (1).

Consequently the endomorphism vector space is the direct sum of the
common scalar and the four spaces

```
Hom_R(L,U),  Hom_R(V,K),  Hom_R(V,U),  Hom_R(L,K).     (6)
```

Here the first and second spaces describe `a-λid` and `d-λid`, and
the fourth describes the factorization `U→L→K→V` of `c`.

Let `[P]` denote maps factoring through projective `R`-modules inflated
to `B`. The first three terms in (6) factor through `add(P)`.
The fourth does so exactly when its map `L→K` factors through an
`R`-projective. It follows as a ring, not only as a vector space, that

```
End_B(E)/[P] ≅ k ⋉ underlineHom_R(L,K),               (7)
```

where the radical square is zero. Two lower-left block maps compose to
zero. The scalar identity survives the quotient because `EM=I≠0`,
whereas every object of `add(P)` has zero `M`-action.

The quotient in (7) is local with residue field `k`. Krull–Schmidt
therefore gives

```
E ≅ E_0 ⊕ P',       P'∈add(P),
```

where `E_0` is a single new indecomposable, with multiplicity one and
residue field `k`. Thus this construction gives a basic endomorphism
algebra after removing only repeated old projective summands; it does
not hide an unknown number of new vertices inside `E`.

## 5. Exact Cartan determinant

Let `H` be the Hom matrix of the indecomposable right projectives of
`R`, and assume `det H≠0`. Write `u,v` for the multiplicity columns
of `U,V` in those projectives, and put

```
k_i = dim Hom_R(P_i,K),
ell_j = dim Hom_R(L,P_j),
q_R(L,K) = dim Hom_R(L,K) - ell H^(-1) k.
```

Equations (4)–(6) give

```
Hom(P,E) dimension column = H u + k,
Hom(E,P) dimension row    = v^tr H + ell,
dim End(E)
 = 1 + ell u + v^tr k + v^tr H u + dim Hom_R(L,K).
```

Its Schur complement over `H` is therefore exactly

```
1 + q_R(L,K).                                       (8)
```

Removing the old summand `P'` from `E` replaces the last basis element
in the split Grothendieck group by that element minus a combination of
old basis elements. The change is integral unimodular. Hence (8) gives
the Cartan determinant of the basic endomorphism algebra itself:

```
det C(End_B(P⊕E_0)) = det C(R) · (1+q_R(L,K)).       (9)
```

In particular, if `det C(R)=-1`, the exact orientation-preserving target
is the bilinear zero condition `q_R(L,K)=0`. This is a condition on
actual source modules, not on a freely assigned Schur matrix. It is
compatible with arbitrarily large source modules and hosts.

## 6. The new simple and a delayed-interaction obstruction

Equation (7) also controls actual quiver loops. Maps from `E_0` through
old projectives belong to the square of the radical of the full
endomorphism algebra. The quotient of the new-vertex radical by these
maps has square zero and is precisely `underlineHom_R(L,K)`.
Thus the number of loops at the new vertex is

```
dim underlineHom_R(L,K).
```

By the usual no-loop necessity for finite global dimension (already
recorded in counterexample Claim 2), any successful instance must have

```
underlineHom_R(L,K)=0.                              (10)
```

Assume (10). Let `Q→K` be a projective cover and map `U⊕Q→E` by
the inclusion `U⊕K=ann_M(E)→E`. Every map from an old projective
to `E` factors through this map, and (7), together with (10), says
that every radical endomorphism of the new summand does too. After
discarding old projective summands this is a radical right
`add(P⊕E)`-approximation. Its source kernel is the inflated module
`Ω_R K`. Consequently the new simple has the exact projective
presentation

```
0 → Hom_B(P⊕E, Ω_R K)
  → Hom_B(P⊕E, U⊕Q)
  → Hom_B(P⊕E, E)
  → S_new → 0.                                     (11)
```

The harmless old projective summands in the third term may be cancelled.
They do not alter the following argument.

For every inflated right `R`-module `X`,

```
Hom_B(E,X)=Hom_R(V⊕L,X).                            (12)
```

Suppose `D` has infinite projective dimension, `f` is a projective
cover, and

```
underlineHom_R(L, Ω_R^n D)=0       for all n≥2.      (13)
```

Apply `Hom_B(P⊕E,-)` to the minimal `R`-projective resolution of
`Ω²_R D=Ω_R K`. It stays exact: on the `V` summand this follows
from projectivity, and on `L` it follows from (13), since every map
into each syzygy then lifts through its projective cover. Its terms
are projective over `End_B(P⊕E)`. The differentials remain radical
maps between old projective summands, so the resulting resolution is
minimal and infinite. By (11), the new simple has infinite projective
dimension.

Therefore a successful orientation-preserving repair in this family
must simultaneously have

```
q_R(L,Ω_R D)=0,
underlineHom_R(L,Ω_R D)=0,
underlineHom_R(L,Ω_R^n D)≠0 for at least one n≥2.    (14)
```

The last condition is necessary, not sufficient. It identifies the
required delayed interaction: the first stable Hom must vanish to avoid
a loop, while a later stable Hom must change the inherited infinite
resolution. The old-vertex simple resolutions remain a further burden;
(14) does not certify them.

## 7. Why independent cores still do not suffice

For instance, take a product `R=R_-×R_+`, choose `D` supported on
`R_-` and `L` supported on `R_+`. Then `q_R(L,K)=0` and (10)
hold automatically, so (9) preserves the old determinant. The source
actions in (1) are genuine mixed bimodule actions; this is not a direct
product of the resulting endomorphism algebras.

Nevertheless all higher syzygies of `D` stay on `R_-`, so (13) holds
as well. If `D` has infinite projective dimension, (11) proves that the
new algebra still has infinite global dimension. Thus even this actual
coupling fails when its defects never interact stably. A successful
chain needs overlapping homological interaction as in (14), not merely
two independent orientation deficits.

One may choose `R_+` with determinant one and infinite global dimension,
for example the radical-square-zero algebra whose simple syzygy matrix
is `[0 1; 1 1]`. Combining it with a negative unimodular `R_-`
preserves determinant `-1`, but the preceding argument proves why that
disjoint choice is not a counterexample.

## 8. A small algebraic illustration of independent control

This is an illustration of the operation, not a candidate search. Take
`R=k[ε]/(ε²)`, `D=k`, `U=V=R`, and use the square-zero host
`B=R⋉(R⊗_kR)`. Let `f:R→k` be augmentation. For `u=1` or `ε`,
define the action

```
(x,v)·(a⊗b) = ( f(v) f(a) u b, 0 ).
```

Both resulting modules have the same restriction
`Hom_B(P,E)=R⊕k`. For `u=1`, the block endomorphism equations give
`c=0` and `a=d_0`, with `b∈R` and `d=d_0+d_1ε` arbitrary. Thus
`dim End(E)=4`, `dim Hom(E,P)=2`, and the Hom-Cartan matrix is
`[2 3; 2 4]`, of determinant 2.

For `u=ε`, the conditions are `c∈kε` and `a_0=d_0`; hence
`dim End(E)=6`, `dim Hom(E,P)=3`, and the matrix is
`[2 3; 3 6]`, of determinant 3. In each case the non-scalar
endomorphisms form a nilpotent ideal, so the new module is indecomposable
with residue field `k`.

Thus identical old multiplication and identical right restriction module
can coexist with different new Hom-Cartan data. The image of the square-
zero action, and hence the left defect, is the additional control. Neither
illustrative algebra has finite global dimension because its determinant
is not unimodular.

## 9. Exact remaining construction problem

This architecture supplies arbitrary-size actual bimodule actions,
two-sided source defects, a computable determinant formula, and an exact
description of the new simple's first obstruction. It has not supplied
a pair satisfying (14) together with terminating new- and old-vertex
resolutions. The live route is to build such delayed stable interactions
through a finite chain of coupled layers, allowing changes of the old
multiplication and preserving the total negative determinant at each
required stage. No assertion of eventual termination or universal
availability is made.

## Canonical implications

Claim 94 records the actual host-extension operation and its Schur determinant. The simple-resolution requirements are not discharged by the formula. The simultaneous-object extension is given in [the ARC-clock note](2026-10-24-124328-arc-clock-delayed-pairs-and-cartan-index.md).
