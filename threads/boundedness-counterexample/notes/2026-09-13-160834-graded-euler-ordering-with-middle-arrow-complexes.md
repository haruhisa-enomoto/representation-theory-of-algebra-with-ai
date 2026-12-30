# Graded Euler ordering with middle-arrow differentials

Date: 2026-09-13T16:08:34+09:00
Agent: /root
Status: proved/agent

## Statement

Let A=⊕_(h≥0)A_h be a finite-dimensional graded k-algebra with
A_0=k^n. Fix primitive projectives P_1,...,P_n, generated in internal
degree zero. A linear projective complex X has X^a a sum of these
projectives with generators in internal degree −a; its differential
has internal degree zero, so its matrix coefficients lie in A_1.

Let X_1,...,X_m be bounded linear complexes. Assume each is presilting
after forgetting internal grading and has endomorphism ring k in the
ungraded homotopy category. Define

    L_ij^p = the space of degree-p chain maps X_i→X_j
             whose matrix coefficients have path degree zero.

Equivalently these maps have internal degree −p. There are no
homotopies of this internal degree: their coefficients would have
degree −1. Suppose rational numbers φ_i satisfy

    p>φ_j−φ_i whenever L_ij^p≠0 and (i,j,p)≠(i,i,0).    (1)

Then, for every t≥1, a basic presilting family of arbitrarily shifted
length-t tensor words in the X_i has at most n^t members. Tensor
products are over k and carry the usual differential signs. A needs
neither finite global dimension nor Koszulity for this criterion.

For the four-vertex algebra A_2 with

    f:0→1, h:2→3, g:0→3, t_1,t_2:1→2,
    f t_i=t_i h=0,

the criterion applies, over every field, to the ten complexes of
[the previous source family](2026-09-13-151449-graded-tensor-word-ordering.md)
together with

    K_m-up:   P_2^m → P_1^(m+1),
    K_m-down: P_2^(m+1) → P_1^m,       m=1,2,

using t_1 on the main diagonal and t_2 on the adjacent diagonal.
Consequently this fourteen-object pool cannot give a Boundedness
counterexample by any tensor power and any relative shifts. The final
section extends the same conclusion to both Kronecker families for
every m≥1, not just m=1,2.

## The graded Euler pairing

For two bounded graded projective complexes put

    χ_z(X,Y)=Σ_(p,q) (−1)^p dim_k Hom_K^p(X,Y)_q z^q,

where q is the internal degree of a homogeneous map. This is a finite
Laurent polynomial. If X,Y are linear, a degree-p cochain of internal
degree q has coefficients in A_(p+q). Hence Hom_K^p(X,Y)_q is zero
whenever p+q<0.

Suppose X and Y belong to a presilting family. Positive cohomological
Hom vanishes. For the remaining degrees p≤0, the inequality p+q≥0
forces q≥0. Thus χ_z(X,Y) is a polynomial in z, with

    χ_z(X,Y)|_(z=0)=dim_k Hom_K^0(X,Y)_0.                (2)

Only coefficient-degree-zero chain maps contribute to this constant
term. In particular, no cancellation with negative cohomological Hom
is possible at z=0.

Let C_A(z)_ij be the Hilbert polynomial of Hom_A(P_i,P_j), and write

    g_X(z)=Σ_a (−1)^a z^(−a) (multiplicity vector of X^a).

Euler characteristic of the finite Hom complex gives the factorization

    χ_z(X,Y)=g_X(z^−1)^T C_A(z) g_Y(z).                 (3)

It follows that every matrix of these pairings has rank at most n
over Q(z). Over A^⊗t the corresponding rank bound is n^t. No Cartan
determinant assertion is involved; only the size of the middle matrix
in (3) is used.

If a complex is shifted cohomologically by s, reassign its internal
generator degrees so that it is again linear. Then

    g_(X[s])(z)=(−1)^s z^s g_X(z),
    χ_z(X[s],Y[u])=(−1)^(s+u) z^(u−s) χ_z(X,Y).        (4)

This records both grading conventions explicitly.

## Tensor words and the constant-term order

For a word w=(i_1,...,i_t) put Φ(w)=Σ_a φ_(i_a).
Each factor Hom group has coefficient degree p+q≥0. Therefore the
coefficient-degree-zero part of the graded Künneth decomposition uses
only coefficient-degree-zero factors:

    L_(w,v)^p = ⊕_(Σ p_a=p) tensor_a L_(i_a,j_a)^(p_a). (5)

If w≠v and the left-hand side is nonzero, at least one factor has
i_a≠j_a. Inequality (1) applies strictly to every nontrivial factor;
the only exempt factor is its scalar identity in degree zero. Thus

    p>Φ(v)−Φ(w).                                      (6)

In (1), diagonal negative-degree L would be impossible; diagonal
positive-degree L is already excluded by presilting. Consequently the
only diagonal factor in (5) is indeed the degree-zero identity.

For shifted words w[s],v[u], a nonzero constant term in (2) comes
from L_(w,v)^(u−s). By (6) it strictly increases the value

    s−Φ(w).

Repeated copies of the same word cannot have distinct shifts in a
presilting family, since its identity would give positive Hom in one
direction. Order the family by s−Φ(w). Its constant-term matrix is
upper triangular with all diagonal entries one. The latter assertion
uses End_K of each tensor word being k: all positive self-Hom of every
factor vanishes, so only degree-zero factors contribute to total
degree-zero self-Hom.

The polynomial Euler matrix has determinant with constant term one.
It is therefore nonsingular over Q(z). Combining with (3) gives the
bound n^t. Possible identifications of word presentations cannot
increase the basic count; select one presentation for each summand.

## A certificate for the fourteen-object family

Order the source objects as

    P0,P1,P2,P3,f,g,h,fg,gh,fgh,K1-up,K1-down,K2-up,K2-down.

The following potential satisfies (1):

    5φ=(0,−3,−3,−3,0,−1,−2,−2,0,−1,1,−2,0,−1).       (7)

Here all complexes are linear for the path-length grading on A_2.
To compute L, replace each projective occurrence P_i in degree a by a
vector-space vertex (i,a). For every arrow j→i in the original quiver,
put a cover arrow (i,a)→(j,a+1). Its representation matrix is that
arrow's coefficient in the complex differential. Scalar-block chain
maps are precisely representation maps on this degree cover. Its
path algebra is hereditary, but no derived equivalence or transfer of
the full Hom profile is being asserted.

For the fourteen shapes, source and target supports have two adjacent
levels. Only p=−1,0,1 can occur. Place the source at levels 1,2 and
the target at levels 1−p,2−p. Four levels suffice for all three
possibilities, including stalks. The
[verifier](../../../experiments/boundedness-counterexample/middle-arrow-graded-ordering.py)
uses QPA to compute every one of these 588 scalar-chain-map dimensions
over GF(2) and checks (7), as well as L_ii^p=k for p=0 and zero otherwise.

This certificate is field-independent for a concrete reason. Every
arrow matrix in every cover representation is a partial permutation
matrix: each row and column contains at most one entry, which is one.
Every entry of an intertwining equation is consequently x=y, x=0,
or a tautology. The solution space has a basis obtained by assigning
one scalar to each unforced equivalence class of variables. Its
dimension is the same over every field. Degree-shift signs can be
removed by alternating changes of basis at consecutive levels before
writing the cover equations. Thus the GF(2) calculation verifies an
integer equality system whose ranks have just been proved to be
characteristic-independent.

The old ten complexes are presilting with End=k by the earlier
all-field calculation. For the new four complexes, the self-Hom
complex has no degree-minus-one term, and its degree-zero to
degree-one differential is the Kronecker intertwining map. The same
equality-system argument proves its rank independent of the field.
The checked GF(2) self-profile (0,1,0) therefore proves the required
End=k and positive vanishing over every field. Equivalently these are
the standard exceptional preprojective and preinjective Kronecker
representations. No finite-field extrapolation without a rank argument
is being made.

Equations (1)–(7) now prove the stated all-power, all-shift bound for
the fourteen-object pool.

## Why the ordinary certificate failed

The [ordinary projective-class obstruction](2026-09-13-155438-middle-arrow-obstruction-to-projective-class-certificates.md)
remains correct. It concerns constant rational bilinear forms after
forgetting internal grading. The present form retains z until after
presilting has ensured nonnegative powers.

For example, on F=(P_1→P_0) and C=fgh over A_r, the graded Euler
matrix is

    [[1,       1],
     [−r z²,  1−r z²]].

At z=0 it is triangular with diagonal one. At z=1 both cross entries
are nonzero and the ordinary strict-ordering inequalities contradict
one another. The distinction is between two different certificates,
not a reversal of the earlier calculation.

## Both entire Kronecker families are excluded

The source enlargement may include K_m-up and K_m-down for every m≥1.
Each is indecomposable presilting with End=k over every field. Write
U_m and D_m for their degree-cover representations. Comparing the
two adjacent-diagonal matrices gives

    dim Hom(U_m,U_n)=max(n−m+1,0),
    dim Hom(D_m,D_n)=max(m−n+1,0),
    dim Hom(U_m,D_n)=m+n,
    Hom(D_m,U_n)=0.                                    (8)

For clarity, a map U_m→U_n consists of matrices A of size m×n and
B of size (m+1)×(n+1). Intertwining the two inclusions identifies the
first m rows of B with [A 0] and the last m rows with [0 A]. Overlap
gives a diagonal recurrence and zero boundary entries, leaving
max(n−m+1,0) free diagonals. Duality gives the D→D formula.
For U_m→D_n the overlap instead gives an antidiagonal recurrence on
an m×(n+1) matrix with m+n free antidiagonals and no zero boundary.
For D_m→U_n the two endpoint rows are forced to zero and the
recurrence kills all entries. These arguments use only equalities
of scalars and hold over every field.

In particular both endomorphism spaces have dimension one. For each
complex its self-Hom complex has degree-zero dimension m²+(m+1)²,
degree-one dimension 2m(m+1), and no degree-minus-one term. Their
difference is one. The one-dimensional kernel just computed therefore
forces surjectivity in degree one, proving presilting for every m.

The only coefficient-degree-zero maps of degree zero between a new
Kronecker complex and the old ten objects are

    U_m→P_2 (dimension m),  D_m→P_2 (dimension m+1).      (9)

Indeed the nonstalk old complexes occupy cover vertices (1,0),(3,0),
(0,1),(2,1), whereas the new ones occupy (2,0),(1,1). Their supports
are disjoint. Only the stalk P_2 meets the new source support, and a
map P_2→U_m or P_2→D_m must lie in the common kernel of the two
arrow matrices, which is zero.

There are no coefficient-degree-zero maps in degree −1 anywhere in
this enlarged family. Such a map would have to kill every arrow
coefficient entering the source complex's degree-one term. Those
coefficient images span each multiplicity space of that term, both
for the old thin complexes and for every U_m,D_m. A stalk source has
no degree-one term. The required map is therefore zero.

Keep the first ten entries of (7) and instead assign

    φ_(U_m)=−1/5+2/(5(m+1)),
    φ_(D_m)=−1/5−2/(5(m+1)).                           (10)

The U potentials strictly decrease to −1/5 and the D potentials
strictly increase to −1/5. Thus every nonidentity map in (8) strictly
decreases φ. Every potential in (10) is greater than φ_(P2)=−3/5,
so (9) also satisfies (1). All potentials lie in [−3/5,0]; any
degree-one L automatically satisfies (1). Degree-minus-one L is zero
by the preceding argument. This proves the criterion for the entire
infinite source family: each finite selection uses only finitely many
of its rational potentials.

## Canonical implications

Universal Boundedness remains unresolved. This supplies a graded Euler
criterion and closes the old ten objects enlarged by both complete
Kronecker families over A_2, at every field, every tensor length, and
every shift assignment. The unfinished
finite unrestricted-shift decision is no longer needed for this
family; stopping it is not an UNSAT solver certificate.

A further counterexample attempt must use complexes outside this
family or avoid criterion (1). Merely increasing Kronecker index,
tensor length, or shift range within this family cannot succeed.
