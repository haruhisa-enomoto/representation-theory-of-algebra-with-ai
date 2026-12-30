# Preprojective left columns with zero right reverse action

Correction (2026-10-15T08:18:11+09:00): [DB handedness and replacement arguments](2026-10-15-081811-correct-dual-dimension-vectors-and-retain-column-exclusions.md) correct the dual dimension vectors used below. The historical argument is retained here.

Date: 2026-10-15T07:15:11+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: all left Kronecker preprojective coefficients in the single-path
crossed construction below, with arbitrary right coefficient annihilated
by the reverse arrow. No GSC counterexample is obtained.

## 1. Statement and crossed data

Use traversal-order path products over an arbitrary field k. Put

    S=k(0 --a_0,a_1--> 1 --b--> 0)/(ba_0,ba_1),
    B=S/(a_1b).

For ell>=1 let L be the left B-module with spaces
U=e_0L=k^(ell+1), V=e_1L=k^ell and bases w_0,...,w_ell,
v_0,...,v_(ell-1), with

    A_0(v_i)=a_0v_i=w_i,
    A_1(v_i)=a_1v_i=w_(i+1),       bU=0.

Let N be any finite right B-module with Nb=0. Suppose h:M->S is
crossed bimodule data, with image k a_1b and actual kernel K=L tensor_k N.
Then the ordinary algebra A=[[S,S],[M,S]], with its h-pairings, satisfies
Gorenstein symmetry. If Ne_1 is nonzero, BOTH regular injective dimensions
are infinite. The dimension of A is

    22+(2ell+1)dim_k N.

Every compatible primitive lift is included. Nonzero right b-actions are
not covered. For ell=1, claim125 gives a different, stronger conclusion
allowing every right action and any number of forward arrows. For ell>=2
the left coefficient here is nonprojective.

Choose x in e_0Me_0 with h(x)=a_1b. Write M=K direct_sum kx.
Peiffer compatibility gives

    a_1(bx)=(xa_1)b=0.

Since A_1 is injective and Nb=0, bx=0. Thus the remaining primitive
actions are exactly

    xa_i=u_i in U tensor Ne_1,       bx=0,

with arbitrary u_0,u_1. These determine compatible crossed data.
There is no assumption that either u_i has been normalized to zero.

Write E=(M->S) in degrees -1,0, with negative products zero. Then
H^0(E)=B and H^(-1)(E)=K. Claim88 transfers right/left perfection of DE
to left/right regular injective finiteness of A, since gl.dim S=2.
If Ne_1=0, the primitive dg corner e_1Ee_1 is k. Claim93 gives symmetric
dual perfection, proving the theorem in that case. Henceforth set

    r=dim Ne_0, s=dim Ne_1>0, n=r+s,
    u=ell+1, v=ell.

The left socle of L is L_0^u, A_1 is injective, and
(A_0,A_1):V direct_sum V->U is surjective. Also End_B(L)=k.

## 2. Minimal-cell conventions

We use the finite minimal dg projective models obtained by cancellation
and idempotent lifting, as in
[claim124's constructing argument](2026-10-15-062926-one-missing-negative-row-and-cyclic-dual-obstructions.md).
A perfect DE has a bounded minimal cell model with highest cell degree one:
a top B-class at the highest degree cannot be hit by a radical differential,
whereas DE has cohomology only in degrees zero and one.

The cell filtration has rows B and K. Its first differential is induced
by radical S-coefficients. Its only possible further differential goes
from the B-row to the K-row two cell degrees later. Negative socle
elements in a lowest-degree cell are actual cycles. Thus a nonzero such
element cannot occur below the cohomological range.

On left models the K-row differential is 1_L tensor a linear map, so
its kernels and cokernels are sums of L. On right models it is a linear
map tensor 1_N, so its kernels and cokernels are sums of N. These are
statements about the actual bimodule K, not a replacement by dimension
vectors or by a formal dg algebra.

## 3. The left dual is never perfect when s>0

If the right socle of N has a vertex-0 component, it is sincere, because
Nb=0 and s>0. The opposite version of claim89 would force a perfect
left DE to be E[-1]. It would follow that DB is isomorphic to K as
a left B-module. This is impossible: soc(DB) contains L_1, while
soc(K) is supported only at 0.

Suppose instead soc(N) is supported only at 1, and assume DE left-perfect.
If the lowest cell degree g were negative, all its cells would be Ee_0:
an Ee_1 cell has a nonzero negative right-socle cycle. Put

    R=rad(B e_0)=span{b,a_0b}.

Every outgoing radical coefficient kills the B-row copy R^p in these
lowest cells. There is no incoming differential there. Moreover
Hom_B(R,L)=0: the image of the generator b would lie in V and be
annihilated by a_1, hence vanish. Therefore the possible second
differential to a sum of L cannot kill R^p. It survives to H^g,
contrary to the cohomology of DE.

Hence g>=0. The degree-zero cells can only be Ee_0, by the same negative
socle argument. The degree-one cells can only be Ee_1, since the top of
the left module DK is supported at 1. We have a two-degree model with
p copies of Ee_0 in degree zero and q>0 copies of Ee_1 in degree one.
Its K-map is

    1_L tensor T: L tensor (Ne_0)^p -> L tensor (Ne_1)^q.

Vanishing of H^(-1) makes T injective. Its cokernel is L^d and embeds
in the left module DB. Since u>=2 while the L_0 multiplicity in
soc(DB) is one, d=0 and T is an isomorphism. If r=0, this already
contradicts q>0.

For r>0, write the B-map using its two scalar arrow matrices. Their
common kernel is zero, since a common kernel vector tensored with any
nonzero element of Ne_0 would lie in ker T. It follows that the
B-map is injective on the e_0 tops of (B e_0)^p. Its whole kernel
is exactly R^p, since both a_i annihilate R on the right.
The degree-zero cohomology would therefore give DB isomorphic to R^p,
again impossible because soc(DB) contains L_1. This proves left
nonperfection for every N under consideration.

## 4. The right dual when soc(N) has no vertex-0 part

Assume now soc(N)=L_1^s and suppose DE right-perfect. Its lowest cells
at a degree g<0 must all be e_1E, because the left socle of K is
supported at 0. Let their number be p>0, and let q be the number of
e_0E cells in degree g+1.

On the K-row the outgoing map has the form

    V^p tensor N -> U^q tensor N.

It must be injective, since its kernel would survive in degree g-1.
It must also be surjective: all of the target U is left socle, so its
cokernel is closed, and there is no possible incoming second differential
from cell degree g-1. Thus vp=uq, and in particular p>q.

On the B-row, the vertex-0 part of (e_1B)^p is spanned by b. Only the
a_0 coefficient can have nonzero product with b, since a_1b=0 in B.
The map into (e_0B)^q therefore has a kernel containing L_0^(p-q).
There is no incoming B-row boundary. The further differential has target
a sum of N, and Hom_B(L_0,N)=0. A nonzero class consequently survives
in H^g, a contradiction.

All cells are therefore in degrees zero and one. Degree zero contains
only e_1E, say p copies; degree one contains only e_0E, say q copies,
because top(DK) is supported at 0. Its multiplicity gives q=un.
The K-map is injective, with cokernel N^d where

    d=uq-vp>=0.

This cokernel embeds in DB. Its socle has L_1 multiplicity sd, so sd<=1.
The B-row coker is DK, of dimension vector (un,vn). Since e_1B has
dimension vector (1,1) and e_0B has vector (2,2), the B-map has ranks
q and (ell+2)n at vertices 0 and 1. The exact degree-zero sequence
0->N^d->DB->ker(B-map)->0 gives

    3=rd+p-q,
    3=sd+p-(ell+2)n.

Subtracting yields (s-r)d=n. Together with sd<=1 and n>0 this forces
r=0, s=d=1. Then q=ell+1 and d=uq-vp forces p=ell+2. The first
displayed equation becomes 3=1. Right perfection is impossible.

## 5. Two vertex-zero simples have infinite projective dimension

We need an ordinary obstruction for the remaining right coefficients.
Use upper projectives Q_i=e_iA, lower projectives P_i=f_iA, and their
simples S_i,F_i. Write c_i,d for the lower copies of a_i,b and
g:e_0->f_0, tau:e_1->f_1 for the forward bridges. The relevant
relations are

    gc_i=a_i tau, tau d=bg, gx=a_1b, xg=c_1d, dx=0.

Negative K-products with a forward bridge vanish. All negative paths
starting at f_0 are generated by c_0,c_1, since (A_0,A_1) is surjective.
Thus rad P_0 has projective cover

    Q_0 direct_sum P_1^2 --(x,c_0,c_1)--> rad P_0.

Choose z_i0,z_i1 in V tensor Ne_1 with
A_0 z_i0+A_1 z_i1=u_i. The kernel contains two disjoint projective
copies Q_1, generated by

    eta_i=(a_i,-z_i0,-z_i1),       i=0,1.

Their first components give the injections: the submodules a_0Q_1 and
a_1Q_1 in Q_0 are disjoint. After quotienting by these projectives,
the remaining upper module is

    ker(A_0,A_1) tensor N = N^(ell-1).

The remaining lower generator is G=(g,0,-d). Its products satisfy

    Gx=eta_1 b,       Gc_i=eta_i tau,       GK=0,

using Nb=0. It therefore supplies a direct lower simple in the quotient.
We obtain an actual exact sequence

    0 -> Q_1^2 -> Omega^2 F_0
      -> F_0 direct_sum N^(ell-1) -> 0.                 (1)

The kernel in (1) is projective; splitting is not asserted. If F_0 had
finite pd d>=2, its quotient in (1) would have pd at most max(d-2,1)<d,
although it contains F_0. Values d=0,1 are excluded respectively by
rad P_0 nonzero and by the nonzero Q_1^2 in Omega^2 F_0. Thus pd F_0=∞.

The kernel of the cover (a_0,a_1,g):Q_1^2 direct_sum P_0->rad Q_0 is
isomorphic to rad P_0 by the assignments

    x   |-> (0,-b,x),
    c_0 |-> (-tau,0,c_0),
    c_1 |-> (0,-tau,c_1),
    k   |-> (0,0,k) for k in U tensor N.

These respect the displayed relations and xa_i=u_i; their last components
make the map injective. Both spaces have dimension 5+u n, so the map
is onto. Hence Omega^2 S_0 is isomorphic to Omega F_0, proving pd S_0=∞.

## 6. A simple summand in an injective syzygy

Suppose soc(N) has a nonzero vertex-0 part. Since Nb=0, this part splits:

    N=N' direct_sum Z,       Z=L_0^z, z>0.

Indeed Z is the common kernel of the two maps Ne_0->Ne_1, and there is
no nonzero incoming map at vertex 0. Choose an arbitrary complement.
All u_i lie in U tensor Ne_1 and so have zero Z-component.

Consider the right injective I_1=D(Ae_1). Its upper spaces have dimensions
(2,1); its lower spaces are D(U tensor Ne_1), D(V tensor Ne_1).
The maps c_i on them are dual to A_i. A projective cover has the form

    Q_0^a direct_sum P_0^(us) -> I_1,       0<=a<=2,

since A_1 is injective and hence its dual is surjective. Let H be its
kernel. Inside the upper vertex-0 space of the P_0 summands lies

    J=(U tensor Z) tensor D(U tensor Ne_1)
      = U tensor DU tensor Z tensor D(Ne_1).

It is contained in H and in soc(H), since every arrow kills Z.

We compute its intersection with rad H. Products from He_1 by b have
zero projection to J, because Nb=0. Products from Hf_0 by x also have
zero projection: constant f_0 coefficients in the P_0 summands map
isomorphically onto I_1f_0 and cannot occur in H, while c_i dx=0.
The Q_0 contributions produce ordinary a_1b paths, not J.

For the remaining products, put

    F=ker[DU direct_sum DU -> DV],
    (lambda_0,lambda_1) |-> lambda_0 A_0+lambda_1 A_1.

The P_0 part of Hf_1 is F tensor D(Ne_1). Its multiplication into J
has image given by

    gamma:F tensor V -> U tensor DU,
    ((lambda_0,lambda_1),v)
      |-> A_0v tensor lambda_0 + A_1v tensor lambda_1,

tensored with Z tensor D(Ne_1). The Q_0 parts are combinations of
a_i tau and annihilate K. These account for all radical contributions
to the upper vertex 0. The displayed image itself lies in J, so

    J intersect rad H = im(gamma) tensor Z tensor D(Ne_1).       (2)

Under the trace pairing with End_k(U), the annihilator of im(gamma)
consists precisely of T_U admitting T_V with

    T_U A_i=A_i T_V,       i=0,1.

It is End_B(L), which has dimension one over every k: the two overlapping
shift inclusions force all off-diagonal entries to vanish and all diagonal
entries to agree. Thus coker gamma has dimension one, and (2) gives

    dim J/(J intersect rad H)=zs>0.

A complement to J intersect rad H in J is semisimple, lies in soc(H),
and injects into top(H). Projection from top(H) onto its image splits
its inclusion. Consequently H has a direct summand S_0^(zs).
Section 5 proves this summand has infinite pd. Thus I_1 has infinite pd,
and the right dual of E is nonperfect by claim88.

Together with Sections 3 and 4, this proves both regular infinities for
s>0 and completes the theorem.

## 7. Consequences for construction

The proof is independent of bounded computations. It closes the previously
probed ordinary 32-dimensional regular and 47-dimensional preinjective or
preprojective right coefficients for ell=2, as well as every longer left
preprojective with zero right reverse action. Their primitive lifts do not
alter the conclusion.

The next changed input can retain ell>=2 and take N with Nb nonzero.
For example N=U_3 direct_sum e_1B, where U_3 is the uniserial chain
along a_0,b, allows bx nonzero. The identity a_1(bx)=(xa_1)b couples
the primitive lifts. This lies outside the theorem and outside claim125,
because its left coefficient is nonprojective. No finite regular side is
asserted for that input. More general coupled left factors and different
pairing images remain open as well.

## Canonical implications

Add the all-field preprojective-left exclusion to the claim catalog and
the current dg frontier. Keep claim125: it permits all right reverse actions
and all numbers of forward arrows, which are outside this result's scope.
The counterexample goal remains active and unresolved. No data/ files were
produced for this theoretical checkpoint.
