# Additional commuting actions cannot compound the quartic coefficient obstruction

Date: 2026-10-27T18:21:19+09:00
Agent: /root/structural_route; integrated by /root.
Root suggested the common lowest off-diagonal direction as a possible
boundary. The original quartic construction and its ramification data
retain the joint provenance in the canonical note cited below.
Status: proved/agent; not independently audited or owner-checked.
This is a symbolic constructing proof; no new numerical computation is used.

## 1. The precise conclusion

Let k=Q(mu), where 2mu^4+3mu-2=0, and let B,L,N=B plus L and T be the
quartic example recorded in
[the ramification construction](2026-10-27-180537-ramified-action-and-coefficient-obstruction.md).

Thus alpha=2,

    F=(v+x,y+z):L->B,
    G(1)=g=e1+mu*e2,
    b=FG=v+x+mu*y+mu*z,
    T=[[0,F],[G,0]],
    R1=B[t]/(t^4-b^2),  t acts as T.                  (1)

Let S be any commutative B-algebra equipped with a B-algebra map
R1->S. Give N any S-action whose restriction to R1 is (1). Then

    image[Ext_S^1(N,N)->Ext_B^1(N,N)]
      =image[Ext_(R1)^1(N,N)->Ext_B^1(N,N)],           (2)

and this common image has dimension eight over k. In particular

    dim_k Ext_S^1(N,N)>=8.                            (3)

The intended case is S finite free over B, but the lifting assertion
does not need that hypothesis. More generally it suffices that the
S-action commute with the specified R1-action. Additional operators
may be arbitrary elements of the full centralizer, and their defining
relations may be arbitrary. No common-parameter form is imposed on
them or on their corrections.

Thus a second commuting action, or any finite collection of them,
cannot obstruct a new coefficient direction while this quartic
component on B plus L is retained. This is a boundary for this
component, not a theorem for arbitrary B^p plus L^q or for unrelated
actions on B plus L.

## 2. Coefficient data and two rank conditions

Write T_L=span(e1,e2) and W=rad L=span(w1,...,w6). The coefficient
inputs used at their existing status are

    End_B(L)=k*id plus Hom_k(T_L,W),
    Hom_B(L,B)_1=span(f,h), f=(v,y), h=(x,z),
    Hom_B(L,B)_2=Hom_k(T_L,B_2),
    B_2=soc B=span(p0=vx,q0=vy,r0=vz).

The four maps obtained by composing f,h with the top maps e1,e2
are linearly independent. Also Ext_B^1(L,B)=0 and
Ext_B^1(L,L)=k^9 is entirely in internal degree zero.

For F=f+h, its map F_W:W->B_2 is surjective. In particular

    F(w4)=-p0/2, F(w6)=-q0, F(w2)=r0-p0/2

already span B_2. The map

    B_1->W,  a |-> a*g                                (4)

is injective. Indeed, for a=A*v+B*x+C*y+D*z, the coefficients of
a*g on w1,w2,w3,w5 are respectively B,D,mu*A,mu*C. Since mu is
nonzero, their vanishing forces a=0.

Multiplication by b is a surjection

    m_b:B_1->B_2.                                    (5)

For example the columns x,y,z have determinant
(mu^2-mu+2)/2 in the indicated socle basis. This scalar is nonzero:
if mu^2-mu+2=0, reduction of the defining quartic gives -3mu+2=0,
which is incompatible with that quadratic. Hence ker m_b has
dimension one.

## 3. Keeping FG=b is the same coefficient-lifting condition as the quartic

Every coefficient Ext class is represented by a graded first-order
deformation L_s of L, still having top of rank two and radical of rank
six over D=k[s]/s^2. The four coefficient arrows may vary arbitrarily;
they still annihilate the radical, so the B relations are preserved.
Adding the unchanged free summand represents every class in
Ext_B^1(N,N)=Ext_B^1(L,L).

The map F admits a homogeneous lift F_s:L_s->B_D because its ordinary
map-lifting obstruction lies in Ext_B^1(L,B)=0. A top lift g_s of g
gives G_s:B_D->L_s. Their composition has the form

    F_s G_s=b+s*delta b,  delta b in B_1.

Different homogeneous choices change delta b by precisely

    V_b=span_k(b, x+mu*z, y+z) subset B_1.             (6)

To see this, vary the two coordinates of F in f,h and the two
coordinates of g in e1,e2. There are three effective parameters:
an overall product scale, the h/f ratio, and the e2/e1 ratio. Their
derivatives in FG are exactly the three vectors in (6); the remaining
direction rescales F and G inversely. The vectors in (6) are independent.

Consequently the class of delta b in B_1/V_b is the complete obstruction
to choosing F_s,G_s with

    F_s G_s=b.                                       (7)

It is a linear map on coefficient Ext: one may choose map lifts
linearly, and a split coefficient deformation transports F,G and hence
has zero class. The target is one-dimensional. It is nonzero, since
along L_a at a=2+s the lift h_a=(x,(2/a)z) changes b by
-s*mu*z/2, while the functional

    (mu,-mu,-1,1) on the basis (v,x,y,z)

annihilates V_b and has nonzero value on this change. Thus the kernel
of this fixed-b obstruction has dimension eight.

For the original quartic action, an arbitrary first-order action
correction has the free-block condition

    m_b(delta b)=0 modulo m_b(V_b).                    (8)

This is the full-choice reduction in the original construction:
diagonal action corrections have no free diagonal contribution to
the derivative of T^4, and higher off-diagonal corrections are killed
by multiplication by b. It is not a restriction to a selected lift.

At the ramification point, the recorded Jacobian has rank two, so
dim m_b(V_b)=2. By (5),(6),

    dim(V_b intersect ker m_b)=1=dim ker m_b.

Hence ker m_b is contained in V_b. Therefore (8) holds exactly when
delta b belongs to V_b. A choice satisfying (7) gives an actual
quartic lift, since T_s^4=b^2. This proves that the eight-dimensional
restriction image for R1 is exactly the fixed-b kernel.

This description allows every one of the nine coefficient Ext classes;
it is not limited to varying the single L_a parameter.

## 4. The full centralizer of T

Give the free B generator degree -1/2, the L generators degree zero,
and B_1 degree one. Then T is homogeneous of degree 1/2. Put

    C=End_(R1)(N)={S in End_B(N): ST=TS}.

For S=[[a,F'],[G',H]], the commutation equations are

    F G'=F' G,
    a F=F H,
    H G=G a,
    G F'=G' F.                                       (9)

They determine the entire centralizer, including nonhomogeneous S.

Its degree-zero piece is k*id. In degree 1/2, independence of the four
projective-factor maps turns the last equation in (9) into equality
of simple tensors; it forces (F',G') to be a common scalar multiple
of (F,G). Thus this piece is k*T.

In degree one, subtract the scalar action of a in B_1 from the
diagonal operator. The remaining operator is zero on B and is a
top-to-radical map J on L satisfying

    Jg=0, F_W J=0.

These maps form

    K=Hom_k(T_L/kg,ker F_W),  dim K=3.                 (10)

The degree-one piece of C is consequently B_1 plus K, of dimension
seven. Its degree-two piece is exactly the scalar B_2, of dimension
three.

In degree 3/2, write F'=phi:T_L->B_2 and G'(1)=u in W. The remaining
condition is

    F_W u=phi(g).

It defines the nine-dimensional space

    U={(phi,u):F_Wu=phi(g)}.                           (11)

There are no other degrees. Therefore

    H_C=1+t^(1/2)+7t+9t^(3/2)+3t^2,
    dim C=21.                                        (12)

The multiplication is particularly restrictive. Every K operator
annihilates the radical of C: products with T vanish by (10), products
with B_1 and K vanish because top-to-radical maps kill the radical,
and products with U vanish by their supports. Products of two U
operators are zero. Products of two degree-one diagonal operators
are just the corresponding products in B_2. These facts show that
C is commutative, not merely that a chosen subalgebra is commutative.

## 5. Its algebra structure depends only on b

Define

    kappa=T^2-b*id_N=diag(0,GF-b|_L).

This is a nonzero element of K. It belongs to K because FG=b.
It is nonzero because otherwise b would act on L through a free
module, contradicting the [recorded injection](2026-10-27-145619-free-and-nonreflexive-coefficient-summands.md)
B/m_B^2 -> stable End_B(L), since b is a nonzero linear element.

The product T on U is the surjection

    j:U->B_2,  j(phi,u)=F_Wu=phi(g).

Multiplication B_1*T gives an injection

    i:B_1->U,  i(a)=(aF,ag),

using (4). Its composite with j is precisely m_b. Since m_b is onto,
choose complements

    K=k*kappa direct_sum K',       dim K'=2,
    U=i(B_1) direct_sum U',        U' subset ker j, dim U'=5.

Both K' and U' annihilate the maximal ideal of C. The subalgebra
H_b generated by B and T has dimension fourteen, with vector-space
pieces

    B, k*T, B_1*T, k*kappa.

Its complete presentation is

    H_b=B[t]/(m_B^2*t, m_B*(t^2-b), t*(t^2-b)).        (13)

Indeed these relations span it by the fourteen listed elements,
which are independent in C. In particular t^3=bt and t^4=b^2.
It follows that

    C is isomorphic to H_b plus a seven-dimensional square-zero
    ideal annihilated by the maximal ideal of H_b.      (14)

The unit acts on that extra ideal as the identity. Equivalently it
is the trivial extension of H_b by k^7 through the residue map.
The presentation and multiplication depend only on the fixed B and b.

## 6. Trivializing the centralizer during every fixed-b deformation

Take any coefficient deformation in the eight-dimensional kernel of
Section 3 and choose F_s,G_s satisfying (7). Let C_s be the centralizer
of T_s on B_D plus L_s.

All arguments in Sections 4–5 work over D=k[s]/s^2. The relevant
linear maps have full-rank minors at s=0: F_s on the radical remains
surjective, B_1,D*g_s remains injective, and the four projective-factor
maps remain independent. End_(B_D)(L_s) is D*id plus the free module
of top-to-radical maps. To see the degree-zero assertion directly,
reduce a degree-zero endomorphism modulo s; it is scalar. Subtract its
scalar lift. The remaining s-times matrix must again commute with the
original coefficient arrows, hence is scalar. Thus no extra degree-zero
endomorphism or torsion is introduced.

Consequently C_s has the same free homogeneous pieces as (12). Its
spaces K_s,U_s and maps i_s,j_s have the same split ranks, with
j_s i_s=m_b fixed. The element kappa_s=T_s^2-b is a primitive vector
in K_s. Choose the complements K'_s and U'_s to lift the choices at
s=0; this is possible for free modules over D, and U'_s can be chosen
inside ker j_s. Their multiplication is still the annihilated
square-zero multiplication in (14).

This gives an algebra isomorphism

    C tensor_k D -> C_s                                (15)

which reduces to the identity, fixes the scalar B_D, and sends T to
T_s. It is therefore compatible with the full R1-action. The choices
in (15) are allowed to depend on the coefficient tangent; no universal
choice over a whole parameter space is needed.

## 7. Transporting all additional commuting operators

For the S-action in Section 1, every rho(s) commutes with T, so
rho:S->End_B(N) takes values in C. Compose rho tensor D with (15).
This is an actual algebra homomorphism

    S tensor_k D -> C_s subset End_(B_D)(B_D plus L_s).

It preserves every relation of S and reduces to the original action.
Thus every one of the eight fixed-b coefficient classes lifts through
every additional commuting action. Conversely an S self-extension
restricts to an R1 self-extension, so its coefficient class belongs
to the same eight-dimensional image. This proves (2) and (3).

The construction is not an ansatz restricting the correction operators
to polynomials in T. It uses the entire twenty-one-dimensional
centralizer and its seven extra socle directions. Operators originally
having arbitrary sums of different weights are transported as well.

## Scope and provenance

The quartic example, full first-order correction calculation, original
rank-one obstruction, and exact finite native certificate are in the
canonical note named in Section 1. Those inputs are used at their
recorded status, without a new audit or replay. The new contribution
here is the fixed-b characterization, full centralizer algebra and its
deformation trivialization, which show that the original obstruction
cannot be compounded by further commuting equations on this module.

The result requires the specified quartic component to remain an actual
R1-action: the relation t^4=b^2 is retained in S through the given map
R1->S. If one keeps only a matrix resembling T but does not retain that
ring relation, the asserted equality of restriction images is not the
statement proved here. No claim is made for B^2 plus L, larger p,q,
or a changed coefficient module. Those branches are not examined in
this bounded task.

## Canonical implications

The quartic obstruction cannot be strengthened by adjoining arbitrary
commuting actions while retaining this R1-component on B⊕L. The result
includes all such operators and relations, rather than only polynomial
operators. A construction intended to obstruct more coefficient directions
must change that component or the coefficient module. The conclusion does
not constrain unrelated actions or larger mixed multiplicities.
