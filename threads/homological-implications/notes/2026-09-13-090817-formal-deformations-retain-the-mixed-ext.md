# Formal deformations of the symmetric induced module retain mixed Ext

Date: 2026-09-13T09:08:17+09:00
Agent: /root
Status: proved/agent. The constructing agent checked the arguments below;
there is no independent or owner audit, novelty certification, or resolution
of the universal conjectures.

## 1. Result and scope

The fixed-quotient obstruction in claim 171 extends to arbitrary formal
module deformations of the induced module. Under the full ARC hypothesis,
every such deformation can, after a change of basis, be written as one of
the extension repairs considered there. All self-Ext groups in degrees at
least two survive unchanged. For indecomposable X, if the induced module
is not rigid, no formal one-parameter deformation of it has rigid generic
fibre.

The proof works for a more general split square-zero extension. Let k be
any field, R a finite-dimensional k-algebra, I a finite R-bimodule, and

    B=R direct_sum I,       I^2=0.

All modules are finite LEFT modules. Fix an R-module X satisfying

    Tor_n^R(I,X)=0,       Ext_R^n(X,X)=0,       n>0.           (1)

Put W=I tensor_R X, Y=B tensor_R X, and E_n=Ext_R^n(X,W). For
xi in E_1, choose an R-extension

    0 -> W --j--> Z_xi --p--> X -> 0.

Give it the B action

    i z=j(i tensor p(z)).                                   (2)

Thus IZ_xi=jW, the action I tensor_R X -> IZ_xi is an isomorphism,
and Z_0=Y. Neither flatness of I on other modules nor self-injectivity
is assumed. Indecomposability of X is needed only for the no-rigid-fibre
conclusion, not for the Ext calculations or the formal normal form.

**Theorem.** For every xi,eta in E_1 there is an exact sequence

    0 -> Hom_R(X,W) -> Hom_B(Z_xi,Z_eta) -> End_R(X)
      --Delta_(xi,eta)--> E_1 -> Ext_B^1(Z_xi,Z_eta) -> 0,    (3)

where

    Delta_(xi,eta)(f)=f^*(eta)-(I tensor f)_*(xi).

For every n>=2,

    Ext_B^n(Z_xi,Z_eta) isomorphic to E_n.                   (4)

All products of positive-degree extensions between members of this
family vanish. Each Z_xi has a minimal B-projective resolution whose
terms are B tensor_R P_n, where P_bullet is a minimal R-projective
resolution of X. In particular pd_B Z_xi=pd_R X, including infinity.

Choose a basis of E_1 and fixed linear representatives for its R-extension
classes. Formula (2) then gives an affine family on the fixed vector space
W direct_sum X. Its completion at zero is formally versal with tangent
space E_1: every deformation of Y over a commutative Artinian local
k-algebra with residue field k, or over a complete Noetherian local
k-algebra with residue field k, is obtained from this family up to a
change of basis reducing to the identity. Parameters need not be unique.

For a complete coefficient algebra C and parameters xi in E_1 tensor_k
m_C, the higher relative self-Ext groups are

    Ext_(B tensor C)^n(Z_xi,Z_xi)=E_n tensor_k C,   n>=2.    (5)

Finally, if X is indecomposable and E_1 is nonzero, every finite-free
formal deformation of Y over k[[t]] has nonrigid generic fibre over
k((t)). This includes arbitrary formal deformations, not only ones
initially required to preserve a quotient or an ideal action.

Here a deformation is a module free over its coefficient algebra,
together with an identification of its residue module with Y. The
algebra B is fixed throughout: algebra deformations are not addressed.

## 2. An explicit deformed projective resolution

Take a projective R-resolution P_bullet -> X in nonnegative homological
degrees. Assumption (1) says that I tensor_R P_bullet resolves W.
The short exact sequence of R-complexes

    0 -> I tensor_R P_bullet -> B tensor_R P_bullet
      -> P_bullet -> 0

is termwise split. In this splitting the differential is initially
diagonal. Represent xi by a chain map of homological degree minus one

    u_n:P_n -> I tensor_R P_(n-1),       n>=1,

with u_0=0 and

    (I tensor d)u+u d=0.                                   (6)

Such representatives exist without projectivity of I tensor_R P_n.
Start by representing xi with a cocycle P_1 -> W and lift it through
I tensor_R P_0 -> W using projectivity of P_1. At each subsequent
degree, exactness of I tensor_R P_bullet and projectivity of the source
lift the next equation in (6). Choose the sign of u so that its
degree-zero homology extension represents xi.

Extend u B-linearly to B tensor_R P_bullet. Its image lies in
I tensor_R P_bullet, and it kills that subcomplex because I^2=0.
Consequently

    Q_xi=(B tensor_R P_bullet, d+u)

is a complex of B-projectives: (d+u)^2=0 by (6) and u^2=0.
There remains a short exact sequence of R-complexes

    0 -> I tensor_R P_bullet -> Q_xi -> P_bullet -> 0.        (7)

Both outer complexes have homology only in degree zero. The homology
sequence gives H_n(Q_xi)=0 for n>0 and

    0 -> W -> H_0(Q_xi) -> X -> 0.

The connecting extension is xi. Multiplication by I on H_0(Q_xi)
is precisely (2). Thus Q_xi is a B-projective resolution of Z_xi.

If P_bullet is minimal, all entries of d lie in rad R and all entries
of u lie in I. Since rad B=rad R direct_sum I, Q_xi is minimal.
Induction of a nonzero finite R-projective is nonzero, as is also seen
by reducing modulo I. This proves the projective-dimension assertion
and the stronger equality of the induced projective terms.

The same construction works with parameter coefficients in any
commutative k-algebra C: take C-linear combinations of fixed u's.
Products of any two of them are zero. The complexes on the two sides
of (7) are obtained from exact k-complexes by tensoring with C, so
exactness persists. This will supply the coefficient version of (4).

## 3. The Hom complex and the surviving groups

Apply Hom_B(-,Z_eta) to Q_xi. Termwise adjunction identifies its
degree-n term with Hom_R(P_n,Z_eta). Reduction to X and inclusion of
W give a short exact sequence of cochain complexes

    0 -> Hom_R(P_bullet,W)
      -> Hom_B(Q_xi,Z_eta)
      -> Hom_R(P_bullet,X) -> 0.                            (8)

Surjectivity is termwise because each P_n is R-projective. To check
the differentials, the extra u has image in I times the projective
term. A B-linear map landing in W kills it, since IW=0. After
reduction to X, its image is zero as well. Thus the differentials on
the outer terms of (8) are the ordinary ones displayed there.

The cohomology sequence of (8), together with Ext_R^{>0}(X,X)=0,
proves (3)-(4). Its connecting map has the claimed description:
a B-map Z_xi -> Z_eta inducing f on the quotient must induce
I tensor f on W. It exists exactly when the pullback of eta along f
is the pushout of xi along I tensor f. This identifies the connecting
map, up to the immaterial simultaneous convention for its sign.

For n>=1 every positive Ext class in (8) is represented by a class
from Ext_R^n(X,W). Lift it, as in section 2, to a degree-minus-n
chain map P_bullet -> I tensor_R P_bullet. Its B-linear extension
is a chain map Q_xi -> Q_eta of the corresponding degree: its
products with both u_xi and u_eta vanish. Such lifts represent every
positive Ext class because the map from E_n is surjective, including
n=1. Composing any two of these chain maps gives zero, again by
I^2=0. This proves the assertion about all positive Yoneda products.

Replacing k by a commutative coefficient algebra C in (8) gives the
same conclusion in degrees at least two. The cohomology of each
outer complex is its original k-cohomology tensor C; exact sequences
of k-vector spaces split, so there is no flatness issue here. This
proves (5). These are Ext groups over B tensor C, not Ext obtained by
forgetting the coefficient algebra and viewing an infinite module
over B.

## 4. Every formal deformation has this form

This step uses only matrix equations and square-zero small extensions
of coefficient algebras, not a general representability theorem.

Choose a k-linear section of the space of normalized R-extension
cocycles onto E_1. For xi in E_1 let tau_xi:R -> Hom_k(X,W) be the
chosen representative. On W direct_sum X, set

    rho_xi(a) = [ rho_W(a)   tau_xi(a) ],     a in R,
                [    0       rho_X(a) ]

    rho_xi(i) = [ 0  (x |-> i tensor x) ],    i in I.
                [ 0           0        ]                  (9)

The extension cocycle identity is exactly the multiplication identity
for the first matrix. All products of two off-diagonal perturbations
are zero; the identities involving I hold because W=I tensor_R X
and I^2=0. Thus (9) is an algebraic family for every choice of its
parameters, over every commutative coefficient algebra. It specializes
to Y at xi=0.

Its tangent map onto Ext_B^1(Y,Y) is an isomorphism. Indeed induced
adjunction, using Tor_R^{>0}(I,X)=0, gives

    Ext_B^1(Y,Y)
      =Ext_R^1(X,X direct_sum W)=E_1.                       (10)

On a first-order perturbation of (9), restriction to the induced
generators X is precisely tau_xi, so the tangent map in (10) is
the identity on E_1. First-order representation perturbations modulo
first-order changes of basis compute this Ext group: writing an
extension on Y direct_sum Y gives the usual cocycle equation, and
changing the vector-space splitting adds the corresponding matrix
coboundary. This also verifies the tangent convention directly.

Consider a surjection C' -> C of Artinian local coefficient algebras
whose kernel J satisfies m_(C')J=0. Suppose a deformation over C'
has, after a change of basis modulo J, already been written as (9)
over C. Lift that change of basis to C' and lift the parameters to
C'. Such matrix lifts are invertible because their residues are.
Compare the given action with the action from the lifted parameters.

Their difference has entries in J. Since m_(C')J=0 and J^2=0,
the multiplication identities say exactly that the difference is a
first-order cocycle for the original module Y, with coefficients in
J. By (10), change the lifted parameters by an element of E_1 tensor J
to kill its Ext class. The remaining difference is a coboundary and
is removed by a matrix 1+h, with h in End_k(Y) tensor J. This change
of basis reduces to the identity modulo J.

Induction on the length of an Artinian coefficient algebra proves
the normal form, as well as the lifting property defining formal
versality. Its tangent map is the isomorphism (10); no uniqueness of
parameters is claimed. For a complete Noetherian local C, carry out
the construction successively over C/m_C^n. The parameter vectors
and changes of basis are compatible. Their limits exist by
completeness, and the limiting change of basis is invertible. This
proves the stated complete-coefficient version.

In particular the formal deformation problem is unobstructed: after
putting a deformation in this form, any small coefficient extension
allows arbitrary lifts of its parameters, and (9) supplies a lift
of the module. Nonzero Ext_B^2(Y,Y) is compatible with this conclusion;
the theorem identifies it as a possible obstruction space whose
obstructions in this deformation problem are zero, not as a group
which has vanished.

## 5. No rigid generic fibre over a formal curve

Assume now that X is indecomposable and E_1 is nonzero. Let a
deformation over k[[t]] be put in the normal form of section 4, with
parameter xi(t) in t E_1[[t]]. Write K=k((t)).

The module X_K remains indecomposable. To check this without an
algebraic-closure assumption, let F=End_R(X), which is local, and
let L=F/rad F be its division quotient. The algebra

    L tensor_k k((t)) = L((t))

is a division algebra: invert a nonzero Laurent series by factoring
its lowest nonzero coefficient and a power of t, then invert the
remaining series with constant term one. The nilpotent ideal
(rad F) tensor K has this division quotient, so F tensor K is local.
Finite-dimensional Hom commutes with the field extension, proving
indecomposability of X_K.

If the generic fibre Z_(xi(t)) were rigid, claim 171 over K would
make its underlying R_K-extension split. Hence xi(t) becomes zero
in E_1 tensor K. Since E_1[[t]] embeds there, every parameter is
zero, and the generic fibre is Y_K. But (10) gives

    Ext_(B_K)^1(Y_K,Y_K)=E_1 tensor K != 0,

a contradiction. Thus no such deformation has rigid generic fibre.
If E_1=0 instead, the formal normal form has no parameters and all
deformations are trivial; higher E_n need not be zero.

## 6. Application to the full ARC input

Let Gamma and X satisfy

    Ext_Gamma^{>0}(X,X direct_sum Gamma)=0,

and set B=T(Gamma), I=D Gamma. Duality identifies
Tor_n^Gamma(D Gamma,X) with D Ext_Gamma^n(X,Gamma), so (1) holds.
Moreover W=D Gamma tensor_Gamma X=D(X*) and therefore

    E_n=Ext_Gamma^n(X,W)=D Tor_n^Gamma(X*,X),
    X*=Hom_Gamma(X,Gamma).

These are exactly the mixed groups in claim 128. The theorem shows:

- Every formal module deformation of Y=T(Gamma) tensor_Gamma X has
  a fixed-quotient, full-ideal-action normal form.
- In degrees n>=2 its self-Ext is the original mixed group tensored
  with the coefficient algebra. A nonzero group cannot disappear
  on passing to a formal generic fibre.
- If X is indecomposable and the degree-one mixed group is nonzero,
  no formal one-parameter deformation of Y has rigid generic fibre.
  If that group is zero, Y is already rigid and all its formal
  deformations are trivial, whether or not higher mixed groups vanish.

This rules out a local module-deformation repair of the induced symmetric
object. It does not address changing the algebra, a different module
dimension, cones not arising in this deformation problem, or unrelated
components of a representation space. It neither proves the mixed groups
zero nor proves projectivity when they are all zero. The universal
Tachikawa-II/ARC equivalence class remains unresolved.

## Canonical implications

Claim 172 records the Ext calculation, formal normal form and
no-rigid-generic-fibre conclusion. Claim 171 remains independently
useful because it allows arbitrary ideal-action quotients and requires
neither Tor vanishing nor self-orthogonality of X. Claim 128 retains
its broader mixed-Hom and algebra-changing assertions.

The ledger now excludes arbitrary formal module deformations as a
repair of this induced object, rather than excluding only a prescribed
extension family. Evidence is the explicit proof above and claim 171.
No computation, data/ output, source download, or manuscript edit is
part of this checkpoint.
