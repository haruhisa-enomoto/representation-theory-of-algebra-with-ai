# Nakayama support and weakly symmetric unitizers

Date: 2026-10-15T00:54:57+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: Frobenius flags with Nakayama-stable projective support, mixed-source
Frobenius finite-gap obstructions, and Gorenstein symmetry for all ordinary
weakly symmetric flags and unitizers. No counterexample is constructed.

The parallel [Frobenius trace test](2026-10-15-003150-symmetric-unitizer-exclusion-and-the-frobenius-trace-test.md)
and its earlier source-kernel and projective-addition results are used at
their recorded evidence levels. This extends their hypotheses; it is not
an independent audit. All module actions below are the actual flag actions.

## 1. Conventions and projective support

Let R be finite-dimensional Frobenius over k. Fix τ and ν by

    τ(ab)=τ(bν(a)).

For a right R-module W, write W^ν for the same vector space with action
w*r=wν(r). For a right ideal N, the actual ideal ν^(-1)(N) is isomorphic
to N^ν by applying ν. The Nakayama functor on projectives is

    N_R(Q)=D Hom_R(Q,R) ≅ Q^ν.

Its permutation of indecomposable projective types is the Nakayama
permutation. Call R weakly symmetric when this permutation is trivial,
equivalently each indecomposable right projective has isomorphic simple
top and socle. The automorphism ν need not be inner or have finite order.

A projective P has Nakayama-stable support when

    add(P)=add(P^ν).                                  (1)

This concerns types, not multiplicities. Since the permutation is finite,
(1) also gives stability under ν^(-1). The simple types in soc P and
top P then agree. In a weakly symmetric R, every projective P satisfies
(1). Also N_R(P)≅P in that case, including multiplicities.

## 2. Right source kernels and the last projective top

Let N≠0 be projective-free, let 0→N→J→C→0 be its injective-envelope
sequence, and let E=eR. Set

    P=E⊕J,       T=E⊕C,
    B=[[R,0],[N,k]],
    U=(E,0)⊕(J,k,i),       A_0=End_B(U),
    H(Y)=Hom_B(U,(Y,0))=Hom_R(T,Y).

Assume (1) for P. For every Y embedding in add(P), we prove

    pd(H(Y)_(A_0))<∞
      iff H(Y) is projective
      iff Y∈add(E).                                  (2)

In particular the right augmentation has pd one if J∈add(E), and
infinite pd otherwise. There is NO next-envelope hypothesis.

Since N is projective-free, N⊂rad J and top C=top J. Also C is
projective-free, by essentiality of N⊂J. Thus top T and top P have
the same simple types. By (1), these include all types in soc P.
Consequently

    0≠Y⊂P', P'∈add(P)  ==> H(Y)≠0.                  (3)

Choose a simple submodule of Y and a surjection from T onto it.

The actual minimal right projective cover of H(Y) is represented by

    d:(Q,0)⊕(J,k,i)^t → (Y,0),       Q∈add(E).

Its source component d_R:Q⊕J^t→Y has kernel K. As in the
[source-kernel construction](2026-10-14-233958-source-kernels-exclude-the-finite-gap-flag.md),
minimality forces every map from a flag summand to the B-kernel to have
zero new-vertex scalar: a nonzero scalar component would be a unit in
End_B(J,k,i), contradicting the projective-cover radical. The unit
assertion uses essentiality of N⊂J, not symmetry of R. Hence the
actual minimal projective presentation is

    0→H(K)→Hom_B(U,(Q,0)⊕(J,k,i)^t)→H(Y)→0,          (4)

with K⊂Q⊕J^t∈add(P). Surjectivity means im d_R contains the images
of EVERY map T→Y; it does not initially mean d_R is onto Y.

Here is the termination induction with its hypotheses explicit. The
nonzero ideal H(N) is the kernel of the action A_0 on T: a nonzero
scalar restriction would split N from P, which is impossible. Every
H(Y) annihilates this ideal, whereas the new projective fA_0 does not.
Thus a projective H(Y) is a sum of old projectives H(Q_0), Q_0∈add(E).
Projective Yoneda gives a map Q_0→Y inducing this isomorphism. Its
kernel has H-value zero, hence is zero by (3). Injectivity of Q_0
splits the map; (3) also kills its complementary summand in Y. This
proves the projective base case of (2).

For positive finite pd H(Y), induction in (4) makes K R-projective.
Since R is self-injective, K splits off Q⊕J^t. Thus W=im d_R is
projective-injective and splits off Y. Every map T→Y lands in W;
(3) kills the complementary summand. Therefore Y=W is R-projective.

There is a further top argument, removing the old next-envelope
condition. For ANY projective-free module C over an artin algebra and
ANY projective Y, every map C→Y lands in rad Y. Otherwise projection
onto an indecomposable summand of Y is nonzero on its simple top,
hence surjective by Nakayama's lemma, and splits a projective summand
from C.

Each J-component of d_R factors through C, so its image lies in rad Y.
We have just proved d_R is onto Y. Therefore its Q-component is onto
top Y, and hence onto Y. Since Y is projective, it is a summand of Q.
This proves Y∈add(E), completing (2).

The actual augmentation sequence

    0→H(J)→fA_0→k_ε→0                               (5)

now gives the stated dichotomy without an assumption on I_R(C).
The augmentation is not projective: its cover kernel contains the
nonzero ideal H(N). This sharpens the symmetric version as well.

## 3. Mixed projective parts must break Nakayama support

Let 0≠X⊂R be a right ideal, with

    A=k·1+Ann_left,R(X),
    p=pd((k_ε)_A),       q=pd(ν^(-1)(X)_A).

Decompose X=N⊕Q, where N is projective-free and Q projective. The
projection X→Q extends to R, since Q is injective, so one can choose
an ACTUAL decomposition

    R=P_0⊕Q,      N⊂P_0,
    P_0=E⊕J,      J=I_R(N),      E=eR.                (6)

For N≠0 we prove

    add(P_0)=add(P_0^ν)  ==> p and q cannot both be finite. (7)

All projective summands of X are included in Q. The support condition
in (7) is independent of the chosen projections, since the isomorphism
types and multiplicities of Q and P_0 are determined by Krull--Schmidt.

Let A_0=F(R,N,e), acting on P_0, and T=E⊕J/N. With the order P_0,Q,
the actual matrices in A are

    [[a,0],[z,ε(a)1_Q]],
    a∈A_0,       z∈Z=Hom_R(T,Q).                     (8)

Indeed acting by the same scalar on N⊕Q forces the upper-right block
to vanish, the lower-right block to be that scalar, and the lower-left
block to kill N. Matrix multiplication gives

    A=A_0⋉Z,       (a,z)(a',z')=(aa', za'+ε(a)z').    (9)

This is a split augmented extension, with left action on Z through ε
and right action by precomposition. Its derivation needs self-injectivity,
not symmetry, so the projective-addition splitting applies here too.
The original multiplication in A_0 has not been split or replaced.

For modules inflated from A_0, inflation of Yoneda extensions along
A→A_0 and restriction along its algebra section give split injections
on Ext. Thus finite pd over A implies finite pd over A_0 for an
inflated module. This assertion does NOT assume restriction preserves
projective modules.

Put Y=ν^(-1)(N). It is nonzero projective-free and embeds in P_0^ν;
under (7) it therefore embeds in add(P_0). Section 2 gives

    pd(H(Y)_(A_0))=∞.                                (10)

The actual A-action on H(Y)=Hom_R(T,Y) is inflation from A_0, because
(8) induces just a on the quotient R/X=T. Hence H(Y) also has infinite
right A-pd.

Restriction of maps R→Y to X gives the exact right A-module sequence

    0→H(Y)→Y_A→(k_ε)^b→0,
    b=dim_k P_R(X,Y).                                (11)

Here P_R means maps factoring through R-projectives. Every first factor
extends across X⊂R since projectives are injective. The action on its
image is scalar, because A acts scalarly on X. These observations give
both the exact image and the displayed right action.

If p and q were finite, Y_A would have finite pd, being a direct summand
of ν^(-1)(X)_A. Equation (11) would then give finite pd H(Y), contrary
to (10) and the split injection on Ext. This proves (7).

For projective X, ν^(-1)(X) is R-projective, so finite p gives q≤p
by the trace sequence 0→A→R→k_ε^(dim X-1)→0. Therefore a strict gap
requires BOTH N and Q nonzero AND failure of (7). In particular P_0
must not be a generator, and the projective types that disappear upon
removing Q must cut a Nakayama orbit rather than be a union of orbits.
Every copy of at least one projective type must occur in Q.

This excludes all weakly symmetric R from the finite-gap construction,
including local Frobenius algebras and parameter changes whose Nakayama
automorphism fixes projective types. The order of that automorphism is
irrelevant to the support obstruction.

## 4. The left augmentation for Nakayama-stable support

The complementary [source-cokernel argument](2026-10-15-001142-source-cokernels-close-the-opposite-regular-side.md)
also extends to the Frobenius flag in Section 2. Define

    F(Y)=Hom_R(Y,P),

with its actual LEFT A_0-action. For Y∈Gen(T), a quotient of a finite
sum of T, (1) and top C=top J imply F(Y) detects nonzero Y. A minimal
cover induced by (q,w):Y→Q⊕J^t has kernel F(L), where

    L=coker[Y --(q,πw)→ Q⊕C^t]∈Gen(T).               (12)

These identifications use the B-cokernel and the projective-cover
radical exactly as before, retaining postcomposition by A_0.

For clarity, the termination step does not use a symmetric trace.
If J∈add(E), all maps Y→P factor through retained projectives, so a
minimal cover has t=0. Otherwise, with R_C=End_R(C), set

    D_C=C/(CeR+(rad R_C)C).

The omitted top type makes C/CeR nonzero, and Nakayama's lemma over
R_C makes D_C nonzero. Also D_C e=0. Projective-factor endomorphisms
of the projective-free C belong to rad R_C. Precomposing with T^m→Y
therefore shows every projective-factor map Y→C dies in D_C. Equation
(12) induces an epimorphism L→D_C^t. If L∈add(E), this forces t=0.
Then the image of q splits from Q and Y; surjectivity of the A_0-cover
and detection by F kill the complementary summand in Y. Thus L∈add(E)
forces Y∈add(E). Induction on finite pd, starting with F(L)=0, proves

    Y∈Gen(T): finite pd(_(A_0)F(Y)) iff Y∈add(E).      (13)

Since C is nonzero projective-free, 0→F(C)→A_0f→{}_εk→0 gives infinite
LEFT augmentation pd. For the mixed unitizer of (6), (9) preserves
this infinity whenever P_0 has Nakayama-stable support.

## 5. All weakly symmetric unitizers satisfy GSC

Assume now the Nakayama permutation of R is trivial. We prove that
A=k·1+Ann_left(X) has either both regular dimensions infinite or both
equal and at most one. The symmetric-unitizer conclusion thus extends
to all weakly symmetric Frobenius ambient algebras.

Write R=eR⊕I_R(X) and use the exact flag identification, with no
symmetry needed: endomorphisms of R acting scalarly on X are precisely A.
First suppose X is nonprojective and Xe≠0. For a retained projective
Q∈add(eR), natural Nakayama duality and restriction give

    D Hom_R(Q,R) ≅ Hom_R(R,N_R Q),
    0→H(N_R Q)→Hom_R(R,N_R Q)→(k_ε)^m→0,
    m=dim_k Hom_R(X,N_R Q)=dim_k Hom_R(Q,X).           (14)

In the first line the left side is the dual of the old LEFT A-projective
Hom_R(Q,R); the isomorphism is right A-linear. Thus the middle term
of the exact sequence is right A-injective. Since N_R Q≅Q, its kernel
H(N_R Q) is an old right A-projective. Choose Q with m>0, using Xe≠0.

Finite left regular id would make this injective have finite right pd,
so (14) would give finite p. The Frobenius trace test would then give
finite q, contradicting (7): every P_0 has stable support here.
Thus id(_A A)=∞. Section 4 and (9) give infinite left augmentation pd;
dualizing (14) gives a left injective of infinite pd, so id(A_A)=∞.

If X is nonprojective and Xe=0, both socles of A are sincere. Here are
the ingredients of the zero-support argument without a symmetric trace.
For a retained indecomposable Q, its simple type does not occur in X,
so weak symmetry implies Q does not occur in I_R(X). Every map
Q→I_R(X) kills soc Q, since otherwise it would split Q into that envelope.
The nonzero diagonal socle of Q therefore supplies its old left simple
in soc(_A A). For the new simple, the projective-free part N of X has

    top(I_R(N)/N)=top I_R(N),
    soc N=soc I_R(N),

with the same types by weak symmetry. A nonzero map I_R(X)/X→X exists;
its composite through the envelope is a nonzero new-corner element z
annihilated on the left by rad A.

Equation (14) with m=0, and N_R Q≅Q, make the old right projectives
injective, with D(e_iA)≅Ae_i and D(Ae_i)≅e_iA. They supply the old
right socle simples. The ideal I=Ann_right,A(eA) contains z. It has
eI=0, and D(eA)≅Ae implies Ie=0 as well. Thus I=fIf is nonzero and
its right socle supplies the new right simple. Both little finitistic
dimensions are zero. Either finite regular id forces self-injectivity,
and hence both dimensions are zero.

Finally let X be projective. Its actual flag is triangular

    [[eRe,0],[Xe,k]].                                 (15)

The corner eRe is Frobenius and self-injective: Nakayama duality gives
D End_R(eR)≅Hom_R(eR,N_R(eR))≅End_R(eR) as a right module.
For a triangular algebra over a self-injective corner B, the two regular
ids are zero if V=0, one if V≠0 is B-projective, and both infinite
otherwise. The projective-source proof in the parallel symmetric-unitizer
note uses only self-injectivity of B at this step, so applies to
B=eRe and V=Xe. This proves the claimed classification of unitizers.

## 6. Ordinary weakly symmetric flags

Let S be weakly symmetric, M≠0 any finite right S-module, and let
P=eS⊕I_S(M). The endomorphism algebra R=End_S(P) is weakly symmetric
Frobenius. Indeed the natural pairing gives

    DR≅Hom_S(P,N_S P)≅End_S(P)

as right R-modules. Its Nakayama functor fixes each projective type
because N_S fixes every projective type in add(P).

The functor Hom_S(P,-) detects every nonzero submodule of add(P):
top P and soc P have the same types. Embed X=Hom_S(P,M) into R
through M⊂P. It is a nonzero right ideal. If a∈R kills X, exactness
of Hom_S(P,-) shows Hom_S(P,aM)=0. Detection gives aM=0. Hence

    Ann_left,R(X)={a∈R:aM=0}.

The ordinary flag is therefore exactly k·1_R+Ann_left,R(X), with the
actual multiplication, without requiring P to generate M. The envelope
of X is Hom_S(P,I_S(M)). To see essentiality, a nonzero map f:P→I_S(M)
has image meeting M. Detection supplies a nonzero map P→im(f)∩M;
projectivity of P lifts it through f, producing a nonzero element of
fR∩X. The envelope is projective-injective over R. Its retained
complement corresponds to eS, and X times that idempotent is Hom_S(eS,M).
Section 5 therefore proves GSC for every such flag. The numerical
cases in the symmetric classification persist: nonprojective M with
Me≠0 gives both infinities, zero retained support gives finite ids only
in the self-injective case, and projective M has the triangular cases.
One can see nonprojective M corresponds to nonprojective X here by the
same detection and projective-Yoneda splitting argument of Section 2,
now for Hom_S(P,-) and all projectives in add(P).

## Canonical implications

The right source-kernel theorem is strengthened: in the symmetric case,
finite pd H(Y) is equivalent to Y∈add(eS) WITHOUT a next-envelope
hypothesis. Its augmentation dichotomy likewise needs no such hypothesis.
The source-kernel and source-cokernel finite-pd statements extend to
Frobenius flags whose P has Nakayama-stable support; no general regular-id
claim is made for nontrivial permutations under that condition alone.

The symmetric-unitizer classification extends to all weakly symmetric
unitizers and ordinary flags, so scalar-only Nakayama twists cannot
rescue the route. A remaining Frobenius strict-gap input needs a mixed
right ideal and a projective complement whose support cuts a nontrivial
Nakayama orbit. These are necessary restrictions, not a constructed
finite-pd input. No finite regular side or GSC counterexample is established.
No QPA computation or data/ file is produced. The dg and corrected-counit
routes are unaffected.
