# Wild Kronecker autoequivalence cones have trivial kernels

Date: 2026-10-10T02:39:38+09:00
Agent: /root/regular_ext_construction; assembled by /root
Status: `proved/agent`, not independently audited or owner-checked.
This is a direct Euler and hereditary-category proof, not a cited
classification of the derived Picard group. No computation was run.

Let A be the ordinary r-arrow Kronecker algebra over ANY field k,
with r>=3. For every enhanced k-linear autoequivalence F of Perf(A)
and every enhanced natural map alpha:Id->F,

    Cone(alpha) is either conservative or the zero functor.       (1)

Equivalently, if alpha is invertible on one nonzero object, it is
invertible everywhere. Consequently postcomposing Cone(alpha) by
any autoequivalence U cannot produce a proper moving killed category.
Its intrinsic eventual-counit/unit tests are symmetric. This includes
ordinary arrow automorphisms, without restricting to the normalized
common-coefficient interface of the [normalized Kronecker obstruction](2026-10-10-015012-normalized-kronecker-fixed-coefficients-are-zero.md).

## 1. A periodic object forces the numerical action to be +/-I

Use right modules for the quiver with r arrows from1 to2. In the
simple basis of K0(A)=Z^2 the Euler form has matrix

    H=[[1,-r],[0,1]].

Write g for the integral matrix induced by F. Euler preservation gives
g^t H g=H. Since H-H^t is a nonzero two-dimensional alternating form,
det(g)=1. The same identity implies that g commutes with

    C=-H^(-1)H^t=[[r^2-1,-r],[r,-1]].                  (2)

The real eigenvalues of C are distinct and positive, since det C=1
and tr C=r^2-2>2. Every real matrix commuting with C is diagonal in
its eigenbasis. Thus g has real eigenvalues lambda,lambda^(-1).
If g has any nonzero periodic vector, then one of these eigenvalues
has a positive integer power equal to1. Hence lambda=1 or -1, and
diagonalizability gives g=I or -I.

Now suppose F(X)=X for some nonzero X. The Hom-finite Krull--Schmidt
category Perf(A) has a finite indecomposable decomposition of X, so
F permutes its indecomposable summands. Some nonzero indecomposable
Y therefore satisfies F^m(Y)=Y. Since A is hereditary, every
indecomposable derived object is a shift of an indecomposable module.
Its K0 class is plus or minus a nonzero dimension vector. Consequently
g has a nonzero periodic vector and

    g=+I or -I.                                        (3)

Using an indecomposable summand is essential: the original object's
K0 class could vanish through cancellations of shifted summands.

## 2. In that case F is an ordinary twist and a common shift

Let P_1,P_2 be the indecomposable right projectives, with dimension
vectors (1,r) and (0,1). Heredity implies F(P_i)=M_i[n_i], with M_i
an indecomposable module. Equation(3) forces dim M_i=dim P_i.

There is only one indecomposable module of dimension (0,1). There is
also only one of dimension (1,r): the r arrow images must span k^r,
or their complement would split off a nonzero direct sum of the
simple at2. Spanning makes the arrow images a basis and identifies
the representation with P_1. Hence

    F(P_i)=P_i[n_i].

The nonzero Hom(P_2,P_1)=k^r, concentrated in degree zero, forces
n_1=n_2=n by preservation of graded Hom. Thus F(A)=A[n]. Enhanced
derived Morita theory now identifies F with an ordinary algebra
automorphism twist followed by [n]: its representing bimodule has
underlying right module A[n], and its left action is an automorphism
of End_A(A). No wider autoequivalence classification is used.

If F fixes a nonzero bounded object X, then n=0. Indeed an ordinary
automorphism twist is t-exact, so a nonzero shift changes the extreme
nonzero cohomology degree of X. Therefore

    F is an ordinary algebra automorphism twist phi*.   (4)

## 3. Its nonzero natural maps are globally invertible

After an inner conjugation, an automorphism phi fixes the two vertex
idempotents. It cannot interchange them: e_1 A e_2 has dimension r,
whereas e_2 A e_1=0. Since both the identity and the bimodule for phi*
are ordinary bimodules concentrated in degree zero, an enhanced
degree-zero natural map between their derived tensor functors is an
ordinary bimodule homomorphism. Such a homomorphism is specified by
a twisted-central element z. Depending on the choice of twist
orientation, its equation is z a=phi(a) z or the equivalent inverse-
automorphism version; fix the former.

Commutation with the vertex idempotents forces

    z=a e_1+b e_2,

because there are no diagonal radical elements. For every arrow v,
the twisted-center equation says

    a v=b phi(v).                                      (5)

If either a or b vanishes, invertibility of phi and the existence of
an arrow force both to vanish. Otherwise both are nonzero, z is a
unit, and (5) says phi is the inner scalar action on the entire arrow
space. The associated natural transformation is then an isomorphism.

Thus a map alpha to the functor in (4) is either zero or globally
invertible. If alpha_X is invertible for a nonzero X, alpha cannot be
zero, so it is globally invertible. This proves (1).

## 4. Consequence for moving-cone constructions

Let Q=U Cone(alpha), with any enhanced autoequivalence U. By (1),
Q is either zero or conservative. In the conservative case, an
eventual counit makes the counit itself invertible; the triangle
identity and conservativity then make the unit invertible, so Q is
an equivalence. Conversely an eventual unit makes the unit invertible
if Q^R is conservative; here it is: the unmultiplied cone and its
right adjoint have the same kernel, and postcomposition by U only
transports that zero kernel. The dual triangle argument gives the
counit. Thus either eventual test forces both. In the zero case both
tests become invertible after applying one power.

The r=2 construction has a different numerical mechanism: its
Coxeter matrix is parabolic, allowing nonzero periodic dimension
vectors without g=+/-I. The present argument makes no inference
from projective-line support to wild representation theory. The
hyperbolic Euler matrix, hereditary indecomposable decomposition,
and ordinary twisted-center calculation are its complete inputs.

This excludes moving autoequivalence-cone kernels on the ordinary
wild Kronecker base. It does not exclude arbitrary perfect kernels,
enlarged algebras with relations, phantom coefficients, or a different
return construction on those categories.
