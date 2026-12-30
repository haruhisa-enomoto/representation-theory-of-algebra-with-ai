# A triangular ARC transfer from duality with the regular module

Date: 2026-09-16T20:46:05+09:00
Agent: /root
Status: proved/agent; constructing-agent proof check, no independent audit
Scope: finite right modules over finite-dimensional algebras over each fixed field k

## Result and unresolved hypothesis

Let T be a Wakamatsu tilting right A-module and suppose T direct_sum M
is self-orthogonal in every positive degree. Set

    Gamma = End_A(T),
    N = Hom_A(T,M), a right Gamma-module,
    L = Hom_A(M,T), a left Gamma-module.

Consider the natural left Gamma-linear map

    alpha: L -> Hom_(Gamma^op)(N,Gamma),
    alpha(h)(n) = h composed with n.                       (1)

Assume

    alpha is an isomorphism,
    Ext_(Gamma^op)^i(N,Gamma)=0 for every i>0.             (2)

Then

    ARC_R(B) and ARC_L(A) => M belongs to add(T),          (3)

where the finite-dimensional algebra is explicitly

    B = [ Gamma  T ]
        [   0    A ].                                    (4)

More precisely, if (2) holds and M is outside add(T), the proof
constructs an ordinary ARC counterexample either over B on the right,
or over A on the left. Its dimension is finite and its coefficient
field is unchanged.

No finite projective dimension of N or L, self-Ext vanishing of N,
or proper T-resolution of M is assumed. The proof uses a complex
unbounded to the left only to establish Ext identities for a finite
ordinary B-module. That complex is not itself presented as an ARC
test object.

Condition (2) is not proved from the Wakamatsu and self-orthogonality
hypotheses. Thus ARC_all=>MSOC_all remains open. This is a different
transfer mechanism from the preceding finite-projective-dimension
argument, not a new named universal implication. No publication
novelty is claimed.

## The finite triangular lift preserves self-orthogonality

A right B-module is a triple (X,Y,f), where X is a right Gamma-module,
Y is a right A-module, and f:X tensor_Gamma T->Y is A-linear. The
two kinds of projectives are

    (Q,Q tensor_Gamma T,id),  Q projective over Gamma,
    j(P)=(0,P),              P projective over A.

Restriction to Y is exact. Its right adjoint is

    R(Y)=(Hom_A(T,Y),Y,evaluation).

It preserves injectives. Its derived functor applied to Y has
components (RHom_A(T,Y),Y). Consequently Ext_A^{>0}(T,Y)=0
implies that the derived right adjoint is represented by R(Y)
in degree zero. Put

    V=R(M)=(N,M,evaluation).

Both M and T satisfy that vanishing, and R(T)=(Gamma,T,id)=e_Gamma B.
Derived adjunction therefore gives, for all i>0,

    Ext_B^i(V,V)=Ext_A^i(M,M)=0,
    Ext_B^i(V,e_Gamma B)=Ext_A^i(M,T)=0.                 (5)

This part requires neither (2) nor a resolution of M by add(T).
The only remaining regular-module test is Ext_B^{>0}(V,e_A B),
where e_A B=j(A).

## Exact description of the remaining regular-module test

In the derived category of right A-modules form the evaluation triangle

    N tensor_Gamma^L T -> M -> C -> (N tensor_Gamma^L T)[1]. (6)

Take a projective resolution of N in nonpositive degrees. It shows
that C belongs to D^{<=0}(Mod A), even if it has infinitely many
nonzero negative cohomology groups. All its individual terms can
be taken finite-dimensional.

Induction from the Gamma corner gives a corresponding triangle

    N tensor_Gamma^L e_Gamma B -> V -> j(C) -> .          (7)

Indeed the map on Gamma components is a quasi-isomorphism onto N;
its cone has acyclic Gamma component and A component C. The natural
inclusion of j(C) into that cone is a quasi-isomorphism.

By corner adjunction,

    RHom_B(N tensor_Gamma^L e_Gamma B,j(A))=0.

The exact functor j sends projective A-modules to projective
B-modules and is fully faithful on derived categories. Applying
RHom_B(-,j(A)) to (7) gives the exact identity

    RHom_B(V,e_A B) = RHom_A(C,A).                       (8)

Thus the missing regular Ext is a derived evaluation defect. It is
not supplied merely by the self-Ext preservation in (5).

## Why condition (2) removes this defect

Applying RHom_A(-,T) to (6), using derived tensor-Hom adjunction and
self-orthogonality of T, gives a triangle

    RHom_A(C,T) -> L -> RHom_(Gamma^op)(N,Gamma) -> .     (9)

The middle map induces exactly alpha in degree zero. Its source L
is concentrated in degree zero because Ext_A^{>0}(M,T)=0.
Condition (2) says precisely that this map is a quasi-isomorphism.
Hence Hom(C,T[i])=0 for every integer i.

The required transfer from T to A works for every bounded-above
complex C, not only for bounded complexes. Write a Wakamatsu
coresolution of A as

    0 -> K_j -> T^j -> K_(j+1) -> 0,
    K_0=A,  T^j in add(T).

Total orthogonality to T gives

    Hom(C,A[i]) = Hom(C,K_j[i-j])                       (10)

for every integer i and every j>=0. If C belongs to D^{<=h}, the
right side vanishes once j-i>h: the target belongs to D^{>=j-i}.
This is the standard t-structure orthogonality, and is uniform over
the modules K_j. It does not require a lower cohomology bound for C.
Therefore RHom_A(C,A)=0. Equations (5) and (8) now prove

    Ext_B^{>0}(V,V direct_sum B)=0.                     (11)

All derived adjunctions above are legitimate without an unbounded
termwise-Hom shortcut: a bounded-above projective Gamma-resolution
of N gives a bounded-above projective B-complex in (7), and derived
Hom on the A side is computed with an injective resolution of the
target. No truncation is asserted to preserve the entire Ext family.

## Projectivity reflection and the alternative ARC witness

If V is nonprojective, (11) is already an ARC counterexample over B.
Suppose instead that V is projective. Its decomposition by the two
types of projectives above gives

    V = (Q,Q tensor_Gamma T,id) direct_sum (0,P),
    M = (Q tensor_Gamma T) direct_sum P,                 (12)

with Q projective over Gamma and P projective over A. In particular
Q tensor_Gamma T belongs to add(T).

For any triple (X,Y,f), take the adjoint of f:

    X -> Hom_A(T,Y).

For V this is an isomorphism by its definition. For the first
summand in (12) it is an isomorphism because Q is projective.
For the second it is 0->Hom_A(T,P). Hence Hom_A(T,P)=0.
Since P is a summand of M, also Ext_A^{>0}(T,P)=0.

The dual Wakamatsu property supplies a resolution

    ... -> T_1 -> T_0 -> DA -> 0,  T_j in add(T).

Total orthogonality of T to P, followed by dimension shifting along
this resolution, gives

    Hom_A(DA,P)=0,  Ext_A^{>0}(DA,P)=0.                 (13)

Explicitly, writing its successive kernels H_j with H_0=DA gives
Hom(H_0,P[i])=Hom(H_j,P[i-j]); take j>i for every i>=0.

Let D=Hom_k(-,k). Since P is projective, DP is a self-orthogonal
left A-module. Duality and (13) give

    Ext_(A^op)^{>0}(DP,DP direct_sum A)=0.              (14)

If P!=0 then DP is not projective: otherwise P would be injective,
and hence a summand of a finite sum of DA, contradicting
Hom_A(DA,P)=0. Thus DP is an ordinary ARC counterexample on the
left of A whenever P!=0. If P=0, (12) gives M in add(T).
This proves the asserted unconditional counterexample transfer
and implication (3).

## Meaning for the universal attack

Let H denote the assertion that (2) holds for every triple (A,T,M)
with T Wakamatsu tilting and T direct_sum M self-orthogonal.
The proof gives, at universal scope over the fixed field,

    MSOC_all <=> (ARC_all and H).                       (15)

For the forward implication, MSOC gives M in add(T), making N
projective and alpha an isomorphism; it also implies ARC by T=A.
The reverse is (3). This is an equivalent-strength reduction, not
a proof of H or MSOC.

There is no justified reason at this checkpoint to expect H to be
automatic. Its degree-zero assertion extends maps from Hom_A(T,M)
to Gamma; its higher assertions are Ext groups over Gamma, not the
given Ext groups over A. Transport of Ext to the new regular
module remains the unresolved mathematical input. Once alpha is
an isomorphism, requiring N itself to satisfy all ARC conditions
would impose an additional hypothesis: no assumption on
Ext_(Gamma^op)^{>0}(N,N) appears in (2).

The previous finite-dual-dimension proof used an add(T) complex
unbounded to the right when its finiteness assumption was dropped.
Here the tensor complex is bounded above, so (10) applies even
when N has infinite projective dimension. This resolves that
boundedness issue for this route; it does not prove (2).

## Provenance and canonical implications

The owner requested a different route for the first proposed arrow.
The triangular construction and its Ext identities are proved above.
The Wakamatsu coresolution and dual resolution properties are the
standard ones recorded in Enomoto, *Maximal self-orthogonal modules
and a new generalization of tilting modules*, arXiv:2301.13498v2,
source/arxiv-source.tex, lines 393-454, especially the self-duality
proposition following the definition. No additional literature
theorem about a triangular transfer is used.

Link this mechanism and its precise unresolved condition from the
ledger. Keep both named implication proposals open. This remains
an attack lemma, so there is no new claim-catalog entry. No manuscript
edit, computation, or data output was made.
