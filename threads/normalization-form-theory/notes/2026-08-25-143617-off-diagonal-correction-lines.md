# Off-diagonal terminal corrections have rank one

Date: 2026-08-25T14:36:17+09:00
Agent: codex

## Purpose

Local translation surjectivity clears a correction whose source and target
lie on the same indecomposable object. A normalization table also contains
off-diagonal corrections: an admissible line on `X` may acquire a value in a
terminal layer at a different indecomposable `Y`.

There is an exact two-object orbit calculation for these corrections. Add
`Y` as a trivial object summand beside the admissible line on `X`. Independent
scaling of that unused summand acts on the residual correction. Finite
constrainedness then forces the correction quotient to have dimension at
most one.

Thus arbitrary terminal correction vectors reduce locally to rank-one edge
labels. What remains is not local linear algebra but the compatibility of
these labels around a global correction circuit.

## Relative terminal layer

Let `𝒞` be a finite Hom-finite Krull–Schmidt category over an algebraically
closed field, and let

`0→T→N→^q Q→0`                                      `(76.1)`

be an exact sequence of finite modules satisfying

`rad 𝒞·T=0`.                                        `(76.2)`

Assume this is one layer of a finitely constrained flag as in Proposition
74. Thus every graph lift of a `Q`-space whose composite into the ultimate
quotient `K` is injective belongs to a category having a finite spectroid.

Choose pairwise nonisomorphic indecomposables `X,Y` and an element
`u∈Q(X)` whose image in `K(X)` is nonzero. Fix a lift `s∈N(X)` of `u`. Define

`D_{u,Y}={c∈𝒞(X,Y) | Q(c)u=0}`

and

`τ_{u,Y}:D_{u,Y}→T(Y)`,  `c↦N(c)s`.                 `(76.3)`

This map is well defined independently of the chosen lift `s`. Indeed every
map between the nonisomorphic indecomposables `X` and `Y` lies in `rad 𝒞`,
and therefore kills `T` by `(76.2)`.

### Proposition 76 — Off-diagonal correction-line theorem

In the preceding setup, put

`C_{u,Y}=T(Y)/im τ_{u,Y}`.                          `(76.4)`

Then the graph lifts supported in the `Y`-coordinate have isomorphism set

`{0} ⊔ ℙ(C_{u,Y})`.                                 `(76.5)`

Consequently

`dim C_{u,Y}≤1`.                                    `(76.6)`

For `Y=X`, Proposition 75 gives the stronger equality `C_{u,X}=0`, with
`τ_{u,X}` defined on the radical line stabilizer.

#### Proof

Consider the admissible `Q`-space

`Z=(k,(u,0),X⊕Y)`.

Its composite into `K(X⊕Y)` is injective because the image of `u` in `K(X)`
is nonzero. For `h∈T(Y)`, let

`F_h=(k,(s,h),X⊕Y)`                                 `(76.7)`

be the corresponding graph lift. Every `F_h` remains in the constrained
category.

Suppose `(λ,a):F_h→F_{h′}` is an isomorphism. Write the object automorphism
in blocks as

`a = [[a_XX,b],[c,a_YY]]`,

where `c:X→Y`. The quotient-space equation says

`Q(a_XX)u=λu`,  `Q(c)u=0`.                          `(76.8)`

Because `X` is indecomposable, write

`a_XX=ν1_X+r`,  `r∈rad End(X)`.

The equality `Q(r)u=(λ-ν)u` and nilpotence of `Q(r)` force `ν=λ`.
Since `a` is invertible and `X,Y` are nonisomorphic, the residue of `a_YY`
is some `μ∈k×`. All off-diagonal blocks and the remaining diagonal parts are
radical. They therefore act as zero on `T`.

The `Y`-component of the lift equation

`N(a)(s,h)=λ(s,h′)`

is consequently

`τ_{u,Y}(c)+μh=λh′`.                                `(76.9)`

Thus isomorphic parameters have images in `C_{u,Y}` differing by a nonzero
scalar.

Conversely, take arbitrary `λ,μ∈k×` and `c∈D_{u,Y}`. The lower triangular
matrix

`[[λ1_X,0],[c,μ1_Y]]`

is an object automorphism and, together with the domain scalar `λ`, gives an
isomorphism `F_h→F_{h′}` exactly when `(76.9)` holds. Hence the equivalence
relation on `T(Y)` is precisely

`h′=αh+d`,  `α∈k×`,  `d∈im τ_{u,Y}`.                `(76.10)`

Its orbit set is one zero orbit together with the one-dimensional subspaces
of `C_{u,Y}`, proving `(76.5)`.

The constrained category has a finite spectroid. Therefore the fixed-domain,
fixed-object family `(76.7)` has only finitely many isomorphism classes by
Krull–Schmidt; the members need not individually be indecomposable for this
conclusion. If `dim C_{u,Y}≥2`, the projective space `ℙ(C_{u,Y})` has
infinitely many points over the infinite field `k`, a contradiction. This
proves `(76.6)`. The diagonal assertion is Proposition 75. ∎

## Meaning for normalization columns

Suppose an action column `a:X→Y` sends an admissible quotient vector `u` to
the prescribed vector or to zero. Replacing `a` by a morphism with the same
quotient action changes its terminal correction by `τ_{u,Y}(c)` for some
`c∈D_{u,Y}`. Proposition 76 says that the residual class of this correction
lies in a quotient of dimension at most one.

Hence, after all quotient-preserving local changes:

- a diagonal correction is zero;
- an off-diagonal correction is zero or occupies one rank-one residual
  direction; and
- all nonzero values in one such residual quotient differ only by endpoint
  scaling.

This does not yet prove simultaneous normalization. One quotient-preserving
morphism change may alter several action columns. The next problem is to
record those coupled changes as an incidence system and prove that its
support-minimal circuits are signed cycles, with the unbalanced order-two
fold as the sole torsion case.

## Canonical implications

- Every off-diagonal terminal correction quotient attached to an admissible
  source line has dimension at most one.
- Together with diagonal translation surjectivity, terminal correction data
  are locally rank one.
- The unresolved terminal theorem is now a global compatibility theorem for
  coupled rank-one labels, rather than a vector-valued matroid problem.
