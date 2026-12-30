Date: 2026-09-07T19:07:40+09:00
Agent: Codex
Status: proved/agent; normed bases for nonempty markings remain open

# Positive Hochschild classes and projective-loop support

## 1. Results

Let A be basic and representation-finite over algebraically closed k.
Let A0=kP be its categorically graded projective companion, with
P=ray(A), categorical degree g, and normalized graded module
category C. Let H_Z be the lattice of integer ray weights and
L=Hom_Z(H_Z,Z), as in the
[weight-lifting theorem](2026-09-07-183653-canonical-weights-and-marking-polynomials.md).
For an object y with nontrivial radical endomorphisms, let rho_y
be its primitive endomorphism-monoid generator and write

```text
c_y(h)=h(rho_y),     c_y in L.                         (1)
```

The c_y in this note include all such objects, not just active
middle objects of the multiplicative construction.

First, in every characteristic, projective restriction induces a
canonical isomorphism

```text
HH^2(A0)_q = coker D_(q+1)(C),     q>0.               (2)
```

The subscript denotes the internal categorical degree of a
Hochschild cochain. This is an isomorphism of first-order
deformation spaces, proved using module and morphism lifting.
It is not an identification with a ray-preserving subcomplex.

In characteristic two, let I be the residual-component set.
Then (2) and the established exact mesh calculation give

```text
HH^2(A0)_q = direct sum_(Gamma in I, 2s_Gamma=q) k_(chi_Gamma). (3)
```

This also records the characters under all ray-weight gradings.
The characters chi_Gamma form part of an integer basis of L;
in particular each is primitive. Away from characteristic two,
the positive spaces in (2) vanish for these companions.

The second result concerns actual projective support. In
characteristic two define

```text
Y_Gamma={y : c_y=chi_Gamma},
Yhat_Gamma={y : c_y=m chi_Gamma for an integer m>0}.   (4)
```

Then Y_Gamma is nonempty for every residual Gamma. Thus each
residual component requires a projective endomorphism generator
of categorical degree exactly 2s_Gamma. The sets Yhat_Gamma
for distinct Gamma are disjoint.

Consider the one-parameter full mesh form r-t p_Gamma, with
all other component parameters zero, and its projective-corner
family A_Gamma,t over k[t]. There is a homogeneous ray-labelled
basis, a ray transversal in every field-valued fibre, for which
the full corner on the objects outside Yhat_Gamma is constant:

```text
e A_Gamma,t e = e A0 e tensor_k k[t],
e=sum_(y outside Yhat_Gamma) e_y.                     (5)
```

The displayed equality means the basis-preserving algebra
identification constructed below. It does not give a normed
multiplicative basis on the remaining objects of A_Gamma,t.
Nor does disjointness in (4) assert that all multicomponent
deformations are independent on the projective corner: mixed
parameter monomials have not been removed.

## 2. Residual characters are primitive periodic circles

Let K be the augmented mesh walk complex: it has the ordinary
arrows, an edge t_v:tau v->v for each nonprojective row, and
triangles identifying each two-arrow mesh term with t_v.
Let P_0 be its discrete subset of projective vertices.

The [reconstructed walk-complex argument](2026-09-07-120830-scalar-removal-from-normalized-modules.md),
Section 2, applies to this normalized C in every characteristic.
It eliminates the nonperiodic mate chains and contracts their
vertical vertex chains. Each nontrivial periodic tree component
retracts to a circle; the remaining connecting edges attach
these circles and the other vertex pieces along a graph.
Consequently K has the homotopy type of a finite graph. Its
periodic circles form part of an integer basis of H_1(K;Z).

An integer one-cocycle on K is precisely a mesh weight:
its value on t_v is the row weight nu_v and its triangle
equations are w(sigma a)+w(a)=nu_v. The kernel in the
weight-lifting theorem consists precisely of the coboundaries
of object functions vanishing on P_0. Thus that theorem gives

```text
H_Z = H^1(K,P_0;Z).                                 (6)
```

Each connected component of K contains a projective. The elementary
relative chain sequence therefore gives

```text
0 -> H_1(K;Z) -> H_1(K,P_0;Z)
  -> ker(H_0(P_0;Z)->H_0(K;Z)) -> 0.                (7)
```

The outer groups are free abelian, so (7) splits over the
integers and its middle group is free. Evaluation of cocycles
on relative cycles identifies the lattice dual in (6) with
H_1(K,P_0;Z). This can also be read directly by choosing a
spanning forest and paths connecting the marked projective
vertices: the additional relative path coordinates supplement
the ordinary loop coordinates. In particular the periodic
circles remain part of a basis in the relative group.

The character chi_Gamma evaluates a mesh weight on the closed
walk p_Gamma t_(v_Gamma)^(-1). This walk winds once positively
around Gamma's circle. To verify the number, use its original
branching-vertex representative, before the optional move to a
leaf. The diagram automorphism fixes that vertex. In the rooted
repetition, the root-to-root path of length 2s_Gamma+2 advances
by s_Gamma+1 sheets, while t_v advances by one. Their difference
is one deck period s_Gamma, including the reflected D/E cases.
All our residual representatives have this form; there is no
type-A residual coordinate to consider.

It follows that chi_Gamma is exactly that primitive positive
periodic-circle coordinate in the dual of (6). The characters
for different Gamma therefore extend to an integer basis of L.
In particular the conclusion is stronger than the earlier
linear independence supplied by uniform component dilations.
No character weight is being reduced modulo the characteristic.

## 3. First-order projective restriction is an isomorphism

We work with cochains normalized relative to the split vertex
algebra. This computes the ordinary graded HH^2: inserting
the primitive idempotents contracts the complementary parts
of the ordinary bar complex. All maps below fix those idempotents.

A homogeneous degree-q two-cocycle mu on A0 gives the algebra

```text
A_epsilon=A0 tensor k[epsilon]/(epsilon^2),
a*b=ab+epsilon mu(a,b).                              (8)
```

Associativity is exactly the cocycle equation. A change
1+epsilon f, with f of degree q, changes mu by its coboundary.
Thus HH^2(A0)_q is precisely the space of these first-order
deformations modulo such changes.

### Flat first-order mesh presentations

For q>0 and any tuple z_v in C_(q+2)(tau v,v), the completed
presentation r_v-epsilon z_v is flat with associated grading
C tensor k[epsilon]/(epsilon^2). Here is a base-ring justification
from the already proved
[completed perturbation theorem](2026-09-07-154130-binary-mesh-forms-and-split-prime-field-models.md),
Section 4.

First use a polynomial parameter t in place of epsilon. Leading
meshes give an associated-grading quotient of C tensor k[t].
The separated arrow-completed quotient has no terms above the
maximum path degree of C: once its filtration stabilizes it is
zero. Choose paths representing a homogeneous basis of C;
their lifts consequently span over k[t]. At every scalar value
of t the perturbation theorem makes these paths a basis. A
polynomial relation between them would specialize to a zero
relation at every scalar, forcing every polynomial coefficient
to vanish, since k is infinite. They are therefore a free
k[t]-basis. Substituting t=epsilon proves the assertion.

Every positive degree-q first-order deformation of C has one
of these presentations. Lift its arrows and take their mesh
defects. The indicated flat presentation maps to the deformed
category and induces the identity on associated gradings,
so it is an isomorphism. An arrow change
a->a+epsilon f_a changes z by D_(q+1) f. Changing a path
representative of z by an existing mesh consequence merely
changes the relation generators by an invertible first-order
operation. It follows that

```text
HH^2(C)_q = coker D_(q+1)(C).                        (9)
```

### Lifting a deformation of the corner

The [positive extension-vanishing theorem](2026-09-07-163622-positive-deformations-and-a-multiplicative-candidate.md)
gives Ext^n_A0(M_i,M_j)_d=0 for n>=1 and d>=0.
For (8), its degree-q module-action obstruction is therefore
zero in Ext^2(M_i,M_i)_q. Each normalized M_i lifts, and
Ext^1(M_i,M_i)_q=0 makes the lift unique up to a change
1+epsilon u of the required degree. A homogeneous morphism
of degree r>=0 lifts because its obstruction is in
Ext^1(M_i,M_j)_(r+q)=0.

Choose all these lifts. Their Hom spaces are free over the
dual numbers, with reduction C: a chosen lift of every basis
map, together with its epsilon multiple, gives existence and
independence by reduction modulo epsilon. Composition makes
a degree-q first-order deformation of C. At the projective
labels choose the actual regular projectives of (8). The
opposite projective corner is then exactly A_epsilon. This
proves surjectivity of projective restriction on HH^2.

### Recovering a deformation of C from its corner

Conversely, start with one of the flat deformations C_epsilon
in (9) and let A_epsilon be its opposite projective corner.
Evaluation C_epsilon(P_x,M_i) gives free deformations of the
normalized modules. Applying the same lifting argument to
A_epsilon gives free Hom spaces with reduction C. Evaluation
on each Hom space reduces to the already proved fully faithful
projective evaluation for C. It is therefore an isomorphism
over the dual numbers. Thus the full category C_epsilon is
recovered from these evaluated modules.

If A_epsilon is trivialized by a first-order change inducing
the identity, transport the evaluated modules across that
change. Vanishing of Ext^1 in degree q identifies each with
the constant module M_i tensor k[epsilon]/(epsilon^2), by
an isomorphism inducing the identity. Their full Hom category
is the constant C. This trivializes C_epsilon too, proving
injectivity of projective restriction.

These arguments concern free lifts of the selected modules;
they do not classify all modules over the dual-number algebra.
Restriction is a linear map on Hochschild cochains and is
compatible with coboundaries. The two assertions therefore
give the canonical linear isomorphism (2). Every step can be
performed weight by weight for the compatible gradings of
the preceding note, so it respects their characters.

Finally the exact positive mesh cokernels are zero away from
two and, in characteristic two, are the one-dimensional
residual coordinates in degrees 2s_Gamma. Their character is
chi_Gamma by definition. Equations (2)–(3) follow. In particular
each residual class survives nontrivially at first order on
the projective algebra, not just at some higher parameter power.

## 4. Span multiplication of ray subbimodules is intrinsic

We need an additional elementary comparison valid in every
characteristic. Let B be any basic representation-finite
algebra with ray category P. Its endpoint rings are
R_x=e_x B e_x. For r:x->y represented by f and s:y->z
represented by h, put U_r=R_x f R_y and U_s=R_y h R_z.
Then the span product U_r U_s has the same ray index as the
span product computed in A0=kP. In particular it is zero
or U_(r*s), where * is the already defined stem product.

Choose a radical generator u of R_y, and set

```text
V_j=R_x f u^j R_y h R_z
   =sum_(l>=j) R_x f u^l h R_z.                      (10)
```

These are endpoint subbimodules and form a decreasing chain.
Products with powers of the endpoint generator behave literally:
if f u^j is nonzero, its ray is r rho_y^j. Indeed the
middle-radical subbimodule for that product is
R_x f u^(j+1) R_y. If f u^j belonged to it, Nakayama for
the cyclic module over the local endpoint tensor algebra
would force f u^j=0. This also shows that a zero ray product
r rho_y^j has zero literal product f u^j.

For a nonzero r rho_y^j, the ray product with s is zero
exactly when f u^j h belongs to V_(j+1). In that case
V_j=V_(j+1). If the ray product is nonzero, V_(j+1)
lies strictly below the endpoint subbimodule generated by
f u^j h, so V_j is precisely that subbimodule. Therefore
at the first n with r rho_y^n s nonzero,

```text
U_r U_s=V_0=V_n=U_(r rho_y^n s).                    (11)
```

If there is no such n, nilpotence makes V_0=0. When R_y=k,
the same argument simply has n=0 or no surviving product.
This proves intrinsic span multiplication and the bound

```text
f h is zero or belongs to U_(r*s).                  (12)
```

Bound (12) permits products in rays strictly below r*s; it
does not turn an arbitrary transversal into a multiplicative
basis. Nor does it assert literal zero for a zero ray product.

## 5. Endpoint characters in an allowed product correction

We now return to characteristic two. Fix Gamma and abbreviate
chi=chi_Gamma. Form the polynomial category with one retained
mesh r-t p_Gamma and take its opposite projective corner A_t.
The polynomial-basis argument in Section 3 applies, and the
established all-support realization theorem makes every scalar
fibre representation-finite with the same graded category C
and the same ray category P.

Use the full lattice grading: t has weight chi, and lift each
ray r by a fixed literal projective path of weight -ell(r),
where ell(r)(h)=h(r). Its leading term is the normed basis
element of A0. These paths give a free k[t]-basis b_r(t).
In every scalar fibre they represent the corresponding rays,
by the projective-ray comparison. The primitive identities
are the constant length-zero paths.

For a product b_r(t)b_s(t), intrinsic span multiplication in
every scalar fibre shows that every output basis ray u lies
in U_(r*s). A polynomial coefficient outside that submodule
vanishes at every scalar and hence is zero. This argument also
proves that r*s=0 forces the whole polynomial product to be zero.

Suppose r*s is nonzero, and let y be the middle object and
n=n(r,s). In A0 the endpoint bimodule U_(r*s) is generated
by one endpoint parameter. Thus any output ray has the form

```text
u=rho_x^j (r*s),   or   u=(r*s)rho_z^j,    j>=0,     (13)
```

using an endpoint that generates this bimodule's radical.
If its coefficient contains a nonzero term alpha t^m with
m>0, homogeneity gives

```text
m chi=ell(u)-ell(r)-ell(s)
     =n c_y+j c_x   or   n c_y+j c_z.               (14)
```

A term with j=0 uses no endpoint character in (14). When
n=0 the correction is strictly deeper than the leading ray,
so j>0. The constant coefficient is exactly the multiplication
of A0.

There is a useful restriction when n,j>0. In the left-endpoint
case, the nonzero product in (13) forces both rho_x r and
r rho_y to be nonzero. The bimodule U_r is cyclic uniserial
and one endpoint parameter generates its radical. The other
nonzero endpoint action is a positive power of it. In the
normed homogeneous ray basis this says

```text
c_x=a c_y or c_y=a c_x for a positive integer a.     (15)
```

For a right-endpoint output use U_s to obtain the analogous
relation between c_y and c_z. This is an equality of integer
characters, derived from nonzero ray products; no congruence
modulo two is taken.

## 6. First-order support and the required projective return

Take the coefficient of t in A_t, so m=1 in (14). Since
chi is primitive, it cannot be an integer multiple at least
two of another lattice element.

If the original P-product rs is nonzero, n=0 and j>0.
Equation (14) forces j=1 and the chosen endpoint character
to equal chi. The correction is therefore the first deeper
endpoint ray, at an outer object belonging to Y_Gamma.

If rs=0, then n>=1. The possibility j>0 is excluded:
using (15), the right side of (14) is a positive integer
multiple at least n+j>=2 of the smaller endpoint character.
Thus j=0, and primitivity forces n=1 and c_y=chi. Such
a correction has exactly the form

```text
mu_Gamma(r,s)=alpha_(r,s) b_(r*s),
rs=0, n(r,s)=1, and y in Y_Gamma.                   (16)
```

In particular this middle object is active. These are the only
possible first-order corrections of a zero ray product for
this homogeneous family. For any fixed pair there is at most
one output, since its categorical-degree layer is one-dimensional.

Section 3 proves that the first-order class of A_t is nonzero.
Its multiplication therefore has at least one nonzero first-order
coefficient in the chosen basis. In either case just analyzed,
some endpoint generator has character exactly chi. This proves

```text
Y_Gamma is nonempty,
and g(rho_y)=2s_Gamma for every y in Y_Gamma.         (17)
```

The argument does not yet show that a coefficient of the
zero-product kind (16) must occur in a representative of the
nonzero class. A priori its visible coefficients might all
correct nonzero P-products at outer endpoints. Eliminating
that possibility, or converting it uniformly into (16), is
a specific remaining step toward the middle-switch construction.

## 7. Confinement of a single parameter at every order

Return to any positive integer m in (14). If n=0 or j=0,
that equation makes the relevant corner character a positive
rational multiple of chi. Since chi belongs to an integer
basis of L, every lattice element on its rational line is
an integer multiple of chi. Positivity under g makes this
multiple positive. Thus the relevant object lies in Yhat_Gamma.

If n,j>0, relation (15) again makes both contributing characters
positive multiples of a common one. Equation (14), together
with primitivity of chi, puts that common character and hence
both endpoint characters in Z_(>0) chi. Their objects lie in
Yhat_Gamma as well.

Consequently any changed coefficient of b_r(t)b_s(t) involves
an outer or middle object in Yhat_Gamma. If all three objects
are outside that set, every positive-power coefficient vanishes.
The path basis restricted to those objects has exactly the
multiplication of eA0e over k[t]. This proves (5).

Distinct chi_Gamma are independent, so their positive rational
lines are disjoint. An object has only one primitive corner
generator character c_y, and therefore belongs to at most one
of the sets Yhat_Gamma. This proves their disjointness. The
smaller nonempty sets Y_Gamma consequently give distinct
projective witnesses for distinct residual components.

This is a support statement for each one-parameter form with
the other coordinates zero. It neither classifies the subalgebra
on Yhat_Gamma nor shows that simultaneous parameters introduce
no mixed terms. Those would be stronger assertions.

## 8. Consequences for the active construction

The positive deformation class of every residual component
now has a nonzero, primitive character visible at an actual
projective endomorphism generator. Its first-order zero-product
terms, when present, already have the form used by the
middle-parameter family: one insertion and the stem output.
The remaining first-order terms change a nonzero product by
its first deeper endpoint ray at the same character.

Thus the next local problem is narrower than arbitrary
projective-algebra normalization. One can study whether those
nonzero-product corrections can be removed by simultaneous
basis changes, retaining a nonzero class among (16). Even that
would still require checking the value at all middle parameters
equal to one and the compatibility of the resulting supports.
The proof above does not infer either condition.

All proofs use the existing graded module realization, positive
Ext vanishing, completed perturbation theorem, integer walk
complex, and elementary endpoint chains. No precomputed
Hochschild table or old marked-form/isolation theorem enters.

## Canonical implications

There is now a proved deformation-theoretic bridge from positive
Hochschild classes of the projective companion to the exact mesh
cokernels. The residual characters are primitive integer circle
classes, not merely independent real functionals. Every one
has a projective endomorphism generator of exactly that character,
and the individual parameter is confined to its positive-multiple
vertex set at every order, leaving the complementary full corner
constant. The explicit first-order alternatives identify the
remaining conversion to middle switches. The full normed-basis
goal, including nonempty markings, remains open. No manuscript
or computation artifact has been changed.
