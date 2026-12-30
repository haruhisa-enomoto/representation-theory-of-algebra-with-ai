Date: 2026-09-07T20:28:07+09:00
Agent: Codex
Status: proved/agent; the full normed-basis construction remains open

# Primitive returns, cyclic corners, and a forest reduction

## 1. Setting and conclusions

Let A0=kP be the categorically graded companion of a basic
representation-finite algebra over algebraically closed k. The field
may have any characteristic. We use its normed homogeneous ray basis,
write R_x=k[rho_x]/(rho_x^N_x), and compose left to right.
A whole Hom bimodule is called bitransit when it is cyclic under
both endpoint rings. For its top generator f:x->y this means
rho_x f=f rho_y whenever its dimension is at least two.

We prove the following uniform statements.

1. If A0(x,y) is bitransit of dimension at least two and has a
   nonzero reverse product, its two whole Hom generators f,g satisfy
   f g=rho_x and g f=rho_y. A higher minimal return would give a
   four-point crown in a representation-finite incidence quotient.
2. For N_x>=3 let S_x consist of x and the objects y admitting
   such a bitransit return with x. The full corner on S_x is a
   cyclic Nakayama algebra. Distinct sets S_x are disjoint or equal.
3. Every positive filtered form with grading A0, including the
   original algebra, has a normed path basis on each of these corners.
   Its local generators make every endpoint action within that corner
   agree exactly. These choices can be made simultaneously.
4. If c_x(h)=h(rho_x) is primitive in the integer weight dual,
   every nontrivial factorization of rho_x passes through S_x.
   Retaining one high-endomorphism vertex from each of any collection
   of such corners produces a full corner with one ordinary loop at
   every retained vertex and a forest of ordinary arrows between them.

The last assertion applies in particular to corners of residual
character chi_Gamma. It concerns the specified full corner. It does
not assert that arbitrary transport between the original corners has
already been normalized or that deleting their other vertices loses
no information.

## 2. The four-point obstruction

We use the elementary finite grading cover from
[the endpoint-action restriction](2026-09-07-195534-unequal-endpoint-actions-land-in-the-socle.md),
Section 2. If D is the maximum categorical degree, its cover modulo
an integer m>2D is finite, thin, and representation-finite. The
faithful quotient of each of its thin projectives is an incidence
algebra of a representation-finite poset. Comparisons between support
vertices whose displayed degrees lie in [0,D] use their actual
integer degrees, without wraparound.

Such a poset cannot have a full subposet with two incomparable
lower vertices and two incomparable upper vertices, with all four
lower-to-upper comparisons. Its incidence algebra has an infinite
family of bricks: put k at each vertex, set three arrow maps to
one and the fourth to lambda in k*. Endomorphisms are common scalars.
The product ratio around the square is invariant under vertex
rescaling, so distinct lambda give nonisomorphic modules. A full
subposet is an idempotent corner, whose induction is fully faithful.
This contradicts representation-finiteness. We refer to this fixed
four-point subposet as the crown below.

## 3. A bitransit return reaches the primitive generator

Let x!=y, and let f generate the whole bitransit A0(x,y), of
dimension at least two. Set d=g(rho_x)=g(rho_y) and e=g(f).
Suppose f A0(y,x) is nonzero, and let a be its least occurring
endomorphism exponent. Choose a homogeneous g_0 with

```text
f g_0=rho_x^a,      a>=1.                            (1)
```

If a>=2, in the faithful quotient of the projective at (x,0)
consider the four support vertices

```text
(x,d), (y,e);             (x,a d), (y,e+d).          (2)
```

They are all present because rho_x^a and rho_x f are nonzero.
The first two are below both of the last two: use powers of
rho_x, the generator f, the return g_0, and rho_y.

There is no comparison (x,d)->(y,e), since it would require a
Hom element of degree e-d below the whole generator f. A comparison
in the reverse direction surviving on this projective would give
a return of exponent one, contradicting minimality of a. Likewise
there is no comparison (x,a d)->(y,e+d), which would require degree
e+(1-a)d below f. The reverse comparison would give a return of
exponent a-1. Thus (2) is the forbidden crown. It follows that a=1.

Choose g with f g=rho_x. Since rho_x f is nonzero,
f(g f)=rho_x f implies g f!=0. Its categorical degree is d,
so g f=rho_y in the normed homogeneous basis. Consequently

```text
f g=rho_x,   g f=rho_y,   g rho_x=rho_y g.            (3)
```

The chosen g is the whole Hom generator. Indeed if it were a
positive endpoint power of a larger ray, multiplying by f and
using bitransitivity would express rho_x as that positive power
times a nonidentity return. The only possible smaller return would
be an identity between distinct primitive objects, which is impossible.
Equation (3) then makes its whole Hom bimodule bitransit too: its
two radical actions agree; if both vanish its dimension is one.

The lengths l_xy,l_yx satisfy the useful bounds

```text
max(N_x,N_y)-1 <= l_xy,l_yx <= min(N_x,N_y).          (4)
```

For example rho_x^(N_x-2) f g=rho_x^(N_x-1)!=0 gives
l_xy>=N_x-1, and the other bounds follow by symmetry. In particular
|N_x-N_y|<=1. If N_x>=3, both Hom spaces in (3) have dimension
at least two, so this return relation is symmetric at x and y.

## 4. The factorizations of one generator form a chain

We need a slightly more general observation. Fix an object x and
a collection of distinct objects y with whole bitransit generators
f_y:x->y and g_y:y->x satisfying

```text
f_y g_y=rho_x,  g_y f_y=rho_y,  rho_x f_y!=0.         (5)
```

In the thin projective quotient put Y=(y,g(f_y)) and
Y^+=(y,g(f_y)+d). Both occur in its support. For two objects
y,z all four comparisons from Y,Z to Y^+,Z^+ occur: the diagonal
ones use the local generators, and the crossed ones use g_y f_z
and g_z f_y. Their actions are nonzero, since for example
f_y g_y f_z=rho_x f_z!=0.

Comparability of Y and Z is equivalent to that of Y^+ and Z^+,
in the same direction. One implication follows by multiplying the
surviving action by rho_x. Conversely, a surviving translated map
gives rho_x f_y h=rho_x f_z; homogeneous ray cancellation gives
f_y h=f_z. If Y and Z were incomparable, their translates would
also be incomparable and these four points would be a crown.
Thus the Y form a chain.

All g(f_y) lie strictly between 0 and d, since their reverse
generators are nonidentity and f_y g_y=rho_x. Distinct objects
cannot have the same position: a comparison would then have degree
zero between different primitive objects. Order the collection as
y_1,...,y_t along this chain.

If y_i precedes y_j, its comparison is a map h_ij satisfying

```text
f_i h_ij=f_j,             h_ij g_j=g_i.              (6)
```

The first equality is the faithful projective action. The second
follows by multiplying by f_i and using nonzero ray cancellation.
The map h_ij is the whole Hom generator: a positive endpoint power
in it would make f_j a proper deeper ray, contrary to its choice.
Both its endpoint actions are nonzero, since their products with
f_i are rho_x f_j!=0; their equal degrees make them equal. Hence
h_ij is bitransit of dimension at least two.

The reverse whole generator is

```text
h_ji=g_j f_i,
h_ij h_ji=rho_i,          h_ji h_ij=rho_j.           (7)
```

Primitivity of the two displayed products makes h_ji the whole
generator by the same argument as in Section 3. It is bitransit,
possibly of dimension one. These assertions concern whole Hom
spaces in A0, not Hom spaces of a quotient.

## 5. The cyclic corners and their disjointness

Take the collection in Section 4 to consist of all return partners
of x with bitransit outgoing Hom dimension at least two. Its full
corner, including x, is generated by the cyclic sequence

```text
x -> y_1 -> ... -> y_t -> x,
f_1, h_12, ..., h_(t-1,t), g_t.                     (8)
```

Every forward simple path is the corresponding whole Hom generator
by (6) and cancellation. Every wraparound simple path is its whole
generator by (7). Their full cycles at the vertices are exactly the
rho_v. Thus every ray is one of these paths followed by a power of
its cycle. Distinct nonzero paths with the same endpoints are distinct
powers in a uniserial ray chain. There are only monomial zero-path
relations. The full corner is therefore a cyclic Nakayama algebra.
For an empty collection it is simply the truncated-polynomial local
ring at x, with its one-loop presentation.

For N_x>=3, (4) shows that the collection is precisely all objects
with a bitransit nonzero return with x. Denote the set including x
by S_x. If y in S_x also has N_y>=3, then S_x=S_y. Indeed the
cyclic presentation gives primitive bitransit returns between any
two objects of S_x; their outgoing Hom dimension at y is at least
N_y-1>=2 by (4), so S_x is contained in S_y. Interchanging x and
y gives the converse.

Two such sets cannot meet only at a lower-endomorphism object z
without being equal. If z belongs to S_x and S_y, the reverse
factorizations at z through x and y have outgoing Hom dimensions
at least N_x-1 and N_y-1, hence at least two. Apply Section 4 to
this two-element collection at z. Equations (6)–(7) give primitive
bitransit returns between x and y, so the preceding paragraph gives
S_x=S_y. The distinct S_x for N_x>=3 are consequently disjoint.
They contain every vertex with N_x>=3 and may also contain some
vertices with N_x=2.

## 6. Normalizing these corners in the original algebra

Let A' be any positive filtered form with grading A0. Restrict to
S=S_x. Its induced filtration has grading the cyclic Nakayama
corner from Section 5. Choose arbitrary lifts, with the prescribed
leading values, of the cyclic arrows in (8).

Each nonzero path of the graded corner lifts to a product with its
prescribed leading ray. These products are a basis by the finite
filtration. If a cyclic path p is zero in the graded corner, every
longer parallel cyclic path is also zero. All nonzero paths with
its endpoints are therefore shorter and have strictly smaller
categorical degree. The endpoint filtration in degree g(p) is zero.
The product of its lifted arrows lies in that filtration piece,
and hence is literally zero in A'.

Thus the lifted arrows satisfy exactly the same monomial path
relations. Their nonzero path products give a normed multiplicative
basis and an isomorphism

```text
e_S A' e_S = e_S A0 e_S
```

with the prescribed leading identity. In particular define each
local generator by the full cyclic product at its vertex. Cyclic
concatenation then gives exact equality of the two endpoint actions
on every Hom space within S, at all orders. This includes the
original algebra, not just its graded companion or a first-order form.

The basis contains the primitive identities and one representative
of every ray on this corner. It is adapted both to the corner's
radical powers and to the intersections with two-sided ideals of
the original algebra: every endpoint ideal intersection is one
member of its uniserial ray chain.

The sets S_x are disjoint, so these choices can be made simultaneously.
Rechoosing endpoint generators with the same leading values does not
disturb the earlier unequal-power socle normalization: every extra
power acts as zero on those socle actions. One-sided bases on the
remaining Hom spaces can then be chosen with the new generators.
Products between different corners have not been normalized.

## 7. Primitive characters detect all factorizations of the return

Let N_x>=3 and assume c_x is primitive in the integer weight dual L.
Suppose homogeneous nonidentity rays f:x->y and g:y->x satisfy
f g=rho_x. Since rho_x^2!=0, both rho_x f and g rho_x are nonzero.
It follows that g f is nonzero; write it as rho_y^a. Integral
ray weights give

```text
c_x=ell(f)+ell(g)=a c_y.
```

Primitivity forces a=1 and c_y=c_x. Associativity gives
f rho_y=rho_x f and g rho_x=rho_y g, both nonzero. The whole
Hom spaces are bitransit: each has a generating endpoint; the other
nonzero homogeneous action has the same generator degree and hence
is its first power. The rays f,g are whole generators, since a
proper power in either would give a smaller nonidentity return
than rho_x. Their Hom dimensions are at least N_x-1>=2.
Consequently y belongs to S_x.

The same containment holds for arbitrary factors whose product has
a nonzero rho_x coefficient: expand them in the homogeneous ray
basis and choose one pair contributing to that coefficient. In
particular it holds for any literal factorization of rho_x.

This proves that every nontrivial factorization of rho_x uses its
own S_x. For a residual parameter, c_x=chi_Gamma is primitive by
the projective-support theorem, so the assertion applies directly.

Choose one vertex with N_x>=3 from each of any collection of these
disjoint corners having primitive character, and take the full
corner on the chosen vertices. Its rho_x is an ordinary quiver
loop: it cannot lie in radical square, because a homogeneous product
contributing to it would factor it through another retained vertex,
which Section 7 excludes. A product through x itself uses at least
the second power of rho_x. The one-dimensional leading ray space
also excludes obtaining rho_x by a sum without such a product.

## 8. Ordinary arrows between retained roots form a forest

Here is a general elementary fact. If a basic representation-finite
algebra has an ordinary loop at every vertex, then the undirected
graph of its ordinary arrows between distinct vertices is a forest,
including the prohibition on parallel or oppositely directed pairs.

Pass to its radical-square-zero quotient. In the separated graph
there are vertices v^+,v^- and an edge u^+--v^- for each arrow
u->v. Retain one loop edge v^+--v^- at every vertex. Contracting
these matching edges produces the undirected graph of the other
arrows and preserves its cycle rank. A cycle among those arrows
would therefore produce a cycle in the separated graph.

Such a cycle gives an infinite family of indecomposable modules,
without a representation-type classification. Put a one-dimensional
top or radical space at each plus or minus vertex of the cycle,
let all its arrow maps be nonzero scalars, vary their alternating
product ratio, and set the other arrows to zero. All products of
two radical maps are zero, so these are modules of the quotient.
Their top and radical are intrinsic. Endomorphisms induce a common
scalar along the connected cycle; the kernel of this scalar map
consists of maps from top to radical and has square zero. Their
endomorphism rings are therefore local. The cycle ratio is preserved
by isomorphisms, giving infinitely many isomorphism classes. The
same argument covers a pair of parallel separated edges.

This contradicts finite representation type. Applying the fact to
the full corner in Section 7 gives the claimed forest of arrows
between its retained vertices. Their local rings have one radical
generator, so there is exactly one ordinary loop at each.

## 9. What this changes in the basis problem

All endpoint transport internal to the disjoint cyclic corners is
now normalized in the original algebra at every order. The previous
triangle conditions alone were insufficient to express this fact;
the primitive-return factorizations supply the additional constraints.

For residual characters, choosing one high-endomorphism vertex from
each such corner also gives a forest of ordinary arrows between
the retained vertices. This is a structural reduction, not a proof
that every remaining transport equation is a tree equation: morphisms
between the original corners can factor through deleted vertices,
and products involving non-bitransit Hom spaces still need attention.
Nor does the argument prove that every residual component has a
projective witness with N_x>=3 or N_x>=4.

The remaining goal is still to construct the full basis, equivalently
to complete a sufficient normalization and nonvanishing argument
for the independent middle families. The results here do not assert
their missing nonvanishing. All proofs use elementary grading covers,
endpoint chains, and two explicit cycle families. No cleaving diagram,
covering classification, old marked-form theorem, or computation enters.

## Canonical implications

Bitransit returns are primitive, their relevant factorizations form
chains, and the resulting disjoint full corners are cyclic Nakayama
algebras with normed bases in every positive filtered form. Their
endpoint normalizations are compatible at all orders. Primitive
characters then give a forest reduction on selected corner vertices.
Transport between the original corners and the full multiplicative
construction remain open. The active goal is unchanged.
