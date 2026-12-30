# Matching-aware bounded weights for determinant-unit filtrations

Date: 2026-10-24T07:15:08+09:00
Agent: /root/field_reductions
Recorded by: /root; constructing provenance retained.

Constructing agent: /root/field_reductions
Idea supplied by /root: retain a matching of opposite-sign determinant
terms during the weight-compression construction.
Status: proved/agent; not independently audited or owner-checked.

Let A be a split basic finite-dimensional algebra over any field k. Fix
primitive orthogonal idempotents e_1,...,e_n, put E=direct_sum_i k e_i,
and let J=rad A have k-dimension d. A filtration in this note is finite,
decreasing and multiplicative, with F^0 A=A and F^1 A=J. Its associated
graded algebra has semisimple degree zero E. Cartan entries are integer
graded dimensions, with the idempotents in the same order on both axes.

Theorem. Suppose d>0 and some filtration F satisfies

    det C_(gr_F A)(t)=1.

There is another such filtration G with a Peirce-adapted radical basis
of positive integral weights at most

    N(n,d)=ceil(max(6,2n)^(d/2)),                     (1)

such that both

    gr_G A ~= gr_F A as ungraded E-algebras,
    det C_(gr_G A)(t)=1.                            (2)

No finite-global-dimension hypothesis is required. Over a finite field,
(1) gives an exact terminating decision procedure for the existence of
a determinant-unit filtration, with no homological-bound assumption.

## 1. Record both the retained products and determinant cancellations

Choose an F-adapted basis x_1,...,x_d of J separately in the Peirce
spaces e_i J e_j. Let w_a>=1 be the filtration degree of x_a. Because
each F^r A is a two-sided ideal, the Peirce-adapted choice is possible
for the fixed idempotents. For each nonzero radical structure coefficient

    x_a x_b = sum_c lambda_(a,b,c) x_c,

multiplicativity is equivalent to

    w_c-w_a-w_b>=0.                                 (3)

The corresponding term survives in the associated graded product exactly
when equality holds. Its strict disappearance means the difference is
at least one, since the weights are integral. Multiplication by E is
already determined by the Peirce blocks and needs no additional variable.

Write the weighted Cartan matrix as

    C_w(t)=I_n+sum_a t^(w_a) E_(i(a),j(a)),           (4)

with the Peirce ordering chosen consistently. Expand its determinant
completely, treating different basis elements as different selections,
even if they have the same weight. There is one constant identity term.
Every other term has sign +1 or -1 and exponent alpha dot w, where

    alpha in {0,1}^d,  |alpha|<=n.                  (5)

Indeed a determinant term chooses at most one basis element in each row
and each column, and a basis element belongs to only one matrix entry.
It cannot occur twice in one term. Diagonal identity selections contribute
no variable. Equivalently, these terms are the decorated directed cycle
covers on nonempty subsets of the vertices.

Let P and M denote the finite multisets of positive and negative
nonconstant terms. Every exponent is positive. The assumption det C_w=1
therefore says that, at each exponent, the positive and negative
multiplicities agree. Choose a bijection between P and M preserving that
exponent. For every matched pair alpha,beta, record

    (alpha-beta) dot w=0.                           (6)

The choice of matching may depend on F. Only its existence is needed for
the weight bound; the eventual decision algorithm need not enumerate
matchings at all.

## 2. The polyhedron preserving both data

In real variables v_1,...,v_d impose the following constraints:

- v_a>=1 for every a;
- v_c-v_a-v_b=0 for each product coefficient retained by F;
- v_c-v_a-v_b>=1 for each product coefficient discarded by F;
- (alpha-beta) dot v=0 for each matched determinant pair in (6).

Call this polyhedron P_F. It contains the original w. Every integral
point of P_F defines a finite multiplicative filtration. It retains
exactly the same nonzero structure coefficients as F, so identifying
the initial basis elements gives the ungraded E-algebra isomorphism in
(2). The recorded matching still cancels all nonconstant determinant
terms, proving the second assertion of (2).

This last condition is the additional datum missing from ordinary
ungraded-fibre compression. An ungraded isomorphism alone does not
preserve the weighted Cartan polynomial of a singular algebra.

## 3. An explicit small integral point

Minimize sum_a v_a on P_F. A nonempty sublevel set bounded by the original
w is closed and bounded, since v_a>=1. Thus a minimum exists and the
minimizing face is a nonempty compact polytope. Choose a vertex v of
that face; it is also a vertex of P_F. Choose d linearly independent
active constraints there, written

    L v=b,

where L is a nonsingular integer matrix and every entry of b is zero
or one.

For a multiplication row, the squared Euclidean norm is at most five:
the coefficients +1,-1,-1 have squared norm three, and coincident
negative indices can give +1,-2, of squared norm five. Coincidence with
the positive index can only lower the bound. A positivity row has
squared norm one. For a determinant-matching row, (5) gives

    ||alpha-beta||^2
       = |support(alpha) symmetric_difference support(beta)|
       <= |alpha|+|beta| <=2n.                      (7)

Apply Cramer's rule. If L_a replaces column a of L by b, a multiplication
row of L_a has squared norm at most six, because inserting its right-hand
side adds at most one before deleting the old entry. A positivity row
has squared norm at most two. A matching row has right-hand side zero,
so replacing an entry by that value cannot increase its squared norm;
the bound 2n in (7) remains valid. Therefore Hadamard's inequality gives

    |det L_a| <= max(6,2n)^(d/2).                   (8)

Set h=|det L|, a positive integer, and put u=h v. Cramer's rule shows
that every u_a is an integer whose absolute value is |det L_a|. Moreover
u_a>=h>=1. The homogeneous equalities remain zero after scaling, and
every lower bound one remains at least one because h>=1. Thus u is an
integral point of P_F satisfying 1<=u_a<=N(n,d). It gives G and proves
the theorem.

The argument does not preserve the original internal degrees, the
original polynomial entries of the Cartan matrix, or a particular Rees
inclusion. It preserves the complete retained multiplication pattern
and a matching that ensures the determinant stays identically one.

## 4. Exact finite-field decision procedure

Suppose k=F_q and A is given by exact structure constants, together with
its radical and the fixed primitive idempotents. Write d_ij=dim e_i J e_j.
The following procedure decides whether any F of the stated type has
det C_(gr_F A)(t)=1.

1. If d=0, return YES with the trivial semisimple grading.
2. Enumerate all ordered bases of each Peirce space e_i J e_j.
3. For each resulting radical basis, enumerate all weight vectors in
   {1,...,N(n,d)}^d.
4. Compute its structure coefficients over F_q and retain exactly the
   vectors satisfying (3) for every nonzero coefficient.
5. Form (4) with INTEGER coefficients and compute its determinant in
   Z[t]. If it equals 1, return YES and the filtration

       G^0 A=A,
       G^r A=span{x_a:u_a>=r} for r>=1.

6. If all candidates have been exhausted, return NO.

The number of radical bases considered is

    product_(i,j) |GL_(d_ij)(F_q)|
       <= q^(sum_(i,j) d_ij^2) <= q^(d^2).

Thus a crude upper bound on the number of weighted candidates is

    q^(d^2) N(n,d)^d.                               (9)

The determinant degree is at most n N(n,d), so every test in step 5 is
a finite exact polynomial calculation. The bound N can itself be
computed using integer arithmetic as the ceiling of the square root of
max(6,2n)^d; no numerical approximation is required.

Soundness follows directly from (3)--(4). For completeness, any successful
filtration has a Peirce-adapted basis; Sections 1--3 compress it on that
same basis to an enumerated weight vector while retaining determinant
one. Hence a negative answer excludes every finite multiplicative
filtration in the stated scope, not merely those initially bounded by
N.

The determinant must not be reduced modulo the characteristic. Its
coefficients are signed integer counts of graded multiplicities. A
nonconstant coefficient divisible by the characteristic is still an
obstruction to being the constant polynomial 1 in Z[t]. The finite
field is used to make the possible bases finite and to decide which
structure coefficients vanish.

No global-dimension calculation, unknown bound on projective resolutions,
or termination oracle occurs in this decision procedure. It decides the
filtration property for an individual finite-field algebra; it does not
prove that the answer is YES for every algebra of finite global dimension.
The size bound is an existence and termination result, not a recommended
practical census.

## 5. Relation to the existing compression theorem and provenance

Claim 88 and its note

    threads/cartan-determinant-proof/notes/
    2026-10-24-055733-bounded-weights-preserve-every-graded-fibre.md

provide the retained-multiplication polyhedron and the Cramer/Hadamard
compression method. The present proof uses that constructing result as
supplied, and develops the additional determinant-matching equations,
their norm bounds, and the resulting exact finite-field decision theorem.
The method and constant are displayed completely so that the extra
property is explicit. This is proof development, not an independent
audit of Claim 88.

The finite signed-cover matching criterion is developed in the companion
[note on signed cycle cancellation](2026-10-24-071508-determinant-unit-filtrations-and-signed-cycle-cancellation.md), Section 2. Root supplied the instruction to
retain such a matching during compression and the valid slightly looser
bound max(6,2n+1)^(d/2). The improvement to max(6,2n) uses the zero
right-hand side of every matching equation.

No computation or data output is used for this proof. The universal existence of determinant-unit
filtrations on finite-global-dimension sources remains open.

## Canonical implications

Claim 97 gives an effective weight bound preserving both the ungraded
fibre and its graded determinant-unit property, and an exact finite-field
decision procedure. Claim 88 alone preserves only the ungraded fibre.
