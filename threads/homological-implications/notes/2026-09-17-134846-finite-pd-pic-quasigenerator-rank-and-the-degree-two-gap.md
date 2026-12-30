# Finite-projective-dimension PIC and the first unresolved rank test

Date: 2026-09-17T13:48:46+09:00
Agent: /root
Status: proved/agent for the numerical reformulations and diagnostics; the proposed ARC implication remains open
Scope: finite modules over finite-dimensional algebras over each fixed field k; no independent audit or certified novelty

## The target and what this attack established

Write P_d for the universal assertion that every Wakamatsu tilting module
T with pd T<=d has |T|=|A|, and P_fin for the same assertion with pd T
finite. These are restrictions of PIC, not of BC; |T| counts indecomposable
types. All universal quantifiers retain the same fixed field.

The current relations are

    BC_all => PIC_all => P_fin,
    FDC_all => WTC_all => P_fin => P_d => C_all,
    P_0 <=> P_1 <=> C_all,                         (1)

for every integer d>=0. Here C is the class in claim 27, now including
MSOC by claim 177. For increasing d, P_(d+1)=>P_d. P_fin is equivalent
to the conjunction of all P_d.

Indeed WTC makes any finite-pd Wakamatsu module tilting and hence full
rank. For projective Wakamatsu modules, full rank is equivalent to being
a projective generator, so P_0 is WTC restricted to pd=0. Claim 173
identifies this with C. The same claim gives C=>WTC restricted to pd<=1,
hence C=>P_1. Restriction supplies all remaining arrows in (1).

The owner-approved attack is C_all=>P_fin. It remains open in this
investigation. Even C_all=>P_2 is not established here. No implication
P_fin=>WTC or P_fin=>unrestricted PIC is asserted.

## An equivalent rank test on the other endomorphism side

Define Q_d as the following universal numerical assertion. If a finite
self-orthogonal right B-module M admits a proper exact coresolution

    0 -> B -> M^0 -> M^1 -> ... -> M^d -> 0,         (2)

with terms in add(M), then |M|=|B|. Proper means Hom_B(-,M)-exact.
There is no hypothesis on pd_B M. Sequences shorter than d are allowed.
This is the numerical assertion for self-orthogonal quasi-generators
of coresolution length at most d, not Cruz's stronger assertion bounding
their projective dimensions.

For every d>=0,

    P_d <=> Q_d.                                   (3)

This is a rank consequence of the higher Morita--Tachikawa correspondence.
The following direct proof records exactly how the two counts exchange.

Start with (2), and put Gamma=End_B(M), acting on the LEFT of M.
Apply Hom_B(-,M) to (2). The result is a finite projective left Gamma-
resolution of M, of length at most d. For V in add(M), evaluation gives

    Hom_Gamma(Hom_B(V,M),M) = V.

Applying Hom_Gamma(-,M) to the resolution therefore recovers the complex
M^0->...->M^d. Its kernel is B and its higher cohomology vanishes, so

    End_Gamma(M)=B^op,
    Ext_Gamma^{>0}(M,M)=0.                          (4)

These are the natural homothety and evaluation identifications. Applying
Hom_B(-,M) to an ordinary B-projective resolution of M now gives a
coresolution of Gamma by copies of the left Gamma-module M. It is exact
by self-orthogonality over B, and proper because evaluation on B-projectives,
using (4), recovers the original resolution. Thus _Gamma M is Wakamatsu
tilting of projective dimension at most d.

The mutually inverse evaluation functors identify add(M_B) with finite
left Gamma-projectives and finite right B-projectives with add(_Gamma M).
Consequently

    |Gamma|=|M_B|,    |_Gamma M|=|B|.               (5)

P_d, applied to left Gamma-modules (or right Gamma^op-modules), gives Q_d.

Conversely let T_A be right Wakamatsu tilting with pd_A T<=d and
Gamma=End_A(T). Wakamatsu duality gives self-orthogonality of _Gamma T,
natural balancedness, and the same dualities between projectives and
summands. Apply Hom_A(-,T) to a finite projective resolution of T. This
gives a proper add(_Gamma T)-coresolution of _Gamma Gamma of length at
most d. Q_d, applied on the left or over Gamma^op, gives

    |_Gamma T|=|Gamma|,
    |A|=|T_A|,

as required. No tilting completion and no finite projective dimension
on the second side have entered the argument.

At d=0, (2) says M is a generator, and its rank conclusion under self-
orthogonality is exactly ARC. The d=1 numerical version likewise has
strength C by (1)--(3). The next concrete test is a self-orthogonal M
with a two-step proper coresolution of B and unknown pd_B M.
Treating M as finite-pd at this point would assume the missing dimension
control rather than prove the rank assertion.

## The ordinary Euler calculation and its limitation

Let T=direct_sum_(i=1)^m T_i be basic, self-orthogonal and finite-pd over
A, with n=|A|. Wakamatsu tilting is not needed for this calculation.
Choose indecomposable right projectives P_1,...,P_n. Let V be the
n-by-m matrix of alternating multiplicities in finite projective
resolutions of T_i, and set

    H_A(a,b)=dim_k Hom_A(P_a,P_b),
    H_T(i,j)=dim_k Hom_A(T_i,T_j).

Then

    H_T = V^t H_A V.                               (6)

The Euler pairing with a perfect first argument depends on the second
argument's Grothendieck class. Applying it twice gives (6), because
positive Ext(T_i,T_j) vanishes. H_T is the projective Hom matrix of
End_A(T), up to the harmless opposite/transpose convention; its
nonsingularity is equivalent to that of the usual Cartan matrix, also
over a nonsplit field.

Thus m>n forces Cartan singularity of End_A(T). More precisely ker V
is contained in both the right and left kernels of H_T and has dimension
at least m-n. This is the ordinary finite-pd Euler obstruction already
underlying boundedness-counterexample:93, not a proof of the bound m<=n.
When m<n, the Wakamatsu dual module _Gamma T is instead a self-orthogonal
module with |A| summands over an algebra with |T| simples. Its projective
dimension need not be finite. Neither case produces an ARC witness.

ARC does not supply the missing Cartan nonsingularity assumption. For an
elementary countertest, take the radical-square-zero oriented two-cycle
algebra. Its indecomposables are its two simples and its two length-two
projectives; the projectives are injective. Each simple has period two,
so its second self-Ext is k. Every self-orthogonal module is therefore
projective, and this algebra satisfies TC2 and ARC. For the valid input
T=A, its projective Hom matrix is [[1,1],[1,1]], which is singular.
This is a countertest to the proposed nonsingularity premise, not a PIC
or BC counterexample; its two summand counts agree.

The stronger compatible-positive-grading result is already claim 82:
its two graded Cartan matrices are invertible over Q(z), and the
coefficientwise coresolution calculation supplies the reverse rank
inequality. It proves full rank in that stated graded situation without
C. Applying it generally would require the two compatible positive
gradings and convergence; taking associated graded does not preserve the
needed all-degree Ext and properness automatically.

## Why the direct ARC transfer does not settle degree two

The existing regular-tail calculation uses

    0 -> K_i -> T_i -> K_(i+1) -> 0,
    K_0=A, T_i in add(T), pd T=d.

For i>=d it gives both mixed orthogonalities
Ext_A^{>0}(K_i,T)=Ext_A^{>0}(T,K_i)=0, and for d>=1,

    Ext_A^q(K_i,K_i)=0 for every q>=d.              (7)

For a nonterminating minimal tail there is an offset 0<=c<=d-1 with
pd K_i=i+c eventually. If c=0, K_i is self-orthogonal; otherwise its
highest nonzero positive self-Ext has degree c. These are the existing
regular-tail theorems, not newly proved vanishing assertions.

Under C, the c=0 branch is excluded: T direct_sum K_i would be self-
orthogonal, so MSOC forces K_i into add(T), terminating the minimal
coresolution. For d=2 the surviving branch has c=1 and nonzero Ext^1
on every sufficiently late K_i. The four-corner transfer preserves this
self-Ext; it does not make K_i an ARC witness. The numerical target only
asks |T|=|A|, but no step converting that persistent degree-one defect
into the desired rank equality was found.

## Sources, provenance and canonical consequences

The local catalog was checked before targeted public searches for
Wakamatsu modules, finite projective dimension, summand counts and Cartan
matrices. No new full-scope implication was verified by those searches.

- Tiago Cruz, *Higher Morita--Tachikawa correspondence*, Bulletin of the
  London Mathematical Society 56 (2024), 2647--2660,
  DOI 10.1112/blms.13090: published Theorem 3.3 and Propositions 4.4--4.5;
  existing derivative references/derived/text/cruz-higher-morita-tachikawa-2024.txt,
  lines 645--710, and the published-source audit in the claim-173 note.
  Formula (3) is a numerical consequence of this correspondence, not a
  certified new literature gap. The stronger projective-dimension assertion
  in Cruz's Conjecture 4.2 remains distinct.
- [Completion equivalences and the ordinary ARC witness](2026-09-13-101130-completable-wakamatsu-modules-and-complement-finiteness.md),
  with its [published-source novelty audit](2026-09-13-102857-restricted-wtc-and-complement-equivalence-novelty-audit.md),
  supplies the d=0,1 implications used in (1).
- [Regular-tail self-extensions](2026-09-09-220658-regular-tail-self-extensions-and-the-auslander-reiten-branch.md),
  Sections 1--4, proves the precise tail bounds and surviving self-Ext
  degree used in (7). It retains its earlier multi-agent provenance.
- [Compatible graded Euler calculation](2026-09-09-165909-graded-wakamatsu-coresolutions-and-euler-cancellation.md),
  already claim 82, supplies the full-rank graded boundary, not an
  unrestricted grading reduction.

Extend claim 19 with the bounded-pd PIC hierarchy and the exact numerical
quasi-generator reformulation. No standalone new conjecture node or proof
campaign is created. The owner-selected C=>P_fin target remains open;
the first unsettled cutoff in this investigation is two. Keep detailed
numerical and tail-route failures here rather than enlarging the catalog.
No computations or data outputs were produced.
