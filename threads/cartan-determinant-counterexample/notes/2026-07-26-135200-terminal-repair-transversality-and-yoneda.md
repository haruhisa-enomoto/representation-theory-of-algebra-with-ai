# Terminal-repair transversality and Yoneda multiplication

Date: 2026-07-26T13:52:00+09:00
Agent: codex, with independent development and audits by internal agent
`terminal_contraction_geometry`
Status: proved/agent

## Result

The endpoint description in Claim 192 admits an exact linear-algebra
solution.  For each endpoint `alpha`, let

```text
K_alpha=e_i K_B e_j,   T_alpha=e_i T e_j,
rho_alpha=dim K_alpha, t_alpha=dim T_alpha.
```

For each terminal repair block `s`, let `Q_(s,alpha)` be its multiplicity
space and write

```text
q_(s,alpha)=dim Q_(s,alpha),
dim V_s=sum_alpha q_(s,alpha)t_alpha,

Lambda_s:V_s ->
 direct sum_alpha Q_(s,alpha) tensor K_alpha.
```

One choice of endpoint maps `phi_alpha:K_alpha->T_alpha` repairs every
block if and only if there are codimension-`t_alpha` subspaces
`N_alpha<=K_alpha` such that

```text
Lambda_s is injective,

Lambda_s(V_s) intersect
 direct sum_alpha Q_(s,alpha) tensor N_alpha=0
```

for every `s`.  Thus repair is an explicit open transversality condition on
a product of Grassmannians.

Let `f_s(phi)` be the determinant of the repaired block.  Over an infinite
field, a common repair exists if and only if every `f_s` is a nonzero formal
polynomial.  There is no additional simultaneous-compatibility obstruction:
the product of the individual nonzero determinants is nonzero.  Over a
finite field, the same conclusion holds after a finite scalar extension; an
extension of cardinality

```text
Q>sum_s dim V_s
```

always suffices.  An exact test over the original `GF(q)` reduces the
determinant product modulo `x^q-x` in every scalar coordinate.

When every endpoint occurs at most once in a block, individual feasibility
has an exact Hall--Rado rank criterion.  Once an endpoint is repeated, the
problem already contains arbitrary linear matrix-space nonsingularity, even
with `dim T_alpha=1`; hence no universal Hall or shrunk-subspace criterion
can replace the determinant polynomial.

The fixed contraction also has an intrinsic homological meaning.  It is the
`(2,1)` component of the bar coalgebra map

```text
Tor_3 -> Tor_2 tensor_E Tor_1.
```

Its dual is chronological Yoneda multiplication

```text
Ext_B^1(S_s,S_l) tensor Ext_B^2(S_l,S_r)
 -> Ext_B^3(S_s,S_r).
```

For an actual no-new-arrow extension `A->B`, the relevant relation
subspace is

```text
L_(r,l)
 =ker[Ext_B^2(S_l,S_r)->Ext_A^2(S_l,S_r)].
```

Repair is precisely the assertion that the Yoneda products restricted to
these subspaces are isomorphisms.

## Exact transversality

Use the common affine parameter space

```text
H=direct sum_alpha Hom(K_alpha,T_alpha)
```

and define

```text
F_s(phi)=
 [direct sum_alpha (1_(Q_(s,alpha)) tensor phi_alpha)] Lambda_s
 :V_s -> direct sum_alpha Q_(s,alpha) tensor T_alpha.
```

Suppose first that every `F_s(phi)` is invertible.  Projection of its image
to an active summand `Q_(s,alpha) tensor T_alpha` shows that
`phi_alpha` is onto.  Put `N_alpha=ker phi_alpha`.  The map following
`Lambda_s` is the quotient by

```text
direct sum_alpha Q_(s,alpha) tensor N_alpha.
```

It is injective on `Lambda_s(V_s)` exactly when the displayed intersection
vanishes.  Because its source and target have the same dimension, this is
equivalent to invertibility.

Conversely, given the subspaces `N_alpha`, choose arbitrary isomorphisms

```text
K_alpha/N_alpha -> T_alpha.
```

The resulting quotient is injective on every terminal image, and the
dimension identity makes every composite an isomorphism.  This proves the
criterion over an arbitrary field.  The admissible kernels form an open
subscheme of

```text
product_alpha Gr_(rho_alpha-t_alpha)(K_alpha).
```

## Determinant polynomials and coefficient fields

After choosing bases and volume forms, put

```text
f_s(phi)=det F_s(phi),   F(phi)=product_s f_s(phi).
```

Each determinant is multihomogeneous, with

```text
degree_(phi_alpha) f_s=q_(s,alpha)t_alpha,
degree F=sum_s dim V_s.
```

Over an infinite field, `F` has a nonzero value if and only if it is a
nonzero polynomial.  Since the polynomial ring is an integral domain, this
is equivalent to formal nonvanishing of every `f_s`.  In particular,
individual feasibility already implies a common choice on a dense open
set.

If the base field is finite and `F` is formally nonzero, it remains nonzero
over every extension.  Schwartz--Zippel supplies a nonvanishing point over
any extension with cardinality larger than `deg F`.  A sharper sufficient
bound is

```text
Q>max_alpha sum_s q_(s,alpha),
```

because the exponent of any single scalar coordinate of `phi_alpha` in
`F` is at most the sum on the right.

For an exact base-field test over `GF(q)`, take the unique representative
of `F` modulo

```text
x^q-x
```

in every coordinate.  Evaluation identifies the resulting quotient ring
with the ring of functions on the finite affine space, so this reduced
polynomial is nonzero exactly when a `GF(q)` repair exists.

Small fields can have a genuine rational-point obstruction.  Over `GF(2)`,
take `K=k^2`, `T=k`, and three one-dimensional blocks whose terminal images
are the three lines in `k^2`.  Each block is individually repairable, but
every functional kills one of the three lines.  The formal product becomes
nonvanishing over a finite extension, as above.

## The Hall--Rado boundary

Fix one block and assume every active multiplicity is one.  Write

```text
Lambda_alpha:V->K_alpha,
U_alpha=image(Lambda_alpha^*)<=V^*.
```

The rows of `phi_alpha Lambda_alpha` can be chosen arbitrarily from
`U_alpha`.  Rado's vector-space transversal theorem therefore gives the
exact criterion

```text
dim sum_(alpha in I) U_alpha
 >=sum_(alpha in I)t_alpha
```

for every subset `I` of the active endpoints.  Equivalently,

```text
rank(pr_I Lambda)>=sum_(alpha in I)t_alpha.
```

For several blocks over an infinite field, imposing this criterion
separately on every block is sufficient for a common repair by the
determinant-product argument.

For repeated endpoints, allowing a different quotient map in every copy
gives analogous Rado inequalities, but they are only necessary.  The same
endpoint map must act in all copies.  This distinction is essential.

Indeed, with one endpoint and `T=k`, any linear matrix space

```text
M<=Hom(V,Q)
```

arises from a terminal contraction.  Take `K=M^*` and let
`Lambda:V->Q tensor K` be the universal evaluation tensor.  Then

```text
(1_Q tensor phi)Lambda
```

runs through `M` as `phi` runs through `K^*=M`.  Thus repair includes the
general commutative-rank problem.

The three-dimensional space of alternating `3 x 3` matrices is an explicit
warning in every characteristic.  All its matrices are singular, while no
subspace is shrunk by the matrix space.  Hence even the exact
noncommutative-rank inequalities do not characterize repair in this range.
Any stronger general criterion must use special homological structure of
resolution-origin contractions.

## Tor coalgebra and Yoneda multiplication

Let `E=B/J(B)`.  In the beginning of a minimal `B`-resolution, write the
arrow lifts in the first differential as `u_mu` and the entries of the
second differential as `a_(nu,mu)`.  A semisimple vector
`x=(x_nu)` in `Omega_B^3(S_s)` has a reduced-bar representative

```text
c(x)=sum_(nu,mu)
 x_nu | a_(nu,mu) | u_mu.
```

The ordinary products cancel because `x` is a third syzygy.  Deconcatenating
after two radical factors gives

```text
sum_mu
 [sum_nu x_nu tensor_B a_(nu,mu)] tensor [u_mu].
```

The first factor in brackets is exactly the minimal-relation class
`z_mu(x)` from Claim 192.  Therefore the fixed map `Lambda` is, up to the
harmless tensor-order convention, the `(2,1)` component

```text
Tor_3^B(E,E) -> Tor_2^B(E,E) tensor_E Tor_1^B(E,E).
```

Finite-dimensional duality turns this coalgebra component into Yoneda
multiplication.  In the thread's chronological left-module convention, its
endpoint block is

```text
Ext_B^1(S_s,S_l) tensor Ext_B^2(S_l,S_r)
 -> Ext_B^3(S_s,S_r),
alpha tensor beta |-> beta composed with alpha.
```

Different algebra-order conventions display the two factors in the reverse
order; this does not affect rank or invertibility.

For a no-new-arrow extension, dualizing Claim 192's exact sequence

```text
Tor_2^A(E,E) -> Tor_2^B(E,E) -> T -> 0
```

gives

```text
0 -> T^* -> Ext_B^2(E,E) -> Ext_A^2(E,E).
```

Thus the image

```text
L_(r,l)=image[(e_rTe_l)^* -> Ext_B^2(S_l,S_r)]
```

is exactly the kernel of the displayed Ext map and has dimension
`t_(r,l)`.  The dual of the repair block is consequently

```text
direct sum_l
 Ext_B^1(S_s,S_l) tensor L_(r,l)
 -> Ext_B^3(S_s,S_r).
```

It is an isomorphism exactly when the original repair block is.

## Rank-three consequences

For Claim 186, fix a right endpoint `r` and take

```text
K_l=e_rK_Be_l,   T_l=e_rTe_l,
Q_(s,l)=k^(R(s,l)),
V_s=Omega_B^3(S_s)_r.
```

Endpoint choices for distinct `r` are independent.  The determinant
identity

```text
dim V_s=D_(s,r)=sum_l R(s,l)t_(r,l)
```

is exactly the required source-target balance.

For singleton peak sets, put

```text
h=R(r,l),   t=dim e_rTe_l.
```

There is one endpoint and one block,

```text
det C(B)=-(ht+1),   degree f=ht.
```

The following reductions are exact.

- If `h=1`, repair exists if and only if
  `Lambda:k^t->e_rK_Be_l` is injective.
- If `t=1`, repair is ordinary nonsingularity of an `h x h` linear matrix
  space.
- If `dim e_rK_Be_l=t`, repair exists if and only if every fixed
  `Lambda` is an isomorphism.
- In the Hom-finite boundary `ht=1`, one has `h=t=1`,
  `det C(B)=-2`, and repair exists exactly when one terminal
  minimal-relation vector is nonzero.  Equivalently, the periodic
  `Ext_B^3(S_r,S_r)` class must be a nonzero product of the return-arrow
  `Ext^1` class with the selected `Ext^2` relation class.

If there is one left peak and two right peaks, fixing `r` gives at most two
blocks sharing the same endpoint quotient.  When both return-arrow
multiplicities are one, injectivity of the two contractions is sufficient
over every field: any two equal-dimensional subspaces have a common
complement.  If there is one right peak and two left peaks and both
multiplicities are one, the single repair block is governed exactly by the
two-endpoint Hall--Rado inequalities.

## Canonical implications

- Shared Hochschild parameters do not produce a new obstruction over an
  infinite field or after a finite scalar extension.  Each individual
  terminal determinant is the correct object.
- Dimension-only relation capacities are exact only in the nonrepeated
  Hall--Rado range.  General repeated-endpoint repair is a commutative-rank
  problem and needs multiplication-sensitive information.
- The terminal maps should be studied intrinsically as restricted Yoneda
  products, not as matrices attached to arbitrary cocycle representatives.
- The sharp Hom-finite negative boundary has become a single-vector
  question: decide whether its period-three class can be a decomposable
  `Ext^1 Ext^2` product under the negative complementary-minor geometry.
