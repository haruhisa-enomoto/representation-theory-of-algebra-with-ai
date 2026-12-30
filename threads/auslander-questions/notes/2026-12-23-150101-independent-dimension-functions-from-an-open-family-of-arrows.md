# How an open family of arrows produces independent dimension functions

Date: 2026-12-23T15:01:01+09:00
Agent: Codex
Status: proved/agent

This is a matrix lemma for [AUS-059](../status/AUS-059.md).
It works in mixed characteristic. The last equation may have to be
analyzed geometrically even when every matrix to be classified is over
the original ring.

Let O be commutative Artinian local with residue k. Let B be a finite
O-algebra, M a finite central B-bimodule and d:B → M an O-linear
derivation. On arrays x of size n over M the morphisms x → y of size
m by n are the arrays over B satisfying

    d(f) + f x − y f = 0.                                      (1)

Use ordinary multiplication of morphisms. We will only use orbits on
size one and morphisms within larger block arrays. Suppose infinitely
many size-one orbits meet an open condition tested on the image in
M/m_O M. We require this condition to be invariant under isomorphisms.
A finite residue field makes the assumption impossible.

A test on y is a finite construction beginning with the column modules
Bⁿ, Mⁿ, their right operations by fixed coefficients, and

    D_y(c) = d(c) − y c.

All are natural in y, with morphisms acting by left multiplication.
Allow finite sums, kernels, cokernels, images, inverse images and
the induced maps. On parts killed by m_O one can also use finite
extensions of k, by matrices in a k-basis. This last operation remains
a finite construction over O.

**Lemma.** There are infinitely many tests, each a pair of maps
L_i,E_i from one test space to another, and for each i a sequence y_{i,n}
of size n with the following properties.

1. The y_{i,n} are triangular with repeated diagonal satisfying the open
   condition. For a preceding quotient of arrow spaces one can lift
   them triangularly, using the same chosen valid lift on the diagonal.
2. On these arrays E_i is an isomorphism. The operator E_i⁻¹L_i on
   y_{j,n} is invertible if j≠i. On y_{i,n} its zero-primary part has
   unbounded nilpotency index as n increases.
3. In particular for each i the kernel of L_i is nonzero on infinitely
   many nonisomorphic indecomposable summands of its own sequence and
   is zero on all summands of all the other sequences. This conclusion
   also holds in any Krull–Schmidt category realizing the arrays and
   the tests additively, even if not every matrix morphism lifts.

The last assertion follows by taking direct sums. On a finite list
of summands for which the kernel is nonzero the zero-primary indices
have a common bound. Summands with invertible operator do not increase
that bound. Tests over finite extensions may be read over k throughout.

The use of a simple bimodule quotient follows the Crawley–Boevey and
Tang matrix reductions, as in the [fixed-pair proof](../../brauer-thrall-ii-simpler-proof/notes/2026-12-16-005719-one-family-and-large-endolengths.md#1-reduce-with-one-fixed-pair-of-projectives).
Here the open condition can depend on the **whole** matrix. Passing to
one primitive summand of a reduced object need not respect it. Instead
we retain every label and recover a varying operator by finite tests.

## 1. Carrying columns through a reduction

At each stage use the same notation B,M,d, with columns F,G specializing
to Bⁿ,Mⁿ and derivative D as above on the slice in question. Also keep
the pairings c ↦ c u from F to G for fixed u ∈ M. For a subbimodule N
write FN ⊆ G for the sum of the images for O-generators of N. On the
slice it is Nⁿ. Similarly define FJ inside F for an ideal J. The
identifications with columns on the slice can be transported by any
isomorphism using (1).

Choose N with W=M/N a simple bimodule. If we fix the projected matrix
to be the image of v ∈ M, replace

    F by ker(F → G/FN,  c ↦ D(c) + c v mod FN),
    G by FN,
    D by c ↦ D(c) + c v on this kernel.

Indeed at y=vI_n+z, z over N, these are the columns for

    B' = {a ∈ B : d(a)+av−va ∈ N},
    M' = N,               d'(a) = d(a)+av−va,

and the array z. All required right operations restrict, and the
derivation and multiplication rules persist. The ambient construction
of the kernel makes sense also outside the slice. Equation (1) between
two arrays in this slice forces every entry into B'. A unit of B in
B' is invertible in B' by the inverse equation. Thus this keeps the
correct orbits.

Write J=rad B. On W both actions of J vanish, and the projected d(J)
is a subbimodule. If nonzero it fills W, and the action of 1+J is
transitive on W by translations. Otherwise the projected equation uses
only S=B/J, W and a derivation ∂:S → W. On columns this equation is
also accessible by tests, by using F/FJ and G/FN with the induced D.
Indeed D(ca)=D(c)a+c d(a). In this case these columns and the projected
operations are over k.

Starting at size one, if there are finitely many projected orbits
among the permitted objects, fix one having infinitely many remaining
orbits, lift its representative and pass to the preceding kernel
construction. This preserves the open condition on the new variable by
translation and restriction. The O-length of M decreases. We must
therefore reach the case d(J) ⊆ N with infinitely many projected orbits
among the permitted objects.

## 2. The geometric equation

Let Z ⊆ W(k) be the set of projected values having a permitted lift
at that step. This is open on k-points. Choose a k-linear splitting of
the projection M/m_O M → W. A nonvanishing condition is satisfiable in
a fibre exactly when the corresponding polynomial in fibre coordinates
has a nonzero coefficient, by infinitude of k. Take the union over basic
opens. The order of choices before reaching this projection is fixed.

On Z the equation is now an ordinary finite linear system in each
space of maps, with isomorphisms selected by a determinant. Two
k-points isomorphic over an algebraic closure are isomorphic over k,
again by infinitude. We shall need a family over k but may analyze the
column operations over the algebraic closure.

Choose an irreducible closed subvariety V of W over k of least
dimension with infinitely many geometric orbits on V(k) ∩ Z. In this
choice one may take the Zariski closure of the relevant k-points. They
are dense, and V is geometrically integral. To see the latter, the
coordinate ring embeds by evaluation in a product of copies of k,
and scalar extension to the algebraic closure still embeds in the
product of the extended fields by linear independence of a finite set
of coefficients. Thus the extension is reduced. A geometric irreducible
component containing a dense set of k-points is defined over k by the
same argument on its equations. More explicitly the finitely many
components cut out finitely many k-closed subsets on the k-points,
by expanding coefficients, so one such subset must be all of V.
No nonempty geometric open of V lies in a single orbit. Otherwise
outside it, in a proper k-closed set on k-points, infinitely many
orbits would remain.

Over the algebraic closure repeat Section 1 on the generic matrices
of V. At a simple quotient with d(J) zero on the quotient, S is now
a product of split matrix rings. A derivation from S into W is inner.
For example use a separability element Σ a_i ⊗ b_i with Σ a_i b_i=1
commuting with the two actions of S, given on each block by
Σ_j e_{j1} ⊗ e_{1j}. Applying differentiation to the first factor of
the commutation identity gives the inner formula. Translate by a fixed
lift to make the projected derivation zero.

A simple bimodule between different blocks has the rank orbits of
rectangular matrices. On one block it has the conjugation action on
square matrices. This follows from the matrix units or the split
enveloping algebra. Until a square with some **nonconstant characteristic
coefficient** occurs, one can put the projection into a fixed form
on a nonempty geometric open by a rational change of basis. For the
square case with constant characteristic polynomial the eigenvalues
are constants and the ranks of the finitely many relevant powers are
generically constant, so take the corresponding Jordan form. In the
translation case the form is zero. To obtain the rational change in
the current ring solve the linear equation for equivalence to the
constant projection. The determinant on its solution space is not
identically zero since units lift modulo J. Gaussian elimination at
generic rank and specialization of free coordinates give a rational
unit after shrinking. Then carry along the remaining entries and use
the kernel construction.

These steps must reach a varying characteristic coefficient. Otherwise
the strictly decreasing dimension terminates in a constant orbit on a
nonempty geometric open, excluded by the choice of V. All steps, open
sets and coefficients use just one finite field extension K/k. In
particular on a nonempty geometric open there is a square matrix T(x)
of fixed size over K(V) with nonconstant characteristic polynomial.

## 3. The operator is a finite test

At this last projection the active block is Mat_b(K) with the same
matrix space as simple bimodule. In the two projected column spaces
take the first column by right multiplication by the first diagonal
idempotent of this block. Multiplication of the first space by the
bimodule's identity matrix in the block gives an isomorphism E onto
the second on our slice. The negative projected D, after the fixed
translation, gives a map L between these spaces which in the same
bases is the active square operator. Here projection on the target
can always be included in the definition. The maps and idempotents
on the intermediate tests exist by the right operations in Section 1.

In particular for a point x of our open set, L relative to E is T(x)
up to similarity. This holds also for x over K[z]/(zⁿ) in the open set,
with coordinates substituted by multiplication matrices on this free
K-space. We require x to lie on V scheme-theoretically. The rational
normalizations of Section 2 are identities on an open subscheme of the
integral variety, so they apply to these infinitesimal points. Reading
a unit change of basis over that ring as a block matrix is an
isomorphism in (1). The kernel constructions at the fixed projections
then give exactly the stated columns over K, with z acting by its
nilpotent shift. At the first projected equation, before extension to
K, any array over O lifting the given k-array works. Its projection,
column by column, discards all subsequent entries of that lift.

## 4. Separating parameters without a separability hypothesis

Factor det(t−T) over the function field after extending the constants
to an algebraic closure. Discard all its constant roots with full
multiplicities. This gives a monic polynomial p(t) of positive degree
with no constant root. Enlarge K finitely to contain the constant roots
and shrink the open set so that the coefficients are regular there,
with no collisions between the two parts. For any fixed λ from the
algebraic closure, p(λ) is not identically zero. Choose successively
smooth k-points x_i of V in Z and this open set, with the root sets
of p at them disjoint even after taking all conjugates over k.
At each step only finitely many constants are excluded. The smooth
locus is dense by geometric integrality and the required k-points are
dense in every such open, by the choice of V. Coefficients defined over
K cause no difficulty by the expansion argument of Section 2. Exclude
also conjugates of all constant roots.

Let q_i ∈ k[t] be the minimal polynomial of a root of p at x_i, allowing
inseparability. Then

    det q_i(T)

vanishes at x_i but is nonzero as a rational function. At x_j with
j≠i it is nonzero. Choose a formal arc x_i(z) through x_i defined
over k in V on which this function is nonzero in K[[z]]. Indeed the
completed local ring at the smooth rational point is a power series
ring over k. In regular coordinates take a straight line with k-direction
avoiding the first nonzero homogeneous term over K. One can equally use
the formal inverse function theorem at an invertible Jacobian minor.

Read x_i(z) modulo zⁿ as a triangular array in W of size n, with
constant diagonal x_i. Lift it at the first k-projection, using a fixed
permitted lift on the diagonal and arbitrary preimages above it, with
zeros below. Undo the earlier additions of fixed diagonal representatives.
This gives the required y_{i,n}. Only the constant diagonal was subject
to the open condition.

For the test use q_i of the operator in Section 3. To avoid taking
inverses outside the slice, the assertion about a pair of maps can be
implemented by linearizing the polynomial. For q of degree r use r
copies of the column space and r copies of the target. Take the
diagonal isomorphism with entries E and the pencil with diagonal L
minus the companion matrix of q times E (that is, I_r ⊗ L − C_q ⊗ E).
Its relative operator is the difference I_r ⊗ T − C_q ⊗ I. Its
determinant is det q(T), by triangularizing the companion matrix
over a splitting field. This uses all multiplicities.

On the i-th arc the operator is invertible over K((z)) but singular
at z=0. Its kernel dimensions on K[z]/(zⁿ) are bounded by the valuation
of its determinant by the elementary divisors over K[[z]]. Yet its
zero-primary dimension is at least n, since the triangular array has
n identical singular diagonal blocks. The largest zero Jordan block
therefore grows without bound. On the j-th arc with j≠i it is invertible.
This proves the lemma.
