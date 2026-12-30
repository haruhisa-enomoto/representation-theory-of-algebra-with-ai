# The Newton-product basis does not support a multiplication proof

Date: 2026-09-26T15:53:53+09:00
Agent: codex
Status: proved/agent; the rational coefficient certificate has the separately stated computational scope

On the representation-finite outfork, every linear multiplier supported
on wide containment in the Newton-product basis lies in

    span_Q{z_1,z_3,z_4}.                               (1)

Its square has rank at most six from degree one to degree three, whose
dimensions are eight. Its fourth power is zero. Thus the canonical
Newton basis from claim 42 does not repair the multiplication route.
Adding an isolated simple also excludes separate homogeneous endpoint
multipliers in this product basis, since the middle pair then requires
a linear multiplier.

These are obstructions to a specified construction, not counterexamples
to wide-Sperner. They do not address claim 41's independently defined
raising operator or arbitrary changes of basis.

## 1. The algebra and field independence of the input

Let `A` have quiver and relations

    1 --alpha--> 2 --beta--> 3,
                   --gamma-> 4,       alpha beta=alpha gamma=0.

Use right modules. Besides the four simples, its indecomposables are
the thin modules

    a=12,       b=23,       c=24,       f=234.

Their complete all-field classification is proved in
[`2026-09-26-121200-filtered-newton-restrictions.md`](2026-09-26-121200-filtered-newton-restrictions.md),
Section 3. All eight are bricks. The projectives are `a,f,3,4`.
The four almost-split sequences ending in the other modules are

    0 -> 2 -> a -> 1 -> 0,
    0 -> f -> b direct-sum c -> 2 -> 0,
    0 -> 4 -> f -> b -> 0,
    0 -> 3 -> f -> c -> 0.

These follow directly by factoring the maps among the eight thin
modules. In the second sequence the two quotient maps have opposite
signs; the maps and exactness work also in characteristic two.
The minimal projective presentations and these sequences give

| Module | g-vector | Auslander--Reiten translate |
|---|---|---|
| `1` | `(1,-1,0,0)` | `2` |
| `2` | `(0,1,-1,-1)` | `f` |
| `3` | `(0,0,1,0)` | `0` |
| `4` | `(0,0,0,1)` | `0` |
| `a` | `(1,0,0,0)` | `0` |
| `b` | `(0,1,0,-1)` | `4` |
| `c` | `(0,1,-1,0)` | `3` |
| `f` | `(0,1,0,0)` | `0` |

The negative projective rays are the four negative coordinate vectors.
Hom spaces between these thin modules are determined by equality and
zero constraints on scalar vertex maps, independent of the field.
Hence the g-vectors, Hom-to-tau compatibility, wide labels, and the
32 maximal g-cones are field-independent. In particular the frozen
`F_2` input used for the rational calculation below is the same fan
and labelling as for this algebra over `C`. This is an analytic
identification, not an inference that arbitrary finite-field output
extends to characteristic zero.

## 2. Five forbidden coefficients

Let `H` be the rational Chow ring of the complex toric variety of this
g-fan. For each brick `B`, let `z_B` be its Newton-polytope divisor.
For a wide `W`, its degree-`rk W` basis element is

    z_W=product_(B in S(W)) z_B.

Claim 42 proves that these products form a basis. Write

    ell=t_1 z_1+t_2 z_2+t_3 z_3+t_4 z_4
        +t_a z_a+t_b z_b+t_c z_c+t_f z_f.

The following are coefficients in that basis:

| Source | Target basis element | Coefficient in `ell` times source |
|---|---|---|
| `z_f` | `z_2 z_4` | `t_c+t_2` |
| `z_f` | `z_2 z_3` | `t_b+t_2` |
| `z_c` | `z_1 z_4` | `-t_a` |
| `z_a` | `z_1 z_4` | `-t_f-t_c` |
| `z_a` | `z_1 z_c` | `t_c` |

Every displayed coefficient must be zero for containment support.
For example `Filt{2,4}` and `Filt{2,3}` omit the support of `f` at
vertex 3 or 4, respectively. The other target wides have indecomposables
`{1,4}` or `{1,c}` and do not contain the indicated source.

The last three equations give `t_a=t_c=t_f=0`; the first two then
give `t_2=t_b=0`. This proves necessity of (1). The exact certificate
also checks every forbidden coefficient on both nontrivial adjacent
rank maps, proving that all of (1) is supported.

Here is the calculation convention, so the coefficient table does not
depend on a choice of unspecified coordinates. For a maximal unimodular
cone, evaluate its dual ray forms at `(1,2,3,4)`. A ray class evaluates
to its dual form on cones containing it and to zero on the other cones.
For any degree-four polynomial, its integral is the sum of these
evaluations divided by the product of the four dual forms. This is
Katz--Payne's localization formula, already source-checked in
[`2026-09-26-105452-dual-perpendicular-basis-obstruction.md`](2026-09-26-105452-dual-perpendicular-basis-obstruction.md),
Section 5; the primary source is arXiv:math/0703672v2, source lines
97--100, 133--143, 179--185, and 189--202.

The Newton heights are `z_B=sum_M dim Hom(M,B) x_M`. Pair against
`m_U=product_(M in G(U)) x_M` and invert the unitriangular pairing
matrix of claim 42 to obtain the Newton coordinates. The verifier
reconstructs precisely these pairings and the five rows above, checks
the five-by-five inverse certificate, and obtains the same multiplication
matrices at `(1,1,1,1)`. The [manifest](../../../results/wide-sperner/newton_basis_support.md)
gives the frozen inputs, exact scope, and regeneration commands.

## 3. Why every supported class fails the endpoint map

For an ambient simple `i`, its Newton polytope is a segment, and

    z_i^2=0.

For example, restrict to each rank-two wide orbit closure. Two copies
of a face of this segment have mixed area zero. The complementary
monomial basis and perfect pairing in claim 42 then give the identity
in `H`. The certificate separately checks it for `i=1,3,4`.

If `ell` lies in (1), its square takes the three-dimensional space
`span{z_1,z_3,z_4}` into the line spanned by `z_1 z_3 z_4`:

    ell^2 z_1=2 t_3 t_4 z_1 z_3 z_4,
    ell^2 z_3=2 t_1 t_4 z_1 z_3 z_4,
    ell^2 z_4=2 t_1 t_3 z_1 z_3 z_4.

It therefore has kernel dimension at least two on `H^1`, and

    rank(ell^2:H^1 -> H^3)<=6<8.                       (2)

Every monomial of degree four in these three square-zero classes also
vanishes, so `ell^4=0`. Neither the interior endpoint map nor the
bottom-to-top map can be Lefschetz.

## 4. Separate endpoint multipliers still fail after a product

For `A x k`, the Chow ring and Newton basis are the products of those
for `A` and `k`. Write its ring as `H tensor Q[y]/(y^2)`. A degree-one
class has the form `ell+b y`. On the middle degrees its matrix is

    H^2 direct-sum yH^1 -> H^3 direct-sum yH^2,

    [ ell   0 ]
    [ b Id  ell ].                                     (3)

Support on this product rank pair imposes the original Newton-basis
support conditions on both `ell:H^1 -> H^2` and `ell:H^2 -> H^3`.
Thus (1)--(2) apply. If `b!=0`, the kernel of (3) is isomorphic to
the kernel of `ell^2:H^1 -> H^3`, by

    v |-> (-b^(-1) ell v, yv).

If `b=0`, its rank is at most `8+8=16`, whereas its source and target
both have dimension `14+8=22`. Thus (3) is always singular.

This middle rank pair requires a degree-one multiplier even when
each pair is allowed its own homogeneous class. Hence that more
flexible multiplication proposal also fails in the prescribed Newton
product basis. This conclusion uses only the outfork and its product
with the field, both representation-finite over every field.

## Canonical implications

Extend claim 37 to the canonical Newton-product basis from claim 42.
Keep the three basis constructions distinct: the original shelling
basis, the perpendicular-labelled Poincare-dual basis, and the Newton
product basis have different support equations.

The positive family theorem and filtered-basis results in claims 42--43
are unaffected. Their mixed-volume pairing was not asserted to be a
containment-supported multiplication matrix in the Newton basis.
