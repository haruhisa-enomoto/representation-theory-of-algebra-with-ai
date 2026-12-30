# Ordinary algebra delooping is not additive under tensor products

Date: 2026-09-10T12:35:02+09:00
Agent: /root
Status: proved/agent, with an exact F_5 certificate; not owner-checked

## Statement

Over every field k of characteristic five there are split basic algebras
A,B of dimensions four and ten such that

    q-dell A=Findim A^op=1 for every q>=1,
    dell B=Findim B^op=1,
    dell(A tensor_k B)>2=Findim((A tensor_k B)^op).

Here ordinary algebra delooping is the supremum over finite right
simple modules. Opposite big finitistic dimension uses arbitrary left
modules. The assertion does not determine ddell(A tensor B). It is
therefore an intermediate result in allocation 45, not a resolution of
Guo's derived tensor question or completion of the active goal.

## Presentation and the factor premises

Paths concatenate from left to right. The algebra A has vertices a,b,
an arrow h:a→b, and a loop u at b, with relations hu=u²=0. The algebra
B has vertices s,o, an arrow p:s→o and loops x,y,z at o. Its relations
are

    x²=y²=z²=zy=0,    yx+2xy=0,    zx=xz,    yz=xz,
    px=3py,           pvw=0 for every v,w in {x,y,z}.

Its old corner is the six-dimensional local algebra R given by the
loop relations. The radical of P_s is a three-dimensional old module
M, with basis p,py,pz. Write S_o,S_s for the B-simples.

For A, ΩS_b=S_b and ΩS_a=S_b. The source simple S_a is not
torsionless, since the socles of both indecomposable projectives are
supported at b. Hence q-dell A=1 for every q>=1.

The B-simple S_o is torsionless, and ΩS_s=M. The finite certificate
checks that M is a stable second-syzygy summand. The simple S_s has
no nonzero map to a projective: P_o has no source component, and a
nonzero source component of a map to P_s would violate compatibility
with its nonzero arrow p. Thus dell B=1.

Both algebras have opposite big finitistic dimension one. Indeed, for
a triangular algebra T=[[k,N],[0,R_0]] with R_0 Artinian local and
N nonzero, a left T-module of finite projective dimension restricts
to a projective R_0-module. Inducing that old module from R_0 and
adding a source-supported projective gives an epimorphism whose
kernel is source-supported, hence projective. This works for
arbitrary modules, so Findim T^op<=1. The old regular module R_0,
inflated with source component zero, has projective dimension exactly
one: its presentation has nonzero source-supported kernel N and
cannot split. Apply this with R_0=k[u]/u² and N=k for A, and with
R_0=R and N=M for B. We use the standard fact that modules of finite
projective dimension over an Artinian local ring are projective,
including arbitrary modules, as in the preceding tensor proof.

The classical tensor formula in [Claim 116](../CLAIMS.md#116-big-finitistic-dimension-is-additive-under-tensor-products)
then gives Findim((A tensor B)^op)=2.

## The obstruction to ordinary level two

Set C=A tensor B and Y=S_a tensor S_s. Use the vertex order
(a_s,a_o,b_s,b_o). The saved finite certificate supplies a monic
left Z_3 approximation f:M_0→D_0, where Z_3 consists of stable
third-syzygy summands and

    M_0=Ω²Y : (0,3,1,9),
    D_0     : (0,6,2,26).

The exact functor F taking the b_s corner has values in modules over
k[u]/u². On M_0 that corner is the one-dimensional simple, with
u acting by zero. On D_0 it is the free rank-one module, with
u-matrix [[0,1],[0,0]].

If dell_C Y<=2, then M_0 is in Z_3. Its identity would factor
through the left approximation f, making f split monic. Applying F
would make the simple dual-number module a summand of a free
module, which is impossible. Hence dell_C Y>2 and dell C>2.

### Universal-property verification

The verifier reconstructs the algebra and all saved arrow and vertex
matrices over F_5. It checks M_0≅Ω²Y, monicity, and membership of
D_0 in add(Q_3(M_0)⊕C), where

    Q_3(M_0)=Ω³ Tr Ω³ Tr M_0 : (0,3,2,23).

This is an ambient object already in Z_3. The verifier checks that
all basis maps from M_0 to Q_3(M_0) and to each indecomposable
projective factor through f. The five Hom-basis counts are

    15, 3, 6, 4, 3.

All 31 maps factor, checked by split pushouts. The stable adjunction
(Tr Ω³ Tr,Ω³), including maps through projectives, then gives the
left Z_3 approximation property for every object of Z_3. This is a
universal test, not a size-bounded module search. The adjunction and
the general obstruction method are documented in the
[allocation note](2026-09-10-121718-iterated-approximations-and-the-ordinary-tensor-question.md).

### Scalar extension

Let k/F_5 be any field extension. These split presentations have the
same radicals, simples and projective covers after scalar extension.
Finite syzygies, transposes and Hom spaces commute with it. The
positive membership witnesses for M and D_0 persist; the 31
factorizations extend to bases of the relevant Hom spaces over k.
The same stable adjunction therefore gives universality even for
modules over k that do not descend to F_5. The free and nonprojective
corner modules persist as well. Thus the argument applies over every
characteristic-five field, including an algebraic closure.

## Evidence and remaining task

The [verification manifest](../../../results/homological-implications/ordinary-tensor-candidate.md)
records the fixed presentation, build and verification commands,
software, conventions and data files. The matrix certificate is
finite and checked independently of the approximation builder's
projective-comparison construction, using transposes and Hom bases.
Both constructions use the same QPA engine.

This shows that even two algebra factors with ordinary delooping
equal to opposite Findim need not have additive ordinary delooping.
Guo's selected question instead predicts equality for the derived
invariant. It remains unresolved: the additional approximations
needed by the all-level obstruction theorem have not yet been
certified. Counts remain 45 allocations and 33 resolutions.
