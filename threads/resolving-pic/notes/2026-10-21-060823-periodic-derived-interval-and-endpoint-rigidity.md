# The periodic derived interval and its finite approximation requirement

Date: 2026-10-21T06:08:23+09:00
Agent: /root/tensor_goodness; integrated by /root
Status: `proved/agent` for the statements below, not independently audited
or owner-checked.

The interval and derived-complement arguments were constructed here.
For the symmetric endpoint corollary, `/root` pointed out that the existing
Nakayama-invariant dichotomy gives the stronger general statement directly.
That dichotomy is an input, not re-audited here.

This note does not construct the intermediate complete pair required for
general periodic goodness ascent. It describes the interval of candidate
coresolving classes and proves an additional necessary admissibility and
finite-representability condition for a successful finite pair.

## 1. Conventions and inputs

Let A be an Artin algebra, and let (C,V) be a complete hereditary cotorsion
pair in mod A, with core C intersect V = add T. All modules in Sections
1--4 are finite. Let G be the rank-four periodic extension, so that
mod G is the category C_2(mod A) of two-periodic A-complexes. Differentials
have degree +1, and indices are taken modulo two. Write Sigma for complex
shift; changing both differential signs makes the unsigned rotation
naturally isomorphic to this shift.

Write dw(V) for the complexes with terms in V, and Psi(V) for the acyclic
complexes whose cycles belong to V. The inherited exact category V is
idempotent complete and coresolving. Set

    K = K_2(V),
    Ac = Ac_2(V) = the image of Psi(V) in K,
    D = D_2(V) = K / Ac.

K is the homotopy category of finite two-periodic complexes in V. The
quotient is the Verdier quotient. These are essentially small categories;
there is no large-category localization issue in these definitions.

The established large-class input is as follows. The finite base pair
extends to a large complete hereditary pair (Ahat,Bhat), with core Add T.
For any rotation-stable complete hereditary pair (L,R) of all periodic
modules satisfying

    Psi(Bhat) contained in R contained in dw(Bhat),             (1)

the core is contractible Add T. Moreover, the following are equivalent:

    R = Ind(R intersect mod G),
    R = filt(Add W) for some finite W in R.

Either condition implies that the finite restriction is complete
hereditary, with core the contractible add T complexes. These are inputs
from the two canonical notes

- [the supporting note](2026-10-21-053644-finite-right-class-density-and-periodic-telescope.md);
- [the supporting note](2026-10-21-055013-disk-generated-periodic-pair-and-shift-obstruction.md).

Their proofs and explicit failures are not repeated.

## 2. Classification of the coresolving interval

**Proposition.** Rotation-stable, summand-closed coresolving subcategories
R_0 of mod G satisfying

    Psi(V) contained in R_0 contained in dw(V)                 (2)

correspond to thick subcategories U of D. The correspondence sends R_0
to its image in D and sends U to its inverse image in C_2(V).

This proposition classifies candidate coresolving classes. It does not
assert that all these classes are covariantly finite or right halves of
complete cotorsion pairs.

**Proof.** The category Ac is thick in K. Cones of maps between acyclic
complexes with cycles in V are acyclic, with cycles extensions of their
old cycles. Direct summands of such complexes have cycles in V because V
is summand-closed. Homotopy equivalent complexes differ stably by
contractible complexes, and all contractible complexes on V belong to
Psi(V).

Suppose first that R_0 satisfies (2). It contains all disks on objects
of V. Consequently its membership is invariant under homotopy
equivalence: a homotopy equivalence makes either object a direct summand
of the other plus a finite contractible complex. For a map X->Y of
R_0-objects, the cone lies in the degreewise split sequence

    0 -> Y -> Cone(X->Y) -> Sigma X -> 0.

Extension and rotation closure put the cone in R_0. Thus the image of
R_0 in K is thick and contains Ac. It therefore determines a thick
subcategory of D.

Conversely, take a thick subcategory U of D, and let R_0 be its inverse
image. It is rotation- and summand-closed and contains Psi(V). Every
injective G-module is a summand of a sum of disks on injective A-modules,
so belongs to Psi(V).

Every short exact sequence of periodic complexes whose terms are in V
gives a triangle in D. Here is the needed exact-category justification.
For a componentwise conflation 0->X->Y->Z->0, the natural map
Cone(X->Y)->Z has contractible kernel isomorphic to a shifted cone of
the identity of X. Its own cone maps onto a cone of the identity of Z,
with a shifted contractible kernel. Hence that last cone is acyclic and
its cycles are extensions of objects isomorphic to terms of X and Z;
they lie in V. Thus Cone(X->Y)->Z becomes an isomorphism in D.

It follows from the triangle that R_0 is extension-closed. For a
monomorphism of R_0-objects, its cokernel has terms in V because V is
coresolving; the same triangle puts that cokernel in R_0. Thus R_0 is
coresolving in mod G.

Finally, thick subcategories of a triangulated category containing the
kernel of a Verdier quotient correspond to thick subcategories of the
quotient. Applied to K->D, this shows that the two constructions are
inverse. Equivalently, the roof calculus allows the isomorphisms and
retracts used in the quotient to be tested after adjoining objects of
Ac, which are already in the subcategory. QED.

The same construction describes the coresolving interval in C_2(Bhat)
when its homotopy and Verdier categories are taken in a suitable larger
universe. None of the finite conclusions below require that enlargement.

The two endpoints in (2) correspond to U=0 and U=D. The proposition does
not assert that every intermediate U admits finite approximation functors.

## 3. What finite completeness adds

Suppose now that (L_0,R_0) is a complete hereditary cotorsion pair in
mod G and that R_0 is rotation-stable and satisfies (2). Let U be its
image in D.

**Theorem.** The inclusion U->D has a left adjoint. There is a
semiorthogonal decomposition with the following explicit form:

    N = left perpendicular of U in D,
    Hom_D(N,U[j]) = 0 for every integer j,
    N_X -> X -> U_X -> Sigma N_X

for every X in D, with N_X in N and U_X in U. Every object of N has a
representative Q which is a finite two-periodic complex on add T and
satisfies

    Hom_K(Q,Z[j]) = 0
    for all Z in Ac and all integers j.                      (3)

For such representatives, the maps

    Hom_K(Q,Y) -> Hom_D(Q,Y)

are isomorphisms for every Y in K. In particular N is realized fully
faithfully by these finite complexes on the core, with their ordinary
homotopy morphisms.

**Proof.** Testing an object L in L_0 against disks on V gives
L_0,L_1 in C, by the disk/evaluation Ext adjunction. Here subscripts on
an individual complex indicate its two terms.

Take X in dw(V), and choose a finite special R_0-preenvelope

    0 -> X -> R_X -> Q_X -> 0,                               (4)

where R_X is in R_0 and Q_X is in L_0. Its component sequences show
that the terms of Q_X lie in V, because V is coresolving. They also lie
in C by the preceding disk test. Thus every term of Q_X is in add T.

For Q in L_0 intersect dw(V), and Y in dw(V), all component extensions
of Q by Y split, since their terms belong to C and V, respectively.
The usual classification of degreewise split complex extensions gives

    Ext^1_G(Q,Y) = Hom_K(Q,Sigma Y).                          (5)

This equality can also be read directly from the two upper triangular
differential matrices of an extension: the off-diagonal matrices are a
degree-one chain map, and changing the componentwise splitting changes
that map by a homotopy.

Since R_0 is rotation-stable, cotorsion orthogonality and (5) give

    Hom_K(Q,R[j]) = 0
    for all R in R_0 and all j.

In particular Q satisfies (3), because Psi(V) is contained in R_0.
For an object left orthogonal to Ac and all its shifts, localization
does not change maps out of it. Indeed, for a roof Q<-Y->Z whose left
arrow has cone in Ac, applying Hom_K(Q,-) shows that this arrow has a
unique inverse on maps out of Q. The roof therefore comes from a map
Q->Z in K, and the same argument proves injectivity. This proves the
displayed localization isomorphism.

The sequence (4) gives a triangle

    Sigma^(-1)Q_X -> X -> R_X -> Q_X                       (6)

in D. The first term is left orthogonal to U and all its shifts, by
the preceding orthogonality. Applying Hom_D(-,U') to (6), for U' in U,
shows that X->R_X is universal among maps from X to U: both adjacent
Hom groups from shifts of Q_X vanish. These universal maps give the
left adjoint to the inclusion U->D.

Every object in the left perpendicular of U is itself represented by
a shifted Q_X as in (6). To see this, take X left orthogonal to U. Its
map X->R_X is zero, and the triangle splits with R_X a summand of a
shift of Q_X. The latter is left orthogonal to R_X and its shifts,
so the identity of R_X is zero. Hence R_X=0 in D and
X is isomorphic to Sigma^(-1)Q_X. This establishes the asserted
description of N and the semiorthogonal decomposition. QED.

The exact classes in the theorem have arbitrary Artin scope. No field,
splitting, symmetry, or homological-dimension assumption was used.

There are two distinct requirements here. A thick U determines a
coresolving class by Section 2. A complete finite pair additionally
makes U reflective, with its complementary objects represented by
finite complexes on add T as in (3). An arbitrary thick subcategory
does not provide these adjoints or representatives.

The theorem is a necessary structural condition, not a converse. In
particular, approximation of objects already in dw(V) does not by
itself give finite approximations of arbitrary G-modules. The latter
modules need not have finite special dw(V)-preenvelopes: the disk-pair
failure in the earlier note is precisely a warning against inserting
that assertion.

## 4. Endpoint rigidity over connected symmetric algebras

The following corollary strengthens the two dual-number examples from
the previous checkpoint, using an existing theorem rather than a new
proof of the Nakayama-invariant dichotomy.

**Input.** For a connected nonsemisimple finite-dimensional
self-injective algebra H, a Nakayama-invariant contravariantly finite
resolving subcategory is either proj H or mod H. The constructing
proof is recorded in

[the supporting note](2026-10-21-031616-nakayama-orbit-closure-criteria.md),
section "A connected-block dichotomy".

This input is used only in its recorded arbitrary-field,
finite-dimensional scope.

Let A now be a connected nonsemisimple finite-dimensional symmetric
algebra over any field k. Let Lambda be the radical-square-zero algebra
of the oriented two-cycle and G=A tensor_k Lambda.

The algebra G is connected and self-injective. For connectedness, a
central element must commute with the two vertex idempotents and hence
have zero off-diagonal components. Commuting with the two arrows forces
its two diagonal entries to be the same central element of A. Thus
Z(G)=Z(A), with z corresponding to diag(z,z), so G has no nontrivial
central idempotent. A symmetric form for A tensored with the Frobenius
form on Lambda proves self-injectivity. On Lambda the form taking
value one on each arrow and zero on both vertex idempotents has
Nakayama automorphism swapping the vertices and arrows. Consequently
the Nakayama equivalence of G is complex rotation; the possible inverse
convention is immaterial because this rotation has order two.

**Corollary.** Every complete hereditary pair of finite G-modules whose
right class is rotation-stable is one of

    (proj G,mod G),
    (mod G,proj G).                                         (7)

**Proof.** Rotation preserves Ext and the right class, so it preserves
the left class. The latter is contravariantly finite and resolving.
It is therefore Nakayama-invariant. The input dichotomy makes it
proj G or mod G, and its right orthogonal is respectively mod G or
inj G=proj G. QED.

Now consider a large complete hereditary pair satisfying (1) and
finite right-class density. The finite-density theorem gives a finite
pair, so the corollary applies. Density then recovers the large right
class from its finite part.

For the base pair (proj A,mod A), the only possibility is

    R = Mod G = dw(Mod A).                                  (8)

Indeed, Psi(mod A) contains a disk on a nonprojective A-module. Such a
disk is not projective over G, so the finite right class cannot be
proj G. It must be mod G. Its Ind closure is Mod G.

For the base pair (mod A,proj A), the only possibility is

    R = Proj G = Psi(Proj A).                               (9)

Indeed, dw(proj A) omits the stalk on a nonprojective A-module. Hence
the finite right class cannot be mod G and must be proj G. Its Ind
closure is Proj G, since G is Artin and filtered colimits of its
projectives are flat, hence projective. Acyclic complexes with
projective cycles are contractible projective complexes, giving the
last equality.

Thus neither endpoint allows a genuinely intermediate finite-dense
rotation-stable class in this connected symmetric setting. The
successful choice is forced, and it is opposite at the two endpoints.
This is stronger than merely showing that the other fixed lift fails
over the dual numbers. It remains a restriction on possible
constructions, not a counterexample to periodic goodness ascent.

The assumption that A is nonsemisimple is needed for uniqueness in
(8)--(9): for semisimple A the two base pairs coincide, and both
periodic extreme pairs can occur. No extension of this rigidity
corollary to arbitrary Artin bases is asserted.

## 5. What remains to construct

In the full Artin problem, Section 2 gives many formal intermediate
coresolving classes. A finite complete lift would have to select one
whose derived image is reflective and whose complementary category is
represented by finite complexes on add T as in Section 3. It must also
approximate periodic modules outside dw(V). The available base finite
special approximations and Loewy filtration bound do not presently
provide these periodic adjoints or finite representatives.

The symmetric corollary shows why a uniform prescription aimed at a
proper interior class cannot work even in the endpoint examples: there
the appropriate extreme is forced. It does not exclude changing the
base realization of add T or an adaptive construction in general.

No universal intermediate-class recipe, finite-density proof, or
resolution of PIC is claimed. This bounded branch supplies the
derived interval description, its additional finite approximation
requirements, and the endpoint rigidity corollary. No computation or data output was used.

## Canonical implications

The finite periodic coresolving interval has a derived classification.
Completeness forces a reflective derived component with finite
degreewise-core representatives for its complement. In the connected
symmetric case the only finite complete rotation-stable pairs are the
two extreme pairs, which forces opposite successful choices at the
two base endpoints. Existence in the full Artin scope remains open.
