Date: 2026-09-07T21:05:01+09:00
Agent: Codex
Status: proved/agent; selected-corner theorem, with the full basis goal open

# Endpoint and ray normalization in primitive-character forest corners

## 1. The selected corner and the conclusion

Let A0=kP be the categorically graded companion of a basic
representation-finite algebra over algebraically closed k. Write
R_x=k[rho_x]/(rho_x^N_x), and compose from left to right. Fix one
primitive character chi in the integer weight dual. From each of any
collection of the disjoint cyclic return corners of
[the primitive-return theorem](2026-09-07-202807-primitive-returns-cyclic-corners-and-forest-reduction.md),
choose one vertex x with N_x>=3 and c_x=chi. Let e be the sum of
these identities and set B0=e A0 e.

That theorem says that B0 is representation-finite and its ordinary
quiver has one loop rho_x at each vertex; the arrows between distinct
vertices form an oriented forest, with no parallel or reverse pair.
All its loops have the same positive categorical degree d=chi(g).
Endpoint Hom bimodules and their ray chains are the whole ones in A0.

Let A' be a positive filtered form with grading A0 and set B'=e A' e.
In particular A' may be the original algebra. The previously proved
positive-deformation and projective-ray comparisons apply to the full
A', so its endpoint chains and initial rays agree with those of A0.
We do not assume that an arbitrary filtered deformation of the smaller
B0 has this property without that full-algebra hypothesis.

We prove, in every characteristic, that B' has a ray-labelled basis
with prescribed leading values such that:

1. all its endpoint actions have their exact graded power formulas;
2. every nonzero P-product is a product of the corresponding basis
   elements with coefficient one;
3. a correction to a zero P-product can have output only in a
   one-dimensional whole Hom space.

Consequently this is a proportional multiplicative basis: every product
is zero or a scalar multiple of one basis element. In characteristic
two the split F2 model upgrades this to a normed multiplicative basis
of the selected corner of the original algebra, allowing the leading
rescalings in the binary normal form. It contains its primitive
identities, represents every nonzero ray once, and is adapted to the
intersections with every two-sided ideal of the original algebra.

The selection of vertices is essential to the scope. This does not
yet extend the basis to all original objects, identify all markings of
the middle family, or settle the full characteristic-two theorem.

## 2. A forbidden order of the two one-sided actions

Choose each ordinary nonloop arrow a:x->y from the normed homogeneous
ray basis. It is the top generator of the whole Hom space: a proper
endpoint power would put it in the ordinary radical square. Since
c_x=c_y, if both rho_x a and a rho_y are nonzero they are equal.
Indeed either endpoint generates the uniserial Hom bimodule, and
equality of generator degrees forces the other action to be its
first power; the normed homogeneous basis fixes the coefficient.

Call such an arrow two-sided. An arrow is left-only if rho_x a!=0
and a rho_y=0, right-only if rho_x a=0 and a rho_y!=0, and annihilated
on both sides if both products vanish. These are exhaustive.

There is no directed path in the forest on which a left-only arrow
occurs before a right-only arrow. We prove this with one module family
valid for a path of any length.

Suppose a_1,...,a_n is the intervening directed path, with n>=2,
whose first arrow is left-only and whose last arrow is right-only.
Write its vertices v_0,...,v_n and loops beta_i. Thus the two
products beta_0 a_1 and a_n beta_n are nonzero, whereas
a_1 beta_1 and beta_(n-1) a_n are zero.

Both nonzero products survive the ordinary radical cube. Between
v_0 and v_1 there is only the one nonloop arrow word a_1: a path
cannot leave and return in an oriented forest. A longer parallel
path has at least two loops, hence has categorical degree at least
g(a_1)+2d, strictly above g(beta_0 a_1). Homogeneous relations cannot
put beta_0 a_1 in the radical cube. The same argument works at
the last arrow. Their respective competing two-arrow paths are the
zero weak actions just displayed.

Pass to the radical-cube-zero quotient and kill the vertices off
this path. This preserves those products, since an ordinary path
between their endpoints cannot go through an off-path vertex.
Kill all remaining radical-square components except their spans.
This is an ideal operation: modulo the radical cube, the radical
annihilates the radical square on both sides, and these chosen
subspaces respect the vertex idempotents. The resulting quotient
Q_n has the displayed loops and path arrows, with exactly

```text
beta_0 a_1,             a_n beta_n                         (1)
```

as its nonzero length-two paths, and all length-three paths zero.
There are no additional relations on the arrows or on (1), by
their independence in radical/radical-square and radical-square/
radical-cube respectively.

Here is an infinite family of indecomposable Q_n-modules. Put

```text
J = [0 0],             S_lambda = [0 1],     lambda in k*.
    [1 0]                        [lambda 0]
```

At v_0 and v_n put k^2 and let the loop act by J. At every
interior vertex put V_top direct-sum V_soc, with V=k^2, and let
the loop be N(u,v)=(0,u). Set

```text
a_1(u)=(0,u),
a_i(u,v)=(0,u)          for 2<=i<=n-1,
a_n(u,v)=S_lambda u.                                      (2)
```

All the defining zero products hold. The two products (1) act
as u->(0,Ju) and (u,v)->J S_lambda u, both nonzero. The module
has total dimension 4n; the shortest one has dimension eight.

An endomorphism at the two outside vertices, commuting with J,
has matrices U=[[a,0],[b,a]] and W=[[c,0],[d,c]]. At an interior
vertex a matrix commuting with N is [[C_i,0],[D_i,C_i]]. The
first arrow in (2) forces C_1=U; the intervening arrows force
all C_i=U. The last equation W S_lambda=S_lambda U forces
b=d=0 and c=a. Hence every endomorphism is a common scalar
plus matrices with only the blocks D_i nonzero. The latter form
a square-zero ideal. The endomorphism ring is local, so the module
is indecomposable.

For an isomorphism between parameters lambda and mu the last
equation becomes W S_lambda=S_mu U. The same calculation gives
b=d=0, c=a and a lambda=mu a. Invertibility forces a!=0,
and hence lambda=mu. As k is infinite this contradicts finite
representation type of Q_n, a quotient of B0. The prohibited order
is proved, without a representation-type classification.

## 3. Every longer Hom space has a path normal form

Consider a nonzero whole Hom space B0(x,y) of dimension at least
two. Some endpoint generates it, and its radical action on its
top ray f is nonzero. Suppose first that rho_x f!=0.

There is a literal ordinary quiver path representing f: the
homogeneous arrows generate B0, each homogeneous endpoint piece
has dimension at most one, and the normed basis fixes every nonzero
path coefficient. Its nonloop word is the unique oriented forest
path from x to y. All other paths between these endpoints insert
loops in that same word.

If the word has a first arrow which is not two-sided, that arrow
must be left-only. To see this, move an extra initial rho_x across
the preceding two-sided arrows and loops. A right-only or doubly
annihilated arrow would kill it, contrary to rho_x f!=0.

After this first left-only arrow there is no right-only arrow,
by Section 2. Thus every later arrow which is not two-sided
has zero right action. Any inserted loop after the first left-only
arrow can be moved left across the preceding two-sided segment,
until it is killed by the nearest preceding arrow which is not
two-sided. Consequently every nonzero word consists of loops before
the first left-only arrow and the nonloop path. Those initial
loops move to the left endpoint. If all arrows are two-sided,
every loop can likewise be moved to the left endpoint.

It follows that every path between x and y reduces, with coefficient
one, to rho_x^j times the bare nonloop path, or to zero. Since f
is the whole top ray, j=0 for a path representing it. The bare
path itself is therefore f. Its nonzero endpoint powers are the
whole ray chain. The case of nonzero right action is dual: use
the last arrow which is not two-sided, which must be right-only,
and move the surviving loops to the right endpoint.

In particular, if the whole Hom space is cyclic on both sides
and has dimension at least two, every arrow in its nonloop path
is two-sided. Otherwise its first exceptional arrow would be
left-only and its last right-only, violating Section 2 (and a
single arrow cannot have both types).

For x=y the analogous normal form is simply the powers of rho_x.
This uses the absence of nonloop cycles in the forest.

## 4. Exact endpoint normalization in the filtered corner

Choose lifts of the ordinary nonloop arrows with their prescribed
leading rays. Choose leading-normalized generators r_x of the
local rings of B'. Zero weak endpoint actions remain literally
zero: the full-algebra ray comparison and endpoint Nakayama argument
from [the endpoint-action restriction](2026-09-07-195534-unequal-endpoint-actions-land-in-the-socle.md),
Section 5, give this for any representative of the whole top ray.

For a two-sided arrow lift a:x->y, its whole Hom bimodule is
cyclic under both endpoint rings. Its actions give a canonical
isomorphism

```text
R'_x/ann_left(a)  ->  R'_y/ann_right(a),
r_x a = a r_y                                                (3)
```

between the two truncated-polynomial quotients. Each radical
generator of one quotient transports to a radical generator of
the other. The leading value is the prescribed rho_y when the
first has leading rho_x, and such a quotient generator lifts to
a generator of the whole local ring.

The two-sided arrows form a subforest. Start at one vertex of
each of its components and propagate generators by (3), traversing
edges in either direction. Each new vertex has just one previously
imposed constraint, so all two-sided arrow actions agree exactly.
This construction works for different annihilator lengths. It uses
only lifting a generator and inverting a finite truncated power
series with leading coefficient one; it does not divide by any
positive integer or impose a characteristic restriction.

Now use the bare path for every Hom space of dimension at least
two, as in Section 3, followed by powers of its generating endpoint.
The same word reductions hold in B': every equality across a
two-sided arrow is exact, and the weak zero actions are exact.
The lifted bare path is the whole generator because its leading
ray is the top one. Its endpoint powers give a basis of exactly
the known Hom length, so the next power is literally zero.
For a one-dimensional Hom space choose a literal path with its
unique nonzero leading ray. Its lift is the unique element with
that prescribed leading value: there is no higher endpoint layer.
Both radical endpoint actions are zero there.

This normalizes every endpoint action on B', at every order.
In particular the result concerns all whole Hom spaces, not merely
the chosen ordinary arrows.

The generator choices can be made compatible with the already
normalized internal cyclic return corners. At their selected root p,
write a desired generator as r_p=c_p u(c_p), where c_p is the
old full cyclic path and u(0)=1. Multiply the cyclic arrow leaving
p by u(c_p) on its left. The new full cycle at every vertex v
of that corner is c_v u(c_v), by cyclic concatenation. Each new
path is its old path times a unit in its endpoint ring, so it
preserves its ray and the monomial zero relations. The resulting
cyclic path basis is again normed. Disjoint return corners allow
these adjustments simultaneously. No normalization of cross products
through their deleted vertices follows from this compatibility alone.

## 5. Products in this basis

Take two basis elements with composable endpoints. They are literal
paths in the chosen lifts. If their output Hom space has dimension
at least two, their concatenation reduces by Section 4 to its
canonical endpoint-power word or to zero. These are exactly the
word reductions of Section 3, including the known endpoint-chain
nilpotence. Therefore the product equals its graded P-product
with coefficient one, and is zero when that P-product is zero.

If the output space has dimension one and the P-product is nonzero,
the product has its prescribed leading value and hence equals
the one basis element exactly. If that P-product is zero, its
literal product may instead be a scalar multiple of this element.
This is the only remaining kind of correction. In particular a
product never has two nonzero basis coefficients.

The basis contains the identities and one representative of every
ray. For any two-sided ideal I of A', its intersection e_x I e_y
is an endpoint subbimodule, hence a member of the uniserial ray
chain. The power bases just constructed restrict to bases of all
these intersections. Summing over x,y proves adaptation to e I e;
in particular this applies to every ordinary radical power of A'.

## 6. The characteristic-two normed basis on the selected corner

Use [the split-model theorem](2026-09-07-154130-binary-mesh-forms-and-split-prime-field-models.md),
Section 6, for the full A'. Its binary mesh model gives an
object-fixing isomorphism A'≅k tensor_(F2) A'_2. The filtration
on A'_2 has graded projective corner F2 P, as justified also in
[the independent middle-family theorem](2026-09-07-192501-independent-middle-families-and-a-linear-marking-criterion.md),
Section 3: each nonzero homogeneous endpoint space over F2 has
one nonzero vector and every nonzero homogeneous product has
coefficient one. The full binary presentation and its filtration
are defined over F2, not merely its scalar-extended algebra.

Perform Section 4 on B'_2=e A'_2 e. Arrow and endpoint-generator
lifts exist over F2. The quotient-ring transport (3) and every
lift of a transported generator are defined over F2; exactness
and dimensions may be checked after the faithful extension to k.
All the resulting path and power basis elements are therefore
defined over F2. The proportional multiplication assertion of
Section 5 shows that every product is zero or one scalar times
one of these vectors. Its scalar lies in F2, so a nonzero one
is exactly one.

Extending scalars and transporting through the binary-form
isomorphism gives a full normed multiplicative basis on e A' e.
That isomorphism may rescale the original graded ray representatives;
the assertion is existence of the normed ray transversal, not
preservation of an arbitrary preassigned leading rescaling. The
identity, ray, and ideal-adaptation conclusions are preserved.
The compatible internal return-corner adjustments of Section 4
can also be carried out over F2.

The F2 step is sufficient here because Section 5 has already proved
that a product has at most one nonzero coefficient. A prime-field
presentation by itself did not supply that missing assertion for
the original full algebra.

## 7. The remaining extension problem

The selected corner now has the full basis property in characteristic
two, and its endpoint generators extend to compatible normed bases
inside the original cyclic return corners. General morphisms between
their other vertices, and vertices of other characters, remain.
Deleting them was never asserted to be an equivalence.

In particular this argument does not prove that every residual
component has a witness with N_x>=3. Nor does it show that the
explicit middle-insertion cocycles are nonzero on every residual
component. Either a sufficient extension of the present basis or
that nonvanishing theorem would advance the full construction.

The new finite-type obstruction is the single family (2), uniform
in the path length. Together with endpoint chains and the forest
reduction it replaces local arrow-type enumeration in this selected
corner. No cleaving diagram, old marked-form theorem, representation-
type classification, external cohomology table, or computation enters.

## Canonical implications

Selected equal-primitive-character corners admit exact endpoint and
nonzero-ray-product normalization at every order. Only one-dimensional
output spaces can retain zero-ray-product corrections. The established
F2 model then gives a normed basis on the selected corner in every
characteristic-two form, including the original algebra, compatible
with internal cyclic-corner endpoint choices. Extension to the full
original algebra and the active goal remain open.
