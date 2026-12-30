# A successful periodic candidate with nonrepresentable finite tests

Date: 2026-10-21T06:46:55+09:00
Agent: /root/ar_boundary; integrated by /root.
Status: `proved/agent`; not independently audited or owner-checked.
Scope: every field k, including finite fields.
The example satisfies PIC and the finite periodic
completeness criterion; it refutes neither of them.

The new calculation concerns finite two-periodic complexes over the dual
numbers. It shows that finite-dimensionality of the Hom tests does not
make them representable, and that finite extension generation of the
base exact category need not give even a finite classical generator
for its periodic homotopy category. These facts delimit a proposed
periodic representability argument.

## The successful endpoint is an input

Let A=k[epsilon]/(epsilon squared) and consider the complete pair

    (C,V)=(mod A,proj A),       T=A.

The explicit minimal simple-envelope construction in
[the minimal-envelope construction](2026-10-21-063112-periodic-derived-converse-and-simple-envelope-candidate.md)
gives M=k and U_M=0. Its finite periodic right class is the projective
class over the rank-four periodic extension. We use that construction
as an input, without independently rechecking it.

The exact category V has the split exact structure. Thus

    D_2(V)=K_2(proj A)=:K.

An acyclic periodic complex for this split exact structure is
contractible, so the indicated derived quotient changes nothing.
Every object of K is already represented by a finite periodic complex
on add T. In particular the necessary finite-core representative
condition for N=left-perp U_M=K holds automatically.

The category V itself has the one-term extension-and-summand generator
A. Its endomorphism algebra, as well as every Hom space in K, is finite
dimensional. Also End_A(M)=k is semisimple.

Consider the finite-valued covariant cohomological functor

    F(Y)=H^0 Hom_A(k,Y),       Y in K.                    (1)

An additive functor applied termwise respects homotopies and mapping
cones, so (1) is indeed cohomological. We will prove that no object Q
of K represents it as Hom_K(Q,-).

## A calculation for arbitrary finite sources

Every finite projective A-module is free. A finite two-periodic free
complex is a direct sum of a contractible complex and a minimal one,
whose differentials have all entries in epsilon A. Here is the
elementary reduction: a unit entry in either differential can be
isolated by row and column operations as a rank-one identity block.
The two equations saying consecutive differentials compose to zero
force the adjacent row and column of the opposite differential to
vanish. This splits off a disk. Repeating finitely many times leaves
only entries in the radical. Disks vanish in K.

We may therefore write an arbitrary source Q, up to isomorphism in K,
as

    Q^0=A^r,       Q^1=A^s,
    d_Q^0=epsilon U,       d_Q^1=epsilon V,              (2)

where U is an s by r matrix over k and V is an r by s matrix over k.
There is no condition on UV or VU, since epsilon squared is zero.

For an invertible n by n matrix J over k define

    Y(J)^0=A^n,       Y(J)^1=A^n,
    d^0=epsilon Id_n,       d^1=epsilon J.               (3)

This is an ordinary acyclic A-complex, but generally not acyclic for
the split exact category V. It is nonzero in K: its identity has
constant matrix part Id_n, whereas every null-homotopic endomorphism
of this minimal complex has entries in epsilon A.

A chain map Q->Y(J) consists of matrices

    a=a_0+epsilon a_1 : A^r -> A^n,
    b=b_0+epsilon b_1 : A^s -> A^n.

The chain equations reduce to

    b_0 U=a_0,       J b_0=a_0 V.

Thus the constant part is freely parametrized by

    b_0 in ker(Phi_(UV,J)),
    Phi_(B,J)(Z)=JZ-ZB.                                (4)

The epsilon parts a_1,b_1 are unrestricted. If h_0:Q^0->Y(J)^1
and h_1:Q^1->Y(J)^0 are the two components of a homotopy, their
constant parts c,d change these epsilon coefficients by

    (a_1,b_1) -> (a_1,b_1)+(Jc+dU, d+cV).              (5)

Eliminate the second component using d. The remaining quotient is
the cokernel of c -> Jc-cVU. Consequently there is a k-vector-space
decomposition, sufficient for the dimension and vanishing statements
below,

    Hom_K(Q,Y(J))
       = ker(Phi_(UV,J)) direct-sum coker(Phi_(VU,J)).   (6)

Both operators Phi are endomorphisms of their respective finite
matrix spaces. In particular the dimension of each cokernel equals
the dimension of the corresponding kernel. Formula (6) was obtained
from all chain maps and all homotopies, not from only a selected
class of maps.

Replacing Q by its shift interchanges U and V and changes both their
signs. Their two products are unchanged up to interchange. Thus all
conclusions obtained symmetrically from UV and VU hold in both
parities. The argument also works in characteristic two.

## The Hom test is not representable

Let J_n=Id_n+N_n, where N_n is one nilpotent Jordan block of size n,
and put Y_n=Y(J_n). The kernel in (4) is the intertwiner space

    Hom_(k[t])((k^d,B),(k^n,J_n)),                       (7)

with d=s or r. Only the generalized 1-eigenspace of B contributes.
Its nilpotent Jordan blocks have sizes m_1,...,m_u whose sum is at
most d. The dimension of (7) is

    sum_j min(m_j,n) <= d.

This Jordan-block calculation is valid over every field: it only
uses the primary factor t-1, for which the nilpotent Jordan form is
defined over k. Formula (6) gives the uniform bound

    dim_k Hom_K(Q,Y_n) <= r+s        for every n.         (8)

On the other hand Hom_A(k,A^n) is the socle epsilon A^n. Both
differentials in (3) vanish on that socle. Therefore

    F(Y_n)=H^0 Hom_A(k,Y_n)=k^n.                         (9)

If Q represented F, equations (8)--(9) would be incompatible for
n>r+s. Thus F has no representing object in K.

This statement is about the cohomological Hom test, not about the
objects of N. Every object of N=K already has a finite core
representative. Also U_M=0 is reflective, with the zero reflection.
Hence finite test-functor representability is strictly stronger than
the successful derived criterion and is not a necessary condition
for finite completeness. The example applies even with End_A(M)=k.

## There is no finite classical generator

The same chain-map formula gives a stronger obstruction to a proposed
strong-generation argument. Fix any object Q, write it in the form
(2), and let p(t) be the product of the characteristic polynomials
of UV and VU. Choose a monic irreducible polynomial f(t) which divides
neither t nor p(t). Such an f exists over every field. For example,
an irreducible factor of 1+t p(t) has these properties; the polynomial
is nonconstant, including when p=1.

Let J_f be a companion matrix of f. It is invertible since f is not
t. Coprimality implies that both intertwiner spaces

    ker(Phi_(UV,J_f)),       ker(Phi_(VU,J_f))

vanish. Indeed an intertwiner is a k[t]-module map between modules
annihilated by coprime polynomials, so a Bezout identity kills it.
The two Phi operators are square linear maps, so their cokernels
vanish as well. Formula (6), and its shifted version, give

    Hom_K(Q,Y(J_f)[j])=0 for every integer j.             (10)

The full subcategory of X satisfying Hom_K(X,Y(J_f)[j])=0 for every
j is thick. It contains Q by (10), hence contains thick(Q). But the
nonzero object Y(J_f) cannot belong to it, because its identity is
nonzero. Thus Y(J_f) does not belong to thick(Q).

No finite object Q classically generates K. A finite list of objects
can be replaced by its direct sum, so no finite list does either.
In particular K has no strong generator. This proof does not rely
on infinitely many k-rational eigenvalues; the companion matrices
make it apply unchanged over finite fields.

Thus finite extension generation of V, finite-dimensional Hom spaces
in its periodic homotopy category, and the successful finite
completeness criterion do not imply periodic classical or strong
generation. The bounded-target obstruction is not the only reason
that a saturation or representability shortcut needs an additional
hypothesis.

## Scope of the obstruction

The endpoint is already a successful instance of the periodic
construction. Therefore this note does not refute universal
reflectivity of U_M, the finite-core representative condition, finite
periodic goodness ascent, or PIC. It identifies two stronger
properties which cannot be used as automatic intermediates:

* representability of the finite cohomological Hom tests by finite
  core complexes;
* finite classical or strong generation of D_2(V) from finite
  extension generation of V.

The proofs are symbolic over an arbitrary field. No QPA operations,
independent audits or data outputs were used.

## Canonical implications

Claim 37’s finite-core representative condition must not be replaced by representability of the individual finite Hom tests. Even its successful dual-number endpoint has a nonrepresentable test and no finite classical generator for the periodic derived category. Thus neither test representability nor periodic strong generation is an automatic route to the required adjoints. The finite-completeness criterion and PIC remain unrefuted.
