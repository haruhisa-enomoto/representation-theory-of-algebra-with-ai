# Nonexceptional brick mirrors and the ordinary25 example

Date: 2026-10-10T03:53:51+09:00
Agent: /root/cotilting_construction
Constructing agent: /root/cotilting_construction
Status: proved/agent, not independently audited or owner-checked.
The general construction and exact dual seeds are taken as input from
`threads/gorenstein-symmetry-counterexample/notes/2026-10-09-215456-arbitrary-inflated-mirrors-and-dual-orbit-seeds.md`.
The argument here is a new construction discriminator, not an audit of
that input. The theorem below uses no numerical or bounded-resolution
extrapolation.

## 1. A conservative return from a nonexceptional brick

Let C be a finite-dimensional algebra of finite global dimension over k,
and let M be a finite right C-module with End_C(M)=k. Assume M is not
selforthogonal, and put H=DM. In Db(C-mod), define the actual evaluation
twist

    T_H(Y)=cone(H tensor_k RHom_C(H,Y) -> Y).

Let r be the total dimension of RHom_C(H,H); thus r>1. Then both T_H
and its right adjoint are conservative.

Indeed, if T_H(Y)=0 and V=RHom_C(H,Y), evaluation identifies Y with
H tensor V. Applying RHom_C(H,-) gives

    V = RHom_C(H,H) tensor_k V.

All complexes are bounded and finite-dimensional. Over a field, total
cohomology dimensions multiply under tensor product. Since r>1, the
displayed equality forces V=0 and hence Y=0.

The right adjoint is

    T_H^R(Y)=cone(Y -> S_C H tensor_k RHom_C(H,Y))[-1].

If this vanishes, the same argument gives
V=RHom_C(H,S_C H) tensor V. Serre duality identifies this coefficient
with D RHom_C(H,H), which has the same total dimension r>1. Thus Y=0
again. This explicitly uses the correct right adjoint; it does not
identify T_H^R with an unshifted mutation at H.

## 2. Both actual mirror seeds, not only the intrinsic return

Inflate M to the symmetric trivial extension S=T(C), and form

    R=End_S(S direct_sum M).

The cited ordinary mirror construction writes R=B semidirect X with

    B=[[C,0],[M,k]],  X=[[DC,DM],[0,0]],  X^2=0.

Let a:Db(B)->Db(C) be top restriction, J its fully faithful right
adjoint, and f the bottom idempotent. Write S_B,S_C for the Serre
functors. The complete regular-side tests are the orbits of

    Q=cone(DM tensor_k M -> DC) tensor_C^L -,
    W=a S_B^2(Bf),
    Z=J^R S_B^-1(Bf).

More precisely, id(R_R) is finite iff Q^n W=0 for some n, and
id(_R R) is finite iff (Q^R)^n Z=0 for some n. The tensor-Hom and Serre
identifications carry the actual evaluation defining Q to that defining
T_H S_C. Hence Q=T_H S_C and Q^R=S_C^-1 T_H^R are conservative by
section1. The two tests therefore reduce to W=0 and Z=0, respectively.

Those conditions are equivalent. The exact adjunctions give

    ker(a)=thick(Bf),    ker(J^R)=S_B thick(Bf).

Consequently

    W=0 iff S_B^2(Bf) belongs to thick(Bf),
    Z=0 iff S_B^-2(Bf) belongs to thick(Bf).

Bf is exceptional because its endomorphism algebra is k. Every
indecomposable object in its thick subcategory is a shift of Bf. Serre
equivalences preserve indecomposability. Thus the first membership is
equivalent to S_B^2(Bf)=Bf[t] for an integer t, which is equivalent to
S_B^-2(Bf)=Bf[-t], exactly the second membership.

We have proved: every inflated mirror of a nonselforthogonal brick
End_C(M)=k over a finite-global-dimension base satisfies Gorenstein
symmetry. The proof retains both complete ordinary-realization seeds.
It does not address non-brick modules or replace their end algebra by k.

## 3. When total self-Ext dimension exceeds two, both sides are infinite

The actual right seed sits in the triangle

    S_C H -> W -> H tensor_k U -> S_C H[1],
    U=cone(M tensor_C^L DM -> k).

The degree-zero map is the dual of End_C(M)=k and is an isomorphism.
Thus U has total cohomology dimension r-1. If W=0, the triangle gives

    S_C H = H tensor_k U[-1].

The left-hand side is indecomposable. If r>2, the right-hand side splits
over k into at least two nonzero shifts of H. This is impossible.
Therefore W and Z are both nonzero, and both regular injective
dimensions of R are infinite.

The remaining nonexceptional brick case r=2 still satisfies GSC by
section2; its finite-versus-infinite decision retains the actual seed
map. No unsupported spherical-object identification is needed here.

## 4. A concrete ordinary25-dimensional instance on A10

Use QPA traversal order for the two-vertex quiver

    a1,a2:U->V,  b1,b2:V->U,
    b_j a_i=0 for all i,j.

This is the A10 of canonical claim51, whose note instead writes
composition in functional order. Let M be the right module with one
copy of k at each vertex and arrow matrices

    a1=1,   a2=b1=b2=0.

Its end ring is k. Write P_U,P_V for the right projectives, of dimension
vectors (5,2),(2,1). The projective cover P_U->M has kernel

    a2 P_V direct_sum k(a1 b1) direct_sum k(a1 b2)
       =P_V direct_sum S_U^2.

Since rad(P_U)=P_V^2, this gives the minimal projective resolution

    0 -> P_V^4 -> P_V direct_sum P_U^2 -> P_U -> M -> 0.

The middle map has components a2,a1b1,a1b2; the first map is the
standard pair (a1,a2) into each P_U summand. Applying Hom(-,M) gives
dimensions1,3,4, with first differential zero and second differential
of rank2. Hence

    Ext^0(M,M)=k,   Ext^1(M,M)=k,   Ext^2(M,M)=k^2.

This derivation works over every field. Here r=4 and
U=k[2] direct_sum k[3]^2, so the criterion in section3 applies.

The ordinary mirror R25=End_(T(A10))(T(A10) direct_sum M) has
dimension 2*10+2*2+1=25 and three simples. Its two regular injective
dimensions are both infinite over every field.


## Canonical implications

Every nonselforthogonal brick inflated mirror over a finite-global-dimension base satisfies GSC. Total self-Ext dimension greater than two forces both regular dimensions infinite, including the explicit25-dimensional mirror over every field. Non-brick modules remain outside this theorem.
