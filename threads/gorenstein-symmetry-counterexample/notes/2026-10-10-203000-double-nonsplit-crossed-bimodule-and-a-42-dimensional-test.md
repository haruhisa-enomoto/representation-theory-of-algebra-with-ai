# A double nonsplit crossed bimodule and a 42-dimensional test

Date: 2026-10-10T20:30:00+09:00
Agent: assistant (pi; constructing agent)
Status: proved/agent; not independently audited or owner-checked; no novelty claim
Scope: the explicitly defined algebra and bimodule over Q; symbolic proof, not a QPA calculation

This constructs a genuinely changed reverse bimodule, rather than a new
scalar on the previous split example. It has neither a regular S-bimodule
submodule nor a regular S-bimodule quotient. Its ordinary crossed algebra
still has two infinite regular injective dimensions. The surviving
projective-summand recurrence motivated the
[all-pairing rigidity theorem](2026-10-10-202851-crossed-coefficient-rigidity-for-all-pairings.md).
The example is retained as a construction and explanation, not as a
separate claim-catalog boundary after that stronger theorem.

## 1. The symmetric base

Work over Q. Use vertices 1,2, arrows a:1->2 and b:2->1, and loops x,y
at 2, with paths written in traversal order. Impose

    x^2=y^2=0,       xy=yx=ba,
    ax=ay=xb=yb=0,   aba=bab=0.

Put z_1=ab and z_2=ba=xy. A basis is

    e_1,e_2,a,b,x,y,z_1,z_2.

The functional tau with tau(z_1)=tau(z_2)=1 and zero on the other six
basis elements is symmetrizing. Nondegeneracy pairs e_i with z_i,
a with b, and x with y; the relations make tau(st)=tau(ts).
Thus S is an eight-dimensional basic symmetric algebra. Both socle
generators are central, and the radical has cube zero.

Write E=e_2Se_2=Q[x,y]/(x^2,y^2). There is a unital map to this corner
(with its identity e_2)

    psi:S->E,
    e_1,a,b,y |-> 0,    e_2 |-> e_2,    x |-> x.

Let P be S e_2 on the left, with right action through psi. Its dimension
is five, with left basis e_2,a,x,y,z_2. It is not an external product:
right multiplication by x is nonzero. Both actions of z_1 on P vanish.

## 2. The double coupling

As a left module take

    M=P direct_sum S direct_sum P.

Write its elements as (u,s,v). Define the right action by

    (u,s,v)e_1=(0,se_1,0),
    (u,s,v)e_2=(u,se_2,v),
    (u,s,v)a=(0,sa,0),
    (u,s,v)b=(0,sb,0),
    (u,s,v)y=(0,sy,0),
    (u,s,v)x=(ux+s z_2, sx+v z_2, vx).               (1)

These maps are left S-linear. They satisfy the relations of S. For
example the square of the x-action is zero because x^2=xz_2=z_2x=0,
and each of xy,yx,ba acts by

    (u,s,v) |-> (0,s z_2,0).

The remaining displayed zero relations follow immediately from the
corresponding products in S. Thus (1) defines an S-bimodule, left
projective of dimension 18, with left multiplicities (1,3).

Define

    h(u,s,v)=s z_1.

This is a bimodule map. The off-diagonal corrections in (1) vanish after
multiplication by z_1, and h(M)=Q z_1. Since z_1 annihilates both copies
of P, for m=(u,s,v) and n=(u',t,v') both sides of the crossed identity are

    m h(n)=h(m)n=(0,s t z_1,0).

The ordinary algebra C=[[S,S],[M,S]] therefore exists and has dimension

    3*8+18=42.

## 3. Right faithfulness and nonprojectivity

Let w=(0,1,0). The right S-linear map S->M, r|->wr, is injective:
it is nonzero on each of the two simple essential socles of the
indecomposable projectives, since

    w z_i=(0,z_i,0).

Equivalently its kernel, a right ideal, cannot have a nonzero socle.
It splits because S is right injective. Hence M_S is faithful and

    M_S = S_S direct_sum N,       dim N=10.           (2)

On all of M each right z_i-action has rank one. If M were projective,
these ranks would give exactly one copy of each indecomposable right
projective, hence M would have dimension eight. Therefore M_S is
nonprojective. The protected-side argument in the ordinary realization
already proves id(C_C)=infinity.

## 4. There is no regular bimodule submodule or quotient

This is stronger than merely choosing a nonsplit presentation of a
bimodule that secretly has a regular direct summand.

A bimodule map S->M is determined by a central element (u,s,v) of M.
Commutation with e_1,e_2 puts u,v in E and s in the diagonal corners.
Write the two semisimple coefficients of s as alpha at 1 and beta at 2.
Commutation with x in (1) forces

    s z_2=0,

so beta=0. Commutation with a then forces alpha=beta=0. The image of 1
under any such map annihilates z_1 on the right. Thus no map S->M is
injective.

Conversely, a bimodule map F:M->S is left-linearly of the form

    F(u,s,v)=u r+s t+v q.

Right idempotent compatibility gives r,q in E and t in the diagonal
corners of S. Compatibility with y on the first and third summands
forces r y=q y=0, so r,q have zero semisimple coefficient. Compatibility
with x on the third summand forces z_2 t=0, so t has zero semisimple
coefficient at 2. Compatibility with a on the middle summand forces the
coefficient at 1 to vanish too. Every such map therefore has image in
rad S and cannot be onto.

The regular representation survives on the right as in (2), but it is
not a bimodule subobject or quotient. The couplings cannot be removed
by a bimodule change of basis that exposes a regular summand.

## 5. The actual kernel still has an infinite dg recurrence

Let A=S direct_sum M[1] with differential h, and use the actual evaluation
kernel K=ker(DM tensor_S M->DS). Since _S M=S direct_sum (S e_2)^2,

    DM tensor_S M = M direct_sum (e_2 M)^2

as right S-modules. Splitting evaluation onto DS=S and applying (2) and
Krull--Schmidt gives

    K = N direct_sum (e_2 M)^2.                      (3)

Here dim(e_2M)=4+5+4=13, so dim K=10+2*13=36.

The element (0,e_2,0) in e_2M has nonzero product with z_2. Consequently
e_2M contains P_2=e_2S as a right direct summand. All these modules are
annihilated on the right by I=h(M)=Qz_1, so the summands in (3) are actual
dg A-summands with zero negative action.

The differential on e_2 A is zero. Its quotient onto P_2 has kernel
(e_2M)[1], giving, for the simple S_2 in degree zero and every n>=0,

    Ext_A^(n+2)(P_2,S_2) = Ext_A^n(e_2M,S_2).

The right side contains Ext_A^n(P_2,S_2). Since Hom(P_2,S_2) is nonzero,
Ext_A^(2n)(P_2,S_2) is nonzero for every n>=0. Thus P_2 is not perfect,
K is not perfect, and the exact ordinary realization yields

    id(_C C)=infinity,       id(C_C)=infinity.

This tests the full module, pairing, and evaluation kernel. Neither
nonsplitting nor a nonzero differential removes the repeated projective
summand at the vertex where the differential vanishes.

## Canonical implications

The example explains why deleting regular bimodule subobjects and quotients
was not a sufficient next discriminator. It is subsumed by the all-pairing
rigidity theorem and gets no independent catalog entry. Preserve it as
explicit theoretical evidence; no QPA run, experiment program, or data/
output was produced.
