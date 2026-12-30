# Graph-source sections and an integer left-kernel idempotent

Date: 2026-10-15T13:03:24+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: a general regular-row graph section; left regular infinity for the
entire two-parameter dimension40 family below; both infinities when its
mixing parameter is zero; and both infinities for the specified dimension44
family. The nonzero-mixing dimension40 inputs were unresolved here.

Subsequent status (2026-10-15T13:51:53+09:00): the
[persistent left-source proof](2026-10-15-135153-unpaired-matrix-projections-and-the-persistent-left-source.md)
closes EVERY γ,ε of the dimension40 family and strengthens the graph
criterion to non-scalar matrices. It does not extend the idempotent below.

## 1. A graph may survive when no coefficient summand is an eigenmodule

Use S=k(0 --a_0,...,a_(m-1)-->1 --b-->0)/(ba_i), m≥3,
B=S/(a_(m-1)b), a finite right B-module N, and regular rows

    K=w(N)⊕v(N), a_0v=w, a_i v=wΦ_i, bK=0,
    M=K⊕kx, h(x)=a_(m-1)b, h(K)=0,
    bx=v(n), xa_i=w(u_i), A=[[S,S],[M,S]].

All primitive compatibility conditions are retained. Let P_i=f_iA be
right projectives and I_1=D(Ae_1). Suppose its minimal cover is P_0^s,
where s=dim Ne_1. For a nonempty set J⊂{1,...,m-1}, assume
Φ_i|Ne_1=λ_i1 for i∈J. For each cover column, the vectors

    c_i-λ_i c_0, i∈J,                                 (1)

are independent tops of the first kernel. Indeed the lower identities
map to a basis of I_1f_0, the lower cycles multiply all c_i to zero,
and the upper negative coordinates annihilate the forward bridge τ.
Thus the next cover has the corresponding selected P_1 copies.

Let T be a finite right B-module, f_i:T→N B-linear, and π:N→T B-linear.
Suppose, for some j∈J,

    Σ_(i∈J)(Φ_i-λ_i)f_i=0, πf_j=1_T, π(n)=0.          (2)

The tuple (v(f_i(t))) in the selected negative coordinates is a genuine
section into Ω²I_1. Its differential is zero by (2). On the j-th
selected rad P_1, send v(z) to π(z) and d to zero. This is A-linear:
the only extra incoming action is dx=v(n), which is killed by π.
Set the map zero on all other projective radicals and restrict it to the
whole second kernel, which lies in those radicals by minimality.
It retracts the section. The s cover columns give orthogonal copies:

    (bar T)^s | Ω²I_1.                                (3)

Here bars mean upper inflation through A→B. No commutation of the Φ_i
is assumed. The source can be a graph across several negative coordinates,
not an eigenmodule for any one endomorphism. If bar T has infinite pd,
(3) proves id(_A A)=∞.

## 2. The two-parameter dimension40 family

Now m=3. Let N=U⊕kn, where U=e_0B/k a_2 has
p,s_0,s_1 at0 and q_0,q_1 at1, with

    pa_0=q_0, pa_1=q_1, q_i b=s_i, Ua_2=0.

The simple summand n is at0. For γ,ε∈k set

    Φ_1p=p+n, Φ_1n=n+γs_1,
    Φ_1q_i=q_i, Φ_1s_i=s_i,
    Φ_2|U=ε1_U, Φ_2n=s_0,
    n_lift=n, u_0=q_1, u_1=u_2=q_0.                   (4)

These are B-endomorphisms and Φ_2n=s_0=u_2b. All data are actual; in
particular the unpaired equality Φ_1n=u_1b is NOT a Peiffer requirement.
The redundant negative generator v(n) is dx, not a deleted action.
The ordinary dimension is40 and the projective-row matrix is

    C_40=[[4,3,4,3],[1,1,1,1],[5,2,4,3],[4,2,1,1]].

The minimal cover of I_1 is P_0². For the q_0^*,q_1^* lower generators,
w(p) supplies a_0^*,a_1^*, while x supplies a_1^*+a_2^*,a_0^*.
These span the whole upper arrow space; c_0 supplies the remaining lower
component. Apply (3) with J={2}, λ_2=ε, T=U, f_2 the inclusion and
π:N→U killing n. Then

    (bar U)² | Ω²I_1,
    Euler_right(bar U)=(3,-5,-3,5)/4.                  (5)

The nonintegral integer Euler class forces pd bar U=∞. Therefore
id(_A A)=∞ for EVERY γ,ε and EVERY field. This is not a transfer of
the injective-right-coefficient theorem: U⊕kn is a different coefficient.

## 3. The complete first LEFT injective kernel

Let I=D(f_1A) and E_0=Ae_0. Cover I by E_0^0⊕E_0^1⊕E_0^n using
v(s_0)^*,v(s_1)^*,v(n)^*. Apart from the three generator images, the
nonzero images are

    b_0↦v(q_0)^*, b_1↦v(q_1)^*,
    (a_0b)_0,(a_1b)_1↦v(p)^*, x_n↦d^*,
    v(s_0)_0,v(s_1)_1,v(n)_n↦f_1^*.

All other projective basis vectors map to zero. Its kernel H has vector
(8,1,14,11). The following is a full basis, not just a dimension profile.
Put P_j=w(p)_j, N_j=w(n)_j, S_ij=w(s_i)_j. Use hats for the
corresponding v-vectors.

    e_0: A_i=(a_i b)_n (i=0,1,2),
         Z=(a_0b)_0-(a_1b)_1,
         B=(a_1b)_0, C=(a_2b)_0, D=(a_0b)_1, E=(a_2b)_1;
    e_1: U=b_n;
    f_0: x_0,x_1, P_0,N_0,S_00,S_10,
         P_1,N_1,S_01,S_11, P_n,N_n,S_0n,S_1n;
    f_1: hat P_0,hat P_1,hat P_n,hat N_0,hat N_1,
         hat S_10,hat S_01,hat S_0n,hat S_1n,
         α=v(s_0)_0-v(n)_n, β=v(s_1)_1-v(n)_n.

The complete nonzero actions outside the c_i are

    a_i U=A_i, gx_0=C, gx_1=E,
    xA_0=S_1n, xA_1=xA_2=S_0n,
    xZ=S_10-S_01, xB=xC=S_00, xD=S_11, xE=S_01,
    dx_j=hat N_j (j=0,1),
    v(p)A_0=hat S_0n, v(p)A_1=hat S_1n,
    v(p)Z=α-β, v(p)B=hat S_10, v(p)D=hat S_01.         (6)

The c_0 action removes hats, with
c_0α=S_00-N_n and c_0β=S_11-N_n. The c_1 action is

    c_1 hat P_j=P_j+N_j (j=0,1,n),
    c_1 hat N_j=N_j+γS_1j (j=0,1),
    c_1 hat S_ij=S_ij,
    c_1α=S_00-N_n-γS_1n, c_1β=S_11-N_n-γS_1n.

Finally

    c_2 hat P_j=εP_j, c_2 hat N_j=S_0j,
    c_2 hat S_ij=εS_ij,
    c_2α=εS_00-S_0n, c_2β=εS_11-S_0n.                 (7)

Unlisted actions vanish. This table also retains the actual unresolved
γ≠0 kernel, so changing γ is not a reset of its primitive data.

## 4. An integer idempotent closes γ=0 over every field

For γ=0 define Π:H→H by the following values. It fixes

    e_0: A_0,A_1,A_2,C;          e_1: U;
    f_0: x_0,P_0,N_0,S_00,P_n,N_n,S_0n,S_1n;
    f_1: hat P_0,hat P_n,hat N_0,hat S_0n,hat S_1n,α.

In addition ΠB=ΠD=C, ΠS_11=S_00 and Πβ=α. Every remaining basis
vector maps to zero. The image basis just displayed is independent.
Equations (6)–(7) verify A-linearity for every ε. For example the
relations xD=S_11 and v(p)Z=α-β become xC=S_00 and zero; the
c_2-images of β and α both project to εS_00-S_0n.
The c_1 check uses γ=0. All coefficients of Π are0 or1, and Π²=Π.

Thus the LEFT module L=im Π, of vector (4,1,8,6), is an actual summand
of ΩI over every field. Its projective Euler coefficients are

    Euler_left(L)=(9,-7,-5,7)/4,                       (8)

using C_40^t. They are not integral, so pd L=pd I=∞. Therefore

    γ=0 ⇒ id(_A A)=id(A_A)=∞ for every ε and field.      (9)

The denominators in (5),(8) concern integral Grothendieck classes,
not division in k. No characteristic is omitted. When γ≠0 this same
Π is NOT a module map: c_1 hat N_0=N_0+γS_10 is not preserved.
The nineteen-dimensional summand must not be transferred to that case.

## 5. A failed finite-side cancellation in dimension44

For a separate attempt take N=P⊕kn_0⊕kn_1, P=e_0B. Write its top p,
arrow vectors q_0,q_1,q_2=z and cycle vectors s_0=q_0b,s_1=q_1b,
with zb=0. Crucially p a_2=z is NONZERO. Define

    Φ_1=1+F, Fp=n_0, Fn_0=n_1, Fn_1=s_1, Fq_i=Fs_i=0,
    Φ_2p=p+n_1, Φ_2n_0=0, Φ_2n_1=s_0,
    Φ_2q_i=q_i, Φ_2s_i=s_i,
    n_lift=n_0, u_i=μ_i q_i.                          (10)

These noncommuting B-endomorphisms satisfy the paired condition because
Φ_2n_0=0=u_2b. The ordinary dimension is44, with projective rows
(4,3,4,3),(1,1,1,1),(6,3,4,3),(5,3,1,1).

There was a genuine finite-side cancellation to test. The cover of I_1
is P_0³. If the μ_i are distinct, its first kernel has top (3,2,0,6).
Indeed y_i=x_i-μ_i w(p)_i generate the off-diagonal upper matrix entries
through y_i a_j=(μ_j-μ_i)w(q_j)_i. Also y_i g=C_2,i and
(c_2,i-c_0,i)d=C_2,i-C_0,i eliminate every old C_0 lower top.
The two remaining upper degree-one tops are diagonal trace-zero classes.
Thus neither the old lower P_0 source nor the obvious upper S_1 top
survives this cancellation. This was NOT a finite-side certificate.

It fails because of a coupled graph. Define θ:P→N by θ(p)=n_0 and
zero on the radical of P. Then

    (Φ_1-1)|P+(Φ_2-1)θ=0.                             (11)

Take f_1 to be the inclusion P→N, f_2=θ and π:N→P the projection.
Since πn_0=0, (3) supplies

    (bar P)³ | Ω²I_1.                                 (12)

But the actual projective-cover sequence

    0→bar N→P_0 --g-->Q_0→bar P→0

gives Ω²bar P=bar N, which contains bar P itself. Hence bar P has
infinite pd, and (12) proves LEFT regular infinity for all μ_i and fields.
No assumption that Φ_1 or Φ_2 is scalar on P was used.

For the other side, the right socle of N meets both vertices: s_i,n_j
are at0 and z is at1. The right-sincere-socle test in
[claim89](2026-10-13-171207-socle-extremes-and-the-failure-of-directional-negative-coefficients.md)
would force a left-perfect D(M→S) to be (M→S)[-1], identifying DB
with K as left modules. Their left socles differ: that of DB meets
both vertices, whereas soc(_B K)=w(N) lies only at0 since a_0v=w.
Together with the [ordinary conversion](2026-10-13-170816-finite-base-conversion-and-an-ordinary-seventeen-dimensional-model.md),
this proves RIGHT regular infinity. Thus the entire specified (10) is
excluded, not just μ=(1,2,3) over GF(5).

## 6. Exact checks and the then-remaining target

The exact source sections in (5),(12) were checked over Q, GF(2), GF(3),
GF(5), GF(7). The all-field conclusions rest on the written maps. The
integer projector Π was discovered as a rational endomorphism of the
explicit H above; its0/1 formula is valid without a field restriction.
Native QPA decomposition over Q was not available; that failed discovery
call was not used as evidence. It was replaced by the explicit idempotent.

The then-current dimension40 targets were γ=1 with ε=0 or1 over GF(5).
Their left regular dimensions are infinite by (5); the remaining right-
regular question was subsequently closed by the 135153 source projection.
Exact opposite injective probes through eight give [2,2,None,None] for
both inputs. Their actual first left injective kernel is H above; over
GF(5), each such H decomposed as one indecomposable with integral Euler
row (4,-2,1,-2). This finite-field statement is not an all-field assertion.

Small scalar-row source probes supplied no invertible Hom-basis-pair
return into the second injective kernel. That absence is not a general
nonsplitting or infinity theorem. No finite regular bound is established.

The ignored constructors are three_arrow_noncommuting.py with
context(prime=5,mix=0,paired=0), where mix=γ and paired=ε, and
three_arrow_projective_mix.py. Old defaults are preserved. The explicit
H constructor is three_arrow_noncommuting_left_kernel.py; its mix and
paired arguments must agree with those used to construct A.
No data/ files or durable computational package were produced.

## Canonical implications

Record the reusable graph-source criterion, not another catalog entry
for a closed finite-dimensional pilot. Mark every γ=0 dimension40 input
and the specified dimension44 family excluded. The γ=1 dimension40
inputs initially retained only the right-regular finite-side question;
135153 subsequently closes it. No qualifying finite regular side, GSC
counterexample or completed goal task is established.
