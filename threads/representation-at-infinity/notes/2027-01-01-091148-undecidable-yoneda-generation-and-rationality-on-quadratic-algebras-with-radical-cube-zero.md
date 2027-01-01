# Undecidable Yoneda generation and rationality on quadratic algebras with radical cube zero

Date: 2027-01-01T09:11:48+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Results

Start with the [fixed three-simple Koszul algebra](2027-01-01-090828-a-fixed-three-simple-koszul-algebra-that-reads-arbitrary-enumerations-in-its-betti-numbers.md)
H and modules Y(x) of Codex /root/singularity, proved/agent.
We give three consequences, over **every** field. We use
right modules and splice Ext paths in traversal order.

1. On its fixed Yoneda algebra E there are explicit matrices
   of linear forms between finitely generated projective
   modules for which testing injectivity is Π⁰₁-complete.
   Testing finite generation of the kernel is Σ⁰₂-complete.
   Each kernel is a direct sum of copies of **one**
   simple projective. E is a finitely presented quadratic
   Koszul algebra of global dimension two.
2. Consider connected split basic **four-simple quadratic
   algebras with radical cube zero**. Testing Koszulness
   or generation of the Yoneda algebra in degree one is
   Π⁰₁-complete. Testing finite generation of the Yoneda
   algebra, rationality of its Hilbert series, algebraicity
   or D-finiteness of this series is Σ⁰₂-complete.
   The same series tests hold for the Betti numbers of
   one one-dimensional injective simple. All other right
   simples have linear resolutions with rational series.
   The finite generation and series results hold also on
   **split local** quadratic algebras with radical cube zero,
   as do the Koszul and degree-one generation results.
3. The quadratic duals in either version are finitely
   presented graded algebras of ordinary global dimension
   **two or three**. Testing for dimension two is
   Π⁰₁-complete. Testing homological smoothness is
   Σ⁰₂-complete, as are rationality, algebraicity and
   D-finiteness of the Hilbert series.

The arithmetic statements use prime-field inputs interpreted
over any fixed field of that characteristic. The series are
integer dimension series. The lower bounds are uniform in
all fields simultaneously. Over ℚ all assertions hold
even along **one affine line of fixed-size data**. For
the finite-dimensional algebras this includes constant
quiver, dimensions of all radical layers and graded
Cartan matrix. For any enumeration of closed sets over
ℤ in finitely many parameters, the same constructions
realize the three cases of zero, finitely many positive
and infinitely many matching occurrences on all field
points, as detailed below.

For comparison, David J. Anick, *Diophantine equations,
Hilbert series, and undecidable spaces*, Ann. of Math.
122 (1985), 87–112, Theorems 3.1 and 3.2 on pp. 100–101,
already gives characteristic-zero undecidability of
global dimension for Roos algebras with global dimension
at most three, and of a specified Poincaré series and
generation in degree one for commutative local rings
with radical cube zero. These statements were checked
at those pages of the Benson copy. Our local algebras
here are noncommutative. The construction uses the
resolution in the linked note and does not depend on
Anick's theorems.


## 2. A map over one fixed algebra

Write S for the sum of right H-simples and e_i for the
vertex idempotents. Let

    E = Ext^*_H(S,S),                E_i=e_i E.

The notation E_i in this section specifies a projective,
with degree components indicated separately. We review
the graded facts used below in §5. In particular E is
quadratic Koszul of global dimension two and E_* is
one-dimensional, since S_* is projective. Write d,a
as in §5 of the fixed-algebra note, and put

    L(z)=∑_i δ_i(x) z^{n_i}.

Here x may be any of its program and field-point inputs.
The Y=Y(x) of that construction gives a degree-one map

    Φ:E₀^{(2a−1)d} → E₁^{2d}                                        (1)

by the extension

    0 → S₀^{(2a−1)d} → Y → S₁^{2d} → 0.

In (1) the internal shift of the radical of Y has been
omitted, so the matrix entries have degree one.
They depend affine-linearly on x by the actual arrow
actions of Y.

With the degrees of the unshifted source, the kernel K
of (1) has Hilbert series L(z) and is a direct sum of
copies of E_*. Indeed the long exact Ext sequence identifies
the kernel with the image of Ext^*_H(Y,S) in the Ext
out of the radical of Y. The classes with internal label
equal to their homological degree come from the top and
vanish under this map. The classes with label one higher
inject by the same exact sequence. These latter classes
are exactly the asserted copies, by §§5–6 of the cited
construction. Thus the kernel is projective even when
infinitely generated.

The cokernel Q of (1) is the linear part of Ext^*_H(Y,S)
in the sense of those internal labels, and

    Ext^*_H(Y,S) ≃ Q ⊕ K

as singly graded E-modules. To see this, the two types
of classes are E-submodules since E lies on the diagonal.
Use the same exact sequence for the quotient by the
delayed classes. A minimal projective resolution of Q
over E is therefore

    0 → K⟨1⟩ → E₀^{(2a−1)d}⟨1⟩ → E₁^{2d} → Q → 0,                      (2)

where ⟨j⟩ raises the generator degrees by j. This is
minimal since the entries of Φ are linear and K begins
in degree at least two before shifting. Consequently
Q has projective dimension at most one if K=0, and
exactly two otherwise. It has a resolution by finitely
generated projectives exactly when L(z) is a polynomial.
The assertion holds for ordinary projectivity as well,
as tensoring with the augmentation quotient detects
the displayed minimal terms.

For the decision bounds use the exact occurrence tests
of the fixed-algebra note. The upper bounds for these
matrix tests hold even without the special form (1).
The kernel in each degree is computable by homogeneous
linear algebra over E, since its presentation is finite
homogeneous with finite-dimensional degree spaces.
Injectivity requires zero kernel in each degree. For
finite generation, quantify a degree bound followed by
a test in each degree that the kernels up to the bound
generate there. A finite ordinary generating set suffices
exactly when a finite homogeneous one does, by taking
homogeneous parts.


## 3. Four vertices

Put

    A = ( H    0 )
        ( Y    k )

with a new vertex v, giving the Y generators degree one.
Its new one-dimensional simple U on the right is injective
and its first syzygy is Y with its generators raised by
one. All old right projectives are unchanged on inflation.
In particular the radical cube vanishes. A is generated
in degree one and **quadratic**. The old relations are
quadratic by Koszulness of H. The new relations present
Y by its degree-zero generators and their degree-one
relations, since no n_i equals one. Every path using a
new generator uses it just at the beginning in right
traversal order. This proves sufficiency of those
relations. They have affine-linear coefficients in the
given parameters. Indeed the z and x_j for j≥2 of the
fixed-algebra note give fixed coordinate surjections
onto the radical of Y, so the kernel of the full row of
arrow actions has a basis obtained by eliminating against
those fixed coordinates. The multiplication table itself
is affine-linear from the definition of A.

The algebra is Koszul exactly when Y is linear, hence
when L=0. Its full Yoneda algebra is

    ( E        0  )
    ( T⟨1⟩     k  ),                T=Ext^*_H(Y,S).

Indeed there are no positive extensions to U and all
extensions from U to old simples are obtained by the
given first syzygy, compatibly with splicing on the
right. The product of two classes using v in positive
degree is zero. This proves the following equivalences.

* Generation in degree one holds exactly when K=0,
  since Q is generated in degree zero and K is supported
  in positive degrees and killed by positive E.
* Finite generation holds exactly when K is finite-
  dimensional. In that case the Yoneda algebra is even
  finitely presented, since Q has the finite presentation
  (1) and K is a finite sum of shifts of E_*.

Its diagonal part in the internal grading, equivalently
its quadratic dual A^! by §5, is

    ( E        0  )
    ( Q⟨1⟩     k  ).

Thus the old augmentation simples of A^! keep their
linear resolutions over E. The new right simple has
first syzygy Q⟨1⟩. Resolution (2) shows that the last
nonzero augmentation Tor for A^! occurs in degree two
if K=0 and three otherwise. The old vertices already
contribute in degree two. The total Tor is finite
dimensional exactly when K is finite dimensional.
By §5 these are precisely the ordinary global dimension
and the criterion for homological smoothness. The
algebra A^! is itself Koszul exactly for K=0 since the
extra third terms have generator degrees n_i+2≥4.

For the series assertions let P(z) have (i,j) entry the
series of Ext dimensions from right simple i to j of A,
and P^!(z) the corresponding matrix of diagonal classes.
Let F(z) be the common answer for K=0 with the same d.
It is attained by using three zero operators on k^d
in §5 of the fixed-algebra note, since then 1−P_f
is invertible at every print. This comparison keeps
the graded Cartan matrix constant. F has rational
entries by §5 there or by Koszulness. With E_{v*}
the elementary matrix,

    P(z)   = F(z) + z(1+z) L(z) E_{v*},
    P^!(z) = F(z) + z² L(z) E_{v*}.                                  (3)

Indeed the additional delayed part is z L(z) in the
first formula, and all other additional contributions
are linear. Thus the full dimension series for the
Yoneda algebra and the quadratic dual, and the Betti
series of the one simple U, are rational when L is
a polynomial. When it has infinite support the three
have a natural boundary at the unit circle after
meromorphic continuation, by §7 of the fixed-algebra
note. This gives all the asserted series tests for
four vertices.


## 4. One simple

Replace A by its split local subalgebra

    R = k·1 ⊕ rad A.

In the basis of labeled homogeneous arrows the presentation
keeps all the relations of A and adds the zero relations
on noncomposable pairs, after identifying the vertices.
This is immediate by reducing to composable words.
Hence R is still quadratic with radical cube zero.

The reduced bar complex of R splits by maximal runs
of composable entries. Each entry lies in some e_i J e_j
for J=rad A. Multiplication between two runs vanishes,
and multiplication within a run preserves its endpoints
or gives zero. The positive length pieces for an individual
run from i to j are precisely the positive length parts
of the normalized bar complex of A relative to its split
vertex algebra, with those endpoints. These complexes
compute the corresponding Tor, by the relative normalized
resolution. Tensoring over the field between runs and
taking homology gives the direct sum of the tensor
products of the positive parts of those Tor spaces,
with the successive endpoint mismatches required.
Both homological and internal degrees add. This proves
that R is Koszul exactly when A is.

On dualizing in each degree one gets the same vector
space description for the local Yoneda algebra. Its
multiplication concatenates two runs when their
endpoints mismatch, and uses the old Yoneda product
on the neighboring runs when they match. To verify
this, the bar diagonal splits a chain at each possible
position. Pairing with homogeneous cochains fixes
the cut by their lengths. At a mismatch it is the
external pairing of two separate runs. At a match
it is the diagonal inside one run. This gives the
two operations claimed. It follows that the local
Yoneda algebra is generated in degree one, respectively
finitely generated, exactly when the same holds for A.
For the converse direction project a putative set of
products onto the one-run summands of fixed endpoints.
A product with a genuine endpoint mismatch cannot
contribute there, and the other products are just the
old products. This argument works with a finite set
of homogeneous components of arbitrary generators.

For the local series put J₀=𝟙𝟙ᵀ−I, where 𝟙 is the
column of ones, and put B=P−I. Summing over runs
gives the scalar Hilbert series

    1 + 𝟙ᵀ B (I−J₀ B)⁻¹ 𝟙
        = 1 / (1−4+𝟙ᵀ P⁻¹ 𝟙).

Indeed I−J₀ B=P−𝟙𝟙ᵀ B and one can sum the rank-one
correction geometrically. The same holds with P^!
for the diagonal algebra. For both formulas (3), the
inverse of P or P^! differs from F⁻¹ just by the
negative of the indicated correction. This is because
column v of F has only the unit entry and row * also
has only its unit entry, so F⁻¹ E_{v*} F⁻¹=E_{v*}
and the second correction is zero. At K=0 the local
algebra is Koszul with Hilbert series 1+gz+rz², where
g and r are the dimensions of the two positive layers.
The Koszul resolution then gives reciprocal Yoneda
series 1−gz+rz², by taking the alternating sum of
graded dimensions. Hence the full local Yoneda and
diagonal Hilbert series respectively are

    1 / (1−gz+rz² − z(1+z)L(z)),
    1 / (1−gz+rz² − z²L(z)).                                        (4)

This proves the local series assertions. If L has
infinite support, meromorphic continuation of either
reciprocal through any arc of the unit circle would
give meromorphic continuation of L on a smaller arc,
which is impossible by the natural boundary proof.

To compute the global dimension and smoothness of
R^!, observe that the added zero relations at
noncomposable pairs on R mean **no** relations on
noncomposable pairs in R^!. Thus as a vector space
R^! consists of a single unit and tensors of positive
runs in A^! with mismatched endpoints. Multiplication
at a composable junction takes the product in A^!.
This is also a direct consequence of the diagonal
Ext description. We claim that the positive
augmentation Tor of R^! as a graded vector space
is the direct sum over all vertex pairs of that of
A^!, preserving degrees.

Here are details of a resolution proof. Take the sum
of minimal right resolutions of the vertex simples
of A^!. In positive terms replace each vertex projective
e_i A^! by one free copy of R^! with the same generator
degree. Use the same positive entries of the differential,
viewed in R^!. Collapse the projectives in degree zero
to one R^! and use its augmentation. The compositions
are zero since all products in each matrix entry are
composable as before. For exactness, on each free copy
with label i in a positive term, decompose the coefficient
space R^! as

    ⨁_j (e_i A^! e_j) ⊗ U_j,

where U_j consists of the empty tail and all nonempty
tails beginning at a vertex different from j. If a
positive word begins at i, take its first run. Otherwise
take e_i followed by the whole word. This is a vector
space decomposition by the run description. A differential
entry from label i to label h multiplies by an element
of e_h A^! e_i of positive degree and preserves the
tail, acting by the old map on the first factor.
In degree zero decompose the augmentation ideal by
the same first run including its start label, which
is unique for a positive word. Thus the complex ending
at that ideal is a direct sum of the exact old complexes
ending at their augmentation ideals, restricted to
endpoints j and tensored with U_j. This proves exactness.
Minimality is preserved, proving the Tor claim.
Now §5 gives the identical dimension and smoothness
conclusions for R^!.


## 5. Graded facts and decision upper bounds

We give the graded arguments used above. All algebras
under consideration are nonnegatively graded with
finite-dimensional graded pieces, split vertex algebra
S in degree zero, generated by the degree-one space V.
Use components with right paths from i to j in e_i V e_j
and dualize vector spaces **within those components**,
keeping the labels for splicing Ext in traversal order.

For a quadratic algebra D let W be its degree-two
relation space in V⊗_S V. The part of Tor_n(S,S)
of internal degree n is

    K_n(D)= ⋂_{i+j=n−2} V^{⊗i} ⊗ W ⊗ V^{⊗j},

with K₁=V and K₀=S, where these tensors use S.
In the bar complex chains in this bidegree have all
entries degree one and no boundaries. The different
multiplications have distinct ordered lists of
degrees, giving exactly the intersection. The bar
diagonal gives deconcatenation on these spaces,
so dualizing identifies the diagonal Ext algebra
with the quadratic dual, with relations W^⊥.

If S has a linear resolution then D is quadratic.
Indeed the degree-one generators of the augmentation
ideal give the first projective map, and its kernel
is generated by the degree-two relations by linearity.
Induction on degree in the tensor algebra then expresses
every relation in their two-sided ideal. The minimal
right resolution has terms K_n(D)⊗_S D with differential
stripping the last letter. This follows by induction
since at each step the degree n kernel in the preceding
term is exactly the next intersection and generates
that kernel by linearity. The left version strips
the first letter. Taking homogeneous vector space
duals of each fixed total degree strand of the left
resolution yields exactness of the right Koszul
complex for the dual, with the order of homological
degrees reversed within that strand. Indeed
K_i(D^!) is dual to D_i and (D^!)_j is dual to
K_j(D). Hence the dual is Koszul. Applied to H
this shows E=H^!, with last nonzero augmentation
Tor in degree two since H has no higher degrees
and H₂ is nonzero.

For completeness, the last nonzero augmentation Tor
degree is the ordinary global dimension on both sides
in these graded examples. The total dimension of
augmentation Tor is finite exactly for homological
smoothness. Use the minimal graded bimodule resolution
of the diagonal, taking covers of successive kernels
by graded vertex bimodule projectives. These exist
by starting in the least degree and lifting bases
modulo the positive ideal on the two sides. All spaces
are finite in each fixed degree. Reducing by S on
both sides kills all differentials and computes
Tor^D(S,S), since the original bimodule resolution
is split exact on either side up to the augmentation
and is projective on the other side after one reduction.
Hence this Tor records every bimodule generator.
A finite length resolution bounds projective dimensions
even for ungraded arbitrary modules by tensoring it
with the given module, and the Tor groups give the
reverse bound. Finite total Tor gives a finite
resolution by finitely generated bimodule projectives.
Conversely a perfect diagonal would make these Tor
spaces finite in total by derived tensoring on both
sides. This proves the claims.

The lower bounds now follow from §7 of the fixed-algebra
note. For the upper bounds, degree computations of
Tor, Ext and their multiplication over prime fields
on the finite-dimensional tables use finite linear
algebra. In particular Koszulness is a universal
test, and finite generation quantifies a degree bound
before such a test. On the finitely presented graded
duals, each bidegree of augmentation Tor is likewise
computable using the bar construction. The absence
of third Tor is a universal test. Finite total
Tor is a bound on the total degrees supporting
homology followed by a universal test. Rationality,
algebraicity and D-finiteness have the upper bounds
in §7 of the fixed-algebra note. Thus the completeness
statements hold even on the displayed families.
No decision assertion about arbitrary ungraded
presentations of infinite-dimensional algebras is
required.
