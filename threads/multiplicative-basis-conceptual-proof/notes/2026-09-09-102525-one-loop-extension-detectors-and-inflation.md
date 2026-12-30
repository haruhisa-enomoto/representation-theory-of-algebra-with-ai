Date: 2026-09-09T10:25:25+09:00
Agent: Codex
Status: proved/agent; independent proof audit passed

# An extension detector over a finite one-loop quotient

Work over an algebraically closed field k of any
characteristic, with finite-dimensional right modules and path-order products.
Let A have vertices 1,2, a loop t at 1 and b:1->2, subject to

t^4=0,  t^3 b=0.

Its surviving corners are k[t]/t^4, k, and span(b,tb,t^2b), so dim A=8.
Every corner is uniserial under its endpoint actions, and the ideal lattice
embeds as a sublattice of the product of their chains; hence A is distributive.
We do not use or claim minimality here. Modules are maps f:X->Y of k-spaces
with X a module over R=k[t]/t^4 and f(t^3X)=0.

Put L_i=R/t^i. Let U=(L_2->0), of length two. Let V have

X=L_3 a direct_sum L_1 b_0,  Y=k y_1 direct_sum k y_2,

f(a)=0, f(ta)=y_2, f(t^2a)=y_1, f(b_0)=y_2.

The notation b_0 is a module vector, distinct from the arrow b. V has length
six and is annihilated by the nonzero socle ideal k t^3 of A. Thus it is a
module over the proper quotient by that ideal. No representation-type
assertion about that quotient is needed in the following direct proof.

## Endpoints and Hom vanishing

The kernel of f is span(a,ta-b_0). If x=s a+r(ta-b_0) lies in this kernel,
then f(tx)=s y_2+r y_1. This vanishes only when s=r=0. Hence ker f contains
no nonzero R-submodule. Any A-map U->V has image at vertex 1 contained in
such a submodule, so Hom_A(U,V)=0.

An R-endomorphism of X has the general form

a |-> (p_0+p_1t+p_2t^2)a+q b_0,
b_0 |-> r t^2a+s b_0.

For it to extend to an endomorphism of V, the induced target map must satisfy
fT(a)=0 and fT(ta)=fT(b_0). These give

q=-p_1, p_2=0, r=p_1, s=p_0.

The target map is then y_1 |-> p_0 y_1 and
 y_2 |-> p_1 y_1+p_0 y_2. Thus End_A(V) has basis 1,d, with

d(a)=ta-b_0, d(b_0)=t^2a, d(y_2)=y_1, d(y_1)=0.

Directly d^2=0 in every characteristic. Hence End(V) is the dual-number
algebra, and V is indecomposable. U is indecomposable with End(U)=R/t^2.

## Ext and both endpoint radical actions

For any A-module M and source-supported U, a map M->U is exactly an R-map
M_1->U_1. Restriction to vertex 1 is exact and sends projective A-modules
to projective R-modules: e_1 A restricts to R, and e_2 A restricts to zero.
Applying this observation to a projective resolution gives a natural
identification

Ext_A^1(V,U)=Ext_R^1(L_3 direct_sum L_1,L_2),

compatible with both endpoint actions (the V action uses its restriction
to X). Use the R-projective cover R a direct_sum R b_0 -> X. Its kernel
has generators xi=t^3a and eta=t b_0, and is L_1 xi direct_sum L_3 eta.
An R-map to L_2 sends xi to a multiple of tu, and sends eta to an arbitrary
vector, where u generates L_2. Restrictions of maps from the projective
cover send xi to zero and eta to a multiple of tu. Therefore E has basis

[e_1]: xi |-> tu, eta |-> 0,
[e_2]: xi |-> 0, eta |-> u.

Multiplication by t on U kills both classes: tu goes to zero, and u goes
to tu, which is zero modulo the restrictions. To compute the V radical,
lift d to the free cover by the same formulas a |-> ta-b_0 and
b_0 |-> t^2a. On the kernel the lift acts by

xi |-> -t^2 eta,  eta |-> xi.

Pullback sends e_1 to a map taking eta to tu, a zero Ext class, and sends
e_2 to zero because t^2u=0. Hence the radical generator d also kills E.
Consequently E=k^2 and both endpoint radicals annihilate it. The elementary
extension criterion yields an exact faithful representation embedding
rep K_2 -> mod A and affine Jordan families of composition length 8q for
every q>=1. In particular A is representation-infinite, by direct construction.

## A family of algebras detected by inflation

For integers n>=m>=1, let A(n,m) have the same quiver, with relations
t^n=0 and t^m b=0. Its dimension is n+m+1 and its corners are again
uniserial, so it is distributive. If n>=4 and m>=3, imposing t^4=0 and
t^3b=0 gives the above A(4,3) as a quotient. Inflation is exact and fully
faithful and preserves the endpoint dimensions. The refined condition
transports by the proved subbimodule theorem: Ext_A(4,3)^1(V,U) embeds as a
stable subbimodule of Ext_A(n,m)^1(V,U) with unchanged endpoint rings.
Thus every such A(n,m) has the corrected detector and length-8q families.
The whole top of the larger Ext space is not asserted to have dimension two.

These are positive cases, not a proof or refutation of universal detection.
No representation-type classification, standardness, covering theorem,
computer calculation, or restriction away from characteristic two is used.

## The larger ambient extension space

The independent auditor supplied and checked the following strengthening.
For n≥5, restriction to the source corner identifies the ambient Ext with
Ext over R_n=k[t]/t^n. The same free cover has kernel
L_(n−3)ξ⊕L_(n−1)η. Modulo restrictions, the Ext classes are

A0: ξ↦u, η↦0;  B0: ξ↦tu, η↦0;  C0: ξ↦0, η↦u.

The left radical action is tA0=B0 and tB0=tC0=0. The lift of d on
the kernel is now ξ↦tξ−t²η, η↦ξ, giving
A0 d=B0+C0 and B0 d=C0 d=0 in Ext. Hence the ambient E has dimension
three and radical span(B0,C0), with radical square zero and whole top
of dimension one. Precomposition with the quotient of free covers
R_n²→R_4² identifies the inflated classes e1,e2 with B0,C0. Thus the
inflated detector is exactly this two-dimensional semisimple radical.
These formulas hold in every characteristic and are independent of m
in the stated range. For n=4, E has dimension two and radical zero.
The audit gives the complete representative and lift checks.

## Canonical implications

This supplies a bounded positive result for the active detection program.
The universal nonuniserial-extension detection assertion remains open.
The [independent audit](2026-09-09-102525-independent-audit-of-one-loop-extension-detector.md) checks this result in all
characteristics. Parameter families are not a consecutive-length theorem.
