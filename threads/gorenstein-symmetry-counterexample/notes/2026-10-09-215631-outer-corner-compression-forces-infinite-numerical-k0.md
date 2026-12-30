# Finite witnesses for an outer corner force infinitely generated K_0

Date: 2026-10-09T21:56:31+09:00
Agent: /root/adjoint_construction

Constructing agent: /root/adjoint_construction, 2026-10-09.
Status: proved/agent by the argument below. Not independently audited or
owner-checked. The theorem applies over every field and requires neither
centrality of the corner nor finite projective dimension of a killed
simple. No finitely presented compression candidate is produced.

## Setup and automatic finite witnesses

Let A be a unital k-algebra, e an idempotent, and

    phi:A -> eAe

an algebra isomorphism taking 1 to e. Regard phi as an injective, generally
nonunital endomorphism of A. Let H be the exact endofunctor on left
A-modules given by eY, with the A-action transported through phi.
The corner right adjoint, followed by the same identification, is

    G(X)=Hom_(eAe)(eA,X).

The counit HG->Id is an isomorphism. Indeed multiplication by e on this
Hom module restricts the argument to eAe, and evaluation at e identifies
Hom_(eAe)(eAe,X) with X. This is the usual corner adjunction, including
its actual evaluation map.

Suppose that eA is finitely generated as a left eAe-module. Then G sends
finite-dimensional modules to finite-dimensional modules: a choice of r
module generators embeds Hom_(eAe)(eA,X) into X^r as a vector space.
In particular the stronger assumption that eA is perfect of finite type
on that side suffices. Perfection also gives a bounded derived right
adjoint on bounded finite-dimensional inputs.

Assume there is a nonzero finite-dimensional A-module Y_0 with H(Y_0)=0.
Define Y_m=G^m(Y_0). These are finite-dimensional, and the counit gives

    H^n(Y_m) = G^(m-n)(Y_0)  for 0<=n<=m,
    H^n(Y_m) = 0             for n>m.

All the displayed G-iterates are nonzero, since applying the appropriate
power of H recovers Y_0. Thus Y_m has exact lifetime m+1. In particular,
for a source satisfying the stated corner and finiteness conditions,
one nonzero finite-dimensional killed module already gives the entire
unbounded family; the family need not be separately designed.

## Nested idempotents and triangular rank functionals

Put

    e_n=phi^n(1),      d_n=e_n-e_(n+1),       n>=0.

Then e_0=1, e_1=e, and the e_n are nested idempotents:
e_n e_(n+1)=e_(n+1)=e_(n+1)e_n. Therefore the d_n are pairwise orthogonal
idempotents. The underlying vector space of H^n(Y) is e_nY, by induction
from the definition of the transported action. Consequently

    dim_k(d_n Y_m)
      = dim_k H^n(Y_m) - dim_k H^(n+1)(Y_m).

In particular,

    dim_k(d_n Y_m)=0             if n>m,
    dim_k(d_m Y_m)=dim_k Y_0>0.                         (*)

For each finite-dimensional Y_m the function

    lambda_m:K_0(A)->Z,
    [P] |-> dim_k Hom_A(P,Y_m)

is well-defined on the Grothendieck group of finitely generated projective
left modules. Hom is finite-dimensional because P is a summand of a finite
free module; it is additive on direct sums and hence on all the split
exact sequences defining this K_0. There is no finite-projective-dimension
assumption on Y_m here.

Since Hom_A(A d_n,Y_m)=d_nY_m, equation (*) says that the matrix
lambda_m([A d_n]) is triangular, with nonzero constant diagonal dim Y_0.
If sum_{n=0}^N c_n[A d_n]=0, applying lambda_0 gives c_0=0; applying
lambda_1 then gives c_1=0; continuing gives c_n=0 for every n. Thus

    {[A d_n]:n>=0} is Z-linearly independent in K_0(A).

The rank of K_0(A) is therefore infinite. This conclusion is stronger
than merely having infinitely many orthogonal idempotents and does not
depend on the killed modules being projective.

More precisely, define numerical K_0 here to be

    K_0^fd(A)=K_0(A) / intersection_{dim Y<infinity} ker(lambda_Y),

where lambda_Y([P])=dim_k Hom_A(P,Y). The same triangular argument proves
that the images of [A d_n] remain linearly independent in K_0^fd(A).
Thus it is this finite-module numerical quotient that has infinite rank,
not merely abstract K_0.

## Consequences for construction choices

An algebra with finitely generated K_0 cannot satisfy all three of:

1. an outer corner isomorphism A=eAe;
2. eA of finite type over eAe on the left;
3. a nonzero finite-dimensional module annihilated by e.

Thus abandoning the central scalar split does not evade the K_0
obstruction under the finite-adjoint hypothesis needed in the campaign.
This does not itself prohibit finite presentation: finitely presented
infinite-dimensional algebras need not have finitely generated K_0.

The same idempotents show that A cannot be left or right noetherian, or
have finite uniform dimension on either side. Indeed the partial sums
of the pairwise orthogonal nonzero d_n give strictly increasing sums of
nonzero direct-summand one-sided ideals. Consequently no noetherian
enveloping algebra, generalized Weyl algebra, or noetherian order can
be the required source without leaving that class.

If eA is not of finite type, the right adjoint may leave finite-dimensional
modules; this is the precise hypothesis whose loss defeats the above
finite-rank-pairing argument. Such a source would still need a separate
explanation for a bounded finite-dimensional derived lift.

## Bounded finite-simple dimensions and PI algebras are excluded

Let A now be finitely generated, and first suppose k is algebraically
closed. If every finite-dimensional simple A-module has dimension at
most D, then K_0^fd(A) is finitely generated. To prove this, consider
the representation scheme Rep_d(A), for each 1<=d<=D. It is an affine
scheme of finite type: finitely many generators give finitely many
matrix-coordinate variables, and all relations cut out an ideal in their
commutative polynomial ring, which is noetherian. Finite presentation of
A is not needed for this assertion.

For a finitely generated projective P and a representation Y in this
scheme, dim Hom_A(P,Y) is the rank of an idempotent matrix with regular
entries on Rep_d(A). It is therefore locally constant, hence constant on
each connected component. Rep_d(A) has finitely many connected components.
Choose one representation in each nonempty component for each d<=D.
All simple-module rank functionals agree with one of this finite list.
Since Hom from P is exact, the functional of any finite-dimensional
module is the sum of its composition factors' functionals. Thus this
finite list detects exactly K_0^fd(A), embedding it in a finite power of
Z. A subgroup of such a power is finitely generated, as claimed.

Now start over an arbitrary field and extend scalars to an algebraic
closure. The corner isomorphism, finite-type hypothesis on eA, and a
nonzero finite-dimensional killed module all survive extension of
scalars. The theorem above therefore forces unbounded dimensions of
finite-dimensional simple modules over the algebraic closure.

In particular a finitely generated PI algebra cannot be this corner
source. Here is a characteristic-free justification of the bound used.
A nonzero polynomial identity has a nonzero multilinear consequence:
take a term of maximal total degree, of multidegree (d_1,...,d_r),
replace each variable x_i by a sum of d_i distinct variables, and use
inclusion-exclusion to retain terms containing every new variable. Only
terms of that chosen multidegree survive; their expanded words are
distinct and retain their nonzero coefficients. This identity is
multilinear and so remains an identity after any field extension.

Any nonzero multilinear polynomial g fails on M_N(k) for some finite N.
Explicitly, take a vector space with basis all words of length at most
deg g in its finitely many variables, and let each variable act by
truncated left concatenation. The value of g on the empty-word basis
vector is its nonzero formal word combination. This gives such N.
Block extension shows failure on every M_n(k) with n>=N. Over an
algebraically closed field the image of an irreducible finite-dimensional
representation is the full matrix algebra, so a simple module of
dimension n>=N would contradict the identity. Hence finite-simple
dimensions are uniformly bounded, contradicting the preceding paragraph.

The surviving finite-presentation problem is consequently confined to
non-PI algebras with infinite finite-module numerical K_0 and unbounded
finite-simple dimensions. This is a class restriction, not a proof that
all finitely presented sources are impossible. Abstract infinite K_0
alone would be inadequate, as already illustrated by commutative affine
examples; the rank pairings are the load-bearing extra information here.
