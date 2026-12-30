# A nonnegative polynomial Cartan unit need not have a positive elementary word

Date: 2026-10-24T09:49:08+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

The polynomial determinant-one condition is insufficient for the positive
elementary factorization in Claim 106, even with constant term I and
strictly positive ordinary entries. The explicit matrix below has a
graded radical-square-zero realization over every field. That realization
has infinite global dimension. No finite-global-dimension realization of
its ordinary matrix is supplied, so this does not refute universal
monomial replacement for the CDC source class.

## 1. The polynomial matrix and a determinant certificate

For an indeterminate z, put

    P(z)=[[1,                 2z+z^5,       z^2+z^6],
          [z^3+z^4+z^8,      1+2z^4+z^8, z+z^5+z^6+z^9],
          [z^2+z^3+z^7,      z^3+z^7,     1+z^5+z^8]].

Every coefficient is a nonnegative integer and P(0)=I. For distinct
indices i,j in {0,1,2}, write E_ij(q)=I+q E_ij, where on the right E_ij
is the usual matrix unit. Direct multiplication gives the exact identity

    P(z)=E_12(z) E_01(z) E_21(z^3) E_10(z^3) E_01(z)
         E_20(z^3) E_02(z^2) E_20(z^2) E_10(-z^3).       (1)

Each factor has determinant one, so

    det P(z)=1.                                           (2)

The negative coefficient in the final factor of (1) matters. Identity
(1) is an integral elementary determinant certificate, not a positive
word. The matrix entries displayed above also allow (2) to be checked
by the ordinary three-by-three determinant formula.

At z=1 the matrix is

    C=[[1,3,2],
       [3,4,4],
       [3,2,3]].                                         (3)

All entries are positive and det C=1.

## 2. No positive word exists, already at z=1

Suppose a nonidentity nonnegative matrix is a product of positive
elementary factors I+m E_ij, with m>=1 and i!=j. Write its final factor
as I+m E_ij. Removing it subtracts m times column i from column j.
The resulting prefix is again nonnegative with every diagonal entry at
least one. In particular, subtracting just one copy of column i from
column j must leave a matrix at least I entrywise.

For (3), the columns are

    c0=(1,3,3),     c1=(3,4,2),     c2=(2,4,3).

The only ordered pair of distinct columns with componentwise domination
is c2>=c0. But c2-c0=(1,1,0), whose entry on the column-2 diagonal is
zero. Thus even this subtraction fails the necessary diagonal condition.
There is no possible final positive elementary factor, proving that C
has no positive elementary word.

Any factorization of P(z) into I+p(z) E_ij with nonzero p(z) in z N[z]
would evaluate at z=1 to a positive word for C. Therefore P(z) has no
such factorization either. The endpoint obstruction is a complete proof;
it does not depend on the result of a bounded factorization search.

## 3. An actual graded algebra with this profile

Over any field k, construct a graded quiver with vertices 0,1,2. For
each coefficient m z^d in P_ij(z)-delta_ij, put m arrows from i to j
of degree d. Kill every path of length two. The resulting split basic
algebra R has basis its three idempotents and its twenty-two arrows,
so dim R=25. Its right-projective-row graded Cartan matrix is exactly
P(z), and consequently its graded Cartan determinant is one.

There are three loops at vertex 1 and two at vertex 2. Since rad^2 R=0,
the radical of P_1 is semisimple and contains S_1 as a direct summand.
The same is true at every subsequent syzygy along that loop. The simple
S_1 therefore has infinite projective dimension, and gldim R is infinite.
This is an explicit module argument for the singularity; determinant
one is not used to infer any homological finiteness.

By Claim 106, no finite-dimensional monomial algebra of finite global
dimension has ordinary Cartan matrix C. This includes every change of
positive arrow weights, because ordinary word membership already fails.
Simultaneous relabeling does not help: conjugating a positive word by a
permutation matrix is another positive word, so the failure is independent
of vertex names.

No conclusion is drawn about whether a NONMONOMIAL finite-global-dimension
algebra can have ordinary Cartan matrix C. The graded square-zero algebra
constructed here does not meet that hypothesis.

## 4. Consequence for the proof routes

A nonnegative polynomial profile with constant term I and determinant
one need not be a monomial finite-global-dimension Cartan profile. Thus
one cannot turn an arbitrary determinant-unit graded certificate into a
monomial replacement using the polynomial identity alone. The actual
finite-global-dimension source condition, or further structure, would
have to provide any additional implication.

The matrix was found by disposable integer polynomial operations. The
proof is the explicit identity (1), the exhaustive six-pair column
comparison, and the displayed graded algebra construction. No census,
module computation, numerical approximation or finite-scope observation
is used as a premise of the result.

## Canonical implications

Claim 106's numerical obstruction now includes nonnegative polynomial
matrices with constant term I and determinant one, even when their ordinary
entries are all positive. The singular graded realization separates these
certificate requirements on arbitrary algebras. No finite-global-dimension
realization of the endpoint matrix is supplied, so universal monomial
replacement for the CDC source class remains undecided.
