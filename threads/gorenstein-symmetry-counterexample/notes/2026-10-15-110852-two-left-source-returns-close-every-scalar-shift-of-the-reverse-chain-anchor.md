# Two left source returns close every scalar shift of the reverse-chain anchor

Date: 2026-10-15T11:08:52+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: the specified dimension32 U_3⊕e_1B coefficient and its scalar shifts,
over every field. BOTH regular injective dimensions are infinite. This is
not a classification of all endomorphisms or lifts on U_3⊕e_1B. The
three-arrow replacement in Section 8 has no established regular-side bound.

## 1. The algebra and conventions

Use claim123's regular-row construction over any field, with

    S=k(0 --a_0,a_1-->1 --b-->0)/(ba_0,ba_1), B=S/(a_1b),
    K=w(N)⊕v(N), a_0v=w, a_1v=wΦ, bK=0,
    h(x)=a_1b, xa_i=w(u_i), bx=v(n), A=[[S,S],[M,S]].

The coefficient and parameters are

    N=U_3⊕V, V=e_1B,
    p,s,t at0; q,z at1; pa_0=q, qb=s, zb=t, Na_1=0,
    Φ=λ1+H, Hp=t, Ht=s, Hz=q, Hs=Hq=0,
    n=t, u_0=z, u_1=q+λz.                              (1)

Thus Φn=s+λt=u_1b, and the two right primitive cycle values remain
independent. The actual a_0b-action p↦s is retained. The crossed identities
give a finite ordinary algebra of dimension22+2 dim N=32.

The split V theorem in
[the coupled-retraction note](2026-10-15-085104-coupled-positive-coordinates-remove-the-reverse-source-lift-exception.md)
already gives id(_A A)=∞ for every λ. We prove the other infinity.

ALL modules below are LEFT modules. Write E_i=Ae_i and F_i=Af_i,
c=a_0b, u=a_1b, C_i=c_i d. The letter t remains a coefficient vector,
not the path u. The forward bridge is τ. The negative generators are
v(p):f_1→e_0 and v(z):f_1→e_1. Their actions retain

    c_1v(p)=λw(p)+w(t), c_1v(z)=λw(z)+w(q),
    dx=v(t), xa_0=w(z), xa_1=w(q)+λw(z),
    gx=u, xg=C_1, gc_i=a_iτ, τd=bg.                    (2)

Let L_2(λ) be the lower LEFT module with basis v_0,v_1 at f_1 and
w_0,w_1 at f_0, c_0v_i=w_i, c_1v_0=λw_0,
c_1v_1=λw_1+w_0, and all other radical actions zero.
It is exactly the negative column Ke_1, under q↔v_0,z↔v_1.

## 2. A common first injective cover

Set I=D(f_1A). Its top is given by the two right-socle functionals
v(s)^*,v(t)^*. The minimal cover E_0^(1)⊕E_0^(2)→I sends generators
to these functionals. In the first copy its nonzero basis images are

    e_0↦v(s)^*, c↦v(p)^*, b↦v(q)^*, v(s)↦f_1^*;

in the second they are

    e_0↦v(t)^*, b↦v(z)^*, x↦d^*, v(t)↦f_1^*.

This is independent of λ. Its kernel K_I has the complete basis

    e_0: u_1,c_2,u_2;
    f_0: x_1,w(p)_1,w(t)_1,w(s)_1,w(p)_2,w(t)_2,w(s)_2;
    f_1: v(p)_1,v(t)_1,v(p)_2,v(s)_2,v(s)_1-v(t)_2.     (3)

There is no e_1 space. The vectors are independent, are killed by the
cover, and fill its vector difference (3,0,7,5). Subsequent actions,
not just this dimension vector, will distinguish λ=0 from λ≠0.

## 3. The nilpotent case λ=0

### 3.1. A seven-dimensional summand of the first injective kernel

In (3), take H with basis

    e_0: a=u_1;
    f_0: h=x_1, P=w(p)_1, T=w(t)_1, S=w(s)_1;
    f_1: v=v(p)_1, w=v(t)_1.

Its nonzero generator actions are

    gh=a, xa=S, dh=w,
    c_0v=P, c_1v=T, c_0w=T, c_1w=S.                   (4)

An actual complementary submodule has basis

    e_0: A=c_2-u_1, B=u_2;
    f_0: P'=w(p)_2-w(t)_1, T'=w(t)_2-w(s)_1, S'=w(s)_2;
    f_1: a'=v(p)_2-v(t)_1, b'=v(s)_2, c'=v(s)_1-v(t)_2.

Its only nonzero actions are xA=T', xB=S', v(p)A=b',
c_0a'=P', c_1a'=T', c_0b'=S', c_0c'=-T', c_1c'=-S'.
Both spans are closed under every generator, and their displayed bases
together span (3). Thus H is an actual summand of ΩI.

The cover F_0⊕F_1→H sends generators to h,v. Its kernel J has basis

    e_0: A_i=(a_i b g,0), B_i=(0,a_iτ), i=0,1;
    e_1: C=(bg,0), D=(0,τ);
    f_0: L=(C_0,-c_1).

Its only nonzero actions are a_iC=A_i, a_iD=B_i, gL=A_0-B_1.
The next cover E_1²⊕F_0→J sends generators to C,D,L.

### 3.2. L_2(0) splits from the next kernel

Write the negative copies of Ke_1 in the two E_1 summands as L^(0),L^(1),
with bases v_(i,j),w_(i,j), i,j∈{0,1}. The entire next kernel has,
in addition to these eight negative vectors, the positive basis

    r=(-a_0,a_1,g), A_i=(a_i b g)_(F_0),
    B=(bg)_(F_0), C_i=(c_i d)_(F_0), D=d_(F_0).

Their extra actions, besides the ordinary positive path actions, are

    br=B, a_iB=A_i, gC_i=A_i, c_iD=C_i, τD=B,
    xr=C_1-w_(1,0)+w_(0,1), v(p)r=-v_(0,0).           (5)

The dimension vector is (3,1,6,5), the cover-vector difference, so this
is the whole kernel. The negative copy L^(1) is a section of L_2(0).
Retract to it by the identity on L^(1), zero on L^(0), and

    D↦-v_1, C_0↦-w_1, C_1↦-w_0,

killing all upper coordinates. Equation (5) makes xr map to zero, and
v(p)r also maps to zero. The remaining listed actions commute with the
map. Thus L_2(0) is an actual summand of Ω²H.

### 3.3. L_2(0) returns in its own second syzygy

The cover F_1²→L_2(0) has first-kernel generators
τ_0,τ_1 at e_1 and c_(1,0), c_(1,1)-c_(0,0) at f_0.
Cover that kernel by E_1²⊕F_0² in this order. Its kernel consists of
two negative copies L^(0),L^(1) and the positive vectors

    r_0=(-a_1,0,g,0), r_1=(a_0,-a_1,0,g),
    A_(i,j)=(a_i b g)_(F_0,j), B_j=(bg)_(F_0,j),
    C_(i,j)=(c_i d)_(F_0,j), D_j=d_(F_0,j).

The full vector difference is (6,2,8,6). The additional actions are

    br_j=B_j, a_iB_j=A_(i,j), gC_(i,j)=A_(i,j),
    c_iD_j=C_(i,j), τD_j=B_j,
    xr_0=C_(1,0)-w_(0,0),
    xr_1=C_(1,1)+w_(1,0)-w_(0,1),
    v(p)r_0=0, v(p)r_1=v_(0,0).                       (6)

Retract onto the negative L^(1) by its identity, zero on L^(0), and

    D_1↦v_1, C_(0,1)↦w_1, C_(1,1)↦w_0,

killing the other positive coordinates. The two x-actions and the
v(p)-action in (6) commute with this map. Thus

    L_2(0) | Ω²L_2(0),      L_2(0) | Ω³I.              (7)

These are explicit split maps. Iteration makes pd L_2(0), pd I and
id(A_A) infinite. No nonterminating numerical prefix is being used.

## 4. A returning eleven-dimensional source when λ=1

Let R be the lower one-dimensional regular module c_0=c_1=1, with all
other radical actions zero. Its first kernel has upper generator τ and
lower generator c_1-c_0; its next cover is E_1⊕F_0. Set T=Ω²R.
The complete basis of T is

    e_0: r=(a_0-a_1,g), A_i=(a_i b g)_(F_0);
    e_1: B=(bg)_(F_0);
    f_0: C_i=(c_i d)_(F_0), w_0,w_1;
    f_1: D=d_(F_0), v_0,v_1.

The negative v_i,w_i form L_2(1). The other nonzero actions are

    br=B, a_iB=A_i, gC_i=A_i, c_iD=C_i, τD=B,
    xr=C_1-w_0, v(p)r=v_0.                            (8)

Hence T has vector (3,1,4,3). Its top is r,D,v_1, so cover it by
E_0⊕F_1⊕F_1 in that order. The entire kernel has upper generators

    U=(b,-τ,0), V=(0,0,τ), and their a_i-products;

lower f_0 basis

    h=(x+w(p),-c_1,0), j=(w(p),0,c_0-c_1),
    T_0=(w(t),0,0), S_0=(w(s),0,0);

and lower f_1 basis e=(v(t),0,0), f=(v(s),0,0). Its relevant actions are

    gh=a_1U, gj=(a_0-a_1)V, dh=e, v(z)U=e,
    v(p)a_0U=f, xa_0U=T_0, xa_1U=T_0+S_0,
    c_0e=T_0, c_1e=T_0+S_0, c_0f=c_1f=S_0.            (9)

All other actions beyond the displayed a_i-products vanish. Its vector
is (4,2,4,2), and its minimal top is U,V,h,j. Cover it by E_1²⊕F_0².

The next kernel is a direct sum of the following two closed spans.
The first has seven independent vectors

    r_0=(-a_1,0,g,0), A_i=(a_i b g)_(F_0,0), B=(bg)_(F_0,0),
    k_0=(-w(z),0,C_0,0), k_1=(-w(z)-w(q),0,C_1,0),
    ell=(-v(z),0,d,0).

The second has eleven independent vectors: the negative L_2(1) in
E_1^(1), and

    r_1=(0,a_1-a_0,0,g),
    A'_i=(a_i b g)_(F_0,1), B'=(bg)_(F_0,1),
    C'_i=(c_i d)_(F_0,1), D'=d_(F_0,1).

The first span is closed by (9). In the second,

    xr_1=C'_1+w(q)_(E_1,1), v(p)r_1=-v(q)_(E_1,1),

and the other actions are the ordinary positive ones and those of its
negative L_2(1). It is isomorphic to T by keeping the positive basis
and multiplying the negative basis by -1. These eighteen vectors fill
the cover-vector difference (6,2,6,4). Consequently

    T | Ω²T,        pd T=∞.                            (10)

In particular, agreement of an intermediate dimension vector with a
sum of projective vectors has not been used to assert projectivity.

## 5. A two-by-two regular kernel contains T

Write J_2=ΩL_2(1). It is the positive module with upper generators
y_0,y_1 and their a_i-products, and lower f_0 generators z_0,z_1, with

    gz_0=(a_1-a_0)y_0,
    gz_1=(a_1-a_0)y_1-a_0y_0,                          (11)

and all negative actions zero. Its cover E_1²⊕F_0² gives a kernel
with negative L_2(1) copies0,1 and positive generators

    r_0=(a_0-a_1,0,g,0), r_1=(a_0,a_0-a_1,0,g),

together with A_(i,j),B_j,C_(i,j),D_j as in Section 3.3. Besides the
ordinary positive and negative-column actions, it satisfies

    xr_0=C_(1,0)-w_(0,0),
    xr_1=C_(1,1)+w_(1,0)-w_(0,1),
    v(p)r_0=v_(0,0), v(p)r_1=v_(0,0)+v_(0,1).          (12)

Copy0 of the positive block together with negative copy0 is exactly T.
A retraction fixes it, kills negative copy1, and sends

    r_1↦r_0, B_1↦B_0, A_(i,1)↦A_(i,0),
    D_1↦D_0-v_(1,0),
    C_(0,1)↦C_(0,0)-w_(1,0),
    C_(1,1)↦C_(1,0)-w_(1,0)-w_(0,0).                  (13)

Equations (12) verify the two primitive compatibilities; all other
products follow from the listed columns. Thus T|ΩJ_2 and pd J_2=∞.

## 6. J_2 splits from the second injective kernel when λ=1

In (3), the minimal top consists of

    A=c_2, B=u_2, h=x_1, P=v(p)_1, Q=v(p)_2,
    M=v(s)_1-v(t)_2.

Cover K_I by E_0^(A)⊕E_0^(B)⊕F_0^(h)⊕F_1^(P,Q,M).
Its kernel Z=Ω²I has six upper e_1 basis vectors

    U_A=b_A, U_B=b_B, U_h=(bg)_h,
    U_P=τ_P, U_Q=τ_Q, U_M=τ_M,

and the twelve independent upper e_0 vectors a_iU_*. Its five lower
f_1 basis vectors are

    v(t)_A,v(s)_A,v(p)_B,v(t)_B,v(s)_B.

Five lower f_0 basis vectors are their c_0-images. The remaining five are

    L_0=x_B-x_A-w(p)_A,
    L_1=(c_1-c_0)_P-C_(0,h),
    L_2=(c_1-c_0)_Q-x_A,
    L_3=c_(0,M)-C_(1,h)+C_(0,h)+x_A,
    L_4=(c_1-c_0)_M+w(p)_A.                            (14)

This is the entire vector difference (12,6,10,5). The maps needed for
the retraction are

    gL_0=a_1(U_B-U_A),
    gL_1=(a_1-a_0)U_P-a_0U_h,
    gL_2=(a_1-a_0)U_Q-a_1U_A,
    gL_3=a_0U_M+(a_0-a_1)U_h+a_1U_A,
    gL_4=(a_1-a_0)U_M;

    dL_0=v(t)_B-v(t)_A, dL_2=-v(t)_A, dL_3=v(t)_A,
    dL_1=dL_4=0.                                      (15)

All negative actions of the upper vectors land in the displayed ten
negative kernel basis vectors; their positive actions preserve that
negative span. In particular x on a_iU_A or a_iU_B is retained there.

The section J_2→Z is

    y_0↦U_M, y_1↦U_h-U_Q,
    z_0↦L_4, z_1↦-L_2-L_3.                            (16)

Equations (15) give exactly (11). Retract by

    U_A,U_B↦-y_0, U_h,U_P↦0, U_Q↦-y_1, U_M↦y_0,
    (L_0,L_1,L_2,L_3,L_4)↦(0,0,z_0-z_1,-z_0,z_0),      (17)

extending over the a_i-products and killing the ten negative KERNEL
basis vectors. Equations (15) verify g and d; the negative actions and
their positive consequences map to zero on both sides. Thus (17) is
A-linear, and its composite with (16) is the identity.

This map is on the WHOLE kernel. In particular w(p)_A in L_4 must not
be discarded: it is not an individual vector of Z. Its cancellation
in the cover is essential. Likewise this argument does not claim that
the seven-dimensional submodule from Section 3 splits when λ=1.

We have proved

    J_2 | Ω²I, T | ΩJ_2, T | Ω²T.

Hence pd I=id(A_A)=∞ when λ=1.

## 7. Every nonzero scalar shift normalizes to λ=1

Inside A_λ with λ≠0, use the actual generator changes

    a'_0=a_0, c'_0=c_0, g'=g, τ'=τ,
    a'_1=λ^(-1)a_1, c'_1=λ^(-1)c_1,
    b'=λ^(-2)b, d'=λ^(-2)d, x'=λ^(-3)x,
    v'(p)=λ^(-4)v(p), v'(z)=λ^(-3)v(z).                (18)

All generators are multiplied by units. For example

    c'_1v'(p)=c'_0v'(p)+c'_0v'(z)b',
    c'_1v'(z)=c'_0v'(z)+c'_0v'(p)a'_0,
    d'x'=v'(z)b',
    x'a'_0=c'_0v'(z),
    x'a'_1=c'_0v'(p)a'_0+c'_0v'(z),
    g'x'=a'_1b', x'g'=c'_1d'.

The base, bridge and annihilator relations are also preserved. Thus
these are the complete λ=1 relations, with the primitive lift transported,
not reset. The resulting algebra map is an isomorphism. Sections 3–6
therefore prove BOTH regular infinities for every λ over every field.

## 8. Exact diagnostics and the genuinely changed next input

The script loewy_three_reverse_chain.py in the ignored
2026-10-15-independent-regular-lifts scratch directory now accepts
context(prime=5,lam=0). Its old default is unchanged. The λ=1 probe
retained u_1=q+z and used auxiliary upper RIGHT R_2, not the resonant R_1.
Its opposite-injective prefix was [2,2,None,None] through eight.

Exact Hom-map composites over Q, GF(2), GF(3), GF(5), GF(7) confirmed
both source-return patterns and their injective connections. The log is
loewy-three-reverse-chain-source-returns-fields.jsonl. The all-field
assertion rests on the written bases and split maps above, not that finite
list. No independent mathematical audit or durable computational package
is being claimed, and no data/ files were produced.

The next construction changes the base to THREE forward arrows:

    S'=k(0 --a_0,a_1,a_2-->1 --b-->0)/(ba_i),
    B'=S'/(a_2b), dim S'=9, dim B'=8.

Take the actual right coefficient N'=D(B'e_0), with p_0,p_1,s at0,
q at1 and

    p_0a_0=p_1a_1=q, qb=s,
    p_0a_1=p_1a_0=N'a_2=0.

The two left rows have a_0=1, a_1=1+J_0, a_2=1+J_1, where
J_0p_0=s, J_1p_1=s and all other images are zero. Put

    n=s, u_0=u_1=0, u_2=q, h(x)=a_2b.                 (19)

The two nilpotent actions are independent; no nonzero scalar combination
of the three left forward arrows is zero. Right a_0 is not invertible,
the right socle is only at0, and no e_1B' summand splits. Both surviving
right path actions a_0b and a_1b are retained.

The actual right S'-module w(N')⊕kx is D(S'e_0): identify p_0,p_1,x
with the duals of a_0b,a_1b,a_2b, identify q with b^*, and s with e_0^*.
This is a concrete source completion, NOT a finite dual certificate.
The ordinary algebra has dimension3·9+(2·4+1)=36. Its right projective
vectors are (4,3,4,3),(1,1,1,1),(4,1,4,3),(3,1,1,1).
The reduced Cartan matrix [[0,2],[-2,0]] passes the row-lattice test.

The exact GF(5) constructor three_arrow_injective_right.py retains all
these actions. Its bound-six injective outputs are

    right:    [None,None,1,2],
    opposite: [2,2,None,None].

Neither regular-side certificate is established for (19). No infinity
from the two-arrow input, and no right-source perfection theorem, is
transferred to it. A finite S'-injective source is not a perfect dual.

## Canonical implications

Close every scalar shift (1) in claim123 and remove the λ=0 reverse-chain
pilot from the unresolved frontier. The new three-arrow dimension36
input (19) has no qualifying finite regular side. The goal remains
unresolved, with every task pending. All algebraic proofs here are
constructing-agent proofs, not independently audited or owner-checked.
