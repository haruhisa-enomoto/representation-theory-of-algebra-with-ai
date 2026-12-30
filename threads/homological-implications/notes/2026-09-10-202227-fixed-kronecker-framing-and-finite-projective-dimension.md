# A fixed Kronecker enlargement realizes every finite height by bricks

Date: 2026-09-10T20:22:27+09:00
Agent: /root, with /root/fresh_nakayama_route, /root/fresh_arc_route, and /root/fresh_gsc_route
Status: proved/agent; independently audited
Scope: arbitrary fixed field k; finite-dimensional algebras and finite LEFT modules

## 1. Statement and the fixed algebra

Let A be any nonzero finite-dimensional k-algebra. There is a single
finite-dimensional k-algebra Lambda, depending only on A, such that

    dim_k Lambda = 2 dim_k A + 4,
    findim_left Lambda = max(1,findim_left A).                 (1)

For every nonzero finite left A-module M there is an ordinary
Lambda-brick N_M with

    End_Lambda(N_M)=k,
    pd_Lambda N_M = max(1,pd_A M),                            (2)

including infinite projective dimension. In particular every positive
finite projective dimension occurring over Lambda occurs on an actual
ordinary brick, hence on a projective-free stable brick, over Lambda.
Moreover Z(Lambda)=k, and every such positive height can be attained
by a FAITHFUL ordinary brick of regular grade exactly one over the
same Lambda.

The algebra is fixed while M and its number of generators vary. This
does not assert detection by bricks over the ORIGINAL algebra A.

Let H be the Kronecker algebra with vertices 0,1 and two arrows

    u,v:0 -> 1.

We use right-to-left path multiplication, so a left H-module is a
pair of vector spaces with two maps from vertex 0 to vertex 1. Put
e=e_0. There are no paths ending at 0 except e, so the RIGHT
H-projective eH is one-dimensional. Set

    W=A tensor_k eH,
    Lambda = [[H,0],[W,A]].                                  (3)

The left A-action on W is regular multiplication on the first
factor; its right H-action is multiplication on eH. Thus W is free
of rank one on the A side and projective on the H side. Its
dimension is dim A, proving the dimension statement in (1).

A left Lambda-module is a triple (X,M,phi), where X is a left
H-module, M a left A-module, and

    phi:W tensor_H X -> M

is A-linear. Here W tensor_H X is canonically A tensor_k eX.
The multiplication in (3) gives exactly this module convention.

## 2. Actual projective-dimension comparison

Write i(M)=(0,M) and F(X)=(X,W tensor_H X,id). Old-corner projective
resolutions show

    pd_Lambda i(M)=pd_A M.                                   (4)

For completeness, restriction to the A corner sends every
Lambda-projective to an A-projective: the restriction of a new-corner
projective F(P) is W tensor_H P, which is a finite free A-module,
and the restriction of i(Q) is Q. This proves the lower bound in
(4); applying i to an A-projective resolution proves the upper bound.
Restriction to the H corner also preserves projectives.

The functor F is exact, since W_H is projective, and sends H-projectives
to Lambda-projectives. Restriction to H gives the reverse inequality,
so

    pd_Lambda F(X)=pd_H X <= 1.                              (5)

Every triple E=(X,M,phi), with no surjectivity hypothesis on phi,
has the actual exact sequence

    0 -> i(W tensor_H X)
      -> F(X) direct_sum i(M)
      -> E -> 0.                                             (6)

At the A corner its maps are

    z |-> (z,-phi(z)),       (z,m) |-> phi(z)+m;

at the H corner the final map is id_X. These maps satisfy the
structure-map condition defining a Lambda-morphism. The first term
is Lambda-projective because W tensor_H X is A-free. Consequently,
when pd_A M is finite,

    pd_Lambda E <= max(1,pd_A M).                            (7)

Both corner restrictions supply

    pd_Lambda E >= max(pd_H X,pd_A M).                        (8)

Thus E has finite projective dimension if and only if its A-corner
M does. In particular (7) gives the upper bound in (1). Equations
(4) and (5), using any nonprojective H-module, give its lower bound.
This proves (1), with infinity allowed.

If E has finite pd d>=2, (7)--(8) force pd_A M=d. Hence the
positive finite projective-dimension spectrum of Lambda is exactly

    {1} union {positive finite projective dimensions over A}.  (9)

## 3. The Kronecker bricks and the epimorphism

For an integer r>=2, let X_r have k^r at vertex 0 and k^(r+1) at
vertex 1. In fixed bases x_1,...,x_r and y_1,...,y_(r+1), put

    u(x_j)=y_j,        v(x_j)=y_(j+1).                        (10)

Then End_H(X_r)=k. Indeed an endomorphism is a pair of matrices
(S,T) satisfying T u=u S and T v=v S. Comparing the overlapping
columns 2,...,r gives

    S_(1,j)=0                           (2<=j<=r),
    S_(i,j)=S_(i-1,j-1)                  (2<=i,j<=r),
    S_(r,j-1)=0                         (2<=j<=r).

The first and last conditions, propagated by the middle one, kill
every off-diagonal entry. The diagonal entries coincide. The two
column equations then force T to be the same scalar matrix.
This computation holds in every characteristic.

Moreover pd_H X_r=1. The algebra H is hereditary, and X_r is not
projective: the indecomposable left projectives have dimension
vectors (1,2) and (0,1). A projective with vector (r,r+1) would
require r copies of the first and 1-r copies of the second. This
is impossible for r>=2. The condition r>=2 is essential here:
X_1 is the projective at vertex 0.

Given a nonzero finite A-module M, choose

    r >= max(2, a finite number of A-generators of M).

Choose any A-linear epimorphism

    phi:A^r=A tensor_k eX_r -> M,

and define N_M=(X_r,M,phi). Every endomorphism of this triple has
the form (lambda id_(X_r),b), with b in End_A(M), and satisfies

    b phi = phi(lambda id_(A^r)) = lambda phi.

Surjectivity of phi forces b=lambda id_M. Conversely every scalar
gives an endomorphism. Thus End_Lambda N_M=k. By (7)--(8) and
pd_H X_r=1, equation (2) follows, also when pd_A M is infinite.

Whenever pd_A M is finite, N_M is nonprojective and indecomposable.
It has no projective summands, and an endomorphism factoring through
projectives cannot be a nonzero scalar, since such a factorization
would make N_M projective. Therefore its stable endomorphism ring
is also k.

Applying this construction to modules of every height in (9)
proves the final assertion of Section 1. Height one is always
available, for example by applying the construction to M=A.

## 4. Exact universal consequence and the remaining distinction

First, Lambda has center k. Commutation with its two corner
idempotents forces every central element to be diagonal, say
(z_H,z_A). The center of the connected Kronecker algebra is k:
commutation with its vertex idempotents kills arrow coefficients,
and commutation with either arrow equates the two vertex scalars.
Thus z_H=lambda 1_H. The remaining centrality condition on W is

    z_A w=w z_H=lambda w.

Since W is the regular left A-module, z_A=lambda 1_A. Conversely
every such scalar is central. In particular Lambda is connected.

For the faithful assertion, replace the original M by M'=M
direct_sum A and carry out the construction with a generating
tuple EXPLICITLY CONTAINING (0,1_A). Adding A leaves every
positive projective dimension unchanged, including infinity.
The Kronecker representation X_r is faithful: its two vertex
actions are nonzero and the two arrow maps in (10) are linearly
independent. The A-module M' is faithful as well. If an element
(h,w,a) of the triangular algebra annihilates the framed module,
these diagonal actions force h=0 and a=0. Write w=b tensor e.
Acting on the source basis vector assigned to (0,1_A) gives
phi(b tensor x_j)=(0,b), so b=0. The framed brick is faithful.

The specified generator matters. An arbitrary A-generating tuple
need not detect every element of A by its action on those vectors
alone. No assertion of faithfulness for every epimorphic framing
is made. Alternatively a k-spanning tuple works whenever M is
already faithful.

There is a general useful fact about this faithful output. For any
finite-dimensional algebra B, a faithful nonprojective ordinary
B-brick L satisfies Hom_B(L,B)=0. Every composite L->B->L is a
projective-factor endomorphism. A nonzero such endomorphism would
be invertible, making L projective, so every composite is zero.
If f:L->B and m is any element of L, compose f with the map
B->L given by b|->b m. Thus f(x)m=0 for every x in L and m in L.
Faithfulness forces f(x)=0 for all x, proving the assertion.

The faithful framed bricks are nonprojective, so this fact gives
their degree-zero regular vanishing. Formula (15) below supplies
a nonzero first Ext into an actual projective summand of Lambda.
Consequently their regular grade is EXACTLY one, where regular
grade means the least i>=0 with Ext_Lambda^i(-,Lambda) nonzero.

For each fixed field k, the following universal assertions are
equivalent:

1. The little Finitistic Dimension Conjecture holds for every
   finite-dimensional k-algebra.
2. For every finite-dimensional k-algebra, the finite projective
   dimensions of its ordinary bricks are bounded.
3. For every finite-dimensional k-algebra, the finite projective
   dimensions of its projective-free stable bricks are bounded.
4. For every finite-dimensional k-algebra with center k, the finite
   projective dimensions of its faithful ordinary bricks of regular
   grade one are bounded.

The first assertion implies the next two. The third implies the
second after ignoring bricks of projective dimension zero. If the
second holds, apply it to the SINGLE algebra Lambda associated to
an arbitrary A. Equations (2) and (9) bound every finite projective
dimension over A, proving the first assertion.
The first also implies the fourth. Conversely, apply the fourth
to Lambda and the faithful framings of M direct_sum A just
constructed. This bounds all finite projective dimensions over A.
The same equivalence holds if "ordinary" in assertion 4 is
replaced by "projective-free stable": the constructed faithful
bricks have both properties.

This is an algebra-changing reduction, not a proof of any of the
four boundedness assertions. In particular it is different from
the previously tested same-algebra implication that unbounded
finite pd over A should force unbounded ordinary-brick pd over
that same A. Tensoring with dual numbers obstructs that proposed
same-algebra implication precisely in the conditional scope
already recorded in HI132. There is no conflict: the new Lambda
has extra vertices and is not the original algebra or that tensor
thickening.

No unrestricted equality between findim A and its finite-pd
stable-brick supremum is proved here. The original pd-two
transpose condition N*=Omega^2 M projective does not by itself
supply a division stable-endomorphism extraction. The present
construction obtains actual ordinary bricks by a fixed framing
corner, retaining every degree of a projective resolution through
the exact projective-preserving functors and (6).

## 5. The self-Ext formula and the unavoidable first regular Ext

The same framing has an exact homological cost. Put m=dim_k M and
retain the chosen integer r and epimorphism phi:A^r->M. Then

    Ext_Lambda^i(N_M,N_M) = Ext_A^i(M,M)       (i>=2),          (11)
    dim_k Ext_Lambda^1(N_M,N_M)
       = r m - dim_k End_A(M) + dim_k Ext_A^1(M,M).           (12)

To justify the remaining property of X_r used here, its actual
minimal projective resolution is

    0 -> (H e_1)^(r-1) -> (H e_0)^r -> X_r -> 0.

The epimorphism is induced by the r basis vectors at vertex 0.
At vertex 1 its two sets of columns span k^(r+1), and its kernel
has dimension r-1 at vertex 1 and zero at vertex 0. Thus the
display is exact. Applying Hom_H(-,X_r), the two projective Hom
spaces have dimensions r^2 and (r-1)(r+1). Their difference is
one, equal to dim End_H(X_r). Therefore Ext_H^1(X_r,X_r)=0.

Apply Hom_Lambda(-,N_M) to (6). Induction-adjunction and the
old-corner projective resolutions identify its terms with
Hom_H(X_r,X_r), Hom_A(M,M), Hom_A(A^r,M) and the corresponding
Ext groups. The first is k and its positive Ext groups vanish.
The restriction map from k direct_sum End_A(M) to Hom_A(A^r,M)
sends (lambda,b) to (lambda id_M-b)phi. Its image is exactly
End_A(M)phi, of dimension dim End_A(M), since phi is onto.
This gives (11) and the exact sequence

    0 -> Hom_A(A^r,M)/(End_A(M)phi)
      -> Ext_Lambda^1(N_M,N_M)
      -> Ext_A^1(M,M) -> 0,

proving (12). No splitting of this sequence is asserted.

For the old regular summand i(A)=(0,A) the same actual sequence
instead gives

    0 -> coker[phi*:Hom_A(M,A)->Hom_A(A^r,A)]
      -> Ext_Lambda^1(N_M,i(A))
      -> Ext_A^1(M,A) -> 0.                                  (13)

In particular equality with that cokernel alone requires
Ext_A^1(M,A)=0; it is not asserted for arbitrary M.

If ker phi is nonzero, the cokernel in (13) is nonzero. Indeed
at least one coordinate map A^r->A is nonzero on this submodule.
Such a map cannot factor through phi, so it has nonzero class in
the cokernel. For nonprojective M every epimorphism from A^r has
nonzero kernel. Since i(A) is a direct summand of the left regular
Lambda-module, this proves

    M nonprojective => Ext_Lambda^1(N_M,Lambda)!=0.            (14)

Consequently this fixed framing cannot send a nonzero full
regular-orthogonal A-module to a full regular-orthogonal module.
Such a source is necessarily nonprojective. Higher self-Ext
preservation in (11) does not remove the explicit degree-one cost.
This guards the scope of the FDC reduction; it is a different
construction from the module-dependent one-point formula in HI130.

There is an even stronger direct regular-target obstruction. The
GSC agent observed that

    J=F(H e_1)=(H e_1,0)

is a Lambda-projective, since W e_1=0. All Hom and Ext groups
from old-corner modules to J vanish, as is seen from their actual
old-corner projective resolutions. Applying Hom_Lambda(-,J) to
(6) therefore gives

    Ext_Lambda^1(N_M,J)
      =Ext_H^1(X_r,H e_1)=k^(r-1).                           (15)

The last equality follows from the displayed H-projective
resolution: Hom_H(H e_0,H e_1)=0 and End_H(H e_1)=k. It is
nonzero because r>=2. Thus NONE of these framed modules is
semi-Gorenstein-projective, even when M is projective and phi
is an isomorphism. Formula (13) remains useful as the separate
exact old-corner contribution; (15) supplies an unavoidable
new-corner contribution for every framing.

## 6. Minimal syzygies of a surjective framing

### 6.1. The actual projective cover

Let H be the path algebra of m parallel arrows 0->1, with m=2 or 3
and right-to-left path multiplication. Put

    W=A tensor_k e_0 H,   Lambda=[[H,0],[W,A]],
    F(X)=(X,W tensor_H X,id),   i(M)=(0,M).

Take a finite left module N=(X,M,phi), with phi:W tensor_H X->M
surjective. Let p_X:P_X->X be the minimal H-projective cover.
Writing r=dim_k e_0X and s=dim_k(X_1/sum_a image X_a), one has

    P_X=(H e_0)^r direct_sum (H e_1)^s.

The vertex-0 map e_0p_X is an isomorphism. Thus
W tensor_H p_X is an isomorphism, identifying W tensor_H P_X
with W tensor_H X=A^r. The actual Lambda-map

    F(P_X) -> N,
    (p_X, phi (W tensor_H p_X))                             (S1)

is an epimorphism and has projective source.

It is the minimal Lambda-projective cover. Indeed the radical of
Lambda has diagonal blocks rad H, rad A and lower off-diagonal
block W. The top of a triple (X,M,phi) has upper part top_H X and
lower part

    M/(rad A M + image phi).

The latter is zero because phi is epic. The top of F(P_X) likewise
has zero lower part, while (S1) induces the projective-cover
isomorphism on upper tops. Hence (S1) is a projective cover.
This argument checks minimality in Lambda, not just exactness of
the standard presentation.

### 6.2. The first kernel and its projective summands

The upper kernel of (S1) is Omega_H X. Its vertex-0 space is zero,
so it is a finite sum of the sink projective H e_1 and

    W tensor_H Omega_H X=0.

The lower kernel is ker phi, after the isomorphism in Section 6.1.
The inherited structure map is therefore zero. Consequently there
is an actual Lambda-module decomposition

    Omega_Lambda N
      = F(Omega_H X) direct_sum i(ker phi).                  (S2)

The first summand is Lambda-projective. No nonprojective upper
kernel persists after the first cover.

Let p_M:P_M->M be the minimal A-projective cover. Since A^r is
projective, phi lifts to a map q:A^r->P_M with p_M q=phi. The
projective-cover property of p_M and surjectivity of phi imply
that q is onto. It splits because P_M is projective. Thus, for
a finite projective A-module P_extra,

    A^r = P_M direct_sum P_extra,
    phi = (p_M,0),
    ker phi = Omega_A M direct_sum P_extra.                 (S3)

The decompositions in (S3) are up to a choice of splitting, not
claimed canonical. Combining (S2)--(S3) gives

    Omega_Lambda N
      = i(Omega_A M) direct_sum F(Omega_H X)
        direct_sum i(P_extra),                             (S4)

up to isomorphism. In particular the stable first syzygy is
exactly the inflated old first syzygy, with the extra terms
actually projective.

For the two-arrow module X_r of dimension (r,r+1),
Omega_H X_r=(H e_1)^(r-1). For the three-arrow module
X_r=(k^r,k^r;I,J,J^t), Omega_H X_r=(H e_1)^(2r).
Thus the first projective term in (S4) is respectively J_0^(r-1)
or J_0^(2r), where J_0=(H e_1,0) is a Lambda-projective.

### 6.3. Every later syzygy and the faithful input

For any finite A-module Y, the minimal Lambda-cover of i(Y) is
i(P_Y)->i(Y). Its radical is i(rad A P_Y), so minimality is
preserved, and

    Omega_Lambda i(Y) = i(Omega_A Y).

Taking another syzygy in (S4) discards its projective summands.
It follows for every q>=2 that

    Omega_Lambda^q N = i(Omega_A^q M),                      (S5)

up to the usual isomorphism of minimal syzygies. No finite-pd
hypothesis on M is needed.

For the faithful framing one replaces M by U=M direct_sum A and
chooses phi:A^r->U with a tuple containing (0,1_A). Then

    P_U=P_M direct_sum A,
    Omega_A U=Omega_A M,
    A^r=P_M direct_sum A direct_sum P_extra.

Thus (S4) and (S5) apply with the SAME old syzygies Omega_A^q M.
In particular this construction does not insert a new
nonprojective tail into the original projective resolution.

## 7. Provenance and verification scope

The fixed two-arrow construction is due to /root/fresh_nakayama_route.
/root checked the construction and proposed the higher-Ext, faithful,
and center-k refinements. /root/fresh_arc_route independently audited
the original proof in full. /root/fresh_gsc_route independently audited
all refinements, supplied the projective-target obstruction (15), and
derived the minimal syzygy formulas in Section 6. The faithful-brick
regular-Hom lemma is due to /root/fresh_nakayama_route. The specified
regular-summand generator and the final term in (13) were checked before
the proof was frozen. /root/fresh_arc_route independently audited all
minimal-syzygy formulas, including infinite projective dimension, and
/root checked the actual cover, kernel decomposition, and later syzygies.

The proof uses symbolic module maps over arbitrary fields, with no
splitness or basicness assumption on A. It uses no numerical computation.
No literature theorem about this brick reduction is used, and publication
novelty is not asserted.

## Canonical implications

HI134 records the fixed-enlargement reduction and its exact scope.
Universal little FDC is equivalent to boundedness on the indicated
faithful grade-one bricks, but no such boundedness is proved here.
HI132's obstruction to extracting bricks over the same algebra and
HI133's same-algebra positive criteria retain their independent scope.
