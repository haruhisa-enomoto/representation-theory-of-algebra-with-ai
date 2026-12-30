# A coefficient algebra with a three-dimensional right-y kernel

Date: 2026-10-25T05:35:11+09:00
Agent: /root/field_reductions
Coauthor provenance: `/root` prescribed the quiver and relations below
to replace the fixed factor 444 by the unit factor 1 in the shared-action
construction. This is a structural coefficient replacement, not a scan
over sizes or module families. Status: `proved/agent`; not independently
audited or owner-checked. The source and basic Cartan matrix are exact;
the resulting endomorphism algebra has infinite global dimension by the
separate return proof linked below.

The general shared-source construction is supplied by
`2026-10-25-051328-the-shared-action-has-an-actual-eight-object-basic-cartan-obstruction.md`.
The domain-dependent determinant identity is supplied by
`2026-10-25-053300-every-common-domain-retains-the-nonunit-cartan-factor.md`.
The present note checks their load-bearing algebraic hypotheses for
the new coefficient source and specifies the resulting actual modules.

## 1. Coefficients and field scope

Work over Q or GF(7). More generally, the proof below works over a
field of characteristic zero or characteristic greater than 5.

Let T be the path algebra of

    e --a--> f --c--> j,
    g --zeta--> f --h--> k,

modulo the relations zeta c=zeta h=0. Products of paths are read
from left to right. A basis is

    e,f,g,j,k, a,zeta,c,h, ac,ah.                        (1)

There are no other paths of positive length. In particular dim T=11.
The augmentation epsilon sends f to 1 and all other basis elements
to zero. Let I=ker epsilon and define

    x=2e+3j+4k+5g,
    y=e+j+k+a+zeta+c+h.                                 (2)

The five eigenvalues of x are 0,2,3,4,5. They are distinct in each
stated field. Polynomial interpolation in x gives the five vertex
idempotents, and sandwiching y by them gives all four arrows.
Thus x,y generate T as a unital algebra, and both have augmentation
zero. The coefficient identities needed in the repaired source are

    xf=xh=0,       f^2=f,       fh=h,       hf=h^2=0.

The elements 1,x,f,h are linearly independent. The elements x,x^2
are also independent: their e and j entries already give distinct
nonzero eigenvalues. Multiplication by x is invertible on both
appropriate (1-f) corners, and 1-x is invertible in T.

These are direct checks in Q and GF(7). No characteristic-zero
rank computation is being transported to GF(7). In particular,
the interpolation denominators and the differences used above
are nonzero in GF(7).

## 2. The exact kernel dimensions

The primitive rows and columns relevant to the source are

    fT=span(f,c,h),       Tf=span(f,a,zeta),
    Tg=kg,               fTg=0.

Right multiplication by y on (1) is

    e->e+a,       f->c+h,       g->zeta,
    j->j,         k->k,
    a->ac+ah,     zeta->0,
    c->c,         h->h,        ac->ac,       ah->ah.

It follows directly that

    ker R_y=span(f-c-h, a-ac-ah, zeta),
    fT intersect ker R_y=k(f-c-h).                      (3)

Also ker R_x=ker R_x^2=Tf, and

    ker R_x intersect ker R_y=k zeta.                   (4)

Thus the parameters in the shared-source formulas are

    d=11,       s=dim fT=3,
    c_y=dim ker R_y=3,       c_f=1.                     (5)

Here c_y is a dimension, distinct from the arrow c. The unique
right augmentation-socle vector is zeta. The useful extra identities
are gx=5g, gy=zeta, zeta x=zeta y=0. Finally

    z:=fy=c+h is not in hT=kh.                          (6)

Equation (3), rather than the dimension of T or a symmetry with x,
is the source of the new factor c_y-2=1.

## 3. The actual three-vertex algebra R

Use vertices 0,1,2 and arrows

    a_R,b_R:0->1,       a_R',c_R,d_R:1->2.

Let Gamma be their path algebra modulo b_R c_R=b_R d_R=0.
It has dimension 12. Let J be the Gamma-bimodule with coefficient
space T in every Peirce position except J_20=I. Its nontrivial
arrow actions are

    left a_R and a_R': identity restrictions,
    left b_R: L_x,       left c_R: L_f,       left d_R: L_h,
    right a_R and a_R': identity restrictions,
    right b_R:0,         right c_R:R_x,       right d_R:R_y.

Every left action commutes with every right action. The left
relations hold because xf=xh=0; the right relations hold because
the right b_R action is zero. The augmentation ideal I is stable
under every multiplication entering the exceptional position.

Define R=Gamma+J, with J^2=0 and the two cocycle products

    b_R c_R=J_02(1),       b_R d_R=J_02(y).              (7)

All other lifted path products are the ordinary Gamma products.
This is associative: the stated actions make J a bimodule, and
the normalized cocycle condition on three radical paths is empty
because the quiver has only the two successive arrow layers.
Idempotent cases are fixed by the Peirce positions. Products with
two J factors vanish. Thus (7) is an actual algebra construction.

The algebra is split basic with three simples and

    dim R=12+(9d-1)=110,
    C_R=[12,11,10; 13,12,11; 15,14,12],
    det C_R=-1.                                         (8)

Use the right projectives P_i=e_iR, R0=rad P0, the path module
Z=(0,k,k;a_R' identity), and S2=(0,0,k). All coefficient and
terminal actions in the following modules are those of this R.

## 4. First sources, their splitting, and the common evaluator

Define B_b by its coefficient row J(T), generators a_N,b_N at
vertex one, terminal vectors

    U=a_Na_R', C=a_Nc_R, H=a_Nd_R, B=b_Na_R', s0,

and the altered products

    b_N c_R=J_2(1),       b_N d_R=J_2(y)+s0.

The coefficient multipliers of U,C,H,B are 1,f,h,x. This gives
the actual nonsplit sequence

    0->S2_s0->B_b->R0->0,
    dimvec B_b=(11,13,16).

Let V be its rank-two deleted-a-head version: retain the row,
b_N and U,C,H,B, add t0,s0, and impose

    b_N c_R=J_2(1)+t0,       b_N d_R=J_2(y)+s0.

Thus dimvec V=(11,12,17). Let A=J_f+k c_A+k d_A, where
c_A J=fJ and d_A J=hJ; dimvec A=(3,3,5).

The actual split retraction V->A sends

    J(t)->J_f(ft),       b_N->f_1,       B->f_2,
    U,C->c_A,            H->d_A,
    t0->-f_2,            s0->0.

Its section uses the row fT and C,H. Therefore V=A+V', and the
quotient V/k s0 is A+T', with residual exact sequence

    0->S2_s0->V' --q'--> T'->0,
    dimvec V'=(8,9,12),       dimvec T'=(8,9,11).        (9)

For explicit residual coordinates put e0=1-f. The row is e0T,
and the extra vectors are

    b'=b_N-f_1, B'=B-f_2, omega=U-C, theta=t0+f_2,

with s0 retained only in V'. The products are

    b'J=xJ,       omega J=e0J,
    b'c_R=J_2(e0)+theta,
    b'd_R=J_2(e0y)+s0          in V',
    b'd_R=J_2(e0y)             in T'.

The source proof of categorical radicality applies literally:
an endomorphism of T' has row lambda e0, b' image lambda b'+J(v)
with v in e0T and vy=0, and omega image lambda omega plus socle.
Its zero-scalar ideal has cube zero. In a map T'->V', the last
relation forces lambda s0+vy=0, hence lambda=0. All radical
endomorphisms lift. The first quotient B_b->R0 is categorically
radical by its coefficient equations and the nonzero d attachment.
Only the coefficient identities checked in Sections 1--2 are used.

Choose D=J_g, the coefficient-row module for the right T-module gT.
It has dimension vector (2,2,2), since gT=span(g,zeta). Let

    M=Hom_k(D,S2),       B=R semidirect M,
    E1=B_b+D,            E2'=V'+D.

Both use this same M, evaluated into their s0. Thus dim M=6 and
dim B=116. The evaluator dimensions are 46 and 35. Full evaluation
and the two categorical-radical maps give split local endomorphism
algebras for E1,E2'. They are nonisomorphic, and their nonzero
ideal action separates them from the inflated summands.

The residual first-source monomorphism V'->B_b extends to an active
map E2'->E1 with D identity. There is no reverse active operator.
A is split indecomposable, with End(A)=k+rad of dimension 7 and
square-zero radical. Therefore

    G=P0+P1+P2+Z+S2+E1+E2'+A                            (10)

is an actual split-basic generator list with eight objects and
ordinary total dimension 205. It contains the inflated R, rather
than the regular B-module; no B-generator homological consequence
is silently assumed.

## 5. Full basic Cartan matrix

The Hom derivation of the shared-source note requires exactly the
coefficient conditions checked above: generation by x,y; distinct
nonzero x eigenvalues off f; ker R_x=ker R_x^2; the independence of
1,x,f,h; the unique simultaneous right-x/right-y socle; and the
dimensions in (5). None of its arguments uses the old coefficient
algebra's size or global dimension.

For D=J_g, the domain maps are

    Hom(J_g,R)=(1,1,1),
    Hom(J_g,Z)=Hom(J_g,S2)=0,
    h(J_g,B_b)=h(J_g,V)=1,       h(J_g,A)=0.

Indeed Tg=kg and fTg=0, while row maps to Z or S2 are zero.
Substituting these actual maps and (5) gives, in the order (10),

    C_Lambda =
    [12,11,10,0,0,11, 8,3;
     13,12,11,1,0,13, 9,3;
     15,14,12,1,1,16,12,5;
      1, 1, 1,1,0, 1, 1,0;
     11,11,11,1,1,12,10,3;
     14,13,13,2,0,14,10,3;
     16,15,15,2,1,17,14,4;
     23,23,22,2,2,25,20,7].                            (11)

Here Lambda=End_B(G), with source-Hom row convention. In particular

    dim Lambda=536,       det C_Lambda=-1.              (12)

The determinant follows symbolically from the already derived basic
formula

    det C_Lambda=2-c_y+(c_f-1)n

with c_y=3,c_f=1,n=1. The dimension is the sum of the entries in
(11). These scalar consequences do not replace the actual source
and basicness proofs in Sections 3--4.

The same matrix and all preceding module equations hold over Q and
GF(7), by the explicit field checks in Section 1. This note does not
assert finite global dimension over either field. Exact resolution
work or source-faithful module computation is still required to
decide whether this specified negative-unit algebra is singular.

## Canonical implications

The [actual common-domain return](2026-10-25-053511-the-common-domain-row-and-first-source-force-an-infinite-resolution.md) proves infinite global
dimension over Q and GF(7). The source construction and negative unit
remain valid; they do not give a CDC counterexample.
