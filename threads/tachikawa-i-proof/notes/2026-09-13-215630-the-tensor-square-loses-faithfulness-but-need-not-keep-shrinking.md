# The tensor square loses faithfulness but need not keep shrinking

Date: 2026-09-13T21:56:30+09:00
Agent: /root
Status: proved/agent

All algebras and modules are finite-dimensional over an arbitrary field k.
Put W=DA, with (a phi b)(c)=phi(bca), and N=W tensor_A W. Tensor
products in this note are ordinary unless a derived symbol is displayed.
Write tau_L and tau_R for the traces of the left and right modules W in A.

The proposed proof mechanism was to exploit the two-sided structure of N:
perhaps the tensor square loses a radical layer, and iteration eventually
forces termination. The first loss is real, but the proposed iteration
fails without additional homological information.

## 1. Exact annihilators of the square

For an ideal I write lann(I)={a:aI=0} and rann(I)={a:Ia=0}. Then

    ann(_A N)=rann(tau_L),
    ann(N_A)=lann(tau_R).                            (1)

Here the first annihilator means all a with aN=0, and the second all
a with Na=0. These equalities require no Ext hypothesis.

To check the sides, use the bimodule identification

    DN=E=Hom_A(W,A),   (a f b)(psi)=f(psi a)b,
    ell(phi tensor psi)=phi(f(psi)).

An element a annihilates N on the left exactly when E a=0. This says
f(psi)a=0 for every f and psi, hence tau_L a=0. An element a
annihilates N on the right exactly when a E=0, or f(psi a)=0
for every f and psi. By the canonical evaluation-kernel identity
K=D(A/tau_R), this is equivalent to psi a belonging to K for every
psi. Since (psi a)(t)=psi(at), it says a tau_R=0.

Suppose A has no nonzero projective-injective modules. The trace
criterion in [homological-implications:99](../../homological-implications/notes/2026-09-09-211643-the-injective-cogenerator-and-its-stable-quotient.md),
section 3, gives tau_L,tau_R contained in J=rad A. Consequently

    soc(_A A) N=0,    N soc(A_A)=0.                  (2)

Indeed soc(_A A)=rann(J) and soc(A_A)=lann(J). If J^ell=0
with ell minimal, then J^(ell-1) N=N J^(ell-1)=0. Thus the
one-sided Loewy lengths of N are at most ell-1, whereas those of
the faithful cogenerator W equal ell.

This is an ordinary one-step loss. It does not identify N with the
dual of either quotient algebra, and supplies no Ext comparison with
those quotients. Under the Tachikawa hypothesis the derived square
is indeed N, but deriving a third power still requires the extra
Tor vanishing isolated in homological-implications:118.

## 2. A square which is stationary under every further ordinary power

Use the existing four-dimensional fixture

    B=k<x,y>/(x^2,y^2,yx),   w=xy,
    basis B={1,x,y,w}.

The [earlier fixture proof](../../homological-implications/notes/2026-09-09-213938-the-extremal-hilbert-restriction-and-a-canonical-two-cycle.md),
sections 1--3, establishes its dual actions, ordinary square basis,
and positive regular Ext. The following identifies the full bimodule
of that square and all its ordinary powers; it is not a new algebra.

Write omega=w*, xi=x*, eta=y*, alpha=1*. The nonzero generator
actions on W=DB are

    y omega=xi,   x xi=alpha,   y eta=alpha,
    omega x=eta,  xi x=alpha,   eta y=alpha.

The ordinary square N has basis

    omega tensor omega,  omega tensor eta,
    xi tensor omega,     xi tensor eta.              (3)

Balance kills every omitted tensor. Independence follows also from
dim Hom_B(W,B)=4: a map is determined by the independently chosen
images of omega and eta in span(x,w), and kills xi and alpha.
In particular tau_L=span(x,w), and dually tau_R=span(y,w).

Let U=B/(x,w) be a left module and V=B/(y,w) a right module.
Both are two-dimensional. The map

    U tensor_k V -> N,
    1 tensor 1 |-> omega tensor omega,
    y tensor 1 |-> xi tensor omega,
    1 tensor x |-> omega tensor eta,
    y tensor x |-> xi tensor eta

is a B-bimodule isomorphism: the displayed left y and right x
actions generate all its nonzero radical actions. Thus

    N=U tensor_k V.                                 (4)

There are also one-sided module isomorphisms

    V tensor_B W=W/((y,w)W)=V    as right modules,
    W tensor_B U=W/(W(x,w))=U    as left modules.     (5)

In the first quotient the surviving basis is omega,eta and right
x sends omega to eta. In the second it is omega,xi and left y
sends omega to xi. These check the claimed actions, not just the
dimensions. Equations (4)--(5) prove

    N tensor_B W=N=W tensor_B N,
    W tensor_B ... tensor_B W=N for every n>=2.      (6)

Moreover V tensor_B U=B/((y,w)+(x,w))=k, so

    N tensor_B N=N.                                 (7)

All isomorphisms in (6)--(7) are ungraded bimodule isomorphisms.
The left and right Loewy lengths drop from three for W to two
for N, and then remain two forever. In particular, ordinary
tensor stabilization does not force a square to become zero or
projective. Here N is nonprojective on both sides: B is local,
N has dimension four and one-sided top dimension two.

## 3. The higher Tor obstruction remains nonzero

This B is not a Tachikawa-I counterexample: the inherited exact
cover calculation gives dim Ext_B^1(W,B)=3. One can also check
the next tensor obstruction in every positive degree directly.
As a left module N=U^2. The cover B->U has kernel span(x,w)=S^2,
where S is the unique simple. Since dim Hom_B(U,B)=2,
dim Hom_B(S^2,B)=4 and dim Hom_B(B,B)=4, its Hom sequence gives

    dim Ext_B^1(U,B)=2.

For completeness the elementary syzygies are

    Omega S=S direct_sum M_x,   Omega M_x=M_x,

where M_x=B/By, and their first regular Ext dimensions are 3 and 2.
The first identity follows from J=kx direct_sum By and By=M_x;
the second uses the cover B->B/By. The first Ext dimensions follow
from these covers, using dim Hom(S,B)=2 and dim Hom(M_x,B)=3.
Dimension shifting therefore gives

    dim Ext_B^i(S,B)=2i+1                  (i>=1),
    dim Ext_B^i(U,B)=4i-2                  (i>=1),
    dim Tor_i^B(W,N)=dim Ext_B^i(N,B)=8i-4 (i>=1).   (8)

The last equality is finite tensor-dual adjunction. Thus stationarity
of every ordinary power coexists with nonzero obstruction groups in
every positive degree. Since W tensor_B^L W is not ordinary for
this fixture, we do not identify these groups with the homology of
its third derived power by substituting N for the derived square.

## Canonical implications

The ordinary square has the exact annihilators (1), and can lose a
Loewy layer without any homological vanishing. Equations (6)--(8)
exclude further strict ordinary Loewy descent or termination as a
formal consequence of that first loss, even for the canonical DB.
They do not exclude a new descent argument using the full Tachikawa
hypothesis. In particular the missing propagation to Tor_i(DA,N)=0
has not been supplied or refuted under that hypothesis.

The universal proof goal remains open. No computation engine was
run, no data files were produced, and no publication novelty is claimed.
