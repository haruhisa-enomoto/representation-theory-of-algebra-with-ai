# Source cokernels close the opposite regular side

Date: 2026-10-15T00:11:42+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: left projective resolutions for ordinary flags with projective-free
source modules over a symmetric algebra. The degree-478 algebra has BOTH
regular injective dimensions infinite. No next-envelope condition or
self-orthogonality is needed for the new left-module argument.

The [parallel source-kernel proof](2026-10-14-233958-source-kernels-exclude-the-finite-gap-flag.md)
is used at its recorded evidence level, not independently audited here.
Its right-module conclusion and trace sequence are retained. The argument
below constructs the complementary LEFT-module projective presentations.

## 1. Statement and source detection

Let S be finite-dimensional symmetric over k, let M be a nonzero
projective-free finite RIGHT S-module, and write

    0→M --i→J --π→C→0

for its injective-envelope sequence. For an arbitrary idempotent e set

    P=eS⊕J,        T=eS⊕C,
    B=[[S,0],[M,k]],
    Y_flag=(J,k,i),   U=(eS,0)⊕Y_flag,   A=End_B(U).

Multiplication is composition. Let f be the new vertex and ε:A→k the
scalar action on M. For a finite right S-module Y define the LEFT
A-module

    F(Y)=Hom_B((Y,0),U)=Hom_S(Y,P),                    (1)

with postcomposition action. Unlike H(Y)=Hom_S(T,Y) in the parallel
proof, this module is not asserted to factor through A's quotient G.

Write Gen(T) for quotients of finite direct sums of T. We prove

    Y∈Gen(T)  ==>  [ pd(_A F(Y))<∞  iff Y∈add(eS) ].  (2)

In the finite case F(Y) is projective. In particular

    pd(_A k_ε)=∞.                                    (3)

If Me≠0, the right regular injective dimension is infinite as well.
Combined with the parallel proof, both regular dimensions are then infinite.

We use two elementary source facts from the source-kernel setting:
M⊂rad J, and C is projective-free. The first gives

    top C=top J,
    every simple type in top T occurs in soc P,        (4)

using symmetry of S. Thus, if Y is a nonzero object of Gen(T), a simple
quotient of Y embeds in P, giving

    F(Y)≠0.                                          (5)

This detection is asserted for Gen(T), not for all S-modules. Quotients
and direct summands of objects of Gen(T) remain in Gen(T).

## 2. The actual minimal projective presentation

Fix Y∈Gen(T) and take a minimal left A-projective cover of F(Y).
Contravariant projective Yoneda represents it by a B-map

    d:(Y,0)→U_0=(Q,0)⊕Y_flag^t,       Q∈add(eS).

Write its source component as

    d_S=(q,w_1,...,w_t):Y→Q⊕J^t.                     (6)

We do not assume that d_S is injective. Its B-cokernel is

    Z_flag=(K,k^t,bar i),
    K=coker d_S,

where bar i is induced by i^t into the J^t summands. Left exactness
identifies the cover kernel with Hom_B(Z_flag,U).

Every B-map Z_flag→Y_flag has zero new-vertex component. Otherwise its
composite U_0→Z_flag→Y_flag would have a component from a Y_flag summand
to Y_flag with nonzero scalar on M. That component is a unit: an
endomorphism of J annihilating its essential submodule M lies in
rad End_S(J). The composite would therefore be outside the radical of
the left projective Hom_B(U_0,U), contrary to minimality of the cover.

Hence every such map kills im bar i on its source component. Maps
Z_flag→(eS,0) have the same property by their defining B-square.
Set

    L=K/im bar i
     =coker[(q,πw_1,...,πw_t):Y→Q⊕C^t].              (7)

All maps Z_flag→U consequently factor uniquely through (L,0). This
identification respects the actual left A-action by postcomposition.
The resulting minimal projective presentation is

    0→F(L)→Hom_B(U_0,U)→F(Y)→0,       L∈Gen(T).       (8)

Thus the kernels stay in the family (1), but now by SOURCE COKERNELS.
No split replacement, quotient-algebra resolution, or discarded
multiplication cocycle is used.

## 3. An omitted-top quotient forces t=0 at termination

We first show that if the L in (7) belongs to add(eS), then t=0.

If J∈add(eS), every map Y→P factors through add(eS). Choosing a left
add(eS)-approximation of Y gives an epimorphism onto F(Y) from old
A-projectives only. Its minimal projective cover therefore has t=0.

Suppose instead that J∉add(eS). Put

    R_C=End_S(C),
    N_C=CeS+(rad R_C)C,
    D_C=C/N_C.                                       (9)

Here (rad R_C)C is the sum of the images of radical endomorphisms of C.
These are S-submodules. The trace CeS is invariant under R_C, so the
finite left R_C-module C/CeS is defined. It is nonzero: by (4), top C
contains a projective type omitted by e. Nakayama's lemma over R_C gives

    D_C≠0,         D_C e=0.                          (10)

Every projective-factor endomorphism of the projective-free module C
belongs to rad R_C. This follows, for example, by applying the local
endomorphism-ring criterion to its nonprojective indecomposable summands:
an invertible component factoring through a projective would split off
a projective summand.

For any Y∈Gen(T), a map Y→C factoring through an S-projective has image
in N_C. Indeed precompose with a surjection T^m→Y. On the eS summands
its image lies in CeS, and on each C summand it is a projective-factor
endomorphism, whose image lies in (rad R_C)C. Surjectivity of T^m→Y
then proves the assertion.

In (7), each πw_j factors through the S-projective J. Therefore projection
Q⊕C^t→D_C^t kills the image in (7) and induces an epimorphism

    L→D_C^t.                                         (11)

If L∈add(eS), (10) makes every such map zero. Thus t=0, as claimed.
This step replaces a next-envelope hypothesis; no assertion that all
projective-factor maps out of C factor through eS is being made.

Now assume L∈add(eS), so t=0. The cokernel of q:Y→Q is L. Since L is
S-projective, W=im q is a direct summand of Q, and hence belongs to
add(eS). The epimorphism Y→W splits, giving Y=W⊕Y'. Surjectivity of
the projective cover in (8), now induced just by q, says that every map
Y→P factors through q. Hence F(Y')=0. The summand Y' lies in Gen(T),
so (5) gives Y'=0. We have proved

    L∈add(eS)  ==>  Y∈add(eS).                        (12)

## 4. Finite projective dimension forces an old source projective

If F(Y) is projective, its minimal cover is an isomorphism. Equation (8)
gives F(L)=0, and L∈Gen(T), so (5) gives L=0. Apply (12) to conclude
Y∈add(eS).

For positive finite pd F(Y), equation (8) makes pd F(L) smaller. Induction
therefore gives L∈add(eS), and (12) again gives Y∈add(eS). Conversely,
for Y∈add(eS), (1) is an old left A-projective. This proves (2).

The actual left augmentation sequence is

    0→F(C)→Af→{}_A k_ε→0.                            (13)

Indeed the scalar-zero maps Y_flag→U are precisely the source maps
factoring through π:J→C. The module C is nonzero and projective-free,
so C∈Gen(T) but C∉add(eS). Equation (2) makes F(C) have infinite left
projective dimension, and (13) proves (3).

## 5. The opposite regular dimension

For a retained source projective Q, the parallel proof supplies the
actual right-module sequence

    0→H(Q)→Hom_S(P,Q)→(k_ε)^m→0,
    m=dim_k Hom_S(M,Q),                               (14)

whose first term is right A-projective and middle term right A-injective.
Dualizing over k gives

    0→({}_A k_ε)^m→D Hom_S(P,Q)→D H(Q)→0.            (15)

The middle term is left A-projective and the last left A-injective.
If Me≠0, symmetry guarantees a retained Q with m>0. By (3) and (15),
that left injective has infinite projective dimension. It is a summand
of a finite sum of copies of DA, so

    id(A_A)=pd(_A DA)=∞.                              (16)

The parallel source-kernel proof already gives id(_A A)=∞ under the same
Me≠0 assumption. Thus EVERY projective-free-source flag with Me≠0 has
both regular dimensions infinite, for arbitrary e. There is no remaining
n≡0 modulo 3 exception to this two-sided conclusion.

## 6. Application to the degree-478 algebra

The actual source M=M_478 is projective-free and Me≠0, as recorded in
its [minimal source resolutions](2026-10-14-212911-minimal-source-resolutions-and-full-degree-478-flag-data.md).
No changed coefficient or algebra is used. Therefore the SAME algebra
specified by the [joint-test construction](2026-10-14-205856-a-realized-higher-flag-passes-the-joint-euler-tests.md)
satisfies

    id(_A A)=id(A_A)=∞.                               (17)

Its augmentation also has infinite projective dimension on both sides.
The previous integer Euler solution, equal Cartan lattices, and absence
of an augmentation loop remain valid. They do not supply finite
resolutions. Taking the opposite of this algebra cannot rescue it.

## 7. Combining the parallel projective-addition result

The parallel [projective-addition note](2026-10-15-000832-projective-flag-additions-and-unbounded-augmentation-self-extensions.md)
proves, with explicit matrices, that

    F(S,N⊕Q,e)=F(S,N,e)⋉({}_ε k⊗Hom_S(eS⊕C_N,Q))    (18)

for a source-projective Q. The section and projection are algebra maps
preserving the augmentation. For modules inflated along the projection,
inflation and restriction along the section give split injections on
Yoneda Ext. Thus an infinite projective dimension on either side cannot
become finite after this source-projective addition. We use that result
at its stated proved/agent level, without re-auditing the bar calculation.

There is a further consequence beyond adding the particular missing
upper projective. Let now M be ANY nonprojective finite right S-module,
write M=N⊕Q with N nonzero projective-free and Q projective, and put

    A_0=F(S,N,e),       A=F(S,M,e),
    C=I_S(N)/N=I_S(M)/M.

Equation (3) for A_0 and the retract (18) imply

    pd(_A k_ε)=∞.                                    (19)

The source-kernel theorem gives infinite right A_0-pd for
H_0(N)=Hom_S(eS⊕C,N). Its right A-action is precisely inflation along
(18): the quotient action on eS⊕C is unchanged. Hence it also has
infinite right A-pd. Therefore

    I_M=Hom_S(eS⊕C,M)=H_0(N)⊕H_0(Q)

has infinite right A-pd.

Assume Me≠0. The retained-projective trace sequence (14) remains valid
with this M, without a projective-free assumption. If id(_A A) were
finite, it would force finite right pd of k_ε. The unitizer criterion
in claim99 would then give finite right pd of X=Hom_S(eS⊕I_S(M),M).
The actual restriction sequence

    0→I_M→X→k_ε^a→0,
    a=dim_k P_S(M,M),                                 (20)

would force finite right pd of I_M, a contradiction. Sequence (20) uses
only that source projectives are injective, so that projective-factor
endomorphisms of M extend across its envelope; it does not require M
to be projective-free or a next-envelope hypothesis.

On the other side, (19) and the dual trace sequence (15) give infinite
right regular injective dimension. Consequently

    M nonprojective and Me≠0
      ==> id(_A A)=id(A_A)=∞                          (21)

for every ordinary symmetric-source flag, including sources with
projective summands.

In particular EVERY source-projective addition Q to the degree-478
input has both regular dimensions infinite, not just additions containing
p_+S. The parallel note's explicit augmentation self-Ext bound (161u)^r
in degree 2r remains a stronger separate conclusion when Q contains u≥1
copies of p_+S. We do not assert that self-Ext bound for arbitrary Q.

## Canonical implications

This closes the previously undecided right regular side of the degree-478
algebra. It is excluded in BOTH orientations, not only from the intended
finite-left construction. More generally the same holds for all recorded
positive-cosyzygy flags with the fixed retention and arbitrary allowed
coefficient additions: their source modules are projective-free and
have nonzero retained components.

The proof gives left-module projective presentations with actual source
cokernels, complementing rather than rechecking the parallel right-module
argument. Combining it with the parallel split-extension result also
excludes all source-projective additions whenever the nonprojective M has
Me≠0. It produces no QPA computation or data/ file and does not infer
unbounded self-Ext from infinite projective dimension. The goal remains
open, and no counterexample task is complete.
