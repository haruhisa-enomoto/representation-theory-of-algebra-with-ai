# A finite coupled-matrix test for wild Kronecker fixed objects

Date: 2026-10-10T00:34:59+09:00
Agent: /root/adjoint_construction, with the stated /root contributions; assembled by /root
Status: `proved/agent`, not independently audited or owner-checked.
Root concurrently developed the same free-algebra normalization and the
two-level nilpotent module template during this construction. Their
organizing contributions are retained below. No fixed object, finite
counit, or GSC counterexample has been found.

## 1. Normalize by one killed (1,1) brick

Let A be the ordinary r-arrow Kronecker algebra, r>=3, with arrows
a_1,...,a_r from vertex0 to vertex1. Use left modules and
a_i=e_1 a_i e_0. Write P_0=Ae_0 and P_1=Ae_1. A point brick M_q has
dimension vector(1,1) and a nonzero scalar arrow tuple q, taken up to scale.

Let H:Perf(A)→Perf(A) be a finite enhanced exact functor and suppose
H(M_q)=0. Change arrow coordinates so q=(1,0,...,0). The actual projective
resolution of M_q is

    0→P_1^(r-1) --(a_2,...,a_r)--> P_0→M_q→0.

Put B=H(P_1). The image of the first map is an isomorphism, so it gives
an actual identification H(P_0)=B^(r-1). Under this identification,
H(a_2),...,H(a_r) are the component inclusions, whereas

    H(a_1)=(u_1,...,u_(r-1))

is a column of degree-zero derived endomorphisms of B. These have no
relations: the source has no composable arrows. Representatives by closed
maps on a bounded projective model of B give a finite perfect bimodule
kernel. Thus the normalization is constructive, not merely a K0 equation.

Conversely, any finite perfect B and such maps u_i define a finite
perfect-kernel functor with these projective images and H(M_q)=0. Moreover

    H_*=0 iff [B]=0 in K0(A).                                  (1)

This is the universal localization at the displayed projective map, whose
remaining corner is the free algebra k<u_1,...,u_(r-1)>. No assertion of a
self-isomorphism B=B^(r-1) is made: P_0 and P_1 are different source objects.

## 2. An explicit matrix cone on every input module

For an ordinary representation M with arrow matrices
M_j:V_0→V_1, the normalized functor satisfies

    H(M)=Cone(
       Phi_M : B tensor_k V_0 → B tensor_k V_1),

    Phi_M = 1 tensor M_1 - sum_(j=2)^r u_(j-1) tensor M_j.       (2)

All entries in (2) are actual derived maps. To derive it, use the standard
projective presentation with domain direct_sum_j P_1 tensor V_0 and
target (P_0 tensor V_0) direct_sum (P_1 tensor V_1). After applying H,
the blocks corresponding to a_2,...,a_r are identity blocks and cancel.
The remaining block is -Phi_M; changing the sign on the source gives (2).

For a bounded complex of representations, totalize this same construction
with its differentials. In particular the finite witness condition

    [B]=0,       B!=0,       H(B)=B                              (3)

is now a concrete isomorphism test on a bounded perfect complex formed from
B, its arrow actions, and the maps u_i. It implies a nonzero fixed complex
for a zero-K0 perfect-bimodule functor. It does not imply the eventual
counit or a factorization through the phantom; those would be later stages.

This finite system retains off-diagonal Ext entries of the u_i. Replacing
them by their cohomology actions in (2) is not justified in general.

## 3. The proposed two distinct point-brick action is impossible

For any r>=2, let M_p and M_q be distinct (1,1) point bricks. No perfect
functor can have simultaneously

    H(M_p)=M_p direct_sum M_q[1],       H(M_q)=0.                 (4)

This proof is algebraic and does not extrapolate the P1 support argument.
Choose coordinates q=e_1 and p=e_2. The normalization reduces H(M_p) to
Cone(u_1:B→B), by canceling the other identity blocks in its presentation.

Use the Fitting decomposition of u_1 in the finite-dimensional endomorphism
ring of B. Its invertible summand has zero cone. On the remaining summand
the endomorphism is nilpotent. If that summand has nonzero cohomology in
lowest degree m and highest degree n, its cone has nonzero cohomology in
degrees m-1 and n: the end maps are respectively a kernel and a cokernel
of a nilpotent linear map. Condition (4) therefore forces m=n=0.
The remaining summand is an ordinary module L with a nilpotent endomorphism
f satisfying

    Ker f=M_q,       Coker f=M_p.

At each vertex the kernel has dimension1, so f is a single nilpotent Jordan
block, of some length l_0 or l_1. Every arrow of L intertwines these two
blocks. If l_0=l_1, its induced top and socle maps have the same constant
coefficient, so Ker f and Coker f are the same point brick. If l_0>l_1,
all induced socle arrow maps vanish; if l_0<l_1, all induced top arrow maps
vanish. In the latter cases one of Ker f or Coker f is the decomposable
zero-arrow representation of dimension(1,1). Neither possibility satisfies
(4). This proves the assertion without a zero-K0 assumption on H.

## 4. A genuine higher-dimensional nilpotent cone, and why its intended action fails

The preceding Jordan argument does not extend to arbitrary dimension
vectors. There is already a concrete three-arrow module L with dimension
vector(3,3) and a nilpotent endomorphism whose kernel and cokernel are
different bricks. At each vertex use basis(u_0,u_1,v), let

    f(u_0)=u_1,       f(u_1)=f(v)=0,

and use the same three arrow matrices between the two vertices:

    a_1=diag(1,1,0),
    a_2=diag(0,0,1),
    a_3=[[0,0,0],[0,0,1],[1,0,0]].

They commute with f. In the kernel basis(u_1,v), the induced arrows are

    K=Ker f:      diag(1,0), diag(0,1), E_12;

in the quotient basis(u_0,v), they are

    C=Coker f:    diag(1,0), diag(0,1), E_21.

Both C and K have scalar endomorphism ring and are nonisomorphic bricks.
The two cross-Hom spaces have dimension1, represented by the respective
diagonal projections. They are not zero. Root's concurrent construction
identified this correction before any durable Hom-zero statement was made.

The cone of f is C direct_sum K[1], since the source category is hereditary.
Nevertheless no exact functor can satisfy

    H(K)=0,       H(C)=C direct_sum K[1].                        (5)

Let A_0 and D_0 be the point bricks with tuples(1,0,0) and(0,1,0).
The two modules fit into opposite nonsplit extensions

    0→A_0→K→D_0→0,       gamma:D_0→A_0[1],
    0→D_0→C→A_0→0,       delta:A_0→D_0[1].

If H(K)=0, H(gamma) is invertible. But delta[1] gamma=0 in
Ext²(D_0,D_0), so H(delta)=0. Thus

    H(C)=H(D_0) direct_sum H(A_0),
    H(D_0)=H(A_0)[1].

This is a pair of adjacent suspensions of the same object. It cannot be
C direct_sum K[1] for two nonisomorphic indecomposable modules. The
nontrivial nilpotent cone is therefore a valid module construction but
does not implement the desired endofunctor action. This obstruction uses
the two exact extension triangles, not their numerical classes.

## 5. Two-brick cancelling coefficients cannot satisfy (3)

Consider the normalized functor with

    B=C direct_sum K[1],

where C and K are distinct modules of the same dimension vector with
End(C)=End(K)=k, so [B]=0.
Even allowing arbitrary off-diagonal Ext¹(C,K) entries in the u_i,
condition H(B)=B is impossible.

The finite fixed-object multiplicity argument used for A2 says that the
two indecomposable summands must contain a recurrent type and a transient
type. Both cannot be recurrent: some power would fix an individual module
up to suspension, contradicting H_*=0 and its nonzero class. One possible
remaining action is

    H(K)=0,       H(C)=C direct_sum K[1].                        (6)

The equality H(K)=0 in (2) makes B^(dim K_0) and B^(dim K_1)
isomorphic, so dim K_0=dim K_1=d. Hence C also has dimension vector(d,d).

The matrix Phi_C acts on B^d. On cohomology it has a scalar d-by-d matrix
on C^d in degree0 and another scalar matrix on K^d in degree-1, because
the two modules are bricks. The latter matrix must be injective to avoid
cohomology in degree-2 of its cone. It is square and therefore invertible.
Cancel that actual isomorphism block. Off-diagonal Ext entries do not
survive this cancellation: the other direction would be negative Ext and
is zero. The remaining cone is that of a scalar square matrix on C^d.
It is a sum of equally many copies of C and C[1], and cannot have its
degree-1 cohomology equal to K!=C. This contradicts (6).

The other recurrent/transient choice would give H(C)=0 and
H(K)=B[-1]=C[-1] direct_sum K. This has nonzero cohomology in degree1,
whereas (2), for a module K and a coefficient B supported in degrees-1,0,
has cohomology only in degrees-2,-1,0. It is impossible as well. Thus a
genuinely nonzero Ext coupling between just these two cancelling bricks
does not provide a fixed complex in the normalized model.

## 6. Current finite frontier

Equations (1)–(3) are a finite exact search interface for a wild case,
rather than an abstract request for an adjunction. They reduce a proposed
functor killing one point brick to a bounded complex B and r-1 derived
endomorphisms, and give its value on every source module by an actual
matrix cone. The following low-complexity choices are now excluded:

* the two distinct (1,1) brick action;
* the explicit opposite-extension(2,2) pair arising from J_2 direct_sum J_1;
* a normalized fixed coefficient B=C direct_sum K[1] with two distinct
  equal-class bricks, even with nonzero off-diagonal Ext coupling.

A credible next finite input needs more interacting indecomposable types
in an extremal cohomological degree, a nonbrick coefficient, or additional
cohomological layers. This note does not assert that every zero-K0 wild
Kronecker functor has no fixed object. No large search or regular-resolution
job was started, and no computation or data file was produced.

## Canonical implications

The wild Kronecker correction route now has a concrete finite matrix-cone
test and the three specified low-complexity exclusions. The general wild
case, phantom factorization and eventual adjunction conditions remain open.
This does not enlarge the tame theorem of claim32 to wild quivers.
