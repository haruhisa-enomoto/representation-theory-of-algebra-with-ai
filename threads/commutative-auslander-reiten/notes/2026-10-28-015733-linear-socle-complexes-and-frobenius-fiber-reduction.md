# Linear socle elements, free complexes and Frobenius fiber reduction

Date: 2026-10-28 01:57:33 JST
Agent: /root
Status: proved/agent. Not independently audited or owner-checked.
Novelty is unassessed. No counterexample or universal ARC proof is claimed.

The split multibranch construction from the preceding note admits an
all-module reduction. Its ARC problem is exactly the ARC problem of its
Artinian Gorenstein coefficient algebra. Arbitrary branch modules, fiber
identifications, direct summands and ungraded actions do not escape this
reduction. The argument also treats nonsplit finite flat Frobenius
extensions over a larger class of coefficient rings.

## 1. A condition on the coefficient ring

Let (D,m,k) be a commutative Noetherian local ring. Assume that a possibly
empty D-regular sequence x_1,...,x_d in m has quotient B with maximal
ideal n and an element z satisfying

    0 != z in soc B,     z not in n^2,     n != (z).       (1)

Here soc B is the annihilator of n. In particular z belongs to n,
ann_B z=n, and B has depth zero. The last condition excludes the
length-two principal case, including the dual numbers and Z/4Z.
There is no completeness, coefficient-field or dimension assumption
in (1).

We first prove a statement about complexes which uses only (1).
Let F be a bounded-below cochain complex of finite free B-modules,
minimal in the sense that all differential entries belong to n. If

    H^i(F)=0 for every i>q,

then F^i=0 for every i>q.

Write b_i=rank_B F^i. At every i>q, minimality and exactness give

    z F^i subset ker d^i = im d^(i-1).

Choose a matrix V_i with d^(i-1)V_i=z I_(b_i). Apply a k-linear
functional on n/n^2 which sends z to 1. Reduction of this matrix
identity gives

    A_(i-1) (V_i mod n) = I_(b_i).

Consequently b_(i-1)>=b_i. If equality holds, V_i is invertible, so

    im d^(i-1)=z F^i,     ker d^(i-1)=n F^(i-1).         (2)

Three successive positive equal ranks b_(i-1)=b_i=b_(i+1) are
impossible when i,i+1>q: applying (2) to the two maps and using
exactness at i would give z F^i=n F^i, contrary to n!=(z).
The nonincreasing sequence b_q,b_(q+1),... must therefore eventually
be zero. Minimality and exactness then force every preceding F^i
with i>q to be zero as well: a nonzero last term would require a
surjective minimal differential into a nonzero free module.

The same conclusion holds over D for a minimal bounded-below complex
of finite free D-modules with zero cohomology above q. Indeed, reduce
successively by x_1,...,x_d. The short exact sequence of complexes
for each regular element shows that cohomology above q stays zero.
The reduced complex is minimal, so the B argument makes its terms
above q zero, and hence the original terms are zero.

For a nonminimal bounded-below finite-free complex C, split off the
contractible two-term free summands to obtain its minimal complex F.
This can be done successively from the lowest degree, with only
finitely many cancellations affecting each term. Thus if H^i(C)=0
for i>q, C is homotopy equivalent to a finite-free complex supported
in degrees at most q. When C starts in degree zero and q=0, its
degree-zero cohomology is free and commutes with arbitrary base
change, and all positive fiber cohomology is zero.

This is a statement about complexes exact in every sufficiently
large positive degree. A finite exact segment alone does not justify
discarding an unexamined tail.

## 2. Flat module pairs reflect entire Ext tails

Let R be a commutative finite flat local D-algebra, and let M,N be
finite R-modules free over D. Set

    A=R/mR,     U=M/mM,     V=N/mN.

For every q>=0,

    Ext_R^i(M,N)=0 for all i>q
      iff Ext_A^i(U,V)=0 for all i>q.                  (3)

To see this, choose an R-free resolution P of M. Its successive
short exact sequences split over D, since M and the free resolution
terms are D-free. Its syzygies are therefore D-free, and P tensor_D k
resolves U over A. The complex

    C=Hom_R(P,N)

has finite free D-terms and satisfies

    C tensor_D k = Hom_A(P tensor_D k,V).              (4)

In a minimal D-free model F of C, all differentials vanish modulo m.
It follows that

    rank_D F^i = dim_k Ext_A^i(U,V).                   (5)

The forward implication of (3) is Section 1 applied to F. The reverse
implication follows from (5) and does not need condition (1).

For q=0, the same argument gives

    Hom_R(M,N) is D-free,
    Hom_R(M,N) tensor_D k = Hom_A(U,V).                (6)

The positive Ext groups also vanish after arbitrary coefficient
base change: the split D-free resolution P remains a resolution,
and the Hom complex is homotopy equivalent to its free degree-zero
cohomology. This assertion concerns such base changes of the given
modules, not arbitrary modules on the changed rings.

Independently of (1), M is R-free exactly when U is A-free. If U is
free, lift an A-basis to a map R^a->M. Nakayama makes it surjective.
Both sides are D-free of equal rank, and the surjection splits over D;
its kernel is therefore zero.

There is a second useful consequence of Section 1. Every finite
D-module X with Ext_D^i(X,D)=0 for all i>0 is D-free: apply that
section to the dual of a minimal D-free resolution. Its positive
terms must vanish, so its first Betti number is zero. This conclusion
needs neither a Gorenstein hypothesis nor an independent Burch-ring
theorem.

## 3. All-module ARC transfer through a Frobenius extension

Continue to assume (1), and suppose R is finite free over D with an
R-linear isomorphism

    R = Hom_D(R,D).                                   (7)

For every finite R-module M, restriction and coinduction give

    Ext_R^i(M,R) = Ext_D^i(M,D).                       (8)

An R-free resolution is also a D-free resolution, so (8) holds in
all degrees without assuming M flat over D. By Section 2, all
positive groups in (8) vanish exactly when M is D-free.
For such M, (3) compares its self-Ext with its closed fiber.
The Frobenius isomorphism (7) reduces to A=Hom_k(A,k), so A is an
Artinian Gorenstein local algebra. We have proved:

> Every ARC witness over R reduces to an ARC witness over A.
> In particular ARC(A) implies ARC(R), for arbitrary D satisfying
> (1), without a completeness or characteristic assumption.

Here a witness means a nonfree finite module with both required
families of positive Ext groups zero; nonfreeness is preserved by
Section 2. No total-reflexivity assumption on the original M was
used to force D-freeness.

For a finite flat local map D->R, (7) is equivalent to the closed
fiber A being Gorenstein. For the direction useful here, choose a
k-linear Frobenius functional on A, lift it to a D-linear functional
lambda:R->D using a D-basis, and consider

    R -> Hom_D(R,D),     a |-> [b |-> lambda(ab)].

Its reduction is an isomorphism; its determinant is a unit, proving
(7). This permits arbitrary finite flat deformations of the fiber,
not just a tensor product presentation.

## 4. The converse for complete equicharacteristic coefficients

Suppose in addition that D is complete and contains a coefficient
field k inducing D/m=k. Then

    ARC(R) iff ARC(A).                                (9)

We give the needed lifting argument rather than assuming that every
fiber module lifts. Let U be finite over A with all positive self-Ext
zero, and put b=dim_k U. A D-free R-lift of U exists because
Ext_A^2(U,U)=0.

Explicitly, fix a D-basis of R lifting a k-basis of A, with 1 as its
first element. Suppose an action on (D/m^n)^b lifting U has been
constructed. Lift its generator matrices arbitrarily modulo m^(n+1),
keeping the identity matrix fixed. The multiplication errors have
entries in J=m^n/m^(n+1). Associativity says these errors form a
normalized Hochschild 2-cocycle for A with coefficients

    End_k(U) tensor_k J.

The bimodule action is a.f.b = rho(a) f rho(b). The usual bar
resolution of the A-module U identifies this Hochschild cohomology
with Ext_A^2(U,U) tensor_k J, which is zero. A normalized 1-cochain
therefore corrects the lifted matrices. Products of corrections are
zero at this order, so this solves the action identities exactly
modulo m^(n+1). Starting from U, induction produces compatible action
matrices at every order. Completeness gives their limit, an action
on M=D^b. The identities hold in D because their errors belong to
every power of m.

The reverse direction of (3) makes M self-orthogonal over R. Its
D-freeness and (8) give all regular-target Ext vanishings.
Nonfreeness is preserved by reduction. Thus every nonfree ARC
witness over A lifts to one over R, proving (9).

This formal lifting argument only used completeness, the chosen
coefficient field, and Ext_A^2(U,U)=0. The coefficient condition (1)
is needed for the other direction, which starts with an arbitrary
R-module. We make no mixed-characteristic lifting assertion here.
The forward implication ARC(A)=>ARC(R) in Section 3 does allow
mixed characteristic.

When m^2=0 and dim_k m>=2, the previous stronger finite test remains
available: Ext_R^2(M,R)=0 alone makes M D-free. Indeed a nonfree
D-module has first syzygy k^c with c>0, and
dim_k Ext_D^1(k,D)=(dim_k m)^2-1. This preserves the quantitative
statement in the earlier square-zero coefficient result.

## 5. Application to every module on split multibranch rings

Let G be any finite-dimensional commutative Artinian Gorenstein
k-algebra with residue field k. Choose m>=2 and r>=2, and put

    D = k[[t_1,...,t_r]] x_k ... x_k k[[t_1,...,t_r]],
    R = G tensor_k D.                                 (10)

There are m branches. Since G is finite-dimensional, the ordinary
tensor product in (10) is already complete. Equivalently,

    R = G[[t_1,...,t_r]] x_G ... x_G G[[t_1,...,t_r]].

We verify (1) directly. Write t_(j,a) for the a-th parameter on the
j-th branch and set f=sum_j t_(j,1). It is D-regular: multiplication
is coordinatewise, and every branch component of f is a nonzero
parameter in a domain. In B=D/fD, the class z of t_(1,1) is nonzero
outside the square of the maximal ideal. The only linear relation
introduced by f is the sum of the first parameters; m>=2 ensures
that t_(1,1) is not killed by that relation. Every other-branch
parameter kills z by the fiber product relations. For parameters
on the first branch,

    t_(1,1) t_(1,a) = f t_(1,a) = 0 in B.

Thus z is a linear socle element. Since r>=2, the class of
t_(1,2) is a further independent element of the cotangent space,
so the maximal ideal of B is not (z). Condition (1) holds with d=1.
In particular D and R have dimension r and depth one.

The symmetric Frobenius form of G extends to a D-linear Frobenius
form of R, and the closed fiber is G. Sections 3 and 4 yield

    ARC(R) iff ARC(G).                                (11)

In this split case the reverse implication can also be seen directly:
a witness U over G induces the D-free module U tensor_k D, whose
Ext groups are the corresponding G Ext groups tensored with D.

The statement concerns every finite R-module. It does not impose
gradability, coefficient multiplicities, selected branch syzygies,
fiber identifications, or a bound on the dimensions of G and U.
Any different finite flat local Frobenius extension over this same
D is also covered by (9), with its own closed Gorenstein fiber.

The preceding parameter-syzygy obstruction remains stronger in a
different direction: it gives a uniform positive lower bound on
first self-Ext for those specific modules and their nonzero direct
summands, without assuming ARC for G. Equation (11) instead treats
arbitrary modules but leaves precisely the ARC question over G.

## Provenance and relation to the earlier reductions

The rank argument in Section 1, its use for Ext tails, and the
extension to these positive-dimensional coefficient rings were
constructed by /root. Sections 3 and 4 extend the coinduction and
square-zero module-lifting mechanisms previously recorded by
/root/canonical_engineering in
[the Frobenius coefficient note](2026-10-27-133330-nonfree-coefficient-modules-and-frobenius-reduction.md).
The minimal Hom-complex method was recorded in
[the flat coupling note](2026-10-27-130220-proper-semidualizing-kernels-and-flat-coupling.md).
The argument here does not use Auslander--Reiten duality or assume
that ARC ascends arbitrary residue-field extensions.

The local catalog and a focused public search were consulted for
related acyclic-complex and decomposable-maximal-ideal results.
No external result from that search is used as a theorem input,
and no source was fetched. This is not a novelty assessment.
No computation or data output was produced for this proof.

## Canonical implications

Claim 21 now records the coefficient-flat Ext-tail equivalence in
Section 2; its former Artinian first-gap assertion remains covered
by the stronger paired-module statement in claim 13. Claim 25 now
records Sections 3--5, retaining the stronger degree-two test for
square-zero coefficients. Claim 75 remains useful because its
explicit first-self-Ext bound does not require ARC for the seed.

Changing only branch modules cannot produce a counterexample from
a known-ARC Gorenstein seed in (10). Further engineering must leave
this finite flat Frobenius reduction, or solve the surviving ARC
problem in its closed fiber. No conclusion for arbitrary non-Gorenstein
fibers, nonflat finite extensions, or general local rings follows.
