# Detecting asymmetry at the regular socle and at one right projective

Date: 2026-11-18T10:20:38+09:00
Agent: Codex /root
Status: proved/agent, without independent audit or owner check.

Let A be a finite-dimensional basic algebra over a field, with finite
n=id(_A A). Call S a regular-socle simple if S embeds in the left
regular module. Let e sum the primitive idempotents of all the
remaining left simple types. Suppose e≠0 and the right finitistic
dimension of eAe is zero. This holds in particular when a single
left simple type is missing from the regular socle.

If n=2, then id(A_A)=2 if and only if ΩS is reflexive for every
regular-socle simple S. Equivalently, it suffices to test whether
the ordinary right regular dual of Ext¹_left-A(S,A) vanishes at
each of these simples. For arbitrary finite n, symmetry holds under
the same corner hypothesis if every regular-socle simple has zero
positive regular Ext. If e=0 the left Kasch criterion already gives
self-injectivity under the standing hypothesis.

There is a second conclusion for split basic A with two simple types,
valid for all finite n. Under asymmetry there is a unique simple T
missing from the left regular socle. Write P=e_T A for its associated
right projective and Z_q(P) for the q-th minimal right cosyzygy of P.
Let c=pd Z_n(A_A)−n, so 1≤c<n. Then

    Ext^c_right-A(Z_q(P),Z_q(P)) ≠ 0    for every q≥n.              (1)

In particular at n=2 vanishing of Ext¹(Z_2(P),Z_2(P)) forces
symmetry. The test involves just one projective summand of the
right regular module on both sides of Ext.

## The first two projectives of the top Ext module

Suppose id(A_A)=∞. Set Z_q=Z_q(A_A) and
W=Ext^(n+c)_right-A(Z_n,A). By [claim 85](2026-11-18-094931-top-ext-detects-simples-of-infinite-delooping.md),
W is nonzero and is the left module of H^c of the canonical
localization, with the regular target action. Write W for the latter
bimodule when both actions are used. For every q≥n the right pd of
Z_q is d=q+c and W=Ext^d_right-A(Z_q,A) on the left.

For any finite left M the last terms P_d→P_(d−1)→P_(d−2) of a
minimal resolution of Z_q give

    Hom_left-A(W,M) = Tor_d^A(Z_q,M),
    Ext¹_left-A(W,M) embeds in Tor_(d−1)^A(Z_q,M).                 (2)

Indeed W=coker(P_(d−1)*→P_d*), where a star denotes regular dual.
A representative for a first Ext class is a map P_(d−1)*→M killing
the kernel of P_(d−1)*→P_d*, modulo maps from P_d*. It in particular
kills the image of P_(d−2)*. Under finite projective duality this
places its class in the stated Tor group with exactly the same
boundaries.

Consequently both groups in (2) vanish for every finite M of finite
Gorenstein-projective dimension. If a syzygy of M at index h is
Gorenstein-projective, then Tor_j(N,M)=0 for j>h for every finite-pd
right N. Shift along a complete projective resolution of that syzygy
until the degree exceeds pd N. Apply this with d−1>h. Also, if the
first group in (2) is nonzero, M has infinite derived delooping
level of order one. If the second is nonzero, M has infinite derived
delooping level of order two. In each case formula (3) of the
[corner bound](2026-11-18-102022-higher-delooping-and-corners-of-long-resolutions.md)
applies for arbitrarily large d.

In particular Hom(W,S)=0 for each regular-socle simple, since it
embeds in A and Hom(W,A)=0. In a minimal left projective presentation
F_1→F_0→W→0, all summands of F_0 therefore have vertices in e.
If Ext¹(W,S)=0 for all the regular-socle simples as well, the same
holds for F_1, as one sees by applying Hom(−,S) to a minimal
resolution. The dual map F_0*→F_1* is a radical monomorphism because
W*=0. Restriction on the right to e gives a radical monomorphism of
right eAe-projectives with nonzero source. Its cokernel has pd one,
contradicting the corner hypothesis. Thus at least one regular-socle
simple S satisfies Ext¹(W,S)≠0.

For this S, any embedding S→F in a finite module of finite
Gorenstein-projective dimension gives

    Hom(W,F/S) ≅ Ext¹(W,S) ≠ 0.                                    (3)

This follows from the two vanishings in (2) for F. In particular
F/S has infinite derived delooping level of order one and cannot
embed in a finite-pd module. Take F projective. Claim 85 gives
Ext^j_left-A(F/S,A)≠0 for some j>c. Since c≥1, dimension shifting
gives nonzero Ext^(j−1)_left-A(S,A) at a degree at least c. This
proves the all-n assertion about regular-socle simples of zero
positive regular Ext.

When n=2 the bimodule W is Q=Ext²_right-A(DA,A)⊗_A DA. For every
finite left Y the identity of [claim 76](2026-09-10-183117-canonical-top-ext-representability-and-grade-two-rigidity.md)
identifies Hom(Q,Y) with the cokernel of ordinary evaluation on Ω²Y
and with Hom_right-A(Ext²_left-A(Y,A),A). These identities also hold
with Q=0 in the Gorenstein case. If S embeds in a projective F,
one can use F→F/S for the first step of a projective resolution.
Thus Ω²(F/S) is stably ΩS, and projective summands have isomorphic
evaluations. Dimension shifting gives Ext²(F/S,A)=Ext¹(S,A).
Together with (3) this proves both versions of the reflexivity test,
including necessity when id(A_A)=2.

## The bimodule over a split algebra with two simples

Assume again that id(A_A)=∞, now with A split basic with two simples.
Let S be the regular-socle simple and T the other simple. The socle
is nonzero and cannot contain both, by the left Kasch criterion.
Write J=rad A. All left simple quotients of W have type T. Both
HH_1(A,W)=0 and W⊗_A W=0 hold for the actual top bimodule. For the
first identity use [claim 68, including the unit argument](2026-09-09-231446-the-localization-unit-and-the-first-nonzero-self-tor.md).
For the second, the top cohomology in degree 2c of the derived tensor
square of the localization is its ordinary top tensor square. Derived
idempotence identifies that complex with the localization, whose top
degree c is strictly smaller than 2c. In particular the right top of
W has only type DS. Otherwise (W/WJ)⊗_(A/J)(W/JW) would be nonzero.

We prove We_T≠0. Suppose We_T=0. Every nonzero right radical layer
WJ^h/WJ^(h+1) then has a bimodule expression X_h⊗_k DS. Indeed the
right action on the layer is the scalar character at S, since A is
split basic. Its underlying left module X_h is generated by copies of
W, using right multiplication by elements of J^h and passage to the
quotient. In particular Hom_left-A(X_h,S)=Hom_left-A(X_h,A)=0.
Every nonzero X_h has only T in its left top.

For any left X the Hochschild chain complex of X⊗_k DS computes
DS⊗_A^L X, by the two-sided bar resolution. Hence its degree-zero
homology is D Hom_left-A(X,S) and its degree-one homology is
D Ext¹_left-A(X,S). The radical filtration and the degree-zero
long exact sequences now give HH_0(A,WJ)=0.

The top layer X_0 is nonzero. Since its top has type T and
Hom_left-A(X_0,A)=0, one must have Ext¹_left-A(X_0,S)≠0.
Indeed if this group vanished, the first two projectives of a
minimal left presentation of X_0 would both have only vertex T.
Their radical dual monomorphism would restrict to a nonzero radical
monomorphism of free modules over the local algebra e_T A e_T,
which is impossible. It follows that HH_1(A,W/WJ)≠0. In the exact
sequence

    HH_1(A,W) → HH_1(A,W/WJ) → HH_0(A,WJ)

both outer terms vanish. This contradiction proves We_T≠0. The
left module We_T is a direct summand of W, so its top has type T.
Therefore e_T W e_T≠0. The right top calculation also gives
We_T⊂WJ, so these diagonal classes already lie in the right radical.

Finally W=Ext^c_right-A(Z_q,Z_q) with the target and source actions
induced from the regular module. This follows from the source
connecting isomorphisms in claim 85 and target dimension shifting
through the right injective resolution in the positive degree c.
The comparison maps are natural in each regular summand. Minimal
injective resolutions commute with finite direct sums, so the corner
e_T W e_T is exactly the group in (1).

## Canonical implications

Claim 87 records the regular-socle criterion and the individual
projective forced to have a self-extension in the split two-simple
case. Whether its diagonal class can actually occur remains open.
