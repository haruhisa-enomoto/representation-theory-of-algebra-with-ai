# Signed stability from missing projective classes and critical partitions

Date: 2026-11-18T13:22:06+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically
closed field k, using left modules. Write the positive and negative
parts of an integral projective class g as p and n, respectively, so
g=p−n and their vertex supports are disjoint. We use p and n also for
their nonnegative functionals on module dimension vectors.

**Theorem.** If g lies outside the two-term silting fan, there are
infinitely many modules of one ordinary dimension vector b, stable
for the integral weight

    θ = n(b) p − p(b) n,          p(b)>0,   n(b)>0.

In particular the weight preserves both supports and all ratios among
the nonzero entries of either sign. One can assign strict signs of
one's choice at the zero entries by a small rational perturbation
followed by clearing denominators.

The previous [missing-vector theorem](2026-11-18-113801-missing-g-vectors-and-stable-bricks-over-arbitrary-fields.md)
gives a minimum-image proof with the dimension functional. Here one
balances the two given parts of g directly. For a differential
P_n→P_p let X be its cokernel and Y the kernel of its Nakayama transform.
The cited argument, using the minimum-image and incidence lemmas of
[Mousavand–Paquette](https://arxiv.org/abs/2609.31417v2), gives an
infinite family of minimum nonzero images M of X→Y of a single bounded
dimension vector b as the differential varies. For any sequence
0→L→M→Q→0 with L,Q nonzero, minimality gives g(L)<0 and g(Q)>0.
Indeed Hom(X,L)=Hom(Q,Y)=0, whereas L embeds in Y and X surjects onto
Q. The identity g(T)=dim Hom(X,T)−dim Hom(T,Y) gives both signs.

Moreover M is generated at the support of p since it is a quotient
of P_p, and cogenerated at the support of n since it is a submodule
of νP_n. In particular p(b),n(b)>0. For a proper nonzero submodule L,

    θ(L) = n(Q) p(L) − p(Q) n(L) < 0,

because p(L)<n(L) and n(Q)<p(Q), with n(L),p(Q)>0. The total weight
vanishes. For the perturbation, assign small rational weights of the
desired signs on the zero entries and correct the value on one occupied
positive vertex to keep θ(b)=0. At fixed vector b there are only
finitely many possible submodule vectors, so all strict inequalities
persist simultaneously. Equivalently, on the rational two-dimensional
cone spanned by p and −n, a missing integral ray exists if and only if
some ray in its relative interior has an infinite common-vector stable
family. The converse uses finiteness of the stable simples at a weight
inside a two-term silting cone, as in the cited missing-vector theorem.

## A numerical test using the two diagonal actions

For a vertex partition X,Z write C=eAe, B=fAf, H=fAe. For nonnegative
multiplicities p on X and n on Z put

    c(p) = Σₓ,y dim(e_y C e_x) pₓp_y,
    b(n) = Σ_z,w dim(e_w B e_z) n_z n_w,
    h(p,n) = Σₓ,z dim(e_z H e_x) pₓ n_z.

If c(p)+b(n)−h(p,n)≤0 for a nonzero integral pair, A has a fixed-vector
infinite stable family at a single weight positive on X and negative
on Z. In fact the parameter space of projective maps P_n→P_p has
dimension h(p,n). The group of changes of bases has dimension
c(p)+b(n), and simultaneous scalars fix every map. Thus no orbit
can be open. The tangent cokernel is Hom in degree one from the
two-term complex to itself, so no such complex is presilting.
If g=p−n belonged to the fan there would be a presilting
representative with these terms: the cones are unimodular on their
spans, and the positive and negative terms of a minimal two-term
presilting complex have no common projective summand. This is
the projective-differential criterion used in the missing-vector
theorem. The signed conclusion follows from its refinement above.

For fixed nonzero integral profiles p,n, some positive integral
rescalings give this numerical test exactly when
h(p,n)²≥4c(p)b(n). Minimize the quadratic in the ratio of the two
multipliers. In the equality case the minimizing ratio h(p,n)/(2c(p))
is rational, so it too is attained after clearing denominators.
In the absence of a signed stable family there is ε>0, depending on
the partition algebra, such that c(p)+b(n)−h(p,n)≥ε(Σp+Σn)² for
every real nonnegative pair. Indeed a negative real value would persist
at a rational point. A nonzero zero of a nonnegative rational quadratic
form on this orthant lies in the relative interior of its support
face. The matrix on that face kills the vector by stationarity.
Its rational nullspace contains a rational vector strictly positive
on the same support. Either case would give the integral test above.
Compactness on the simplex Σp+Σn=1 gives ε.

The same tests work with the images of C and B acting on H in place
of the original diagonal algebras. The corresponding triangular
algebra is a quotient of R=C⊕H⊕B. The kernels of those actions already
annihilate every R-module generated at X and cogenerated at Z, by
the injective joint columns and surjective joint rows. Signed stable
modules over the quotient are automatically in this subcategory.
[Restriction and reconstruction](2026-11-18-130746-top-and-socle-partitions-for-the-all-wide-criterion.md)
therefore give the signed stable family over A. Vertices disappearing
in the quotient have zero dimensions and can be given arbitrary
weights of the indicated signs.

## Critical corners and thin socle coefficients

The numerical test is unchanged if one replaces H by DₖH and
interchanges the two sides with their multiplicity lists. It also
agrees with the test at any full vertex corner, by using zero
multiplicities elsewhere. Suppose such a corner of either triangular
algebra has infinitely many pairwise nonisomorphic prinjective bricks
with fixed multiplicities. Prinjective here means projective on the
source side and injective on the sink side. With those terms fixed,
their structure maps run through an affine space of dimension h(p,n)
and the acting group has dimension c(p)+b(n). Each brick stabilizer
is the scalar group. Infinitely many orbits of dimension c(p)+b(n)−1
in this irreducible space require h(p,n)≥c(p)+b(n), since a full
dimensional orbit is open and unique. This gives a signed stable
family in the original partition. The same argument works after
taking the images of the diagonal actions.

In particular a triangular prin-critical corner on either side
suffices. In the generalized Kronecker case its (1,1)-family supplies
the prinjective bricks. In the tame concealed case the homogeneous
regular simples of one dimension vector are prinjective, by
[Kasjan, Theorems 3.10 and 3.12 and Corollary 3.13](https://matwbn.icm.edu.pl/ksiazki/cm/cm76/cm76212.pdf).
Their projective and injective multiplicities are fixed on an infinite
subfamily because their ordinary vector is fixed. The [critical
bipartite poset argument](2026-11-18-131015-fixed-dimension-semibricks-for-every-thin-socle-cut.md)
provides precisely such a corner if either partition algebra is an
incidence algebra of infinite prinjective type.

Apply this to a thin coefficient of a socle cut. Its endpoint supports
X,Z are disjoint. The full configuration category is the generated
and cogenerated part of the algebra Λ in the [disjoint-support
construction](2026-11-18-131413-local-endpoint-layers-and-disjoint-supports-after-a-socle-cut.md).
The algebra with reversed dual cross bimodule is the incidence algebra
of the bipartite poset used in the critical poset argument. Indeed the
internal actions on a thin coefficient have a path line exactly for
each comparison, with the ordinary composition of scalars. The dual
cross line z→x occurs exactly when x is not below z in the coefficient
poset. Composition with an internal comparison is the identity on
these lines in their matrix-unit bases. Infinite indecomposable
configuration type gives infinite prinjective type on both sides.
The critical corner therefore gives an infinite common-vector family
at one weight strictly positive on X and strictly negative on Z.
The disjoint-support correspondence sends this weight to an ordinary
integral stability weight for A and preserves the common ordinary
class. Thus **every infinite-type thin socle chamber gives stable
second brick Brauer–Thrall**, in every algebraically closed
characteristic. This conclusion also applies to any disjoint-support
coefficient, of arbitrary multiplicities, with a prin-critical corner
of either effective bipartite algebra.

## A single socle vertex

Suppose the partition has a single sink z and all spaces H_zx have
dimension at most one. The algebra with effective diagonal actions
is an incidence algebra. Discard the zero columns and fix a basis
of each remaining line. Each entry of the right action of C on H
is a space of scalar maps between two lines, hence zero or the full
line. A composition of two nonzero entries is nonzero and is ordinary
scalar multiplication in normalized bases. There are no cycles of
nonisomorphisms: their product would lie in the radical of a primitive
diagonal corner and would act nonnilpotently on a line. These entries
give a partial order on the source vertices, with the order oriented
as in C. The local algebra at z acts through its scalar residue on
every line. Each nonzero cross line ends at z, which is the greatest
element of the resulting poset. The common bases normalize the
diagonal and cross products simultaneously. If H=0 there is no
nonzero module in this partition.

Consequently infinitely many indecomposable modules generated on X
and cogenerated at this z give a fixed-vector family for a single
strictly signed stability weight, with no bound on the number of
vertices or on the original diagonal algebras. Indeed the same
subcategory over the effective incidence algebra has infinitely many
indecomposables and hence infinite prinjective type. The critical
corner result applies. The statement with a single source and all
cross spaces of dimension at most one follows by vector-space duality.

There is also a local obstruction at arbitrary cross multiplicities.
At any source x and sink z let C_x=e_xCe_x and B_z=e_zBe_z. In the
absence of a strictly signed stable family, the right C_x-module
H_zx/(rad B_z)H_zx and the left B_z-module H_zx/H_zx(rad C_x)
must each be uniserial, allowing the zero module.

To prove the first assertion, take the ordinary two-vertex corner of
R, quotient its sink algebra by its radical, and descend the cross
bimodule to H′=H_zx/(rad B_z)H_zx. For every nonzero C_x-submodule
U of DₖH′ take the representation with source U, sink k, and cross
action given by evaluation. Its joint column is the inclusion and its
row is surjective. Any nonzero submodule meets the sink, so the weight
(1,−dim U) is stable. Two such modules of the same source dimension
are isomorphic only when their subspaces are equal: an isomorphism
on the sink is scalar, and evaluation determines its action on U.

If DₖH′ is not uniserial, take two incomparable submodules. Modulo
their intersection their nonzero images have disjoint socles.
Choose a simple line in each socle. The split local algebra C_x acts
by the same scalar residue on both, so all lines in their span have
submodules as preimages, distinct and of a single dimension. These
give an infinite stable family in the indicated corner quotient.
Inflate to the corner and use [intermediate extension](2026-11-18-092453-stability-under-poset-reductions-and-scalar-twists.md)
to R, extending the weight by zero. On an infinite subfamily the
extended modules have a common vector. Perturb the formerly zero
coordinates to the desired strict signs, correcting the weight at x
as above. The resulting stable modules are generated at X and
cogenerated at Z, and hence lift to A. Vector-space duality gives
the second assertion and equates uniseriality of H′ with that of
its dual.

## Canonical implications

In a least counterexample to the stable assertion, every infinite
socle chamber has nonthin coefficient. Both effective triangular
algebras at disjoint endpoint supports must avoid prin-critical
corners, even if one tests a proper vertex subset. The positive
quadratic lower bound for their projective-map form is independent
of the negative quadratic bound on the ordinary hereditary form
along their unbounded bricks from the [partition quiver theorem](2026-11-18-131917-stable-families-from-the-hereditary-quiver-of-a-top-and-socle-partition.md).
