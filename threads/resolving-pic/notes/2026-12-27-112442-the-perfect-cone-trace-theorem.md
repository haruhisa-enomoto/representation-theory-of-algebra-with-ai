# One contraction with perfect cone

Date: 2026-12-27T11:24:42+09:00
Agent: Codex /root/winding, following a question of /root
Status: proved/agent. No independent audit or owner check.

Use [the cyclicity proof](2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md) for the two partial traces, cyclicity,
and their degree-zero free-factor formula. Use the filtration
calculation of /root in
[2026-12-27-104501-the-cyclic-sequence-and-the-radical-in-degree-zero.md](2026-12-27-104501-the-cyclic-sequence-and-the-radical-in-degree-zero.md).

Let A be a finite-dimensional split algebra over a field k of
characteristic zero. Let M be a finite bimodule projective on each
side and ε:M→A a bimodule map. Suppose one of the two contractions

    a=ε M,          b=M ε    from M² to M

has perfect cone over Aᵉ=A⊗ₖAᵒᵖ. For example, the kernel and cokernel
of that contraction may both have finite projective dimension as
bimodules. No splitting is needed.

**Theorem.** M⊗_A− has equal integer traces on the projective and
ordinary Grothendieck groups. In fact its two matrices have equal
nonzero spectra with multiplicities.

Below it suffices that an even syzygy of the given contraction be an
isomorphism modulo projective bimodules. For such an order m≥0 and
ℓ with (rad A)^ℓ=0, the trace equality in k holds also in positive
characteristic p>(m+2)(ℓ−1).

## Moving projective resolutions past a bimodule

Work with finite bimodules projective on each side. Tensor products
are over A, and preserve maps factoring through projective bimodules
on either side. We use the stable category modulo these maps. Fix
a bimodule-projective presentation

    0→J→P→A→0

of the unit, with augmentation π. Here J is a syzygy, not the radical.
This sequence splits separately on either side. In particular J
belongs to our category, and a syzygy of X may be taken as JX or XJ.

There is a natural stable isomorphism

    v_X:XJ→JX

induced by any comparison XP→PX lifting the identity on X. Indeed
the reversed comparison gives a stable inverse, and the choice of
comparison does not matter stably by the lifting property. Moving
X and Y successively gives the comparison for XY, so

    v_{XY}=(v_X Y)(X v_Y).

Crucially, v_J=−1. To see this choose a common lift c:P→P² for πP
and Pπ. Such a lift exists since (πP,Pπ) maps onto P×_A P and P
is projective over Aᵉ. Indeed first lift the
second coordinate via P π and then correct the first via π P on P J,
which maps onto J. On JP use c(Pπ) minus
the inclusion into P². It lands in PJ, lifts the identity on J,
and restricts to −1 on JJ.

Write Z=J^m for an even m≥0. Moving past all m copies gives

    u_X:XZ→ZX,       u_{XY}=(u_X Y)(X u_Y),       u_Z=1,       (1)

the last sign being (−1)^{m²}. These identities are stable. All
maps u_X may also be represented by actual comparisons, by iterating
chosen lifts for v_X.

We take the contraction a, reversing sides if needed. Choose m even
so that Z a is stably invertible. Indeed tensoring a projective
resolution of A obtained from the displayed presentation on the
right with an object computes a projective resolution of that object.
Thus Z a represents the map on m-th syzygies. If the kernel and
cokernel have finite projective dimension, use horseshoe resolutions
for the two short exact sequences through im a to see invertibility
in all sufficiently high syzygies. More generally the cone of a
comparison of projective resolutions is a bounded-below homological
complex of projectives. If perfect it is homotopy equivalent to a
bounded projective complex by projective comparison. Thus there is
a contracting homotopy in its sufficiently high degrees. In the
usual cone Y_n⊕X_{n−1} of a map X_•→Y_• the lower-left block of
this homotopy gives an inverse comparison up to homotopy in high
degrees. Passing to the syzygies makes the homotopy error factor
through projective terms. This proves the stated stable invertibility.

## Passing from one contraction to two

All equalities in this section are stable. Set

    X=ZM,       p=(Z b)(Z a)⁻¹ on X,      ε₀=Z ε:X→Z.

Since a(a M)=a(M a), we have Z a M=Z M a=Z b M. Hence p M=1.
Also p(Z b)=(Z b)(p M)=Z b as Z b=X ε. Thus p is idempotent
and ε₀ p=ε₀. By (1), p X=p Z M is conjugate to Z p M=1.

Split p as projection onto N in X=N⊕L, as in [the cyclicity proof](2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md). Then
L X is projective as a bimodule. The contraction α=ε₀ X:X²→ZX
is an isomorphism and

    u_X (X ε₀)=(Z p)α.

Indeed after identifying X² with Z²M² via Z u_M M, the two maps
α and u_X(X ε₀) become Z² a and Z² b respectively, using u_Z=1.
Since α intertwines X p with Z p, restriction to X N gives an
isomorphism onto Z N. But X N=N² stably. Thus the actual map
η:N→Z obtained by restriction has

    η N = u_N (N η) : N² → Z N                                (2)

stably invertible.

The numerical trace difference is additive on short exact sequences
of these bimodules and zero on projective bimodules. Indeed such
sequences split separately on each side, and an exterior projective
has equal traces. Thus the difference for X is that for M, by m
even syzygies. And the difference for L is zero because L² is
projective, as in the last paragraph of [the cyclicity proof](2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md). It remains to
prove the equality for N under (2).

## The Hochschild calculation with a shifted unit

Let H_n(Y)=HH_n(A,Y). Use the partial trace T in [the cyclicity proof](2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md) with
N as the fixed bimodule in place of M. For any finite Y projective
on both sides and f:NY→YN define

    λ_n(Y,f)=tr(T(f) on H_n(Y))−tr(ρ_{Y,N} f_* on H_n(NY)).

All λ_n are invariant under changing f by a map through a projective
bimodule. For n=0 this is (2) of [the cyclicity proof](2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md). For n>0 both correction
maps vanish separately by projective vanishing in that proof.
For h:Y→W and g:NW→YN we also have

    λ_n(W,(h N)g)=λ_n(Y,g(N h)).

Indeed the two terms use ordinary rectangular trace cyclicity with
h_* and (N h)_*, respectively, by naturality.

Take h=η, and take g to represent the stable inverse of η N followed
in the input by u_N, that is g=(η N)⁻¹ u_N. Then (2) gives

    λ_n(Z,u_N)=λ_n(N,1).                                      (3)

Also on H_n(Z) for n>0, T(u_N)=η_* T(g) and T(g)η_*=1 by (1)
of [the cyclicity proof](2026-12-27-112442-two-transfers-by-cyclicity-and-dimension-shifting.md) and stable invariance of T in these degrees. Thus
T(u_N) is a projection onto im η_*.

Apply the same calculation on the opposite side. This uses the
inverse crossing u_N⁻¹:ZN→NZ, represented by the reversed comparison,
and the other contraction N η. The counterpart of the right-hand
side of (3) is the very same number. In fact T(1) in both cases
is the identity, and rotation of the two N factors becomes its
inverse, equal to itself. Here the usual reversal on Hochschild
homology agrees with the commutator-quotient identification on
projective resolutions by dimension shifting. Reversing a tensor
of two resolutions just interchanges them with the Koszul sign,
so it conjugates rotation to inverse rotation. Likewise the
opposite-side projection on H_n(Z) has image im η_* for n>0.

To compare (3) with the transfers on H(A), start with Y₀=A and
f₀=1_N. At the r-th step use

    0→Y_{r+1}→P_r→Y_r→0,      Y_r=J^r,      P_r=J^r P.

The middle term is bimodule projective. Lift f_r:NY_r→Y_r N
at P_r via f_r P followed by J^r times a comparison NP→PN.
Restriction gives exactly the successive crossing f_{r+1} with one
more J. Thus f_m represents u_N. On the opposite side the same
coefficient sequences and reversed comparisons give u_N⁻¹.

These maps give endomorphisms of the long exact homology sequences
in both terms of λ, by naturality of T and ρ for connecting maps.
In degrees n≥1 dimension shifting identifies

    λ_n(Y_{r+1},f_{r+1})=λ_{n+1}(Y_r,f_r).

In degree zero the four terms H₁(Y_r), H₀(Y_{r+1}), H₀(P_r), H₀(Y_r)
form an exact sequence, and similarly after multiplying by N.
As λ₀ at P_r is zero this gives

    λ₀(Y_{r+1},f_{r+1})=λ₁(Y_r,f_r)−λ₀(Y_r,f_r).

For the difference between the two orientations the starting
sequence at A is precisely

    h_n=tr(d on HH_n(A)),       d=left transfer−right transfer,

since the second term in both λ's is dim H_n(N). The ending
sequences agree by (3). Consequently

    Σ_{n=0}^m (−1)^n h_n = 0,       d²=0 on HH_n(A) for n>m.    (4)

For the second assertion the transfers above degree m correspond
under the same connecting isomorphisms to the two projections on
positive H(Z) with common image. This uses that reversal is natural
in the coefficient sequences and commutes with connecting maps.

## Extracting the ordinary traces

Work in the cyclic bicomplex as in the cited cyclic-sequence note,
with d from (4). Write c_n and q_n for the traces of d on HC_n
and on im(B:HC_{n−1}→HH_n), taking negative degrees zero.
The cyclic exact sequence gives

    h_n=q_n+c_n−c_{n−2}+q_{n−1}.

Indeed the quotient of HH_n by the image of B identifies with
ker(S:HC_n→HC_{n−2}), whose cokernel in the target of S is
the next image of B. Sum with alternating signs up to m+1. By (4),
h_{m+1}=q_{m+1}=0 and so c_m=c_{m+1}.

For n=m,m+1 one has

    d^{2s} HC_n ⊆ S^s HC_{n+2s}

by the same exact sequence, since d² vanishes on all higher HH.
For sufficiently large s the right-hand side lies in the image
of HC_n of a semisimple section A/rad A→A. Here are the details
of the degree bound in the filtration argument of the cited note.
Put t=(n+1)(ℓ−1). The total radical filtration F^{t+1} vanishes
on chains of total degree n. On the reduced complex modulo this
filtration all weights are between 1 and t. The further filtration
by number of positive letters reduces to square-zero pieces with at
most t positive letters. In characteristic zero or p>t each such
letter count is invertible. The square-zero calculation in the
cited note gives zero homology in degree n+2s≥t for each piece.
Thus reduced classes have representatives in F^{t+1}, killed by
S^s. This gives the assertion for n=m,m+1 under our field hypothesis.

In odd degree m+1 the semisimple section has zero cyclic homology,
so c_{m+1}=0. In even degree m the composite

    HC_m → HC₀=HH₀ → HH₀(A/rad A)

using S^{m/2} is an isomorphism on the section and has d-invariant
kernel. Indeed the transfers preserve the radical part on HH₀.
Thus d is nilpotent on this kernel and c_m is precisely the trace
on HH₀(A/rad A). By the coordinate calculation of the cited note,
the latter is the difference of the two numerical traces for N
in k. It is zero, as claimed.

Finally in characteristic zero the same proof applies to every
tensor power of M. Use the tensor power of ε. Contracting the
first half of M^{2r} by ε^r is a composite of a followed by
unchanged right factors at each step, and hence has perfect cone.
Indeed tensoring with the powers preserves exactness and bimodule
projectives, and perfect cones are preserved by composition by the
cone triangle. The traces of all powers therefore agree as integers,
so the two matrices have the same nonzero spectrum with multiplicities.
