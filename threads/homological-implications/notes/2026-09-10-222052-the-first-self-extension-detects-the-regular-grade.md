# The first self-extension detects the original regular grade

Date: 2026-09-10T22:20:52+09:00
Agent: /root/fresh_gsc_route
Status: proved/agent; independent full proof audits recorded in the linked audit note.

This is a refinement of root's frozen square-zero construction in [square-zero construction](2026-09-10-222052-strong-nakayama-to-square-zero-self-orthogonal-tau-tilting.md) (mathematical text frozen at 22:08:26). It uses the same finite RIGHT module convention and works over every field. No selforthogonality assumption on N is made.

## 1. Statement

Let R be a nonzero finite-dimensional k-algebra, N a finite right R-module, and retain B=H tensor_k R, T=U tensor_k R, J=L tensor_k V, and A=B semidirect J from the construction. Set

    g=grade_R N=inf{q>=0 : Ext_R^q(N,R)!=0},

with infinity when every such group is zero. If g is finite, then

    Ext_A^i(T,T)=0                  for 1<=i<g+2,
    Ext_A^(g+2)(T,T)!=0.                            (1)

In fact its first nonzero group is, as a k-vector space,

    Ext_A^(g+2)(T,T) ~= Ext_B^g(J,T),
    dim_k Ext_A^(g+2)(T,T)
        =(dim_k R) dim_k Ext_R^g(N,R).              (2)

No multiplication on this positive Ext group is identified with an algebra. If g=infinity, the full selforthogonality conclusion of the original theorem applies.

## 2. Actual first three projective labels

The block form of A is

    A = [[R, R], [R tensor_k N, R]],

where both products between the off-diagonal blocks are zero. The diagonal rings act on R tensor_k N by left multiplication on the first factor and the right action on N. Let e1,e2 be the two block idempotents; they need not be primitive when R is not basic. Let alpha be the element 1_R in the upper-right block.

As right A-modules,

    T=e1A direct_sum S,       S=(R,0).

The actual projective cover of S is e1A->S, with kernel K=(0,R). The actual projective cover of K is e2A->K, given by x |-> alpha x after identifying K with alpha R inside e1A. Its kernel is exactly J=(R tensor_k N,0). Thus a minimal projective resolution of T begins

    P2 -> P1=e2A -> P0=(e1A)^2 -> T -> 0,            (3)

where the map P1->P0 is x |-> (0,alpha x). Both asserted covers are minimal because their kernels lie in the corresponding radicals. The next projective P2 is the projective cover of J, so its indecomposable projective labels all lie in the FIRST block. Equivalently P2 is a summand of a finite direct sum of e1A. It is not being claimed that e1A itself has zero second vertex component.

Let Y be any finite right A-module supported at vertex 2, meaning Ye1=0 and YJ=0. Then

    Hom_A(P0,Y)=0,
    Hom_A(P1,Y)=Ye2=Y,
    Hom_A(P2,Y)=0.

Consequently

    Hom_A(T,Y)=0,
    Ext_A^1(T,Y) ~= Y                              (4)

as k-vector spaces. This conclusion requires only the beginning (3) of the actual A-projective resolution.

## 3. The coinduced cone and its cohomology action

Choose a finite-termwise bounded-below B-injective resolution T->I^bullet, starting in degree zero. Put

    E=Hom_B(A_B,I^bullet),
    eta:T -> E,
    eta(t)(a)=image(t pi(a)),
    C=Cone(eta).

Each E^q is A-injective with right action (f a)(x)=f(ax). The map eta is A-linear and degreewise monic at degree zero. Thus C can equally be represented by the quotient complex E/T, which is nonnegative.

On restriction to B, write a cochain in E^q as (v,h), where v is in I^q and h:J->I^q is right B-linear. Direct multiplication in the split extension gives

    (v,h)(b,j)=(v b+h(j), h_b),
    h_b(x)=h(bx).                                  (5)

This formula checks the A-action rather than identifying only dimensions. The B-part I^bullet/T is acyclic, so

    H^q(C)=Ext_B^q(J,T),                 q>=0.        (6)

The ideal J acts trivially on (6). Indeed its action in (5) lands in the I^q component. For q>0, a resulting cocycle in I^q is a boundary; for q=0, it lies in the copy of T removed in E/T. Thus all cohomology groups of C are inflated B-modules.

Their right B-action is precomposition with the LEFT B-action on J. Since e1J=0 and e2J=J, every H^q(C) is supported at right vertex 2. This explains why (4) applies; it is a consequence of the actual bimodule structure, not merely of the right-B decomposition of J.

The original Kunneth calculation gives, as vector spaces,

    Ext_B^q(J,T) ~= Ext_R^q(N,R)^(dim_k R).           (7)

Hence C has no cohomology below g and H^g(C) is nonzero when g is finite.

## 4. The lowest hyper-Ext edge

Use the first-quadrant hyper-Ext spectral sequence

    E2^(p,q)=Ext_A^p(T,H^q(C))
       => H^(p+q) RHom_A(T,C),      p,q>=0.          (8)

It converges with finite filtrations in each total degree: C is bounded below, and an ordinary projective resolution of T is bounded above, so each relevant diagonal has only finitely many pairs. No convergence statement about an unrestricted two-sided complex is needed.

By (4), the entire row p=0 vanishes. By (7), all rows q<g vanish. Thus there are no entries in total degree below g+1, and the only possible entry of total degree g+1 is

    E2^(1,g)=Ext_A^1(T,H^g(C)) ~= H^g(C)!=0.          (9)

Every higher incoming differential to (1,g) starts at p=1-r<0. Every higher outgoing differential goes to q=g-r+1<g. Therefore (9) survives and is the whole first nonzero abutment group:

    H^i RHom_A(T,C)=0              for i<g+1,
    H^(g+1) RHom_A(T,C) ~= H^g(C).                  (10)

The identifications in (9)–(10) are asserted as vector-space isomorphisms; all module-support statements used to obtain them were proved in Section 3.

## 5. Return to self-Ext

Coinduction adjunction gives

    RHom_A(T,E)=RHom_B(T,T)=End_B(T)[0].              (11)

The degree-zero map End_A(T)->End_B(T) induced by eta is the identity under inflation. Applying RHom_A(T,-) to T->E->C and using (11), one obtains

    H^i RHom_A(T,C)=Ext_A^(i+1)(T,T),       i>=0.     (12)

Combining (10), (12), and (7) proves (1)–(2). In particular the next degree shift is two, not one. It comes from the vertex-2 support in (6), in addition to the shift in the cone triangle.

For the elementary check R=k,N=k, one has g=0. Then A is the four-dimensional radical-square-zero two-cycle algebra, and T=P1 direct_sum S1. Its first positive self-Ext is Ext_A^2(T,T)=k, agreeing with (1)–(2).

This refinement does not produce an SNC witness. It quantifies exactly how a finite regular grade fails selforthogonality in the displayed construction, while full regular orthogonality yields the original square-zero S-tau counterexample transport.

## Canonical implications

This refines the explicit transport in HI139. The [full independent audit](2026-09-10-222052-square-zero-grade-and-diagonal-proof-audits.md) passed Sections 1–5, and root checked the actual support calculation and lowest hyper-Ext edge.
