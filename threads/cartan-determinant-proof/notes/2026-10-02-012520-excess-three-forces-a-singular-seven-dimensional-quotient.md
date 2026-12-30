# Peak excess three forces a singular seven-dimensional quotient

Date: 2026-10-02T01:25:20+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## Statement and conventions

Let k be algebraically closed. Use the three-simple, global-dimension-at-most-
three, negative-Cartan-determinant setting of proof Claim 65. Its notation is

    m=E_ll, n=E_rr, Delta=C_ss, E=C^(-T),
    a=dim Ext^1(S_l,S_r), h=dim Ext^1(S_r,S_l),
    c=dim Ext^2(S_l,S_r), d=dim Ext^3(S_l,S_r),
    delta=m+n-2-ah.

The vertices l,r are distinct left and right projective Loewy maxima, and s
is the remaining vertex. Suppose m,n>=2 and hd-Delta=3. Then necessarily

    (m,n,a,h,c,delta)=(2,2,2,1,1,0),   d=Delta+3.       (1)

Pass to the opposite algebra and right modules, keeping the original Ext
labels; below this algebra is again called A. Put p=l, q=r, e=e_s and

    R=eAe, I=AeA, B=A/I.

With left-to-right path multiplication, B has the exact presentation

    B=k(p --x,y--> q --z--> p)/(xz,zy,yzx).             (2)

It has dimension seven, Cartan determinant two and infinite global
dimension. Moreover, with J_R=rad(R),

    dim HH_0(R)=4,
    2 <= dim J_R/J_R^2 <= 3,
    J_R^2 != 0.                                      (3)

Here HH_0(R)=R/[R,R], where [R,R] is the vector space of commutators.
Opposition does not change these corner conclusions. Section 8 also gives
a restriction on the final differential of the retained bimodule complex.

The preceding note left two patterns at excess three. This note excludes
`(2,2,1,1,0,1)` entirely and proves (1)--(3) for the other. These are
necessary conditions, not an assertion that an algebra A realizing them
exists. Neither requested whole cell, (2,4) or (3,3), is resolved.

## 1. Retained resolutions and the corner trace

Throughout the proof the right-projective-row Cartan convention is

    C_A(i,j)=dim e_iAe_j,       E_A=C_A^(-1).

For either remaining excess-three pattern the retained Euler block is

    E_pair=[[2,-Delta-4],[-1,2]],   d=Delta+3.          (4)

Write Q_ij=Be_i tensor_k e_jB and Q=Q_pq. Tensor a minimal projective
A-bimodule resolution of A with B on both sides. Call the resulting
complex D. It ends in degree three, with D_3=Q^d. Its homology in degrees
zero and one is B and zero. The multiplicities in D_0,D_1 agree with the
first two terms in the minimal B-bimodule resolution.

Let P_2 be the projective cover of the second B-bimodule syzygy, and let
G be the excess projective summand in D_2. Then a change of projective
coordinates identifies

    ker(D_2 -> D_1)=N=Omega^3_(B^e)(B) direct_sum G.

Indeed, compare the surjection D_2 onto that syzygy with its projective
cover. A lift identifies a cover summand in D_2; the map from the remaining
summand lifts through that cover and can be subtracted. Hence

    theta:Q^d -> N,       K=Tor_2^A(B,B)=coker(theta).  (5)

As a right B-module N is projective. This follows because the B-bimodule
resolution, viewed as a right resolution of the projective module B,
splits at each step. It does not require finite global dimension of B.

For any left B-module W define

    T(W)=Tor_2^A(B,W),       F(W)=Tor_3^A(B,W).

The same splitting through degree two gives

    T(W)=K tensor_B W,
    F(W)=ker(theta tensor_B W),
    L w=w+dim T(W)-dim F(W),   L=C_B E_pair,           (6)

where w is the column dimension vector of W. All these Tor groups are
left B-modules. The order C_B E_pair follows directly by tensoring
Q_ij with W: it gives (Be_i)^(dim e_jW).

We also need the trace argument without assuming finite global dimension
of B. Multiplication has kernel K in

    0 -> K -> Ae tensor_R eA -> I -> 0.               (7)

The identification with Tor_2 and the cyclic-rotation isomorphism
HH_0(A,Ae tensor_R eA)=HH_0(R) are proved in the preceding primitive-corner
note. In particular eK=Ke=0. Taking traces gives a right exact sequence

    HH_0(B,K) -> HH_0(R) -> I/[A,I] -> 0.             (8)

The kernel of the Hochschild chain map from A to B has degree-zero
homology I/[A,I]. Since HH_1(A)=0 and HH_0(A)=k^3, whenever
HH_0(B)=k^2 its homology sequence gives

    0 -> HH_1(B) -> I/[A,I] -> k -> 0.

Consequently, for t=1+dim HH_1(B),

    t <= dim HH_0(R) <= t+dim HH_0(B,K).              (9)

The assertions about HH_*(A) use the same recorded Keller mixed-complex
input as the preceding notes. All four quotient algebras below satisfy
HH_0(B)=k^2; their surviving cycles are commutators.

There is one additional observation when R=k. Then Ae tensor_k eA is
projective on the left, and (7), followed by 0->I->A->B->0, shows

    pd_A K<=1,       F(K)=0.                          (10)

If K=0, taking the Schur complement of C_ss=1 in the multiplication
sequence gives det C_A=det C_B.

## 2. Local multiplication identities

We collect the local identities used in the case analysis. They are
identities for actual A-modules, not formal dimension constraints.

First suppose R=k[t]/(t^N), N>=2. For P=Ae put

    U=ker(P --(-).t--> P)/Pt^(N-1),
    V=ker(P --(-).t^(N-1)--> P)/Pt.

They are B-modules with the same dimension vector u. Each nonfree
indecomposable R-summand of e_iP contributes one to u_i; a free summand
contributes zero. In particular u!=0, since otherwise the entire e-th
Cartan column would be divisible by N. The Tor argument in Section 4 of
the preceding cyclic-corner note gives

    L u=dim T(U)+dim T(V).                            (11)

For N=2 the two modules coincide.

More generally, suppose v in R satisfies

    v^2=0,       ker(R --(-).v--> R)=Rv.              (12)

Then U=ker(P --(-).v--> P)/Pv is a B-module and

    L u=2 dim T(U),       [U]=[Ae]-2[Pv] in K_0(A).  (13)

If u=0, every entry of the e-th Cartan column is even, contrary to
unimodularity. The proof of (13) only uses (12): for X=Pv and
Z=ker((-).v), the sequences 0->Z->P->X->0 and 0->X->Z->U->0 give
0->T(U)->U->F(U)->0, and (6) gives the identity.

Finally suppose J_R^2=0, g=dim J_R and Delta=g+1. Choose a basis
t_1,...,t_g of J_R and put

    P=Ae, X=PJ_R,
    Z=ker(P^g -> X),    (a_i) |-> sum_i a_i t_i,
    U=Z/X^g.

Here superscripts g denote direct sums. At the deleted vertex both Z
and X^g have value J_R^g, so U is a B-module. If W_0=Tor_2^A(B,X),
the same long exact sequences give

    F(U)=W_0^g,
    0 -> T(U) -> U^g -> W_0 -> 0.

Thus

    (L+(g^2-1)I)u=Delta dim T(U),
    [U]=g[Ae]-Delta[X].                              (14)

In coordinates, u_i=g dim e_iP-Delta dim e_iX. This vector is nonzero:
if a right R-module M has top dimension a and radical dimension b,
the corresponding coordinate is ga-b, precisely the kernel dimension
of a projective cover R^a->M. Its vanishing makes M free, and vanishing
at all vertices would make the e-th Cartan column divisible by Delta.

We use also the elementary local classification from Section 8 of the
preceding note. If k is algebraically closed and dim HH_0(R)<=3, then R
is one of:

- k[t]/(t^N), 1<=N<=3;
- the three-dimensional algebra with two-dimensional square-zero radical;
- a four-dimensional algebra with radical layers (1,2,1), whose degree-two
  multiplication form has nonzero alternating part.

In the last case an element v satisfying (12) exists; an analogous
element exists in R^op. Briefly, HH_0 dimension three and two radical
generators force J_R^2=[R,R], with dim J_R^2/J_R^3<=1. If this layer
is nonzero, an isotropic vector v for its nonsymmetric binary product
form can be chosen with a nonzero right column. Associativity then
kills the third radical layer. Right multiplication by v has image and
kernel both of dimension two. Apply the same argument to the opposite
form for the other side. This is the exact classification proved there;
no classification of corners with HH_0 dimension four is assumed below.

## 3. The four quotient possibilities

The peak identity and the earlier zero-slack exclusion leave exactly

    I:  (m,n,a,h,c,delta)=(2,2,1,1,0,1),
    II: (m,n,a,h,c,delta)=(2,2,2,1,1,0).              (15)

In pattern I the quotient has arrows x:p->q and z:q->p. Its two
retained self-relation spaces have dimension one each. The quadratic
trace surjection requires at least one of their quadratic projections
to be nonzero. Killing either quadratic cycle also kills every path of
length three, and nilpotence removes any higher tails. Therefore B is
one of

    B_5=k(x,z)/(xz),       B_4=k(x,z)/(xz,zx),         (16)

or the version of B_5 with zx=0. Passage to the opposite algebra and
exchange of p,q turns that last version into B_5 while preserving (4).

In pattern II the two self-relation projections are complementary under
cyclic rotation. Choose x,y:p->q and z:q->p so that their quadratic
terms are xz and zy. These kill all length-four paths. Again nilpotence
removes higher tails of the quadratic relations. The only remaining
cubic path is yzx. The one retained off-diagonal relation either kills
it or projects to zero. Hence B is exactly one of

    B_8=k(x,y,z)/(xz,zy),
    B_7=k(x,y,z)/(xz,zy,yzx).                         (17)

Their right-projective-row Cartan matrices and their last targets N are

    quotient    C_B                 N
    B_5         [[1,1],[1,2]]       Q_qq
    B_4         [[1,1],[1,1]]       Omega^3_(B_4^e)(B_4)
    B_8         [[2,3],[1,2]]       Q direct_sum Q
    B_7         [[2,2],[1,2]]       Omega^3_(B_7^e)(B_7).

B_5 has global dimension two and B_8 has global dimension three, as
their simple resolutions show. For B_5, the unused self-relation at q
is the excess summand G. For B_8, its third bimodule syzygy is Q and
the unused off-diagonal relation gives a second Q. In B_4 and B_7,
all retained degree-two multiplicities are minimal. The four cases now
require separate maps theta; the earlier argument with matching
resolutions alone did not cover these cases.

## 4. Exclude B_5

Here

    L=[[1,-Delta-2],[0,-Delta]],
    dim HH_0(B_5,N)=dim e_qB_5e_q=2.

Since HH_1(B_5)=0, (9) bounds dim HH_0(R) by three. The classification
in Section 2 is therefore exhaustive.

If R=k, every map Q->Q_qq has generator image in
x tensor span(e_q,zx). It misses the left top, so e_qK!=0. The map
theta tensor K has source dimension 2d dim e_qK and target dimension
3 dim e_qK. Here d=4; it cannot be injective. This contradicts (10).

For a cyclic R with N>=2, the q-coordinate of (11) gives u_q=0.
Since N=Q_qq, both T(U) and T(V) depend only on their q-components,
and hence vanish. The p-coordinate then gives u_p=0, a contradiction.
Exactly the same argument with (13) excludes the four-dimensional
corner admitting (12).

For the three-dimensional square-zero-radical corner, (14) gives

    [[4,-5],[0,0]]u=3 dim T(U).

Thus T(U)_q=0. But at the q-coordinate every map Q->Q_qq has image
in k(zx) tensor e_qU, inside span(e_q,zx) tensor e_qU: left
multiplication by z changes its generator image x tensor b to zx
tensor b. Surjectivity at this coordinate forces e_qU=0. Then T(U)=0
and u_p=0, again contradicting Section 2. This excludes B_5 and its
opposite variant.

## 5. Exclude B_8

Now N=Q^2 and

    L=[[1,-2(Delta+1)],[0,-Delta]],
    dim HH_0(B_8,Q)=1.

Again dim HH_0(R)<=3. If R=k and K=0, (10) gives det C_A=det C_B=1.
Otherwise e_qKe_p!=0. To see this, the radical of

    End_(B_8^e)(Q)=k[u_0,v_0]/(u_0^2,v_0^2)

annihilates the one-dimensional (q,p)-corner of Q. If the scalar matrix
of theta:Q^4->Q^2 had full rank two, theta would split onto Q^2 and
K would vanish. Therefore its cokernel on that corner is nonzero.
It follows that theta tensor K has a larger source than target, and
F(K)!=0, contradicting (10).

The negative q-entry of L excludes cyclic corners and the four-dimensional
corner exactly as in Section 4: after u_q=0, the target Q^2 tensors to
zero and the remaining coordinate forces u_p=0.

For the three-dimensional square-zero-radical corner, (14) gives

    [[4,-8],[0,0]]u=3 dim T(U).

The trace bound is saturated: HH_0(R) has dimension three and N has
trace dimension two. Thus HH_0(K) has dimension two and the trace map
of theta is zero. For End(Q) displayed above, this says that every
entry of theta lies in its radical. At the q-coordinate these entries
act through the radical of e_qB_8e_q=k[zx]/((zx)^2). Consequently
T(U)_q=0 forces e_qU=(zx)e_qU, hence e_qU=0. The first coordinate
again gives u_p=0. Thus B_8 is impossible.

## 6. Exclude B_4, and hence pattern I

Write r_p=xz and r_q=zx for formal relation generators in the degree-two
bimodule term. Its third syzygy M has generators

    g_pq=x r_q-r_p x,       g_qp=z r_p-r_q z.

Its basis is g_pq,g_qp and their two independent radical products; the
relations include

    z g_pq=-g_qp x,       g_pq z=-x g_qp,

and all further radical products vanish. Thus M is the invertible
twisted regular bimodule associated to the automorphism exchanging p,q
and sending x to -z and z to -x. In particular, for any left module W,

    dim(M tensor_B W)=(w_q,w_p),    dim HH_0(B,M)=1.   (18)

Here HH_1(B)=1. For example, relative to k e_p direct_sum k e_q,
the normalized degree-one Hochschild chains have basis z tensor x,
x tensor z and zero boundary. The degree-two boundaries span their
sum, so the quotient has dimension one. Consequently t=2 in (9).

The space of maps Q->M is e_pMe_q=k g_pq. Therefore theta is either
zero or has image B g_pq B. In the latter case its cokernel is the
one-dimensional bimodule supported at (q,p). Its trace is zero, so
(9) forces dim HH_0(R)=2. Hence R is the dual-number algebra and
Delta=2.

For this nonzero-map case, (6) gives

    T(W)=S_q^(w_p-rank(x:e_qW->e_pW)),
    L=[[1,-Delta-2],[1,-Delta-2]].                   (19)

Apply (13) to the dual-number generator. Its p-coordinate says
u_p=4u_q; its q-coordinate then says T(U)_q=0. Equation (19) gives
u_p=rank(x)<=u_q. Thus u=0, a contradiction.

If theta=0, then K=M and (9) gives 2<=dim HH_0(R)<=3. For a cyclic
corner, (11) and (18) give L u=2(u_q,u_p). The two equal rows of L
force u_p=u_q, and their negative row sum forces u=0. The same argument
with (13) excludes the four-dimensional corner. For the remaining
three-dimensional square-zero-radical corner, (14) reads

    [[4,-5],[1,-2]]u=3(u_q,u_p).

Its second coordinate gives u_p-2u_q=3u_p, impossible for nonzero
nonnegative u. This excludes B_4, completing the exclusion of pattern I.

## 7. The third bimodule syzygy of B_7

Only pattern II with B=B_7 remains. Its bases at the two right projectives
are

    e_pB: e_p,x,y,yz;       e_qB: e_q,z,zx.

In particular det C_B=2, so finite global dimension is impossible.
The degree-two bimodule term has formal relation generators

    r_1=xz,       r_2=zy,       r_3=yzx.

The third syzygy M is generated by

    g=x r_2-r_1 y       at (p,q),
    g_q=z r_3-r_2 zx   at (q,q),
    g_p=r_3 z-yz r_1   at (p,p).                     (20)

For explicit calculations put

    b=g zx=-x g_q,      c=yz g=g_p y,
    t=y g_q,            u=g_p x,
    f=yz r_3 zx.

The following cornerwise list is a basis:

    (p,q): g,b,c,t,u,f;
    (p,p): g_p,g z,c z,t z;
    (q,q): g_q,z g,z b,z u;
    (q,p): g_q z=z g_p, z g z.                       (21)

One can verify (21) directly inside Q_pp r_1 direct_sum Q_qq r_2
direct_sum Q_pq r_3. Each listed vector is a syzygy and the listed
vectors are independent by their formal-relation components. The Euler
dimension calculation for the first three bimodule terms gives

    C_M=2C_(Q_pp)+2C_(Q_qq)-C_(Q_pq)-C_(Q_qp)-C_B
       =[[4,6],[2,4]].                              (22)

Thus their sixteen independent vectors exhaust the kernel, proving the
presentation used here. This is a direct proof with the displayed basis,
not a computational certificate or a reconstruction of A.

As right modules,

    e_qM=(g_q)e_qB direct_sum (z g)e_qB,
    e_pM ~= e_pB direct_sum (e_qB)^2.                (23)

The first equality is visible in (21). The second follows either from
that basis or from right projectivity of M and its row in (22).
Consequently

    M tensor_B S_p=S_p.                              (24)

The trace space HH_0(B,M) has dimension three, with representatives

    g_p,       g_q,       g z=z g.                   (25)

Indeed the diagonal corners in (21) have eight dimensions. The four
classes c z,t z,z b,z u vanish by commuting with z (or with x,y), and
the two representatives g z,z g are identified. These are all relations:
commutators with x,y,z generate the trace relations, and substituting
(21) gives no further relation among the three displayed classes.

Also HH_1(B)=0. In the minimal bimodule complex, the degree-one trace
space has dimension four: one reverse path z for each of x,y, and two
reverse paths x,y for z. Its boundary has rank two, with image spanned
by yz,zx. The derivatives of the self-relations xz and zy give two
independent vectors in its kernel, which therefore equal the whole
kernel. Thus t=1 in (9).

Write each component of theta:Q^d->M by its generator image as

    lambda_i g+beta_i b+kappa_i c+tau_i t+nu_i u+phi_i f.

Let epsilon be the rank, zero or one, of the scalar row (lambda_i).
By (25) the induced trace map has exactly that rank. Therefore

    dim HH_0(B,K)=3-epsilon,
    dim HH_0(R)<=4-epsilon.                         (26)

For later use set eta=zx in e_qBe_q, so eta^2=0. Relative to the right
basis g_q,z g of e_qM, the q-component of theta has columns

    (nu_i eta, lambda_i+beta_i eta)^T.               (27)

This follows by multiplying its generator image by z and using (21).
For every left B-module W, T(W)_q is consequently the cokernel of the
matrix (27) acting from (e_qW)^d to (e_qW)^2. Further, (24) and
Q tensor_B S_p=0 give

    T(S_p)=S_p,       F(S_p)=0,
    L=[[2,-2Delta-4],[0,-Delta]].                    (28)

## 8. Exclude corner trace dimension at most three

First R cannot equal k. The first row in (27) has image in eta e_qB,
so e_qK!=0. After tensoring with K, the q-coordinate of theta has
source dimension d dim e_qK and target dimension 2 dim e_qK. Here
d=4, so F(K)!=0, contradicting (10).

Next suppose R=k[t]/(t^N), N>=2. The q-coordinate of (11) and (28)
forces u_q=0. Thus e_qAe is free as a right R-module. Both C_qs and
C_ss=N are divisible by N. The principal Cartan minor on q,s is -2,
because det C_A=-1 and (E_A)_pp=2. Hence N divides two, so N=2.

Apply the same argument to A^op after exchanging p and q. Its Euler
block is again (4); its quotient again has presentation (2), after also
exchanging the two forward arrows. The stable right A-module obtained
from the opposite dual-number multiplication is supported at q, whereas
the stable left A-module U above is supported at p. Call their dimension
vectors v and u, respectively. The identities in K_0 are

    [U]=[Ae]-2[X],       [V]=[eA]-2[Y].              (29)

Cartan unimodularity makes u_p and v_q odd: otherwise an entire Cartan
column or row would be even. For the tensor Euler pairing between a
right and a left A-module, finite global dimension gives

    chi(V,U)=v^T E_pair u=-v_q u_p,

which is odd. But (29) gives

    chi(V,U) = chi(eA,Ae) = Delta = 0 mod 2.

This contradiction excludes every cyclic R.

The same parity argument has a useful stronger form. If R admits an
element satisfying (12) and R^op admits such an element, (13) and the
negative q-entry in (28), on the two sides, give exactly the supports
used above. The identities (29) still hold. Exactness of the square-zero
map on R makes Delta even, so the same contradiction applies. The two
elements need not be equal. In particular this excludes every
four-dimensional corner in the small-trace classification of Section 2.

For the three-dimensional square-zero-radical corner, (14) and (28) give

    [[5,-10],[0,0]]u=3 dim T(U).

Thus T(U)_q=0. The first row of (27), regardless of the lambda_i,
has image in eta e_qU. Projection onto its first target coordinate
modulo eta e_qU forces e_qU=eta e_qU, and hence e_qU=0. Now U is
S_p^(u_p), and (28) gives T(U)=U. The p-coordinate reads 5u_p=3u_p,
so u=0, a contradiction.

All corners of trace dimension at most three have now been excluded.
Combining this with (26) proves

    dim HH_0(R)=4,       epsilon=0.                  (30)

In particular every lambda_i vanishes: the component along the cubic
overlap g=x r_2-r_1 y is zero in each column of the actual last map.
Since [R,R] is contained in J_R^2 and R is not cyclic, (30) also proves
2<=dim J_R/J_R^2<=3.

## 9. Exclude a square-zero radical in the remaining corner

If J_R^2=0, equation (30) makes Delta=4 and g=3. In (14), the
q-coordinate of L+8I is four, so

    dim T(U)_q=u_q.                                 (31)

All lambda_i vanish. Thus every entry of (27) is a scalar multiple
of eta. Its image on (e_qU)^d lies in (eta e_qU)^2, so its rank is at
most 2 rank(eta|e_qU), which is at most u_q because eta^2=0. By (31)
its target dimension 2u_q and cokernel dimension u_q force both
inequalities to be equalities. Hence u_q is even.

The K_0 identity in (14) reads [U]=3[Ae]-4[X], so u is congruent
modulo two to the e-th Cartan column. Since u_q is even and u_s=0,
unimodularity makes u_p odd. Apply the same reasoning to A^op with
the vertex exchange already described. It produces a right module V
whose vector v has v_p even and v_q odd, and whose K_0 class is
congruent to [eA] modulo two.

Consequently chi(V,U) is congruent to chi(eA,Ae)=Delta=4 modulo two.
On the other hand,

    E_pair=[[2,-8],[-1,2]]

makes v^T E_pair u odd. This contradiction proves J_R^2!=0 and
finishes (3).

## Remaining scope

The entire first pattern of (15), and every finite-global-dimension
ordinary quotient at excess three, are now excluded. The remaining
case is exactly (1)--(3), with the terminal-map restriction (30).
No upper bound on dim R or dim A follows here from dim HH_0(R)=4.
In particular, this is not a finite enumeration in disguise.

The unresolved step in this branch is to decide whether the retained
complex over B_7 and a corner satisfying (3) can be compatible with
finite projective resolutions over A. Larger peak excess and the
peak-unit-minor branch also remain, as does the unrestricted (2,4)
target. No counterexample search or algebra computation was performed.

## Canonical implications

- Strengthen Claim 65 at excess three to the unique pattern (1), the
  exact singular quotient (2), and the corner conditions (3).
- Replace the two-pattern opportunity in ACTIVE.md with the remaining
  B_7 compatibility problem and its last-map restriction.
- Keep both whole-cell goals open and the persistent goal active.

## Dependencies

- [Quadratic peak traces](2026-10-01-235030-quadratic-traces-at-rank-three-peaks.md):
  the peak identity and the projected quadratic-relation constraints.
- [Primitive-corner traces](2026-10-02-002716-extremal-peak-quotient-forces-dual-number-corner.md):
  equation (7), its Tor identification, cyclic rotation on traces and the
  convention for minimal bimodule resolutions.
- [Cyclic-corner obstruction](2026-10-02-004835-cyclic-corner-obstruction-excludes-peak-excess-two.md):
  the preceding excess exclusions, multiplication-complex identities,
  and the small-trace local classification.
- The Keller mixed-complex theorem remains the source-checked literature
  ingredient inherited through those notes; no new literature assertion
  is used here.
