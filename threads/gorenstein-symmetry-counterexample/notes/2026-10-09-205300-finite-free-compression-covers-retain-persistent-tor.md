# Finite free compression covers retain persistent Tor

Date: 2026-10-09T20:53:00+09:00
Agent: /root/adjoint_construction; /root
Status: proved/agent

The free-cover Tor and K_0 calculation was supplied by /root; the
finite-depth extension and stable-letter obstruction were constructed
by /root/adjoint_construction.
These constructing arguments have not been independently audited or
owner-checked. They do not establish a Gorenstein-symmetry counterexample.

Use the three-generator recursive construction in
[2026-10-09-205300-exact-morita-compression-with-unbounded-finite-lifetimes](2026-10-09-205300-exact-morita-compression-with-unbounded-finite-lifetimes.md). Write S=k<u,v,t> for the free associative
algebra. The assignment

    beta(u)=(0,E12),
    beta(v)=(0,E21),
    beta(t)=(0,[[t,u],[v,uv]])

is a SURJECTION S -> k times M2(S). Surjectivity follows by exactly the
matrix-unit extractions used for the injective recursion of R. Thus finite
presentation is available before all recursive relations are imposed.
The problem is that the resulting map is not a homological epimorphism.

## The free cover

Let theta:S -> M2(S) be the matrix component of beta. Let G be inflation
along theta after column Morita, and F=P tensor_S^L -, its derived left
adjoint, with P the standard row Morita module. As a left S-module, P=S^2;
as a right S-module its action is through theta. G is exact and fully
faithful on module categories, preserves finite-dimensional modules, and
doubles their vector-space dimensions. Its underived left adjoint H lowers
the recursive witnesses Y_n and kills Y_0.

For any finite left S-module Y of dimension d, the standard free-algebra
resolution is

    0 -> S^(3d) -> S^d -> Y -> 0.

Applying F gives a two-term complex S^(6d) -> S^(2d), in degrees -1,0.
Its degree-zero cohomology is H(Y). Its degree-minus-one cohomology K_Y is
projective because free algebras are hereditary. If H(Y) is finite dimensional,
comparison with its displayed finite free resolution shows K_Y is finitely
generated and stably finite free; Schanuel's lemma suffices, without requiring
a classification of all projective modules over a free algebra.

For Y=G(X), dim X=m, H(Y)=X and d=2m. In K_0(proj S)=Z[S],

    [X]=-2m[S],
    [F G(X)]=(4m-12m)[S]=-8m[S],
    [K_(G X)]=[X]-[F G(X)]=6m[S].

In particular K_(G X) is nonzero for nonzero finite X. The derived counit
F G(X)->X induces the identity in degree zero, so its cone is K_(G X)[2].
Since F acts on K_0(proj S) by multiplication by two, every F^a K_(G X)
has class 2^a 6m[S] and is nonzero. Therefore

    F^a epsilon_F fails to be an isomorphism for every a>=0.

For the terminal witness Y_0, H(Y_0)=0 but [K_(Y0)]=4[S]. Thus the raw
underived termination already disappears after deriving the free cover.

## Every finite-depth free tail has the same defect

For N>=0 define

    A_N = (product_(0<=i<N) M_(2^i)(k)) times M_(2^N)(S).

Thus A_0=S. Iterating beta N times gives a surjection pi_N:S->A_N.
These are finitely presented hereditary algebras. The matrix recursion descends
to a surjection

    theta_N:A_N -> M2(A_N).

For a direct verification, pi_N records the first N scalar/matrix evaluation
coordinates and the depth-N matrix of free states. An element killed by pi_N
has zero earlier coordinates and zero depth-N states, hence its first-level
matrix states are killed by pi_N too. Surjectivity again follows from the
same matrix-unit extractions.

Let H_N,G_N and F_N=LH_N be the Morita compression, inflation, and derived
compression for theta_N. G_N is exact and fully faithful on module categories;
H_N G_N=Id there. All finite witnesses Y_n factor through A_N, and
G_N Y_n=Y_(n+1).

Let P_i (i<N) be one minimal column projective for the factor M_(2^i)(k),
and P_N one column projective for the final factor M_(2^N)(S). These form a
basis of K_0(proj A_N). The underived H_N sends projectives to projectives,
and the recursion gives

    H_N P_0=0                         (when N>=1),
    H_N P_i=P_(i-1)                  (1<=i<N),
    H_N P_N=P_(N-1) direct_sum P_N^2 (N>=1).

For N=0 the last formula reads H_0 P_0=P_0^2. To see the final formula for
N>=1, follow a rank-one column in the depth-N free matrix factor through the
root matrix compression. Its target support consists of the new depth-(N-1)
scalar factor with rank one and the new free tail with rank two. This is also
obtained by applying beta to one free column before reversing the N Morita
identifications.

Fix n>=N and put d=2^(n-N). Under Morita equivalence for the tail factor,
Y_n is the d-dimensional free-S representation with recursive matrices.
Consequently

    [Y_n]=-2d[P_N],             [G_N Y_n]=-4d[P_N].

The Tor module K=H^(-1)(F_N G_N Y_n) is finitely generated projective by the
same hereditary and Schanuel argument as above. For N>=1 it has class

    [K]=4d[P_(N-1)] + 6d[P_N],

and for N=0 it has class 6d[P_0]. Every iterate F_N^a K retains a nonzero tail
coefficient 2^a 6d. Thus every finite-depth free approximation fails the
campaign's eventual counit condition at every exponent.

This does not prove that R is not finitely presented. It rules out all
approximations which enforce the recursive relations only through a fixed
finite depth and leave a free tail. A successful finite presentation would
need extra relations that change the tail itself and make its new Tor defect
uniformly mortal. Merely increasing the enforced depth cannot work.

## Stable-letter shortcut also destroys the finite witnesses

Another tempting finite presentation is an HNN-style implementation of the
corner isomorphism R->pRp by elements s,r with rs=1 and sr=p. In a nonzero
finite-dimensional representation, rs=1 implies rank(p)=dim(Y). But the root
matrix units p=uv and q=vu have equal rank and p+q<=1, forcing
2dim(Y)<=dim(Y), a contradiction. Thus this shortcut has no nonzero
finite-dimensional representations. It cannot preserve the finite witness
modules of the compression selector.


## Canonical implications

Record the persistent Tor defect as the discriminator for all finite-depth
free-tail covers of the new compression source. Increasing the depth does
not repair the derived counit. This does not establish that the exact
source algebra is not finitely presented.
