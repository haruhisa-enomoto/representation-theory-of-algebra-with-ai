# Unitized annihilators and a specified proper-flag candidate

Date: 2026-10-14T06:30:36+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: ordinary finite-dimensional algebras and finite modules over a field;
right modules unless another side is displayed. The candidate is unresolved.

## 1. An actual dual-regular calculation for a unitized annihilator

Let R be symmetric, with symmetrizing form τ:R→k, and let X be a nonzero
right ideal. Put

    L=Ann_left,R(X),      A=k·1_R+L,
    ε:A→k,  ε(λ·1+l)=λ,  m=dim_k X,
    K=X∩ker τ.

Since X≠0, k·1 meets L trivially. The left ideal L of R is an algebra
without a required identity; it is a two-sided ideal of A. Thus A is an
actual ordinary unital subalgebra of R, with

    dim A=dim R-dim X+1.

Let k_ε denote the augmentation module, on the displayed side. There are
three ACTUAL exact sequences of right A-modules:

    0→A→R→k_ε^(m-1)→0,                              (1)
    0→K→X --τ--> k_ε→0,                              (2)
    0→K→R→DA→0.                                     (3)

All restrictions retain their original right actions. In (3) the map is
r↦(a↦τ(ar)). In particular the differentials are not chosen from Euler
classes or cohomology dimensions.

Here is a direct verification. Symmetry and nondegeneracy give

    L=X^⊥,       L^⊥=X.

For the first equality, τ(aX)=0 implies τ(axr)=0 for every r∈R because
X is a right ideal, so ax=0. The other inclusion and the second equality
follow by nondegeneracy. Thus dim L=dim R-m. Since RL⊂L, the right action
on R/A is scalar through ε, proving (1). The restriction τ|X is nonzero:
otherwise τ(xr)=0 for every x∈X,r∈R, forcing X=0. Moreover

    τ(xa)=τ(ax)=ε(a)τ(x),    x∈X, a∈A,

because LX=0. This proves (2). Dualizing the inclusion of left modules
A⊂R and using DR≅R gives (3); its kernel is
A^⊥=L^⊥∩ker τ=K. The same formula checks the right A action explicitly.

Consequently, if p=pd((k_ε)_A)<∞, then

    id(_A A)<∞  ⇔  pd(X_A)<∞.                        (4)

Indeed (1) makes R_A perfect, (2) identifies perfection of X and K, and
(3) identifies perfection of K and DA. If q=pd(X_A)<∞, the actual short
exact sequences also give

    id(_A A)=pd((DA)_A)≤max{p,q+1}.                   (5)

This calculation does NOT assume self-orthogonality of X over R.
It does not make either of the two projective dimensions finite.

For comparison, dualizing (1) retains the opposite test

    0→(_A k_ε)^(m-1)→_A R→_A DA→0.                 (6)

For m>1, finite pd(_A R) together with infinite pd(_A k_ε) is therefore a
sufficient opposite-side obstruction. No example satisfying this detector
and the finite-side hypotheses of (4) is established here. In particular,
right finiteness cannot be substituted for either left hypothesis in (6).

## 2. The proper-summand end algebra is a flag algebra

Let S be symmetric, let M be a nonzero module, and let

    0→M --i--> J --π--> C→0

use its injective envelope. Thus J is projective. For an idempotent e∈S
form the ordinary one-point algebra

    B^flat=[[S,0],[M,k]]

and its right modules (eS,0) and (J,k,i). Their end algebra F=F(S,M,e),
with composition multiplication, has the four corners

    eFe=End_S(eS)=eSe,
    fFe=Hom_S(eS,J),
    eFf=Hom_S(C,eS),
    fFf={(a,λ)∈End_S(J)×k : ai=λi}.                 (7)

The element g∈eFf represents gπ:J→eS. Pairings are v,g↦(vgπ,0) and
g,v↦gπv; diagonal actions are composition, including the map induced by
a on C. The scalar λ is the actual action at the new vertex. Essentiality
of i makes (J,k,i) indecomposable, with endomorphism residue field k.

The dimension, with no expansion of the presentation, is

    dim F=dim eSe+dim Je+dim Ce+1+dim Hom_S(C,J).      (8)

The last summand comes from the actual scalar-zero maps a=hπ. Symmetry
identifies Hom_S(C,eS) with D(Ce).

If P=eS⊕J is an S-progenerator, put R=End_S(P). It is symmetric. The
inclusion M→J→P identifies

    X=Hom_S(P,M)⊂End_S(P)=R

as a right ideal, with action by precomposition. The Morita equivalence
Hom_S(P,−) detects equality of maps on M, so (7) identifies, with its
actual multiplication and identity,

    F(S,M,e)=k·1_R+Ann_left,R(X).                     (9)

This is a unitized annihilator, not a quotient or a direct sum with altered
pairings. Equations (1)--(6) consequently apply to it.

### Relation to the inherited GSC construction

Take G=S⊕N, with the inherited nonprojective self-orthogonal N, and
Γ=End_S(G). Write M_n=Ω_S^(-n)G and J_n=I_S(M_n), with M_0=G.
The functor Hom_S(G,−) is fully faithful because G contains the regular
module. It sends the injective coresolution of G to the minimal injective
coresolution of Γ:

    C_n=Hom_S(G,M_n),       I^n=Hom_S(G,J_n).

Exactness follows from self-orthogonality and dimension shifting. It
preserves essential embeddings: for a nonzero Γ-submodule of Hom(G,J),
a nonzero image meeting M can be precomposed with a map through the S
summand of G to obtain a nonzero map landing entirely in M. Thus the
embedding of Hom(G,M) is essential too.

The proper-summand algebra of the
[preceding note](2026-10-14-052642-finite-global-dimension-hosts-force-a-finite-end-algebra.md)
is therefore exactly F(S,M_n,e), not merely an algebra with matching
corner dimensions.

At n=0, J_0 contains S, so P=eS⊕J_0 is always a progenerator. The actual
natural left F-module U_(0,e), over the original host B_0, is

    _F U_(0,e)≅D(X_F)⊕_F k_ε.                       (10)

On the old Γ component this is the natural symmetric evaluation
Hom_S(G,P)≅D Hom_S(P,G); on the new component it is the scalar λ action.
Thus the two modules in (4) are exactly the two parts of the missing mixed
injective-dimension hypothesis. The original U_(0,e) is self-orthogonal
of projective dimension one, by the inherited construction. No claim of
finite projective dimension is made for the flag module over B^flat.

## 3. Socle restrictions on which summands can be deleted

Assume in this section that S is split basic, e is a sum of primitive
idempotents, and M is nonprojective. No self-orthogonality is needed.

### 3.1 A strict left-socle class at the new vertex

There is a nonzero map g:C→M. For an elementary construction, split off
the projective summands of M. For the remaining nonzero M', its embedding
in J'=I(M') lies in rad J': a nonradical component would split off an
indecomposable projective from M'. Thus J'/M' has the same top as J'.
Since S is symmetric, the top types of J' are exactly the socle types of
M'. A nonzero map from one such top simple into soc M' supplies g.

The endomorphism z=igπ of J is nonzero, kills M, and has image in M.
Regard it as an element of fFf with scalar zero. Then

    (rad F)z=0.                                     (11)

Every scalar-zero fFf map kills M, and every eFf map factors through π
and hence also kills M. These are precisely the relevant radical blocks.
In particular the left socle of F contains its new-vertex simple.

For a retained vertex i whose projective e_iS does NOT occur in J, let
c_i generate the simple socle of e_iS. It lies in e_iSe_i and is killed
by rad S on both sides. Every map e_iS→J kills c_i: otherwise it is
injective on the essential socle, hence injective, and splits because S
is self-injective, contradicting the absence of e_iS from J. Consequently
c_i, placed in the eFe corner, also satisfies (rad F)c_i=0.

If (soc M)e=0, all retained vertices have this property. The left socle
of F is then sincere. A finite minimal right projective resolution of
positive length is impossible: a nonzero vector killed by rad F in a
last projective summand is killed by its outgoing minimal differential,
contradicting injectivity of that differential. Hence

    (soc M)e=0  ==>  findim_R F=0.                    (12)

The right augmentation simple is nonprojective, because (11) is nonzero
in the radical of its projective cover. Its projective dimension is
therefore infinite in (12). This directly fails the intended mixed test.

### 3.2 An invisible M forces both finitistic dimensions to vanish

If the stronger condition Me=0 holds, then Hom_S(M,eS)=D(Me)=0. Hence
Hom_S(C,eS)=Hom_S(J,eS), with actual actions. Symmetric evaluation now
gives

    D(Fe_i)≅e_iF

for every retained vertex. Thus the retained projective-injectives are
stable under Nakayama, on both sides.

For completeness, the missing right-socle class can be obtained without
inventing a dual of (11). Let I=Ann_right,F(eF). It is a nonzero two-sided
ideal: z from (11) belongs to it. We have eI=0. Duality and the preceding
projective-injective identifications give

    D(eF)≅Fe,       Ie=0.

Therefore I=fIf. Its nonzero right socle contains the f-simple. The right
socles of the retained projective-injectives contain all retained simple
types. The right socle of F is sincere too. Applying the same minimal-
resolution argument on the other side proves

    Me=0  ==>  findim_R F=findim_L F=0.               (13)

Either finite regular injective dimension then forces the corresponding
dual regular module to be projective, so F is self-injective. Finite-
dimensional one-sided self-injectivity is two-sided. This invisible-
coefficient family cannot give a GSC counterexample in either orientation.
The weaker (12) is a handed restriction and is not silently promoted to
(13).

## 4. A specified ordinary candidate over F₂(q)

Use the finite construction in
[the symmetric Tachikawa note](../../auslander-reiten-counterexample/notes/2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md),
over k=F₂(q), with H_1=q and H_2=q². It gives

    E_0=(C⋉DC)⊗(C⋉DC),       X_0=s⊗s,
    Λ=[[E_0,0],[F_0,E_0]],
    Z=(X_0,N_Z,inclusion),
    S=Λ⋉DΛ,       M^*=S⊗_Λ Z.

Here s is the distinguished f-simple of the ten-dimensional seed C. The
source note retains the actual side-projective bimodule F_0 and maps;
we inherit that construction and its proof, without an independent audit.
In particular M^* is a nonprojective self-orthogonal LEFT S-module, and
induction of the specified totally acyclic Λ-resolution resolves it.

Let p be the primitive vertex at f⊗f in the UPPER E_0 block of Λ, also
viewed as a vertex of S. Its simple left S-module restricts to (X_0,0)
over Λ. Induction adjunction on the actual induced resolution, followed
by upper-component restriction, gives

    Hom_S(M^*,L_p)=k,
    Ext_S^1(M^*,L_p)=Ext_(E_0)^1(X_0,X_0)=0.         (14)

The source computes the last Ext algebra as k[τ_1,τ_2], with both
operators of degree three. The upper restriction sends Λ-projectives
to E_0-projectives, so the comparison in (14) retains the resolution,
not just the self-Ext profile of M^*.

Take the basic nonprojective part of D M^* as a RIGHT S-module N.
There is no projective summand at p to remove: such a summand of M^*
would give a Λ-projective summand at the upper p vertex after applying
Λ⊗_S−, hence a nonzero projective summand of its upper component X_0.
But X_0 is a nonprojective simple. Thus (14) implies

    [I_S(N):pS]=1,        [I_S(Ω^(-1)N):pS]=0.        (15)

Passing to a basic module preserves these assertions: the only
nonprojective summand type contributing at p has multiplicity one.

Set e=1-p, G=S⊕N, J=I_S(G), P=eS⊕J, and define

    R=End_S(P),
    X=Hom_S(P,G)⊂R,
    A_*=k·1_R+Ann_left,R(X).                         (16)

The injection uses the actual injective-envelope map G→J→P. Equivalently
A_*=F(S,G,e), or the proper end algebra End_(B_0)(j(eW)⊕Y) from the
preceding note. This is a finite sequence of ordinary finite-dimensional
constructions over the EXPLICIT field F₂(q). Formula (8), or dim R-dim X+1,
proves finite dimensionality without expanding a quiver presentation.

This deletion is not an arbitrary omitted vertex: J contains pS twice,
once from S and once from I(N), but I(Ω^(-1)N) has no pS. Let C_1=J/G.
Its injective envelope therefore lies in add(eS). Every map C_1→J
extends across that envelope, so it factors through add(eS). In (7) every
scalar-zero fFf endomorphism consequently factors through the retained
corner. Write e_P∈A_* for the projection of P onto its eS summand.
Hence, with L=Ann_left,R(X),

    L=A_* e_P A_*,       L²=L.                         (17)

In particular Ext^1(k_ε,k_ε)=0 on both sides. This removes a first
self-extension obstruction; it does not assert finite projective
dimension of k_ε. The general tests of Section 1 still require

    pd((k_ε)_(A_*))<∞,       pd(X_(A_*))<∞.           (18)

Neither assertion in (18), nor an opposite-side obstruction, is currently
proved. The candidate is not a GSC counterexample, a completed goal task,
or a qualifying finite regular-side construction at this checkpoint.

## 5. Diagnostic prototype and scope

The scratch program
`.research-scratch/gorenstein-symmetry-counterexample/2026-10-14-proper-flags/probe.py`
encodes (7) for S equal to the symmetric two-cycle with paths of length
three zero, M=S⊕simple_0, J=S⊕P_0, and either retained vertex. QPA constructs
and checks the matrix modules, end-algebra presentations, and resolutions.
This simple source is NOT a Tachikawa witness and is not used in (16).

With qpa-rust 0.2.1 over GF(2), both bound-6 runs completed. The flag end
algebras have dimensions 11 and 12. All displayed simple and injective
projective-dimension queries, in both presentation orientations, returned
None. These are bounded diagnostics only, not infinity certificates or
proofs about (16). The output paths are `nakayama-keep1-F2-bound6.jsonl`
and `nakayama-keep0-F2-bound6.jsonl` in that scratch directory.

The source-faithful QPA preflight passed. No computational assertion from
these probes is promoted to a canonical homological claim, and no data/
file was produced.

## Canonical implications

Record the exact trace-kernel test (1)--(6) as an ordinary finite-side
mechanism, not a completed input. The proper-summand route has a specified
candidate (16), with its field, inclusion, actions, and first quotient
condition fixed. Its higher projective dimensions and opposite detector
remain open. Record the uniform socle restrictions (12)--(13), so that
invisible-coefficient deletions are not retried as asymmetric candidates.
The full family of the preceding checkpoint remains excluded; nothing here
revives it or changes the status of the other recorded GSC obstructions.
