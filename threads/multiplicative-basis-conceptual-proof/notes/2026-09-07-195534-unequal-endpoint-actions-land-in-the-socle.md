Date: 2026-09-07T19:55:34+09:00
Agent: Codex
Status: proved/agent; the full multiplicative-basis goal remains open

# Unequal endpoint actions land in the socle

## 1. The uniform restriction

Let A be basic and representation-finite over an algebraically closed
field k, in any characteristic. Let A0=kP be its categorically graded
projective companion, with grading g. Endpoint rings are truncated
polynomial rings, endpoint bimodules are uniserial and cyclic on at
least one side, and each homogeneous endpoint space has dimension at
most one. We use the normed homogeneous ray basis of A0.

For distinct objects x,y suppose that A0(x,y) is cyclic on the left,
and write its whole basis as

```text
f, rho_x f, ..., rho_x^(l-1) f.
```

Here f generates the entire endpoint bimodule, not just a proper
subbimodule. If the right radical generator acts nontrivially, write

```text
f rho_y = rho_x^a f,       1 <= a < l.                (1)
```

Then

```text
a>=2 implies l=a+1.                                 (2)
```

Thus a nonzero action by the weaker endpoint is a socle action.
Otherwise both endpoints generate the bimodule, and a=1. The analogous
assertion holds with left and right interchanged. A weaker endpoint
may also annihilate the bimodule.

The proof uses one fixed seven-point incidence category, with an
explicit infinite family of bricks. It does not use a classification
of representation-infinite categories, a contour theorem, or cleaving
diagrams. The categorical grading cover is justified directly from
the already realized graded indecomposable modules.

The restriction has an immediate deformation consequence. In any
positive filtered form with grading A0, choose the endpoint generators
with their prescribed leading values and use powers at a generating
endpoint to choose each whole Hom basis. Every unequal-power endpoint
action is then exactly (1), with no higher terms. Only the actions
between bimodules cyclic on both sides can retain nonlinear transport.

## 2. A finite thin grading cover

Put D=max{g(r):r a nonzero ray of A0}, and choose an integer m>2D.
The cyclic grading cover B has objects (x,j), j in Z/m, and

```text
B((x,i),(y,j)) = direct sum_(q congruent to j-i mod m) A0(x,y)_q.
```

Composition is that of A0 on the homogeneous summands. Since m>D,
each Hom space has dimension at most one. The cover is finite and
basic. It is representation-finite, for the following direct reason.

Every indecomposable A0-module has its normalized integer grading
from the graded module realization of C. Reduce that grading modulo
m to get a B-module lift. Let F_! denote fibre sum and F^* fibre
pullback. The literal block decompositions give

```text
F^* F_! U = direct sum_(j in Z/m) shift_j U,
F^* M_i   = direct sum_(j in Z/m) shift_j M_i^graded.  (3)
```

A chosen lift M_i^graded is indecomposable because its fibre sum is
M_i. For an indecomposable B-module U, decompose the finite A0-module
F_!U into the finitely many M_i and apply (3). The first identity
makes U a summand of a finite sum of shifts of their chosen lifts.
Krull–Schmidt makes U one of those shifts. There are only finitely
many choices. No averaging over the cyclic group is used, and m
need not be invertible in k.

For X=(x,0), consider the right projective B(X,-). It is thin.
Its faithful quotient B/ann B(X,-) is an incidence algebra of a
finite poset. Indeed each surviving Hom space embeds into the
maps between two one-dimensional values of this module. Surviving
composable maps have nonzero composite, and the module action
normalizes all scalar coefficients. There are no nontrivial
isomorphisms between distinct surviving objects: B is basic and
all off-diagonal maps belong to its radical. Thus the resulting
relation on objects is a partial order.

This incidence algebra is representation-finite, as a quotient of
B. Every full subposet has a representation-finite incidence algebra
too: induction from an idempotent corner is fully faithful. We use
this for one particular seven-point subposet.

## 3. A short return through the other endpoint is impossible

Assume toward a contradiction that a>=2 and l>=a+2. Put
d=g(rho_x) and e=g(f). Equation (1) gives

```text
g(rho_y)=a d.                                       (4)
```

We first show that no homogeneous g_0 in A0(y,x) can satisfy

```text
f g_0 = rho_x^b,      1<=b<=a+1.                    (5)
```

If it did, f g_0 f=rho_x^b f would be nonzero because b<l.
Consequently g_0 f is a nonzero endomorphism of y, of categorical
degree b d. Its degree is a positive multiple of a d by (4), so
b=a in the indicated range. On the other hand g_0 rho_x f is
an endomorphism of y of degree (a+1)d. That is not a multiple of
a d; hence it is zero. Associativity would then give

```text
0 = f(g_0 rho_x f) = (f g_0)rho_x f
  = rho_x^(a+1)f != 0,
```

a contradiction. The case b=0 cannot occur either, since x and y
are distinct primitive objects and their cross maps are radical.
All products here are homogeneous, so this also excludes every
nonzero scalar multiple of a power in the stated range.

## 4. The seven-point subposet

In the faithful projective quotient from Section 2, use these objects:

```text
X_i=(x,i d),             i=0,1,a,a+1,
Y_j=(y,e+j d),           j=0,1,a.
```

Each is in the support: its value is respectively generated by
rho_x^i or rho_x^j f. All displayed integer degrees lie between
0 and D, because these elements are nonzero. Since m>2D, Hom
comparisons among these objects use exactly the displayed integer
degree differences; no wraparound introduces another homogeneous
component. The seven objects are distinct.

The X_i form a chain in their displayed order. A map X_i->Y_j
survives exactly when i<=j: it is given by rho_x^(j-i)f, and its
action sends rho_x^i to rho_x^j f. There is no such map for j<i
because f is the generator of the entire Hom bimodule. Among the
three Y_j, the only strict comparison is Y_0<Y_a, by (1) and (4).
A map Y_j->X_i could survive only if its composition with
rho_x^j f were rho_x^i. Its projected map g_0 would satisfy
f g_0=rho_x^(i-j), with 0<=i-j<=a+1. Section 3 excludes this.

Relabel X_0,X_1,X_a,X_(a+1) as u_0,u_1,u_2,u_3 and
Y_0,Y_1,Y_a as v_0,v_1,v_2. The full subposet therefore has
exactly the following generating comparisons:

```text
u_0 < u_1 < u_2 < u_3,
u_0 < v_0 < v_2,
u_2 < v_2,
u_1 < v_1.                                         (6)
```

Its incidence algebra has one independent commuting relation,
between the two paths from u_0 to v_2. This description is the
same for every a>=2.

Here is an infinite family of bricks for (6). For each lambda in k
put k^2 at u_1 and u_2, and k at all other vertices. Take the map
u_1->u_2 to be the identity. The other covering maps are

```text
u_0->u_1 : column (1,0),
u_2->u_3 : row (1,1),
u_1->v_1 : row (1,lambda),
u_2->v_2 : row (1,0),
u_0->v_0 : 1,
v_0->v_2 : 1.                                      (7)
```

Both paths from u_0 to v_2 have composite one, so this is a
representation. An endomorphism has the same matrix T at u_1,u_2.
The column (1,0), row (1,0), and the two scalar identity maps
force T=diag(alpha,delta), with the same alpha at u_0,v_0,v_2.
The row (1,1) then forces delta=alpha and the same scalar at u_3.
The row (1,lambda) forces the remaining scalar at v_1 to equal
alpha. Its endomorphism ring is therefore k.

The same equations for an isomorphism between the representations
at lambda and mu force T=alpha identity with alpha nonzero.
The rows (1,lambda) and (1,mu) then force lambda=mu. Thus (7)
is an infinite family of pairwise nonisomorphic indecomposables,
contradicting the representation-finiteness of this full subposet.

This proves l<=a+1. Nonzero action in (1) also requires l>=a+1,
so (2) follows. The proof is valid in every characteristic.

## 5. Normalizing the endpoint actions in a filtered form

Let A' be any positive filtered form with grading A0, including the
given A. By the positive-deformation and ray-comparison theorems,
it has the same ray chains. Choose lifts r_x of the normed primitive
endomorphism generators rho_x. The powers

```text
1_x,r_x,...,r_x^(N_x-1)
```

are the whole basis of the endpoint ring, and r_x^N_x=0. This
follows directly from its truncated-polynomial structure and the
prescribed leading generator.

For each whole Hom bimodule choose an endpoint that generates its
radical in A0, and choose a lift f' of its top ray. If this is the
left endpoint, the powers r_x^j f', 0<=j<l, are a basis, with the
prescribed leading ray values. They normalize all actions of that
endpoint, simultaneously with the already chosen endpoint ring basis.
Use the analogous right powers when the right endpoint is selected.

In the left-generated case write the remaining endpoint action as

```text
f' r_y = sum_(j=0)^(l-1) a_j r_x^j f'.              (8)
```

If its ray action is zero then its literal action is zero. Indeed
a zero product with an endpoint generator would put f' r_y in
the submodule generated by f' r_y^2; Nakayama forces it to vanish.
If its leading action is (1), then a_j=0 for j<a, a_a=1, and
only terms with j>a could remain. When a>=2, (2) leaves no such
term. Hence (8) is exactly r_x^a f'. The only remaining possibility
for nonlinear endpoint transport is a=1, when the bimodule is
cyclic on both sides.

These statements also hold over the polynomial one-parameter mesh
families used in the projective-support theorem. The powers have a
triangular leading basis and therefore give a free polynomial basis.
All fibres have the same rays. Relations asserted to vanish hold in
every scalar fibre and hence polynomially. The construction preserves
the full lattice grading when the chosen lifts are homogeneous for it.

This is a simultaneous normalization of the local rings and of all
one-sided Hom bases. It is not yet a normalization of products between
two general Hom spaces.

## 6. The remaining first-order endpoint transport

Now assume characteristic two and fix a residual character chi=chi_Gamma.
Use its homogeneous one-parameter form, and work modulo T^2 after
the choices in Section 5. For a bimodule cyclic on both sides, the
two endpoint characters are equal. A first-order term in (8) must
satisfy chi=(j-1)c_x. Primitivity of chi forces j=2 and c_x=chi.
Thus the only possible remaining endpoint correction is

```text
f_xy r_y = r_x f_xy + T lambda_xy r_x^2 f_xy,
c_x=c_y=chi,  dim A0(x,y)>=3.                        (9)
```

The unequal-power case has already been removed by the uniform
restriction, including at all higher orders. A zero weaker action
stays zero. If the common endpoint character in the two-sided cyclic
case is not chi, there is no first-order correction of this weight.

The generator changes preserving the chosen leading values are
r_v -> r_v+T b_v r_v^2 at vertices with c_v=chi. Equation (9) gives

```text
lambda_xy -> lambda_xy + b_y-b_x.                    (10)
```

Changing the top Hom representative by
f_xy -> f_xy+T a_xy r_x f_xy does not change lambda_xy: its
contribution is the same on the two leading sides of (9). Thus
these coefficients are endpoint-transport data, up to the vertex
changes (10), rather than removable choices of top Hom vectors.

For composable such morphisms r:x->y and s:y->z with
rho_x^2 r s nonzero in A0, associativity gives

```text
lambda_xz=lambda_xy+lambda_yz.                       (11)
```

To check this, expand (r s)r_z=r(s r_z) with (9) twice and compare
the coefficient of r_x^2 r s. The Hom space from x to z is also
cyclic on both sides; its generator has the same transport coefficient
as any of its powers for which the displayed second deeper ray remains
nonzero. For x=z use lambda_xx=0, because the normalized local ring
is commutative. Equation (11) then gives the corresponding two-edge
condition.

Equations (10)–(11) give a finite graph formulation of this remaining
part. Put an oriented edge x->y for each two-sided cyclic whole Hom
space of dimension at least three with c_x=c_y=chi, and attach the
triangle relations (11), including two-edge cells when x=z. The
actual lambda is a one-cocycle on this complex. All these endpoint
actions can be normalized at first order exactly when its class is
a vertex coboundary. No assertion that every cocycle is realizable,
or that this first cohomology group vanishes, is made.

## 7. Consequences for the active basis construction

There are no nonlinear corrections to unequal endpoint actions.
This removes the possible even-power ramification defect that an
abstract uniserial bimodule would allow in characteristic two.
The removal follows from finite representation type through the
single family (7), rather than a list of ray configurations.

For a residual parameter, the remaining endpoint issue is now the
transport (9) between equal-character projectives. Even after solving
it, products of general Hom representatives still require normalization
or conversion to the integrated middle-insertion cocycles of the
[independent-family theorem](2026-09-07-192501-independent-middle-families-and-a-linear-marking-criterion.md).
That theorem's nonvanishing criterion is not proved here.

The proof uses only the established graded module realization,
homogeneous endpoint chains, elementary grading covers, and the
explicit linear maps (7). No external representation-type criterion
or old normalization theorem is retained. No computation is used.

## Canonical implications

The endpoint-normalization problem has a new uniform restriction:
a nonzero unequal-power action on a whole Hom bimodule lands in its
socle. All such actions are rigid in the filtered forms under study.
First-order endpoint corrections for one residual parameter remain
only on two-sided cyclic Hom spaces between projectives of its exact
character, with the explicit vertex-gauge law (10). The full normed
basis goal remains active and open.
