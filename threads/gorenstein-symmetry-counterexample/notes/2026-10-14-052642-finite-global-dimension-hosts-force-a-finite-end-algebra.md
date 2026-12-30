# Finite-global-dimension hosts force a finite end algebra

Date: 2026-10-14T05:26:42+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: ordinary finite-dimensional algebras over a field k; right modules
unless another side is displayed. No GSC counterexample is constructed.

## 1. A stronger restriction on the endomorphism construction

Let U_A be a nonzero finite self-orthogonal module and set E=End_A(U),
with composition multiplication and its natural left action on U. Suppose

    n=gl.dim A<∞,
    d=pd(U_A),
    t=id(_E U)<∞.

Then

    gl.dim E ≤ d+t.                                   (1)

In particular this route cannot give a GSC counterexample from a finite-
global-dimension host, even WITHOUT summand excess or a rank-based
opposite obstruction. This strengthens the finite-global-dimension part
of [claim82](2026-10-10-153708-pretilting-endomorphism-transfer-and-finite-id-host-obstruction.md),
whose finite-right-regular-id hypothesis by itself only gave a rank bound.
We do not extend (1) to a merely one-sided finite-id host.

Here self-orthogonal means Ext_A^i(U,U)=0 for every i>0. Finite-dimensionality
of E is automatic. The assertion uses no separability of A/rad A over k.

## 2. Strong generation and an elementary ghost bound

For a triangulated category write <G>_m for the objects obtained by at most
m extension factors from finite sums, shifts, and summands of G. Thus
<G>_1=add{G[i]:i∈Z}. We use two facts, with proofs to fix their scope.

### 2.1 A finite-global-dimension algebra strongly generates by its regular module

For gl.dim A=n,

    Perf(A)=<A>_(n+1).                                (2)

Indeed, for a bounded-cohomology complex X choose projective covers of
its finitely many cohomology modules. Projectivity lifts these covers to
maps from the corresponding shifts of projectives into X. Their sum
P_0→X is surjective on every cohomology group. In the triangle

    X_1→P_0→X→X_1[1],

H^i(X_1) is the first syzygy of H^i(X). Repeating n times gives X_n whose
cohomology is projective in every degree. Lifting its cohomology classes
splits X_n as the finite direct sum of these shifted projective modules.
The n triangles give (2).

### 2.2 Uniform generation of Perf(E) bounds global dimension

For any finite-dimensional algebra E,

    Perf(E)=<E>_N  ==>  gl.dim E≤N-1.                  (3)

A morphism in D(E) inducing zero on all cohomology is an E-ghost. An
N-fold composite of ghosts out of an object of <E>_N is zero. This follows
by induction on extension factors: a ghost kills every map from a shift
of a projective, and the induction factors a partial composite through the
last extension factor. Finite sums and summands preserve the conclusion.
Targets of these ghosts need not be perfect.

If a finite module M has projective dimension at least N, or infinite
projective dimension, take the length-N initial segment of a minimal
projective resolution and let

    P=[P_N→...→P_0]

in degrees -N,...,0. Compose its augmentation P→M with the connecting
maps of the first N syzygy sequences:

    P→ΩM[1]→Ω²M[2]→...→Ω^N M[N].                     (4)

These are N ghosts. For the first one, the only possible cohomology of P
is in degrees 0 and -N. The degree-zero target cohomology is zero; when
N=1, the map on bottom cohomology is also zero because it restricts the
resolution differential to its kernel. The later maps have source and
target concentrated in different degrees.

The composite (4) is represented in degree -N by the surjection
P_N→Ω^N M. It would be null-homotopic exactly if this surjection factored
through P_N→P_(N-1) by a map P_(N-1)→Ω^N M. Such a map splits the
inclusion Ω^N M→P_(N-1). Its quotient Ω^(N-1)M would then be projective,
contrary to the chosen projective dimension of M. Thus (4) is nonzero.
Since P is perfect, this contradicts <E>_N and proves (3).

This argument applies to every finite module; for a finite-dimensional
algebra it bounds global dimension. It does not infer global dimension
from a bound on projective dimensions of only the modules already known
to have finite projective dimension.

## 3. Proof of the end-algebra theorem

The natural functors on right modules are

    F=-⊗_E^L U,
    G=RHom_A(U,-).

Self-orthogonality and ordinary module concentration identify the ACTUAL
adjunction unit E→RHom_A(U,U) with an isomorphism. Hence F is fully
faithful on Perf(E), its image lies in Perf(A), and GF≅Id there.

A finite injective coresolution of A_A has length at most n. Applying G
represents G(A) by a complex in degrees 0,...,n whose terms belong to
add(DU): for an injective right A-module I, RHom_A(U,I)=Hom_A(U,I), and

    Hom_A(U,DA)=DU.

All maps retain their right E actions. The assumption t=id(_E U) says
pd((DU)_E)=t. Replacing the terms by bounded projective resolutions, or
successively totalizing their finite projective cone models, gives a
projective E-model for G(A) in degrees [-t,n]. Its cohomology above d
vanishes because pd(U_A)=d. Cancelling split surjections at the upper end
therefore reduces it to degrees [-t,d]. In particular

    G(A)∈<E>_(d+t+1),       G(Perf A)⊂Perf E.          (5)

For any X∈Perf(E), (2), (5), and GF(X)≅X give

    X∈<G(A)>_(n+1) ⊂ <E>_((n+1)(d+t+1)).             (6)

Section 2.2 proves that E has finite global dimension. The displayed
argument gives a preliminary numerical bound

    gl.dim E ≤ (n+1)(d+t+1)-1.

To sharpen it, use the actual regular coresolution from claim82:
applying Hom_A(-,U) to a length-d projective resolution of U gives

    0→E→Hom_A(P_0,U)→...→Hom_A(P_d,U)→0,

with every later term in add(_E U). Thus id(_E E)≤d+t.
For an algebra of finite global dimension, this regular injective dimension
equals global dimension. Explicitly, if a finite left module has maximal
projective dimension g, the last term in its minimal projective resolution
gives Ext_E^g(M,E)≠0: a map from that term onto a projective summand of E
which hits its top cannot factor through the radical preceding differential.
Hence g≤id(_E E), and the reverse inequality is immediate. This proves (1).

The strong-generation argument is the new step. It rules out every input
with gl.dim A<∞ satisfying the mixed hypotheses, not only oversized ones.
It does not show that arbitrary finite-pd self-orthogonal U has finite
endomorphism-side injective dimension.

## 4. Why keeping the Wakamatsu structure does not repair a known bad host

There is a second restriction on the attempted replacement of the natural
endomorphism action. Let _E U_A be faithfully balanced and self-orthogonal
on BOTH sides, as for the Wakamatsu inputs under consideration. If

    pd(U_A)=d<∞,       id(_E U)=t<∞,

then

    id(_E E)≤d+t,       id(_A A)≤d+t.                 (7)

The first inequality is claim82. For the second, apply the same argument
to the right E-module DU. Its projective dimension is t, its endomorphism
algebra is A by faithful balance, and the injective dimension of the
natural left A-module DU is d. Its self-orthogonality is the dual of
that of _E U. These are actual sides and actions, not an interchange of
injective dimensions on the original side.

This is the mixed four-corner mechanism already used in the Wakamatsu
route, restated here as a construction constraint. In particular a host
whose LEFT regular injective dimension is already known to be infinite
cannot support such a repair while faithful balance and left self-
orthogonality are preserved. This applies to the hosts B_n of the
[cosyzygy-monomorphism family](2026-10-10-145831-mixed-wakamatsu-dimensions-and-cosyzygy-monomorphism-lifts.md),
which have two infinite regular dimensions. Their finite pd and id on
the original module side do not help with the mixed condition.

In the special case t=0, faithful balance makes the source-side finite
bound especially transparent. After a Morita replacement accounting for
multiplicities, an injective _E U has the form D(eE), and A=eEe. It
contains DA as a right A-summand, so id(_A A)≤pd(U_A)=d. If e is not
full, the regular coresolution above puts DE in thick(eE); the
[proper-support theorem](2026-10-10-165910-regular-support-descent-and-zero-pairing-bridge-obstruction.md)
then makes the smaller source corner A itself a GSC counterexample.
If e is full, A is Morita equivalent to E. Thus an injective, balanced
endomorphism-side repair does not bypass the original source's regular
finiteness problem.

No new Wakamatsu counterexample or independent audit of the inherited
family is asserted in this section.

## 5. A remaining singular-host modification, with its actual actions

A different next possibility is to DROP the Wakamatsu requirement by taking
a proper summand of the inherited finite-pd self-orthogonal module. This
section specifies the data and the first obstruction to test; it does not
establish the missing finite side.

Use the notation of the inherited family: Γ=End_S(S⊕N), W=Hom_S(S⊕N,S),

    0→C_n --u_n--> I^n --π_n--> C_(n+1)→0,
    B_n=[[Γ,0],[C_n,k]],
    Y=(I^n,k,u_n).

Choose a nonzero proper idempotent e∈End_Γ(W)=S, and put W_e=eW and

    U_(n,e)=jW_e⊕Y,
    E_(n,e)=End_(B_n)(U_(n,e)).                        (8)

These are finite ordinary data as soon as the established source S,N and
e are chosen. As a direct summand of the old module, U_(n,e) is
self-orthogonal and has projective dimension n+1, because Y is retained.
No faithful balance or left self-orthogonality is assumed after the deletion.

Let f select Y in E_(n,e). Its four corners and actions are explicit:

    eEe=End_Γ(W_e),
    fEe=Hom_Γ(W_e,I^n),
    eEf=Hom_Γ(C_(n+1),W_e),
    fEf={(a,λ)∈End_Γ(I^n)×k : a u_n=λ u_n}.           (9)

An element of eEf acts as gπ_n:I^n→W_e. The pairings are actual
composition:

    (g,v) ↦ gπ_n v,
    (v,g) ↦ (v gπ_n,0).

The diagonal actions are the corresponding compositions; a in fEf induces
its actual map on C_(n+1). Thus (8) is not just a list of dimension vectors.
Equivalently E_(n,e) is the corner selecting jW_e⊕Y in the old end algebra.

The natural left E_(n,e)-module U_(n,e) contains its new-vertex component
k_f as a direct summand. Consequently finite id(_E U_(n,e)) requires
finite id(_E k_f), or equivalently finite pd((Dk_f)_E). The latter right
simple has the exact first presentation

    0→Hom_(B_n)(U_(n,e),jI^n)→fE→Dk_f→0.             (10)

The injection is induced by jI^n→Y, and the surjection takes the scalar
new-vertex component. Thus the first kernel is an actual module with
composition action. It is not asserted projective after deleting summands.

The old bound findim_R(E_n)≤2 used I^n∈add(W), projective restriction to
S, and factorization of every scalar-zero Y-endomorphism through that
whole W. These facts do not automatically survive replacement by W_e:
I^n may not lie in add(W_e), the restricted cross-module over eSe may be
nonprojective, and scalar-zero endomorphisms need not factor through W_e.
Neither that finitistic bound nor the old natural-module infinity proof
may be transferred to this corner without checking those conditions.

If I^n DOES belong to add(W_e), however, the same argument applies in
full. The symmetric corner eSe receives projective restrictions of both
kinds of E_(n,e)-projective; the quotient is k and (10) gives pd(k)≤1.
Evaluation from the corner then gives findim_R(E_(n,e))≤2. This excludes
asymmetry in the finite-LEFT orientation supplied by the mixed transfer.
Indeed, if its left regular id is finite, every right injective has finite
pd. All cosyzygies of the right regular module consequently have finite
pd, hence pd at most the finitistic bound f. Dimension shifting through
an injective coresolution makes its extension at stage f split, so the
right regular id is finite as well. A successful finite-left transfer must
therefore omit a projective-injective type occurring in I^n.

This is a HANDED restriction. A finite right finitistic dimension does not
by this argument exclude the opposite orientation, with finite right
regular id and infinite left regular id. No such opposite-side example
is established here either.

Conversely, escaping that particular proof is not evidence of finite
injective dimension. No idempotent e for which all natural-module
injective resolutions terminate is currently certified. An independent
opposite obstruction would still be needed if that finite side were found.
The family is a provisional next construction, not a completed goal task.

## 6. The full cosyzygy endpoints actually have two infinite regular sides

Before deleting summands, put T=T_n=jW⊕Y and E=End_(B_n)(T), and let f
select Y. The earlier note proved findim_R(E)≤2 and id(_E T)=∞. We can
now prove the stronger endpoint statement

    id(E_E)=id(_E E)=∞.                               (11)

First the LEFT simple k_f has an explicit infinite minimal projective
resolution. The exact sequence

    0→Q→Y→jC_(n+1)→0,       Q=(C_n,k,Id),

and injectivity over Γ of W and I^n give

    0→Hom(jC_(n+1),T)→Hom(Y,T)→Hom(Q,T)→0.

Here Hom(Y,T)=Ef and Hom(Q,T)=k_f, with their actual left E actions.
Apply Hom_(B_n)(j−,T) to the remaining injective coresolution
C_(n+1)→I^(n+1)→I^(n+2)→... . It is exact because its Γ-targets W
and I^n are injective. It splices into

    ...→Hom(jI^(n+2),T)→Hom(jI^(n+1),T)→Ef→k_f→0.    (12)

All terms before Ef are projective left E-modules, since every I^m
belongs to add(W). The last displayed differential is induced by the
actual composite Y→jC_(n+1)→jI^(n+1). It is radical: Y is indecomposable
with nonzero new-vertex component and is not isomorphic to a summand of
jW. All earlier maps are radical because the Γ-injective coresolution
is minimal, and the full embedding of add(jW) into add(T) preserves its
nonisomorphisms. Every term is nonzero: the original Γ has infinite right
regular id, and Hom from a nonzero object of add(jW) to T is nonzero.
Thus (12) is infinite and minimal, and

    pd(_E k_f)=∞,       id((Dk_f)_E)=∞.                (13)

Next use the ACTUAL injective sequence of B_n-modules from the inherited
construction:

    0→T→H(W⊕I^n)→(0,V_n)→0,

where H(Z)=(Z,Hom_Γ(C_n,Z),evaluation), and

    V_n=Hom_Γ(C_n,W) ⊕ Hom_Γ(C_n,I^n)/(k u_n).

The first summand is nonzero, so r=dim_k V_n>0. Self-orthogonality of T
makes its Hom(T,−) sequence exact:

    0→E→Hom(T,H(W⊕I^n))→(Dk_f)^r→0.                 (14)

The middle term is an INJECTIVE right E-module. To see the precise reason,
let ν_Γ be Nakayama on Γ-projectives. The symmetric-source identification
D(Γp)=pΓ for W=pΓ gives add(ν_Γ W)=add(W). For P∈add(W), the actual
coinduction/Nakayama identity is

    H(ν_Γ P)=ν_(B_n)(jP).

Consequently

    Hom_(B_n)(T,H(ν_Γ P))
       =D Hom_(B_n)(jP,T)

is E-injective: jP∈add(T), so the module inside the dual is projective
on the left. This applies to W⊕I^n and proves the assertion about (14).

If E_E had finite injective dimension, (14) would give finite injective
dimension to (Dk_f)^r, contradicting (13). Thus id(E_E)=∞. Finally,
findim_R(E)≤2 and the handed argument in Section 5 show that finite
id(_E E) would force finite id(E_E). Hence id(_E E)=∞ as well.

This proof uses the full add(W) twice: in the projective resolution (12)
and in the injectivity assertion for (14). After a proper summand deletion,
missing I^m-types can invalidate either step. Thus (11) closes the entire
original family but does not close all of (8).

## Canonical implications

Strengthen claim82 by (1), retaining its distinct finite-right-id-host rank
bound. Finite-global-dimension realization cannot supply ANY asymmetric
endomorphism transfer with the mixed hypotheses. Strengthen claim81 by
(11), with the actual infinite simple resolution and regular injective
sequence (12)--(14). For the known singular Wakamatsu hosts, a new mixed
repair cannot keep all Wakamatsu properties because (7) would already make
the host left-regular dimension finite. Record (8)--(10) only as an untested
singular-host direction with actual maps and no finite-side claim. No
computation or data/ output was produced.
