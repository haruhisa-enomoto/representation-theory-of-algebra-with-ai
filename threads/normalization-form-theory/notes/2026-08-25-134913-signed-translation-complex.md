# Signed translation complexes isolate the order-two fold

Date: 2026-08-25T13:49:13+09:00
Agent: codex

## Purpose

The one-line graph-fiber theorem produces local translation maps, but a
simultaneous normalization problem needs a compatibility complex. This note
separates two issues which must not be conflated:

1. the affine-orbit theorem once a correction system has been realized by a
   constrained-space carrier; and
2. the integral normal form of a rank-one signed compatibility system.

The second calculation has a strikingly small answer. Tree corrections always
clear. A connected signed system has only free cycle coordinates and, when it
is unbalanced, one possible `ℤ/2` coordinate. Thus the only obstruction which
can disappear after inverting `2` is an unbalanced unicycle, equivalently a
negative loop after contracting a spanning tree.

This is an abstract normalization theorem, not yet the realization theorem for
the annihilator lift. The remaining load-bearing step is to prove that every
support-minimal terminal defect produces such a carrier and that its free
cycle coordinates give bands.

## Translation carriers

Let

`0→L→M→Q→0`                                           `(64.1)`

be exact over a finite Hom-finite Krull–Schmidt category, and assume

`rad 𝒞·L=0`.

Fix an injective `Q`-space `Z=(V,u,X)`, a lift `s:V→M(X)`, and put

`H_Z=Hom_k(V,L(X))`.

As in Proposition 61, every avoiding lift over `Z` is a graph `F_h`, with
`h∈H_Z`. Write an endomorphism of `Z` as `α=(φ,a)` and set

`c_s(α)=M(a)s-sφ`.

Call `Z` a **translation carrier** if

1. `E=End_Q(Z)` is local with residue field `k`, so
   `E=k1_Z⊕J` as vector spaces for `J=rad E`; and
2. every `j=(φ_j,a_j)∈J` satisfies `φ_j=0` and `L(a_j)=0`.

The second condition says that radical automorphisms of the quotient carrier
act on a lift only by translating its graph parameter. It is stronger than
indecomposability and must be proved for an actual carrier, not assumed.

### Proposition 64 — Exact orbit quotient of a translation carrier

For a translation carrier, `c_s|_J:J→H_Z` is linear and

`F_h≅F_h′  ⇔  h′-h∈c_s(J)`.                           `(64.2)`

Every `F_h` is indecomposable. Hence, if `H_Z/c_s(J)≠0` and `k` is infinite,
the constrained category contains infinitely many pairwise nonisomorphic
indecomposable avoiding spaces.

#### Proof

Every unit of the local algebra `E` has a unique form

`α=λ1_Z+j`,  with `λ∈k×` and `j∈J`.

For such an element, the assumptions give

`φ_α=λ1_V`,  `L(a_α)=λ1_{L(X)}`,  and `c_s(α)=c_s(j)`.

Formula `(61.3)` therefore becomes

`h↦h+λ⁻¹c_s(j)`.

Since `J` is a vector space, these orbits are exactly the cosets of `c_s(J)`,
which proves `(64.2)`.

The endomorphism ring of `F_h` is the subring of `E` consisting of the pairs
which satisfy the graph equation. An element in this subring with nonzero
residue is a unit of `E`, and its inverse again satisfies the graph equation;
an element with zero residue belongs to the nilpotent ideal `J`. Thus
`End(F_h)` is local and `F_h` is indecomposable. A nonzero finite-dimensional
quotient `H_Z/c_s(J)` has infinitely many points over an infinite field, and
distinct cosets give nonisomorphic lifts. ∎

Proposition 62 is the one-line instance of this statement. There the radical
part has zero scalar-space component automatically, and radical-triviality of
`L` kills its object component on `L`.

## The signed incidence complex

Let `Γ` be a finite connected graph; loops and multiple edges are allowed.
Choose an orientation of every edge and a sign `σ_e∈{+1,-1}`. Define

`d_Γ:ℤ^{V(Γ)}→ℤ^{E(Γ)}`

by

`(d_Γx)_e=x_{h(e)}-σ_e x_{t(e)}`.                    `(65.1)`

Changing the orientation of an edge only multiplies the corresponding row by
a unit. Switching at a vertex—changing the signs of that vertex variable and
of all incident edge ends—is likewise an integral change of basis.

A cycle is **balanced** if the product of its edge signs is `+1`. The graph is
balanced if all its cycles are balanced, equivalently if switching makes every
edge positive. Put

`m=|E(Γ)|-|V(Γ)|+1`,

the cycle rank.

### Proposition 65 — Integral normal form of a signed correction graph

The cokernel of `(65.1)` is

`coker d_Γ ≅ ℤ^m`                                    `(65.2)`

when `Γ` is balanced, and

`coker d_Γ ≅ ℤ^{m-1}⊕ℤ/2`                           `(65.3)`

when `Γ` is unbalanced.

Consequently, for a field `k`,

- if `Γ` is balanced, `dim_k coker(d_Γ⊗k)=m`;
- if `Γ` is unbalanced and `char(k)≠2`, that dimension is `m-1`;
- if `Γ` is unbalanced and `char(k)=2`, that dimension is `m`.

In particular, a connected signed graph has no free integral obstruction
precisely in either of the following cases:

1. it is a tree; or
2. it is an unbalanced unicycle, when its entire obstruction is `ℤ/2`.

#### Proof

Choose a spanning tree `T`. By switching successively away from a root, make
every tree edge positive. The ordinary incidence submatrix on the tree has
Smith form consisting of `|V|-1` unit entries. Unimodular row and column
operations therefore eliminate the nonroot vertex variables and all tree-edge
coordinates.

One root variable remains. For a chord `e`, propagation through the tree
identifies every vertex variable with the root variable, up to the product of
the signs along its tree path. The remaining entry in the row of `e` is

`1-σ(C_e)`,

up to sign, where `C_e` is the fundamental cycle formed by `e` and its tree
path. It is therefore `0` for a balanced fundamental cycle and `±2` for an
unbalanced one.

There are `m` chord rows. If all fundamental cycles are balanced, the residual
matrix is zero and its cokernel is `ℤ^m`. Otherwise its only column contains
zeros and entries `±2`; its Smith form has one entry `2` and `m-1` zero rows.
This gives `(65.2)` and `(65.3)`. Tensoring the displayed Smith forms with
`k` gives the dimension statements. The final dichotomy follows by asking
when the free rank is zero. ∎

### Corollary 65.1 — Tree, band, and fold alternatives

Suppose a simultaneous additive correction problem has one variable at every
vertex, one signed difference equation at every edge, and gauge map `d_Γ`.
Then:

- a spanning tree clears without division and in every characteristic;
- every free summand of `coker d_Γ` is a characteristic-free cycle parameter;
- after all free summands have been excluded, the only remaining integral
  possibility is an unbalanced unicycle; and
- contracting its spanning tree turns that unicycle into one negative loop,
  whose gauge equation is multiplication by `2`.

Thus an additive normalization defect can survive solely in characteristic
two only at a folded order-two site.

#### Proof

This is Proposition 65 together with the spanning-tree elimination used in
its proof. For a negative loop, `(65.1)` reads `x-(-x)=2x`. ∎

## How finite constrainedness can use the complex

Suppose a translation carrier `Z` comes equipped with identifications

`H_Z≅k^{E(Γ)}`  and  `c_s(J)=im(d_Γ⊗k)`.             `(66.1)`

Proposition 64 and Proposition 65 then give an exact conclusion: every
nonzero field-valued cokernel in Proposition 65 produces infinitely many
indecomposable avoiding spaces. A finitely constrained pair therefore permits
no such **translation-rigid** carrier.

This has an important scope guard. In characteristic two, an actual
penny-farthing form is expected to retain one folded algebra parameter while
remaining representation-finite. It therefore cannot realize `(66.1)` as a
translation carrier with scalars acting trivially. The folded carrier must
have an additional scaling symmetry. On a one-dimensional residual line, any
nonzero-weight action of `k×` has exactly two orbits over an algebraically
closed field: `{0}` and `k×`. This is the abstract mechanism by which a folded
additive residue can classify a standard versus a marked nonstandard form
without creating an affine family.

No such scaling may be inserted for an ordinary free cycle unless it is
derived from the carrier endomorphisms. The next realization theorem must
therefore distinguish, rather than merely name, the following two outcomes:

1. a free cycle has a translation-rigid or band carrier and is forbidden by
   finite constrainedness;
2. the unique failure of that rigidity is an unbalanced unicycle concentrated
   at a loop-square site, where the residual scaling leaves only the zero and
   nonzero marked forms.

The signed complex concerns additive collision and base-law corrections. The
multiplicative scalar holonomy of Proposition 52 is a separate torus problem
and is characteristic-free.

## Exact remaining realization gate

To apply the calculation to the normalization campaign one must still prove:

1. a support-minimal family of terminal correction choices reduces, after
   clearing a spanning forest, to rank-one signed transport;
2. every free component of the resulting integral cokernel produces a
   translation carrier satisfying `(66.1)`, or an explicit band with the same
   orbit invariant;
3. repeated objects, extra radical maps, and larger endomorphism rings only
   add coboundaries or reduce the defect to a shallower radical layer; and
4. failure of translation rigidity occurs only for the loop-square fold, with
   the stated nonzero-weight scaling action.

These assertions contain the true structure theory. Proposition 65 makes
their target small enough for a bounded local classification or a certified
computer check after the human reduction is established.

## Canonical implications

- A translation carrier has an exact affine quotient of indecomposable graph
  lifts; a nonzero quotient contradicts finite constrainedness.
- Signed rank-one compatibility has only free cycle coordinates and one
  possible order-two coordinate.
- The order-two coordinate is precisely an unbalanced unicycle, or a negative
  loop after tree contraction.
- Characteristic two enters the additive correction theory only through this
  `2`-torsion normal form.
- The campaign's next hard theorem is realization of terminal defects by the
  signed complex, not further graph linear algebra.
