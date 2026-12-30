# Quadratic products and the nonflat coefficient interface

Date: 2026-10-27 15:29:39 JST
Agent: /root/canonical_engineering; recorded by /root,
with the coefficient-quotient observation jointly obtained with
`/root/dg_realization`. Status: `proved/agent` with the explicit finite
native certificate below; not independently audited or owner-checked.
No new ARC witness or rigid mixed module is claimed.

## The genuinely changed ring and its nine classes

Let D=Q[eps]/(eps^2), and use the previously certified flat algebra

    R_A=Q[u,v,w,z,t,eps]/(
      u^2,v^2,wz,2uw+vw,uz+vz,
      w^2+2ut-vt-eps*w, z^2+ut-vt,wt,zt,t^2,eps^2).

It is D-free of rank twelve, with Hilbert function `(1,6,10,6,1)`.
Set U=coker D(1), where D(c)=[[u,c*w],[z,v]]. The unchanged complete
resolution has differentials D(2^(i-1)). U is D-free of rank twelve
with Hilbert function `(2,10,10,2)`. The source and flatness proofs
are in [the negative ring deformation note](2026-10-27-144759-negative-ring-deformations-and-unchanged-ext-tails.md).

Consider the nine internal-degree-zero self-extension classes whose
fiber representatives are C1,...,C9 from
[the middle comparison note](2026-10-27-144759-middle-extension-comparison-maps.md). Their lifted representatives
F1->U are the following matrices followed by the free cover R_A^2->U:

    C1=[[v,0],[0,0]],
    C2=[[w-2eps,-2t],[0,-2eps]],
    C3=[[t,0],[0,0]],
    C4=[[0,-u],[t,0]],
    C5=[[0,u+v],[0,0]],
    C6=[[0,w],[0,0]],
    C7=[[0,0],[0,u]],
    C8=[[eps,t],[0,w+eps]],
    C9=[[0,0],[0,t]].                                       (1)

Only C2 and C8 needed eps corrections. Native QPA checks that these
are cycles and form a basis of Ext^1_(R_A)(U,U)_0, of dimension nine.
It solves D(1)*L1=L0*D(2) for each comparison matrix L1 and computes
the 81 Yoneda products as the cochains L0_i*L1_j, modulo native
degree-two boundaries. The product order is C_i after C_j.

There is also an explicit all-degree comparison: take the earlier
formulas at a=b=1 and alpha=2; subtract 2eps*I from every comparison
matrix of C2 and add eps*I to every comparison matrix of C8. The
other seven sequences are unchanged. Direct multiplication proves
the comparison equations in all degrees. For example the extra
eps*w in w^2 adds 2^n*eps*w to the C2 equation, precisely cancelled
by the constant -2eps*I correction.

## Complete product table in a small form

A concrete basis E1,...,E8 of Ext^2_(R_A)(U,U)_0 is represented by

    E1=eps*[[v,0],[0,0]],
    E2=eps*[[w,-4t],[0,0]],
    E3=eps*[[t,0],[0,0]],
    E4=eps*[[0,-u],[t,0]],
    E5=eps*[[0,u+v],[0,0]],
    E6=eps*[[0,0],[0,u]],
    E7=eps*[[0,t],[0,w]],
    E8=eps*[[0,0],[0,t]].                                  (2)

These are eps times the eight standard high-tail fiber cochains.
In particular eps annihilates the entire target space.

Put

    Z=C2+2C8, P=C8,
    Q0=(E2+4E7)/7,
    V=(-2E2+13E7)/7.

All products are symmetric in their two inputs. The complete nonzero
table in the source basis C1,C3,C4,C5,C6,C7,C9,Z,P is

    P^2=V, Z*P=3Q0,
    P*C1=E1, P*C3=E3, P*C4=E4,
    P*C5=E5, P*C7=E6, P*C9=E8,
    C1*C3=Q0, C4^2=-Q0, C4*C5=Q0, C7*C9=Q0.                (3)

Every product not forced by symmetry or listed in (3) is zero.
Thus Z^2=0 and C6 annihilates all nine degree-one classes. The target
vectors Q0,V,E1,E3,E4,E5,E6,E8 are independent. Consequently the
81 products span all eight dimensions of Ext^2_0. In the original
C1,...,C9 basis, exactly35 ordered products are nonzero. The certificate
records the full 9-by-9-by-8 table and the explicit target matrices (2).

For noncommuting coefficient parameters T1,...,T9, let

    Zpar=T2, Ppar=T8-2T2, {A,B}=AB+BA.

The eight formal primary product equations are

    Ppar^2=0,
    {Ppar,Tj}=0 for j=1,3,4,5,7,9,
    3{Zpar,Ppar}+{T1,T3}-T4^2+{T4,T5}+{T7,T9}=0.            (4)

This is a concrete new quadratic constraint absent from the fiber,
where all products of these nine classes vanish.

For the intended coefficient algebra B8, base change eps to its exact
self-zero-divisor v_B. Then (2) makes the product-level constraints
v_B times (4). This is only a primary screen: coefficient End modules
need not be D-flat, so ordinary cohomology base change does not by itself
give a sufficient construction criterion. No actual mixed module is
inferred merely from solving (4).

## The unique torsion class and an explicit nullhomotopy

Native QPA also computes multiplication by eps from Ext^1_0 to Ext^1_1.
The latter has dimension eight. This multiplication has rank eight,
and its kernel is exactly Q*C6. Therefore, as D-modules,

    Ext^1_(R_A)(U,U)=D^8 direct_sum k*C6,
    eps*C6=0.                                             (5)

The chain realizing this torsion is explicit. Put

    h_n=[[w,-2^n*t],[0,0]], n>=0.

Then in the actual changed ring,

    h_n D(2^n)-D(2^n)h_(n+1)
      =eps*[[0,2^n*w],[0,0]].                             (6)

The right side is the signed endomorphism-complex representative of
eps*C6: the ordinary comparison for C6 is
`L_n=[[0,(-2)^n*w],[0,0]]`. Equivalently, with the standard differential
on End(P), use H_n=-h_n and the signed cocycle
`C6_n=(-1)^n L_n`; then dH=eps*C6. The native Hom convention has
positive precomposition, so its saved degree-zero matrix is h_0 and
it verifies d(h_0)=eps*C6 directly.

This also specifies multiplication with the torsion homotopy without
inventing a D-linear splitting of cohomology. If C_i,n=(-1)^n L_i,n
is any of the signed all-degree comparison sequences, then H*C_i and
C_i*H are the actual sequences

    H_n*C_i,n and C_i,n*H_(n+1),

and satisfy

    d(H*C_i)=eps*C6*C_i,
    d(C_i*H)=-eps*C_i*C6.                                 (7)

The class products on the right vanish in cohomology by (3), but
the chain equations (6)--(7) retain information needed with coefficients
annihilated by v_B.

## What ordinary Ext base change would miss

Let C=Hom_(R_A)(P,U), using the complete resolution truncated to a
nonnegative free resolution. Its terms are D-free. Its minimal D-complex
has ranks17,9,8,8,..., obtained from the fiber End/Ext profile. The
[earlier all-degree rank certificate](../../../results/commutative-auslander-reiten/js-coupled-module-tangent.md) shows that its only nonzero
differential is one eps entry from degree zero to degree one. Thus,
up to D-linear chain homotopy, C is the direct sum of

- D^16 in degree zero, with zero differential;
- D^8 in every positive degree, with zero differential;
- the two-term complex `[D --eps--> D]` in degrees zero and one.

In particular H^0(C)=D^16 direct_sum k and (5) holds, while H^n(C)=D^8
for every n>=2. A D-linear cohomology splitting does not exist: the
last two-term block cannot be replaced by its two k cohomology groups.

This is an exact interface for the nonfree coefficient problem. Let
B=B8, let R=R_A tensor_D B via eps->v_B, and let N be any finite
B-module. Put M=U tensor_D N. Then a tensor-product free resolution
gives

    RHom_R(M,M) is represented by
    C tensor_D RHom_B(N,N).                               (8)

Indeed tensor the R_A-free resolution P with a B-free resolution Q of N.
Its total complex is R-free. The D-freeness of U makes it a resolution
of U tensor_D N. Termwise Hom separates into the two complexes in (8),
since every free module in P and Q has finite rank.

Consequently the missing nonflat contribution is the explicit complex

    [D --eps--> D] tensor_D RHom_B(N,N),                   (9)

or the cone of multiplication by v_B on the coefficient derived
endomorphism complex, with its degrees placed as above. For
N=B^p direct_sum L^q, v_B acts by zero on every positive coefficient
self-Ext group: those groups are matrices over Ext_B^n(L,L), whose
cochains are radical-valued and hence killed by v_B. This produces
nonzero contributions from (9) in arbitrarily high degrees for the
untwisted module. Mixed perturbations must treat (9) at chain level.

For example the parameter self-extension eta of L has representative
(w4,0) and is strictly killed by v_B. Therefore H tensor eta is a
genuine degree-one cycle in (8), although H alone is not closed.
Likewise H tensor K is a degree-zero cycle for an endomorphism K
strictly annihilated by v_B. These classes are invisible to replacing
coefficient endomorphisms by their quotient modulo ann(v_B).

The quadratic quotient-transport observation, jointly obtained with
`/root/dg_realization`, is compatible with this gap: End_B(B plus L_a)
modulo ann(v_B) is constant as a varies, after scaling f and e2. It
allows transport of the v_B-weighted equations (4), but it supplies
neither the chain data in (9) nor a lift of a complete ring action.
The next genuine construction must control those additional terms.

## Native finite evidence

`c_products.py` is standalone and reads no source paper or other
experiment. With qpa-rust 0.2.1 over Q it constructs R_A and U, checks
the nine lifted cochains, solves their first comparison maps natively,
forms the native quotient of cycles by boundaries, computes all81
products, and verifies the eps-action rank and the explicit torsion
boundary. The finite scope is exactly alpha=2 and module parameter1.
The all-degree comparison and homotopy formulas are proved by the
displayed identities separately.

The [native manifest](../../../results/commutative-auslander-reiten/js-nonsplit-c-products.md) gives the certificate, replay, negative control, exact commands and finite scope. No larger mixed ARC module was constructed or tested.

## Weighted coefficient equations forget the L parameter

Use the recorded eight-dimensional coefficient algebra B_alpha, and set

    N_a=B^p direct_sum L_a^q,
    E_a=End_B(N_a), I_a={f in E_a:v_B*f=0}.

Work in the formal neighborhood of a=alpha, or on the open set where
a, a-1, and a-alpha^(-1) are invertible. Then

    E_a/I_a is isomorphic to E_alpha/I_alpha
    as a B-algebra.                                    (T1)

Here is an explicit construction. First take p=q=1 and keep the free
and L idempotents. The four corners of E_a/I_a are

    free-free: B/(v_B),       L-L: k,
    L-to-free: span(f,h_a),   free-to-L: span(e1,e2),

where

    f=(v_B,y), h_a=(x,(alpha/a)z).

Indeed ann_B(v_B)=v_B B. Multiplication by v_B kills the radical of
End_B(L_a), all radical-valued maps B to L_a, and all degree-two maps
L_a to B; it is nonzero and independent on the listed cross bases.

Products going from L to the free corner and back to L vanish in this
quotient, because they are radical endomorphisms of L_a. Products in
the other direction are the evaluations

                   e1        e2
             f      0         y
             h_a    x     (alpha/a)z                    (T2)

in B/(v_B). Its radical span(x,y,z) annihilates both cross corners and
has square zero. These descriptions specify all products.

Fix the free corner and the L scalar corner. Sending the source cross
bases at a=alpha to

    f -> (alpha/a)f, h_alpha -> h_a,
    e1 -> e1,        e2 -> (a/alpha)e2                   (T3)

makes every entry in (T2) constant. It therefore defines (T1). Matrix
amplification in the two multiplicity spaces proves the result for
all p,q. This is an isomorphism of B-algebras: the diagonal scalar B
actions are fixed, including the images of x,y,z in the free corner.

For any finite collection of noncommutative polynomials Q_h with central
B coefficients, the condition v_B Q_h(T)=0 is equivalent to Q_h(T)=0 in
E_a/I_a. Therefore every solution at a=alpha of a system of the form v_B Q_h(T)=0 transports through the L_a parameter. One may lift the transported
parameters to actual endomorphisms of N_a: the displayed bases give
locally free families of the four corners and their kernels, so lifts
can be chosen to agree with the original operators at a=alpha.

Consequently even the full-rank product table cannot, by these weighted
quadratic constraints alone, obstruct the coefficient parameter. This
statement is exact for the coefficient equations. It does not construct
a full family of actions satisfying every higher cochain equation.

The unweighted evaluation f(e1)=v_B is discarded in the quotient. Under (T3) it becomes (alpha/a)v_B. Thus the transport changes a genuine product in the annihilator ideal and does not provide a lift of every cochain equation. This quotient argument was obtained jointly by /root/canonical_engineering and /root/dg_realization.

## Explicit cohomology of the nonflat contribution

The following consequences of (9) are due to /root/dg_realization. Write E_N=Hom_B(P_N,N). The complex [E_N --v_B--> E_N], with the first copy in relative degree zero, has natural exact sequences

    0 -> coker(v_B:Ext_B^(n-1)(N,N) -> itself)
      -> H^n([E_N --v_B--> E_N])
      -> ker(v_B:Ext_B^n(N,N) -> itself) -> 0.

For N=B^p direct_sum L^q, all positive coefficient Ext is annihilated by m_B. Its dimensions are 9q^2 in degree one and 8q^2 thereafter. Thus this contribution has dimension 17q^2 in degree two and 16q^2 in every degree at least three. In degree zero it is ann_(v_B) End_B(N); in degree one it contains End_B(N)/v_B End_B(N) with quotient Ext_B^1(N,N). These are exact contributions for the induced module before any new coupled action, not invariants asserted to survive all deformations.

## Canonical implications

The nonsplit ring introduces genuine quadratic products, but every v_B-weighted polynomial screen on the coefficient End algebra transports through L_a. Solving more of those same equations cannot by itself remove that parameter. The next specified data are the signed chain interactions of H tensor eta with the corrected C classes and cross maps, where dH=eps*C6 and v_B eta=0. Such interactions use the discarded annihilator products and must be checked before claiming a full coupled action. The induced module remains far from self-orthogonal.
