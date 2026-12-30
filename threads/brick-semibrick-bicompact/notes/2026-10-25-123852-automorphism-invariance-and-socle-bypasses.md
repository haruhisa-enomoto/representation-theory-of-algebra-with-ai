# Automorphism invariance and socle bypasses

Date: 2026-10-25T12:38:52+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked.

The current target is U(A)=>brick-finiteness, where U(A) says that the
ordinary simples are the unique semibrick with as many elements as there
are simple classes. This note gives another necessary condition for U(A).
Over C, derivations of A cannot produce nontrivial self-extensions of a
brick when U(A) holds. This handles one source of self-extensions, not all
of Ext^1. In particular it does not prove the conjecture, even in rank two.

## 1. Connected automorphisms fix every brick class

Let A be a finite-dimensional algebra over an algebraically closed field.
Assume that every brick has an open orbit in its representation variety.
This follows from U(A) by Claim 58. Let G be a connected algebraic group
acting on A by algebra automorphisms. Then

    B twisted by g is isomorphic to B for every brick B and g in G.   (1)

Use the representation variety on one fixed underlying vector space,
without prescribing vertex dimensions. Twisting gives a morphism from G
to that variety. Its image consists of bricks. The inverse images of
their isomorphism orbits form a partition of G into open subsets. An open
brick orbit in the usual fixed-dimension-vector variety is also open in
this formulation: the decomposition by primitive idempotents is locally
constant in ranks and is locally trivial under change of basis. Since G
is connected, only one set in the partition is nonempty. It contains the
identity, proving (1).

The same argument applies to the identity component of Aut(A). If the
automorphisms fix the primitive idempotents, one may work directly in the
fixed-dimension-vector variety throughout.

Here is the infinitesimal consequence in the chosen field k=C. Let
rho:A->End_C(B) be a left-module representation and D:A->A a derivation.
Then there is an endomorphism H of the underlying vector space such that

    rho(D(a)) = H rho(a) - rho(a) H       for every a in A.             (2)

Indeed, exp(tD) is an algebra automorphism for every complex t. The
analytic path rho composed with exp(tD) stays in the orbit of rho by
(1). Its derivative at zero is therefore tangent to that orbit, whose
tangent space consists precisely of the commutators in (2). Equivalently,
the usual map sending D to the extension represented by the cocycle
rho composed with D vanishes:

    Der_C(A,A) -> Ext^1_A(B,B) is zero.                               (3)

Inner derivations already map to zero without any hypothesis. Thus (3)
also says that the induced map from HH^1(A,A) is zero. If this map is
surjective for a particular brick, that brick is rigid. Surjectivity has
not been established for the faithful bricks in a minimal counterexample.

## 2. A rank test using the two-sided socle

Write A=kQ/I with I admissible, and use traversal-order paths. Let a:i->j
be an arrow, and let s be a linear combination of paths from i to j such
that

    s in rad^2 A,       (rad A)s=0=s(rad A).

For t in k the substitution

    a |-> a+t s,       all other arrows and all vertices fixed         (4)

defines an automorphism alpha_t, with alpha_t alpha_u=alpha_(t+u).
Every term obtained by substituting s into a path of length at least two
is zero. Hence the relations are preserved and alpha_t(s)=s; alpha_(-t)
is the inverse.

It follows from (1) that U(A) forces

    rank B(a+t s) = rank B(a)       for every brick B and every t.     (5)

Consequently a brick for which this rank changes disproves U(A) for the
given algebra. This is a test on a proposed algebra, not a counterexample
to the finite-size conjecture. More generally all ranks of algebra
elements are constant along a connected automorphism orbit of a brick.

## 3. A two-simple test with faithful nonrigid bricks

The following small construction tests the faithfulness-to-rigidity
route. It has a whole semibrick family, so it does not satisfy U.
It illustrates (5) explicitly and avoids inferring rigidity from
faithfulness alone.

Use right modules, traversal-order paths, and the quiver

    x a loop at 1,     a:1->2,     b:2->1,     y a loop at 2,

with relations

    x^2=y^2=bx=yb=bab=xay=0.                                         (6)

The algebra has the following sixteen path-basis elements:

    e_1,e_2;  x,a,b,y;  xa,ab,ay,ba;
    xab,aba,bay;  xaba,abay;  xabay.

In particular s=xabay is a nonzero element of the two-sided socle,
parallel to a. For lambda in k define B_lambda with dimension vector
(3,3), and row-action matrices

    X = [0 1 0]       A_lambda = [0 0 lambda]
        [0 0 0]                  [1 0   0   ]
        [0 0 0]                  [0 1   0   ]

    C = [0 0 1]       Y = [0 0 0],
        [0 0 0]           [0 0 1]
        [0 0 0]           [0 0 0]

where C is the matrix for b. These satisfy (6). The module B_0 is the
uniserial word module for xabay, with successive composition factors
S_1,S_1,S_2,S_1,S_2,S_2. The matrix of s is E_13, so B_lambda is the
twist of B_0 by (4).

Faithfulness can be read off corner by corner at lambda=0. The two
diagonal corners act by independent matrices

    {I,X,A_0 C,X A_0 C},       {I,Y,C A_0,C A_0 Y}.

The seven 1->2 paths in the displayed basis give independent matrices:
six are distinct matrix units and the remaining one, A_0, has entries
in two positions unused by those six. The 2->1 corner is spanned by C.
Thus B_0 is faithful, and twisting proves faithfulness for every lambda.

The Hom calculation is equally explicit. A homomorphism B_lambda->B_mu
is a pair of matrices P,Q with

    XP=PX,       YQ=QY,       CP=QC,       A_lambda Q=P A_mu.

The first three equations give matrices of the form

    P = [p r s]       Q = [v 0 w].
        [0 p 0]           [0 h l]
        [0 0 v]           [0 0 h]

The last equation forces

    r=s=w=l=0,       v=h=p,       (lambda-mu)p=0.

Therefore, over every field,

    End(B_lambda)=k,
    Hom(B_lambda,B_mu)=0 when lambda!=mu.                            (7)

For infinite k, (7) is an infinite semibrick of faithful bricks of
dimension vector (3,3). The rank of a is two at lambda=0 and three at
every nonzero parameter, as predicted by the test in Section 2.

Each B_lambda also has a nonzero self-extension. The same Hom equations
hold over the dual numbers k[epsilon]/(epsilon^2). They exclude an
isomorphism between B_(lambda+epsilon) and the constant deformation
B_lambda: such an isomorphism would require p to be a unit while
epsilon p=0. This is a nontrivial first-order deformation, hence a
nonzero class in Ext^1(B_lambda,B_lambda).

Twisting fixes the submodule lattice and the vertex dimensions. The
proper nonzero submodules of B_0 are its radical powers, whose dimension
vectors have first component strictly smaller than the second. Thus all
B_lambda are stable for theta(d_1,d_2)=d_1-d_2, with the convention that
proper submodules have negative weight.

The [QPA verification](../../../results/brick-semibrick-bicompact/socle-bypass-bricks.md)
checks the algebra dimension, faithfulness, Hom spaces and self-Ext
dimensions for parameters 0,1,2 over Q. The proofs above establish the
parameter-uniform assertions; the finite computation does not replace them.

## 4. Faithfulness does not make the derivation map surjective

The residual issue in (3) already occurs for a faithful brick over a
two-simple algebra. Over C, take the eight-dimensional algebra L with
loops x at 1 and y at 2, one arrow a:1->2, and relations x^2=y^2=0.
Define a right module V of dimension vector (2,3) by

    X = [0 1],       A = [1 0 0],       Y = [0 1 0].
        [0 0]           [1 0 1]           [0 0 0]
                                          [0 0 0]

Then V is faithful, End_L(V)=C, and Ext^1_L(V,V)=C, but every algebra
derivation induces zero in that self-Ext space.

For faithfulness, the four off-diagonal paths a,xa,ay,xay act by
independent matrices, and each diagonal corner acts faithfully. An
endomorphism commuting with X has the form [[p,q],[0,p]]. One commuting
with Y has the form [[r,s,t],[0,r,0],[0,u,v]]. The arrow equation gives
q=s=t=u=0 and r=v=p, proving the brick assertion.

Here is an elementary first-order calculation of self-Ext. The source
is the free rank-one module over C[x]/(x^2), so its infinitesimal
deformations can be removed by change of basis. The target is the sum
of the free rank-one module and the simple over C[y]/(y^2). Since the
free module is projective and injective, its only self-Ext direction
comes from the simple summand. Thus the loop deformation can be
normalized to Y+epsilon c E_33. After these normalizations the arrow
has an arbitrary first-order variation in Mat_(2x3)(C). The source and
target centralizers have dimensions two and five; their infinitesimal
action on that arrow space has the one-dimensional kernel End_L(V).
It is therefore surjective, and removes every arrow variation. The
unique remaining parameter is c, detected by trace(Y+epsilon c E_33).

After subtracting an inner derivation, an algebra derivation can be
assumed to fix the two primitive idempotents. Its value at y then lies
in C[y]/(y^2); the derivation equation on y^2, in characteristic zero,
forces D(y) to be a multiple of y. Its trace on V_2 is zero. The same
holds at x, and the arrow variation is removable as above. This proves
that the derivation map is zero although the self-Ext space is nonzero.

This algebra also fails U. Set a=I on two two-dimensional vertex spaces,
x=E_12, and y=lambda E_21 for lambda!=0. A module homomorphism between
parameters lambda and mu must commute with E_12 and intertwine the two
y matrices. Its matrix is a scalar and that scalar is zero unless
lambda=mu. These modules form an infinite semibrick over C.

This example excludes surjectivity from faithfulness alone. It does not
exclude a surjectivity theorem using U or the additional constraints of
a minimal counterexample. The QPA verifier also checks V over Q.

## 5. What remains missing

The canonical-quotient route still allows a brick cokernel to move far
below the original labels in a torsion chain. No bound on those jumps was
obtained. On the rigidity route, (3) eliminates self-extensions induced
by algebra derivations under U, but general self-extensions need not be
of this form. The existing faithful open nonrigid example in Claim 40
already prevents treating open orbits as ordinary rigidity.

In rank two, proving that only finitely many bricks are nonrigid would
finish by Claim 42. Neither that statement nor rigidity of the faithful
bricks under U is proved here. The higher-rank finite replacement gap
also remains.

## Canonical implications

Add connected-automorphism invariance and its complex infinitesimal
consequence to Claim 58. Add the rank test and the remaining derivation
surjectivity issue to ACTIVE.md. Keep the full conjecture open and the
proof goal active.
