# A left top generator exposes the recurring right coefficient

Date: 2026-10-15T08:41:48+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: a general first-injective-syzygy obstruction, all nonprojective left
strings defined below, and a three-arrow two-pairing construction. The two
specified construction families have both regular dimensions infinite.
No GSC counterexample or qualifying finite regular side is obtained.

## 1. A general source projection

Over any field k use traversal-order paths. Let q>=2, let J be a nonempty
subset of {0,...,q-1}, and put

    S=k(0 --a_0,...,a_(q-1)-->1 --b-->0)/(ba_i : all i),
    I=span(a_j b : j in J),       B=S/I.

Let a left B-module L have spaces and actions

    e_0L=kp direct_sum W,       e_1L=V,
    bp=v_0!=0, bW=0,           a_iV subset W,
    W!=0, dim V>=2,
    intersection_(j in J) ker(a_j:V->W)=kv_0.            (1)

For any NONZERO finite right B-module N, take any crossed h:M->S with
image I and actual kernel K=L tensor N. Form the ordinary context
A=[[S,S],[M,S]] with its h-pairings. Then

    pd_A(bar N)=infinity,
    bar N is a direct summand of Omega_A D(Ae_v)
      whenever Ne_v!=0,
    id(_A A)=infinity.                                  (2)

A bar means upper inflation through A->B. Here e_v are the upper
idempotents; f_v denote the lower ones. Write Q_v=e_vA, P_v=f_vA,
c_i,d for the lower arrows, and g,tau for the forward bridges.
No conclusion for id(A_A) is asserted by this general lemma.

### Normalize the primitive lifts

Choose x_j in corner (f_0,e_0) with h(x_j)=a_jb. For every i,j in J,
the crossed identity says

    a_j(bx_i)=(x_j a_i)b.

Modulo V tensor Nb on the left and e_0L tensor Nb on the right, (1)
therefore puts bx_i in kv_0 tensor (Ne_0/Nb). Replace x_i by
x_i-p tensor n_i for a suitable n_i in Ne_0. After these changes,

    bx_i belongs to V tensor Nb.

Since (Nb)a_l=0 for every l, bimodule compatibility then gives
b(x_i a_l)=0. Thus every primitive right-arrow image belongs to
W tensor Ne_1. In ordinary notation the normalized relations retain

    dx_i=bx_i in V tensor Nb,
    x_i a_l in W tensor Ne_1,
    gx_i=a_i b,       x_i g=c_i d.                       (3)

This is a change of lifts inside the SAME crossed data, not a restriction
on its parameters.

### An actual map out of rad P_0

There is an A-linear map

    pi:rad P_0 -> bar N

that sends p tensor n to n, kills W tensor N, kills each normalized
x_i, and is zero on the lower ordinary coordinates. To check it, the
products entering the negative part from a lower arrow have the form
c_l(V tensor N) or c_l d M; their left factors belong to W. Products
x_i a_l also lie in W by (3). The product x_i g is lower, and forward
bridges kill K. All these products are killed by pi. On K itself,
pi commutes with the actual right B-action on N. These checks cover
all radical generators. Notice that dx_i need not be zero.

### The coefficient is in the first injective kernel

Fix v with Ne_v!=0. The left socle of Ae_v contains W tensor Ne_v
at the lower vertex f_0. In a minimal projective cover of I_v=D(Ae_v),
select a P_0 summand corresponding to a nonzero coordinate functional
on W tensor Ne_v. Extend that functional to vanish on p tensor N
and on the other vector-space components of Ae_v.

The entire right submodule p tensor N in this selected P_0 maps to
zero in I_v: multiplying it by an upper path keeps its left factor p,
and its products with forward bridges vanish. Hence it supplies an
inclusion bar N->Omega I_v. Projection of the kernel to the selected
P_0 coordinate lands in rad P_0 by minimality. Composing with pi gives
a retraction. This proves the splitting in (2), with its actual maps.

### The coefficient cannot have finite projective dimension

If N has a nonzero vertex-0 top, take an upper projective cover of
bar N. For each corresponding Q_0, the forward generator g is an
independent f_0 top vector in its kernel: radical relations among the
upper generators cannot produce its identity coefficient. Select the
resulting P_0 summand in the next minimal cover. Its negative submodule
p tensor N maps to zero because gK=0. Projection followed by pi now
shows

    bar N is a direct summand of Omega^2 bar N.

This positive syzygy return proves infinite projective dimension.

If the vertex-0 top is zero, Ne_0=Nb. All forward arrows kill N, and
splitting the b-map gives

    N=(e_1B)^r direct_sum S_1^(s-r),
    r=dim Ne_0, s=dim Ne_1.

The upper module U=bar(e_1B) always has the exact minimal sequence

    0 -> bar N^(dim V) -> P_1 --tau--> Q_1 -> U -> 0.

Indeed tau is injective on the two-dimensional ordinary lower part of
P_1 and kills exactly its negative part V tensor N. If r>0, U returns
as a summand of its second syzygy, so U and bar N have infinite pd.

Finally, if r=0, N=S_1^s and Nb=0. The normalization makes dx_i=0.
Choose v' in V outside kv_0 and a linear functional lambda on V with
lambda(v')=1, lambda(v_0)=0. There is an A-linear map

    rad P_1 -> bar N,
    v tensor n |-> lambda(v)n,       d |-> 0.

The only lower products needing a check are dx_i=0 and dK, whose left
factor is v_0. In the cover (b,tau):Q_0 direct_sum P_1->rad Q_1,
the submodule v' tensor N of P_1 belongs to the kernel. Projection
followed by this map retracts it. Thus bar N splits from Omega^2 S_1,
and S_1, hence bar N, has infinite pd. All cases prove (2).

## 2. All left strings with a nonzero reverse action

Specialize to q=2,J={1}. For every ell>=2 let L_ell have bases

    e_0L=span(p,w_0,...,w_(ell-1)),
    e_1L=span(v_0,...,v_(ell-1)),

with bp=v_0, bw_i=0, a_0v_i=w_i, a_1v_0=0, and
 a_1v_i=w_(i-1) for i>=1. For EVERY right B-module N and EVERY
compatible crossed lift with kernel L_ell tensor N,

    id(_A A)=id(A_A)=infinity.                           (4)

These are nonprojective left coefficients with nonzero b. They have
left dimension (ell+1,ell), but are different from claim126's
Kronecker preprojectives, on which b is zero. The ordinary dimension
is 22+(2ell+1)dim N.

For N!=0 the first infinity follows from (2). If Ne_1=0, the primitive
dg corner e_1Ee_1 is k, so claim93 supplies the other infinity. For
N=0, E is quasi-isomorphic to B. Its right Cartan matrix [[2,2],[1,1]]
has unequal rational row and column spaces; both duals are nonperfect.

It remains to prove left dual nonperfection when s=dim Ne_1>0.
Set r=dim Ne_0. If the right socle of N is sincere, claim89 would
identify a perfect left DE with E[-1], hence DB with K as left modules.
Their socles have different supports: soc(L_ell)=span(w_i) is only
at 0, while the left DB has a vertex-1 socle.

Suppose the right socle is only at 1. Then Nb=0. Put
R=rad(B e_0)=span(b,a_0b). Every map R->L_ell is a scalar multiple
of the inclusion into R_0=span(v_0,w_0). In particular it cannot
exhaust L_ell. The two-row minimal-cell argument therefore bounds
any hypothetical left model to degrees -1,0,1: a lower cell Ee_0
has B-row kernel containing R, and its second differential cannot
exhaust a nonzero sum of L_ell in a negative degree. For r=0 the
same argument uses that every such vertex-1 image lies in kv_0.
The possible shape is

    (Ee_0)^p in degree -1,
    (Ee_0)^h direct_sum (Ee_1)^q in degree 0,
    (Ee_1)^z in degree 1,       z=(2ell+1)s.

The terminal K-row is L_ell^d, d=sz-rh. If r=0, incoming B-row
vertex-1 vectors can remove at most d dimensions from its ell d
vertex-1 space. Its quotient embeds in the left DB, of vector (3,3).
This would require (ell-1)(2ell+1)s^2<=3, impossible.

If r>0, the bottom K-map is an isomorphism, so its B-row kernel is
exactly R^p. It injects into L_ell^d. Scalar row reduction of this
injection gives the quotient

    L_ell^(d-p) direct_sum (L_ell/R_0)^p.

Both L_ell and L_ell/R_0 have vertex-0 socle dimension ell:
the latter splits as S_0 plus the regular left string on v_1,...,v_(ell-1)
and w_1,...,w_(ell-1). Thus the quotient has socle multiplicity ell d
and embeds in DB, forcing d=0. Then p=q=0, and the remaining B-row
kernel R^h would have to equal DB, contrary to its socle support.

Finally suppose the right socle is only at 0. Then b on N is injective,
a_1 acts by zero, and t_0=r-s>=0. If t_0=0, b identifies e_1Ee_1
with e_1Ee_0 as left dg modules. Claim93 gives symmetry, and (2)
already supplies right nonperfection.

For t_0>0 the same three-degree window as in the
[projective-column argument](2026-10-15-065029-all-right-actions-on-projective-left-columns.md)
is valid: its bottom B-kernel is S_0^a and cannot exhaust L_ell^d,
which has a nonzero vertex-1 space. Its shape is

    (Ee_1)^a;
    (Ee_0)^a direct_sum (Ee_1)^h;
    (Ee_0)^z,       z=(2ell+1)dim soc(N)e_0 >=2ell+1.

The middle K-row gives an injection T^a direct_sum (Ne_1)^h -> (Nb)^z,
where T=Ne_0/Nb. Hence d=rz-t_0a-sh>=t_0z. If a>0 the bottom
socle cancellation forces soc(N)=Nb, so a_0:T->Ne_1 is injective;
factoring the scalar map on (Ne_1)^h gives a<=z-h<=z.
The terminal quotient embeds in DB, so its vertex-0 socle requires
ell d-a<=1. For a=0 this fails immediately. Otherwise
ell d-a>=(ell t_0-1)z>1. This proves (4).

## 3. A three-arrow construction with two independent pairings

Now put q=3,J={1,2}. Let L have left spaces span(p,w_0,w_1) and
span(v_0,v_1), with

    bp=v_0, bw_i=0,
    a_0v_i=w_i,
    a_1v_0=a_2v_0=0, a_1v_1=w_0, a_2v_1=w_1.

Again EVERY right B-module N and compatible crossed lift with kernel
L tensor N gives both ordinary regular dimensions infinite. Its dimension
is 29+5 dim N. These assertions cover all primitive lifts of BOTH
pairing generators, not just diagonal or zero lifts.

For N!=0, (1)--(2) apply with W=span(w_0,w_1), V=span(v_0,v_1).
For the opposite side, the sincere-socle case is unchanged. If the right
socle is only at 1, use R=rad(B e_0)=span(b,a_0b). Its maps into L
have image R_0=span(v_0,w_0). Both L and L/R_0 have vertex-0 socle
dimension two. The preceding three-cell argument for r>0 gives 2d<=1,
then d=p=q=0 and the same final socle contradiction. If r=0, the
remaining vertex-1 dimension is at least d=5s^2, whereas the left DB
has vector (3,4). This is impossible as well.

If the right socle is only at 0 and s>0, b is injective. When r=s,
claim93 and (2) give both infinities. Otherwise t_0=r-s>0, the
three-cell K-row again gives d>=t_0z, with z=5 dim soc(N)e_0>=5.
The bottom B-kernel is now S_0^(2a), because both a_1 and a_2 are
killed by right b. Its image is supported only at 0. Hence the terminal
quotient still has vertex-1 dimension 2d and embeds in left DB, whose
vertex-1 dimension is four. Thus d<=2, contradicting d>=5.
The case s=0 follows from the primitive corner k and (2).

For N=0, E is quasi-isomorphic to B. As right B-modules,
Omega S_1=S_0 and Omega S_0=e_1B direct_sum S_1^2. Moreover
Omega D(B e_0)=S_1^2: the cover e_0B kills precisely its a_1,a_2
vectors. These actual kernels show the right dual of B is nonperfect.
Its primitive corner e_1Be_1=k gives the other side by claim93.

## 4. Concrete inputs and exploratory scope

The single-pairing length-two case with a right coefficient of vector (1,1),
a_1=1,a_0=mu,b=0, has dimension 32. Normalized lifts have dx=xa_1=0
and xa_0=(alpha_0 w_0+alpha_1 w_1) tensor y. Six GF(5) probes used
mu=0,1 and alpha=(0,0),(1,0),(0,1), through degree four.

For the three-arrow case take the right coefficient a_2=1, a_0=mu_0,
a_1=mu_1,b=0. The resulting dimension-39 contexts have normalized
bx_1=bx_2=0, x_i a_2=0, and arbitrary vectors x_i a_0,x_i a_1 in
W tensor ky. Six GF(5) probes tested zero, identity, exchanged, and
generic pairs of lift matrices through degree five. Both lists retained
two unresolved right injectives; the other two had pd one and two.

Actual summand probes then found N in Omega^2 N and Omega I_0 at the
default point of each construction. Sections 1--3 replace these bounded
observations by uniform proofs. No inference of infinity from a finite
prefix is used, and no numerical claim beyond the listed scopes is made.

The disposable programs left_tail.py, two_pairings.py and tail_summands.py,
and their JSONL outputs, are in
.research-scratch/gorenstein-symmetry-counterexample/2026-10-15-nonzero-left-reverse/.
All completed with exit zero. Engine qpa-rust 0.2.1, exact GF(5), preflight
passed. No data/ files were produced in this checkpoint.

## Canonical implications

Add the general source projection and the two uniform both-infinite families
to the claim catalog. Their nonzero left reverse action, nonprojectivity,
and independent primitive pairings do not remove the recurring coefficient.
A successful finite-side construction must avoid this actual projection;
changing the right coefficient or the lifts within these families cannot do so.
