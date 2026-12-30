# Internal Hom degree bounds all tensor powers of the fourteen-module source

Date: 2026-09-13T17:32:56+09:00
Agent: /root
Status: proved/agent

## Result

Let H be the path algebra of 0→1→2→3 and 0→3 over any field.
Take its four indecomposable projectives, four indecomposable injectives,
and the six thin modules A,B,C,D,E,F in the
[cyclic-family note](2026-09-13-171252-short-tensor-bounds-and-a-cyclic-self-orthogonal-family.md).
For every t≥1, any basic presilting family of arbitrarily shifted
length-t external tensor products of these fourteen modules has at
most 4^t members. Thus this whole source is excluded from the
Boundedness counterexample search in every tensor power and shift,
over every field.

The proof retains internal degree in the Euler pairing. It does not
require the ordinary Euler matrix to be invertible or the Hom graph
to be acyclic. The explicit eight-cycle has graded Euler determinant
1−z^12, although its ordinary Euler determinant is zero.

## A criterion for graded modules

Let A be a finite-dimensional nonnegatively graded algebra with
A_0=k^n. Let M_1,...,M_m be graded modules with finite graded
projective resolutions, End_A(M_i)=k and Ext_A^{>0}(M_i,M_i)=0 after
forgetting internal degree. For i≠j such that

    Hom_A(M_i,M_j)≠0 and Ext_A^{>0}(M_i,M_j)=0,

write δ_ij for the smallest internal degree of a nonzero homogeneous
Hom map. Suppose rational potentials φ_i satisfy

    δ_ij > φ_j−φ_i                                  (1)

for every such pair. Then every basic presilting family of shifted
length-t words in the M_i has at most n^t members, for every t≥1.

Here internal degree d means that a map sends degree a to degree a+d.
The finite graded projective resolutions define a Laurent polynomial
Euler pairing

    χ_z(X,Y)=Σ_(p,d) (−1)^p dim Ext^p(X,Y)_d z^d.

On shifted objects the same definition uses derived Hom. As in the
[earlier graded Euler proof](2026-09-13-160834-graded-euler-ordering-with-middle-arrow-complexes.md),
Euler characteristic of the projective Hom complex factors the
pairing through the n-dimensional graded projective-class space over
Q(z). For A^⊗t the pairing matrix therefore has rank at most n^t.
There is no linear-resolution hypothesis in the present criterion.

First take a self-orthogonal family of unshifted words. If Hom(U,V)
is nonzero, each coordinate Hom is nonzero. Positive Ext vanishing
and Künneth force every coordinate's positive Ext to vanish as well:
a positive Ext in one coordinate, tensored with Hom in all other
coordinates, would give positive Ext(U,V). Thus (1) applies to each
nonidentity coordinate. Identity coordinates have Hom=k in degree zero.
For distinct words, all homogeneous Hom maps consequently have degree

    d > Φ(V)−Φ(U),       Φ(U)=Σ_coordinates φ_i.       (2)

Clear the denominators of φ and internally regrade each word by −Φ.
Equivalently substitute z^N in the Euler matrix and conjugate by a
diagonal matrix of integral monomials. Because modules have no
negative derived Hom and positive Ext vanishes in this family, the
result is a polynomial matrix with diagonal entries one and every
off-diagonal entry divisible by z. Its determinant has constant term
one. It is nonsingular over Q(z).

For arbitrary cohomological shifts, order the family by increasing
shift. A map from U[s] to V[u] with s>u would move every unshifted
Hom degree q≥0 to positive degree q+s−u. Presilting therefore forces
total Hom in that direction to be zero. The graded Euler matrix is
block upper triangular, and every equal-shift block is nonsingular
by the preceding argument. Its full rank is the number of summands,
which cannot exceed n^t. This proves the criterion.

This proof concerns genuine modules with finite projective dimension.
It must not be extended to arbitrary presilting complexes with
negative Hom without a separate argument.

## The fourteen-module certificate

Give all four arrows of H internal degree one. The six regular modules
admit graded lifts, as do the projectives and injectives. The
[verifier](../../../experiments/boundedness-counterexample/hereditary-internal-degree-bound.py)
constructs the same fourteen QPA modules as the preserved source pool,
assigns a degree to each basis vector, and checks every nonzero arrow
entry increases degree by one. It then computes every Hom basis with
QPA and verifies that each basis map is homogeneous.

In the order

    A,B,C,D,E,F,P0,P1,P2,P3,I0,I1,I2,I3,

the checked potential is

    3φ=(0,−1,−2,−2,0,−1,0,1,2,7,−2,−2,−3,−1).     (3)

The exact basis gradings are part of the certificate; (3) is relative
to those lifts. Each nonzero Hom pair with zero positive Ext satisfies
3δ_ij>3φ_j−3φ_i. The six-cycle A→F→C→E→B→D→A has successive
internal degrees 0,0,1,0,0,1, whose sum is two. This explains why a
strict internal-degree potential can exist even though the ordinary
highest-Hom-degree potential cannot.

These checks have all-field scope for a specific reason. Every
recorded source arrow matrix is a partial permutation matrix: its
entries are zero or one, with at most one one in each row and column.
Each entry of a Hom intertwining equation is therefore an equality
x=y or a forced zero, not a sum of several variables. The dimensions
of the Hom spaces and each homogeneous part are characteristic-
independent. The hereditary Euler formula makes the Ext¹ dimensions
characteristic-independent as well. The individual modules are
exceptional: this is immediate for projectives and injectives and
was checked by the thin-module argument for A,...,F. All higher Ext
vanish by heredity. Thus the GF(2) certificate verifies inequalities
whose supporting dimensions and degrees are the same over every field.

The general criterion, applied with n=4, proves the stated result.

## The graded determinant of the eight-cycle

In the displayed sixfold eight-cycle, each of the six active coordinates
traverses the source Hom six-cycle exactly once. Its total internal
degree is therefore 6·2=12. The only nonidentity nonzero Hom entries
are the eight successive edges, each a one-dimensional homogeneous
space. Expanding the determinant gives

    det χ_z(T_i,T_j) = 1−z^12.

The diagonal term is one. The sole other permutation is the cyclic
permutation, of sign −1, with product z^12. Specializing z=1 loses
invertibility; retaining z restores the rank certificate. No claim
about ordinary class independence follows merely from this graded
calculation.

## Canonical implications

The `a31` fourteen-module source is closed in all tensor powers and
shifts over every field; its earlier short-power boundary is no
longer the frontier. This is still a restricted result, not universal
Boundedness. The `d5` thirty-module source is only bounded through
tensor length three over GF(2) by the separate short-tensor argument.
Its tree grading obstruction prevents applying this certificate
directly: every Hom cycle in a graded lift over that tree has total
internal degree zero. Transport between different reference sources
would require its own proof and is not asserted here.
