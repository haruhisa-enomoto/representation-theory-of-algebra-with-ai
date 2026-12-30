# Irredundant parameters for the one-symbol list

Date: 2026-12-23T14:15:04+09:00
Agent: Codex
Status: proved/agent

Here are the parameter sets and the reconstruction rule for [Part I](2026-12-23-141504-minimal-cartan-obstructions-by-adding-one-radical-symbol.md).
They complete the recursive classification in every dimension and
characteristic. The aim is to specify actual representatives and equality
of their parameters, even when neither the marked line nor the table of
the quotient is intrinsic. In particular the construction requires no
classification of the subspaces of a relation space under automorphisms.

For a fixed total dimension d the output consists of a finite ordered list
of discrete data and, for each, a finite list of sets of polynomial
coefficients given by Boolean combinations of matrix rank conditions.
Each admissible coefficient tuple gives a single isomorphism type, with
equality of tuples and discrete data the only identification. Recovery
of a multiplication table needs just splitting a polynomial into linear
factors and the rule (1) of Part I. The coefficients in the conditions
are in the prime field. The procedure is uniform in the dimension,
although the rank bounds are large.

## 1. The elementary operation on polynomial conditions

For a Boolean combination of polynomial equalities in parameters c and
auxiliary entries u define its projection in c as follows. Write the
condition as a finite disjunction of lists of equations and inequations.
In a list replace all inequations by v times the product of the nonzero
requirements equal to 1, with v a new unknown. Leave just equations
P_i(c,u,v) = 0. Treat empty conditions literally.

Here is a finite rank rule for any list. With c as coefficients,
homogenize in all unknowns using h to fixed degrees (allowed to be
larger than the specialized degrees). Let D ≥ 1 bound these degrees
and let w count the unknowns including h. Use the integer B = B(w,D)
of the [coefficient lemma](2026-12-23-141019-a-coefficient-rank-test-for-zero-and-nonzero-coordinates.md). In the degree-B monomial basis
form columns of all monomial multiples of the homogeneous equations
of degree B. Retain the parameter exactly when the column h^B
**raises** their rank.

Indeed the equations have no solution over k if and only if the ideal
before homogenization is the whole ring, by the Nullstellensatz.
Equivalently a power of h belongs to the homogeneous ideal, by clearing
degrees in an identity for 1. This works even with zero equations and
overhomogenization. As in the coefficient lemma, lexicographic order
with h last bounds a pure h-power by B. Homogeneous membership at
degree B is precisely the listed column test. Thus the operation gives
a Boolean combination of rank conditions, one list at a time. Expanding
ranks by minors permits repetition and complementation. In particular
the output can be prepared before the values of c are known.

For two ordered tables of the same size, write E(M,N) for the following
rank condition. Introduce a square matrix X and scalar z and project

    z det X = 1,          X M(u,v) = N(Xu,Xv)

for all ordered pairs of basis vectors u,v. For size zero use true.
This tests exact algebra isomorphism: a bijective multiplicative map
also preserves the unit. It tests actual isomorphism even for laws
whose orbits are not closed.

## 2. The size recursion and the two filters

Use H₀ consisting of the empty table. For B ∈ T_b use the following
test in each Peirce corner with its coordinate basis e_r (now including
the vertex symbol in a diagonal corner). Write u = ∑ u_r e_r.
Require u to be annihilated on both sides by every radical symbol.
Cover the lines by taking each possible first nonzero coordinate in
turn, setting the earlier coordinates to zero and this coordinate u_j
to 1. On this chart the smaller table B[u] is obtained by deleting
e_j from the inputs and replacing e_j by −∑_{r≠j} u_r e_r in the
outputs. The entries are polynomial functions. In particular this
also treats deletion of an isolated vertex.

In each chart project the conjunction of these linear requirements
and

    ∧_{D ∈ H_{b−1}}  ¬ E(B[u],D).

Keep B in H_b exactly if all projections are false. This uses only
smaller finite lists, since B itself is based. The simple-ideal argument
of Part I proves the recursion. The negations here allow a line with
a special, nongeneric quotient to be detected.

For the tables A(c) in Part I, take the following Boolean rank conditions
on the free coordinates of its projective chart.

1. Require ¬ E(A(c),D) for every D ∈ T_{b+1}.
2. For every corner h,l and every possible leading coordinate of u
   in the radical symbols of T in that corner, use u_j = 1, u_r = 0
   for r < j. Impose the linear equations of U_{hl} in Part I and
   the condition a = 0 if required there. Delete the indicated input
   and substitute −a s − ∑_{r≠j} u_r e_r for its output. Project
   these requirements together with

       ∧_{D ∈ H_b}  ¬ E(A(c)[u+a s],D)

   in the variables u,a. Require every such projection to be false.

The entries used here are polynomial in c,u,a. No choices of bases of
varying kernels are needed. This completes the direct parameter sets
of Part I. Each discrete choice of T, corner, projective chart and
multiplicities is called a row below. Order this finite list in any
fixed way, for example by the integer encodings of the tables. One can
fix the total dimension d throughout this procedure, or take a list
for each basic dimension and omit the multiplicities to obtain just
the Morita classes.

## 3. A bounded finite set of actual vectors for each isomorphism type

Here is a way to remove **all** redundancy without choosing a total
order on k. Use E on the final multiplication tables, with their block
enlargements if requested. First remove an entry if it is equivalent
to one in an earlier row, using the projection rule on the coordinates
of that earlier row. Thus every isomorphism type occurs in just one
row. The marking by s is not part of E.

Within a row write X for its allowed vectors in k^m and x ∼ y for the
rank condition E on their tables. For each i = 1,…,m, prepare by
projection a Boolean polynomial formula in x, a prefix b of length i−1
and one scalar t for

    P_i(x,b,t) : some y ∈ X with y ∼ x has prefix (b,t).

Let C_i be the sum of the degrees in t of all polynomials of this
formula after expanding the rank conditions. For fixed x,b the set of
possible t has size ≤ C_i or has complement of size ≤ C_i. Indeed
outside the roots of the nonzero specialized polynomials all the
truth values are constant. Polynomials specializing identically to
zero cause no problem.

Fix a grid G_i of more than C_i scalars given over the prime field.
In characteristic zero take 0,…,C_i. In characteristic p take all
roots of t^q−t where q is the least p-power exceeding C_i. No ordering
of the roots is needed. Keep exactly the x ∈ X satisfying, for every i,

    x_i ∈ G_i  or  there is no t ∈ G_i with P_i(x,x_{<i},t).       (2)

These again are finite rank conditions by projection. Write X₀ for
the result. Within each class, (2) is a successive choice from a
nonempty set of available coordinates, beginning with the empty prefix.
If a grid intersection is nonempty it keeps precisely that intersection.
Otherwise the available values already form a finite set of size ≤ C_i.
Since P_i depends on x only through its class, every prefix retained in
this way has a continuation, including when returning to earlier levels
would change many of the coordinates. Thus each class has between 1 and

    M = ∏_i |G_i|

vectors in X₀. For m = 0 the empty vector is the unique entry of
a nonempty row. This gives an explicit uniform finite ambiguity bound
on actual one-symbol tables before the last step.

## 4. The irredundant output list

For this row and each 1 ≤ l ≤ M, take coefficient vectors of homogeneous
polynomials P of degree l in Z₀,…,Z_m. Use the projection rule once more
to impose the following conditions, leaving only these coefficients as
parameters.

* There are l pairwise distinct vectors y¹,…,yˡ in X₀, all equivalent
  to y¹, and the coefficients are those of

      ∏_{j=1}^l (Z₀ + ∑_{i=1}^m y^j_i Z_i).

* The projection for another vector in X₀ equivalent to y¹ and different
  from every y^j is false. Apply this inner projection before discarding
  the tuple y¹,…,yˡ.

This specifies the polynomial coefficient sets by finite ranks alone.
For an allowed parameter use **any** factor, normalized at Z₀, in (1)
of Part I. The whole list of factors is precisely the finite set of
vectors from that isomorphism class left by (2). Conversely every
class has such a finite nonempty set and hence occurs. Unique
factorization and the earlier-row deletion prove that two entries
give isomorphic algebras exactly when their rows and polynomials agree.
Thus even multiple distinct realizations with different socle lines
introduce no further equivalence on the output parameters.

The distinction from recognizing a given obstruction is useful. The
construction starts from the integer dimension and characteristic.
It produces parameter domains and the law at every parameter using
only smaller based tables, the graph of products, ranks, and roots.
It needs neither input structure constants of a proposed obstruction
nor precomputed isomorphism classes of any nonbased algebras.
