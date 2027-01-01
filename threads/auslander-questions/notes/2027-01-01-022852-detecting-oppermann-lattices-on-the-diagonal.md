# Detecting Oppermann lattices on the diagonal

Date: 2027-01-01T02:28:52+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

## Statements and conventions

Let A be a finite-dimensional algebra over a field k and
R=k[x₁,…,x_d]. Work on either side, with L a finite A-family free
over R. Put LU=L⊗_R U. A closed point p is detected if

    Ext_R^d(U,V) → Ext_A^d(LU,LV)                                  (1)

is nonzero for some finite-length modules supported at p. We use
the definition in [Ringel, §6.1](https://arxiv.org/abs/1107.1861v1),
arxiv-source.tex lines 1340–1385, 1417–1419. An Oppermann lattice
detects a dense set of closed points. Odim denotes the supremum of
such d. The finite-length hypothesis also appears in
[Oppermann, Corollary 4.9](https://opperman.folk.ntnu.no/repdim.pdf),
prepared text oppermann-lower-bounds-representation-dimension-2009.txt
lines 863–879. We treat d≥1. A nonzero algebra has the dimension-zero
test automatically.

We prove the following.

* The detected locus is closed. In particular an Oppermann lattice
  detects **every** closed point, over **every** field extension.
  A single finite matrix test at the generic point decides the
  lattice condition. There is a uniform finite order of thickening
  sufficient for testing at all rational points over all field
  extensions.
* The further assertion about testing a fixed L just on the simple
  module at p in Ringel, loc. cit., lines 1388–1413, fails even
  over algebraically closed fields of characteristic zero. See
  [the examples](#failure-of-the-simple-test) below. In positive
  characteristic a change of parameter ring on L makes the simple
  test sufficient everywhere.

* Polynomial Odim is monotone under taking corners in the sense
  Odim(eAe)≤Odim(A). It is unchanged by separable scalar extension
  and can increase without bound under purely inseparable extension.
  Testing in degree d over any finitely generated k-domain of
  dimension d gives the same invariant.

## The finite module on the diagonal

Use two copies of the variables, S=R_x⊗ₖR_y and
I=(x₁−y₁,…,x_d−y_d). Let K be the Koszul resolution over S of
S/I, with its usual ordered basis. Choose a resolution P of L by
finite free A⊗R modules in each degree and put

    C = Hom_{A⊗S}(P(x)⊗_{R_x}S, L(y)⊗_{R_y}S),
    M = coker(C^{d−1}→C^d).

All Cⁱ are finite free over S. Lift the natural map from L(x)
extended to S to L on the diagonal by a chain map

    P(x) ⊗_{R_x} S → K ⊗_{R_y} L(y).

The target resolves L on the diagonal. This gives a cochain map
Hom_S(K,S)→C by evaluation on the K factor. Let c∈M be the image
of the top dual Koszul generator. It is killed by I, since the
image of the penultimate Koszul coboundary in the top term is I.
It is independent of the lift by chain homotopy.

For finite-length R-modules U,V put W=DₖU⊗ₖV with x acting on
the dual and y acting on V. After tensoring with W the cochain map
computes (1). Indeed, the source identifies with

    Hom_{R_y}(K⊗_{R_x}U,V)

and the target with Hom_A(P⊗_R U,LV), using that P has finite
free terms over A⊗R. The first complex uses a free R_y-resolution
of U since K resolves the diagonal and is split with its augmentation
over R_x. The second uses an A-projective resolution since P resolves
the R-free L and splits with its augmentation over R.

Under these identifications a cocycle is first tensored with L
and then pulled back by the resolution comparison above tensored
with U. This is precisely the action on Yoneda extensions. The
image of the top element represented by w∈W is thus c⊗w in
M⊗_S W. Nonvanishing in this cokernel is equivalent to nonvanishing
of that cohomology class because the element is a cocycle.

Let q be the inverse image of p on the diagonal, i.e. I+p(x).
If U,V are supported at p, q is the only possible prime in the
support of c⊗w. Conversely, if c_q≠0 take U=Dₖ(R/p^b), V=R/p^b.
Then W=S/(p(x)^b+p(y)^b). Its unit detects c for large b by
Krull intersection at q, since the displayed sum lies in q^b.
This proves

    p detected ⇔ c_q≠0.

The locus on the diagonal is V(Ann_S c), and density of the closed
points of affine space gives the equivalences

    L Oppermann ⇔ Ann_S c=I ⇔ c_I≠0.

Thus one may compute the annihilator from finite polynomial
matrices, for instance by syzygies. All constructions commute with
field extension, including the annihilator as the kernel of
S→M, 1↦c, by flatness. Faithful flatness gives reflection as well
as preservation of the lattice condition.

## Uniform rectangular thickenings

At a tuple a over any field extension E/k put

    H_b(a)=E[x₁,…,x_d]/((xᵢ−aᵢ)^b : 1≤i≤d).

It is self-dual as an E[x]-module by taking the coefficient of
the top monomial in x−a. Thus for U=V=H_b(a), the test is just
nonvanishing of c modulo the b-th powers of the individual
coordinates xᵢ−aᵢ and yᵢ−aᵢ. For an Oppermann lattice this holds
for some b at each a by Krull intersection, and remains true for
all larger b.

For each b the condition is constructible over k. Indeed put
x=a+u, y=a+v in the finite presentation of M and the representative
of c and compare ranks over the field using the truncated monomial
bases. This works also at points of Spec R with their residue
fields, including generic points. The increasing constructible
sets therefore cover the whole scheme. They do so at a single
finite stage, by taking a dense open about each irreducible
component's generic point and using Noetherian induction on the
remaining closed subset. The same b works over all field extensions
by the rank test.

The top Ext of H_b(a) with itself over E[x] is free of rank one
over H_b(a). A generator is the product of the d self-extensions
which, one coordinate at a time, replace its exponent b by 2b,
using multiplication by that coordinate difference to the power b
as inclusion. This follows by tensoring the one-variable resolutions.
If the map on top Ext is nonzero it is nonzero on this generator,
since all multiples come from endomorphisms and (1) is functorial.

In characteristic p>0 take b a sufficiently large power of p.
View L instead as a lattice for the polynomial ring in xᵢ^b. It is
free of finite rank over that ring. At a geometric point with new
coordinates aᵢ^b the simple module gives exactly the preceding
thickening before applying L, and its coordinate self-extensions
give exactly the exponent doublings. This uses freeness of the old
ring over the new one and xᵢ^b−aᵢ^b=(xᵢ−aᵢ)^b. Thus the new
lattice passes the simple test everywhere geometrically. It does
so at all closed points over k as well. For a residue field F
finite over k one has DₖF≅F as F-modules via any nonzero linear
functional. A vanishing of the new c modulo p(x)+p(y) at a closed
point p would persist on passage to any geometric point above it.
This argument needs no separability.

## Failure of the simple test

In characteristic p>0 the Kronecker family (1,t^p) over an
algebraically closed field sends the first-order extension at
every simple parameter to a split extension. On the quotient by
(t−a)^p the exponent doubling is detected, since t^p−a^p acts
nontrivially in the middle and by zero on both ends. The identity
arrow identifies the two vertex spaces. Thus the issue already
occurs in dimension one.

Here is a two-parameter example **in every characteristic**, with
no bound on the thickness needed as the algebra varies. We give
details also for thickened modules. Fix r≥2. Use vertices 0,1,2,3,
with arrows

    X₀,X₁ : 0→1,    Y_{ij} : 1→2  (i=1,2 and 0≤j<r),
    Z₀,Z₁ : 2→3.

Write products in composition order, and set Y_{i,r}=0. Take the
relations

    Z₁ Y_{ij} X₀ − Z₀ Y_{ij} X₁ − Z₀ Y_{i,j+1} X₀ = 0.         (2)

Over k[t,s] take one free copy at each vertex with

    X₀=Z₀=1,       X₁=Z₁=t,       Y_{10}=1,       Y_{20}=s,

and all other arrows zero.

For use in checking the calculation, the usual cochain complex
between two representations U,V has terms indexed by vertices,
arrows and relations in degrees 0,1,2, with entries linear maps
U_source→V_target. The last differential inserts the arrow
cochain into each word in (2), once in all possible positions,
with the other arrows acting by V on the left and U on the right.
A product of two degree-one cocycles is represented by inserting
them at two positions in order, using the intermediate representation
between them.

For completeness, start the projective resolution of U by
the induced modules at each vertex tensored with its vector
space, then at each arrow's target tensored with its source
space. The first differential identifies following an arrow
on a path with its action on U. In the free path algebra the
kernel in this step is zero, by taking paths of largest length,
and the relations among these identifications in the quotient
are generated by telescoping along each relation. More explicitly
the degree-one projectives are unchanged on passing to the quotient
because no arrow ends at 0. The degree-zero projectives lose
exactly the subspace spanned by the independent relations tensored
with U₀, since no nontrivial path can extend (2) at either end.
Their unique preimages under the free-path differential are those
telescoping sums. This proves the resolution and differential
formulas. The product formula follows by lifting the second cocycle
to an extension by the first with block triangular arrows and
computing its coboundary. The upper off-diagonal entry on the
left of the insertion gives the second insertion in the word.

At a geometric point (a,b) consider the rectangle with exponents
q in t and v in s. Write T,S for the two parameter actions on it,
and H↦[T,H] as D. In the two coordinate extensions doubling an
exponent, use the evident monomial splitting. The first cocycle
has entries P only at X₁,Z₁, where P sends the last t-basis
vector to the first on each s-copy. The second has entries only
at Y_{20}, with the analogous s-map. Their ordered product has
a single possibly nonzero entry in (i,j)=(2,0).

If 2q−1<r, this entry, whatever its value B, is a coboundary.
Indeed D^{2q−1}=0 by the binomial expansion using (T−a)^q=0.
Use arrow entries H₀=0, H₁=−B and H_{j+1}=D Hⱼ for j≥1 at
Y_{2j}. Then H_r=0. Their coboundary has entries D Hⱼ−H_{j+1}
as required. In particular the simple test fails everywhere.

In fact this vanishing covers arbitrary finite-length parameters
at (a,b) killed by (t−a)^q. Take v sufficiently large. The source
embeds in a sum of copies of the rectangle by self-duality of that
ring, and the target is a quotient of such a sum. Top Ext pulls
back and pushes forward surjectively along those maps since
Ext³ vanishes. The rectangle calculation therefore suffices.

Now take q=r and v=1. Then B=P for the product with the t-cocycle
on the left. Were this cochain a coboundary, subtract b times
row i=1 from row i=2. Contributions from changes in X and Z
cancel, leaving

    P = D H₀ − H₁,       D Hⱼ=H_{j+1}  (1≤j<r),        H_r=0.

Here the Hⱼ denote the same differences of arrow variations.
Write N=T−a, the shift on the t-basis. The functional
H↦tr(N^{r−1}H) kills im D by cyclicity. It also kills ker D^{r−1},
since N^{r−1}=D^{r−1}(E₁₁) in the ordered basis
1,t−a,…,(t−a)^{r−1} and D is skew-adjoint for the trace pairing.
But its value at P is 1. This contradiction proves detection at
every geometric point, and hence the lattice condition. The
example distinguishes the two tests **on this lattice**. It does
not give a dimension gap after maximizing over all lattices.

## Rational families and corners

Any finite A-module over k(x₁,…,x_d) has a free polynomial model,
up to isomorphism at the generic point. Indeed a finite-dimensional
division algebra over k remains division over this rational field.
The polynomial ring over the division algebra with central variables
has no zero divisors, so neither does its localization, which is
finite-dimensional over a field. Thus the radical base changes
and every simple comes from k by the matrix block description of
the semisimple quotient. Choose a basis adapted to a composition
series with the diagonal block actions defined over k. With
column vectors the action matrices are upper block triangular.
Take a common nonzero polynomial denominator f for the remaining
entries of a basis of A. Multiply the basis vectors of block j
by f^j. Each strictly upper block (i,j) acquires the factor
f^{j−i}. The matrices are now polynomial and satisfy the relations
since they do so over the fraction field. Any initially given
model on a nonempty open agrees with this one on a possibly
smaller nonempty open, by spreading the isomorphism and its inverse.

For B=eAe take a polynomial Oppermann lattice L for B on the left
and use Ae⊗_B L. Its restriction by e is L and after localization
on a nonempty open it is free over the parameters. Apply the
preceding observation. Restriction by e is exact, so the new
polynomial family detects on the common open. This proves

    Odim(eAe) ≤ Odim(A).

It completes the polynomial extension left open in
[the earlier lower bound](2026-10-05-234129-corners-preserve-oppermann-lower-bounds.md#1-the-lattice-argument).
The same proof works for the version using only simple parameters
for both algebras. Duality interchanges sides for the finite-length
definition, by applying vector space duality also to both parameter
modules and using Hom_R(L,R) as the new family.

## General parameter domains in top degree

Suppose B is a finitely generated k-domain of dimension d and
a finite B-projective A-family detects degree d at a dense set
of closed points of B. Use a finite Noether normalization
R=k[x₁,…,x_d]⊆B and restrict to a principal open in Spec R on
which B and the family are free over the base. We may suppose
also that B is regular there. Its regular locus contains a dense
open since B is of finite type over a field, and a finite map
takes the complement to a closed set missing the generic point.
Regularity here need not be geometric regularity.

Fix a detected maximal ideal p above q in R on this open. In
R_q take a regular sequence of parameters and let J be generated
by sufficiently high powers of them. In B_p the same powers are
a parameter sequence and regular. Thus B_p/JB_p is an Artin
Gorenstein local ring. The witnesses U,V at p can be assumed
annihilated by J. Embed U in a finite sum of copies of this
self-injective ring and cover V by a finite sum. As before, top
Ext between the sums surjects onto Ext^d(U,V) by vanishing of
Ext^{d+1}. All these groups can be computed locally since the
modules have finite length supported at p.

Now B_p/JB_p is a direct factor of B⊗_R(R_q/J). Thus on the
larger quotient the A-family still detects top Ext, by inclusion
and projection. Its top self-Ext over B is generated over the
quotient by the scalar extension of the top generator over R_q,
by the Koszul resolution and flatness over R_q. Consequently
that generator itself is detected under the family viewed over
R on the open. In this argument one can localize B over R_q
throughout, as all the parameter modules are supported over q.
The contracted points q are dense. Polynomial extension by the
preceding argument proves Odim(A)≥d. This applies in top degree
without a separability assumption on the function field.

## Scalar extension

We have seen that Odim(A_E)≥Odim(A) for any field extension E/k.
Suppose E/k is separable, in the sense that each finitely generated
subextension is separably generated. Take a polynomial lattice
over E detecting in degree d. We explain how to descend the bound.

At a tuple of indeterminates over E the product on a finite
rectangular thickening is nonzero. This is a finite rank condition.
In detail, write the A-action by matrices, use the monomial
splittings of each doubled exponent to get the off-diagonal
one-cocycles, and multiply them using the bar resolution. In the
bar cochains Hom(A^⊗i,End(U)) for the resulting A-module U, a
one-extension is precisely the off-diagonal action and the product
is given by successive composition on consecutive inputs. These
formulas also follow by successively connecting along the split
vector space extensions. Thus nonvanishing says that one column
increases the rank of the coboundary matrix. All entries are
polynomial in the tuple, with coefficients in a finitely generated
k-subalgebra of E.

Keep the lattice identities and specialize the coefficients so
that the ranks over the rational function field stay the same.
There are just finitely many nonvanishing conditions on coefficients
of minors, while identically vanishing minors remain zero. Such
a specialization exists over a finite separable extension K/k.
Indeed the finitely generated domain has separably generated
fraction field, hence a nonempty smooth open, by choosing a
separating transcendence basis and spreading a finite separable
field presentation. Intersect with the required nonvanishing
open and use an étale coordinate neighborhood over affine space.
Its open image contains a point over a separable closure, whose
nonempty étale fiber has a point there. Only finitely many
coordinates are needed. The specialized family therefore detects
at the generic tuple over K. This gives an Oppermann lattice over
K by the diagonal test.

Finally view this family as an A-family over k[x]. After extension
to an algebraic closure of k it splits into the conjugate families
by separability. A nonzero image on one summand is still nonzero
by projection and inclusion. Faithful flatness in the diagonal
criterion gives the assertion over k. Hence

    Odim(A_E) = Odim(A)        for E/k separable.

In particular equality holds for arbitrary extensions of perfect
fields. Pure inseparability can produce unbounded jumps even on
split basic directed algebras. In
[the examples by /root/corners](../../corner-global-dimension/notes/2027-01-01-021403-unbounded-changes-under-scalar-extension-and-split-hosts.md)
the ground-field algebra has a host of global dimension two,
so its Odim is at most two by corner monotonicity. After the finite
purely inseparable extension the displayed constant diagrams there
detect dimension m−1, for arbitrarily large m. The global dimension
bound gives equality.

## Scope

The arguments concern ordinary lattices and ordinary Yoneda Ext.
They do not turn the relative or complex tests for representation
dimension into ordinary ones. In particular they leave intact
[the unbounded gaps](2026-11-08-095246-tang-corner-audit-and-consequences.md)
between representation dimension and Odim+2.
