# A fresh classical target: Tachikawa's second conjecture

Date: 2026-09-09T15:32:20+09:00
Agent: /root
Status: active allocation; exact target open; first restrictions proved/agent

## Mandate and exact allocation

The owner requested a change of target, a new goal, and a fresh attack after
the Boundedness construction ceased to be the desired sole focus. The
renewed goal remains a complete proof or certified counterexample to another
open classical homological conjecture. Field choices and free pivots persist.
The target is now Tachikawa II, union allocation 41:

    For every finite-dimensional self-injective k-algebra B and every
    finite left B-module X, Ext_B^i(X,X)=0 for all i>0 implies X projective.

The first construction test uses k algebraically closed of characteristic
two and the ordinary symmetric local algebra B=T(A_(T²)) described in the
[graded Euler note](2026-09-09-152931-graded-euler-restrictions-for-tachikawa-ii.md).
An algebraic closure of F_2 is allowed; the presentation needs no
transcendental parameter. Other fields and hosts remain available. Proving
TC2 only for this host would be a class result, not completion. A genuine
counterexample on this host would resolve the allocated conjecture.

The existing source and subject exclusions remain in force. Extension work
assigned to another session and the separately parked Proj=Inj campaign
are not taken over. This allocation creates no thread and authorizes no
manuscript editing or external communication. Boundedness remains unresolved
and available in the broad pool; its tensor construction is no longer the
lead attack.

## Exact source and eligibility check

Hongxing Chen, Ming Fang and Changchang Xi, *Mirror-reflective algebras and
Tachikawa's second conjecture*, arXiv:2211.08037v2, states the named TC2
verbatim in its introduction. The local source is

    references/items/arxiv/2211.08037v2/source/arxiv-source.tex,
    lines 159–165, with the exact statement at line 162.

The published title is *Tachikawa's second conjecture, derived recollements,
and gendo-symmetric algebras*, Compositio Mathematica 160 (2024),
2704–2737, DOI 10.1112/S0010437X24007395. The arXiv page checked on
September 9, 2026 lists v2 as its current version.

Hongxing Chen and Changchang Xi, *Homological theory of self-orthogonal
modules*, arXiv:2208.14712v2, Trans. Amer. Math. Soc. 378 (2025),
7287–7335, DOI 10.1090/tran/9426, again states TC2 at
`source/arxiv-source.tex`, lines 171–179, and develops equivalent
characterizations rather than a general resolution. The current v2 source
was fetched and read. Its arXiv abstract uses the shorter title
*Homological theory of orthogonal modules*.

The local catalog was checked before discovery. Both papers were found by
identifier; their initially missing author/title metadata was repaired from
the source title blocks and the catalog refreshed. Searches of this thread's
ledger, claim catalog, campaign and notes, and of the union allocations,
found TC2's open node and implications, but no prior resolution or exact
TC2 allocation. Claims 11 and 27 distinguish its fixed-algebra equivalence
with ARC from the universal Nakayama–Tachikawa relation.

The forward-citation commands were

    uv run python tools/reference_citations.py arxiv:2211.08037v2 --json
    uv run python tools/reference_citations.py doi:10.1112/S0010437X24007395 --json

Semantic Scholar returned HTTP 429. The DOI query let OpenAlex resolve the
published paper and exhaust its one page of four citing works. They were
Chen–Xi's 2025 orthogonal-module paper, Chen–Xi's 2026 virtually Gorenstein
paper, Wang–Zhang–Luo's 2026 monomial dominant-dimension paper, and
Fang–Zhang's 2026 invariant-symmetrizing-form paper. The provider check is
partial, not globally complete. Targeted current searches and the relevant
primary-source comparisons found no general TC2 resolution; publication
novelty of the present restrictions has not been certified.

## Boundaries of the known positive results

The proposed B has radical fourth power zero and nonzero third power.
Hoshino's *Modules without self-extensions and Nakayama's conjecture*,
Arch. Math. 43 (1984), 493–500, DOI 10.1007/BF01190950, proves the
symmetric radical-cube-zero case and the trivial extension of a hereditary
algebra case. The existing derivative is
`references/derived/text/hoshino-modules-without-self-extensions-1984.txt`,
lines 311–312 and 350–351; no new extraction was needed.

Diveris–Purin, *Vanishing of self-extensions over symmetric algebras*,
arXiv:1309.1088v1, `source/arxiv-source.tex`, lines 460–475, covers
symmetric algebras with no stable ZA_infinity AR component, wild tilted
type, and trivial extensions of iterated tilted algebras. It does not cover
arbitrary trivial extensions. A split local algebra of finite global
dimension is k, so this 12-dimensional local B cannot be T(H) for an
iterated tilted H. Its actual stable AR components remain undetermined.

Chen–Xi, *Virtually Gorenstein algebras of infinite dominant dimension*,
arXiv:2509.04990v1, `source/VGADM-arxiv.tex`, lines 210–218, applies
to M=B⊕X only if End_B(B⊕X) is virtually Gorenstein. The virtual
Gorensteinness of B itself does not establish that hypothesis. The
retract and growth proof in the graded Euler note also excludes periodic,
twisted periodic, finite representation type and polynomial-growth Fg
arguments for this host. These are targeted exclusions of known
sufficient hypotheses, not a claim that every applicable theorem has
been exhausted.

## Why the original Xi–Zhang module is not the new witness

The Xi–Zhang singular presilting object supplies inspiration for the host,
but its ordinary module cannot be inflated into a TC2 witness. More
precisely, for F(T)=T^p, with t transcendental and M=N_t in the notation
of claim 68, the following refinement holds at proved/agent status:

    Hom_Dsg(A_F)(M,M[d]) is k if d=0, and zero if d≠0,
    thick(M) is equivalent to D^b(mod k).

Here k denotes the actual extension field containing t. For a=t^(p^m),
the source's projective-factorization calculation gives stableEnd(N_a)=k:
every radical endomorphism is represented by E/kh_a, and its factorization
image is (kh_a+ker μ_a)/kh_a, with μ_a(h_a)=F(a)−a≠0. Thus every
radical map factors through A_F. Syzygy maps preserve the remaining
identity class. For r>0 the stabilization formula is

    Hom_Dsg(M,M[−r])=colim_m stableHom(N_(t_m),N_(t_(m+r))).

Each term is zero by the source formula
stableHom(N_a,N_b)=k/(F(b)−a)k, since F(t_(m+r))≠t_m. Positive
vanishing is the source theorem. Finite sums of shifts of M are already
closed under cones and summands: their morphisms reduce to matrices over
k, so their cones split by kernels and cokernels. This proves the thick
description. Exact source: Xi–Zhang, arXiv:2608.29044v1,
`source/8-xz-6-xi3.tex`, lines 238–394 and 591–653; see also the
[original source audit](2026-09-01-131515-xi-zhang-singular-presilting-counterexample-audit.md).

For any finite-dimensional symmetric B, its stable Serre functor is
Ω=[−1]. Every nonzero stable object X therefore has
Hom(X,X[−1])=D stableEnd(X)≠0. There can be no fully faithful exact
transfer of this exceptional object into such a stable category.

Inflation along T(A_F)→A_F preserves its positive ordinary self-Ext as
a split summand: restriction along the algebra section retracts Yoneda
inflation. Those dimensions are p in degree one and p−1 thereafter by
the original audit. Derived induction is also unbounded, since
D Tor_i^(A_F)(DA_F,M)=Ext_(A_F)^i(M,A_F) has dimension 2p−2 for
every i>0. This says nothing about derived coinduction, which requires
a different Ext calculation. The new construction must use another
B-module with nontrivial DA_F action.

## First checked outcome and remaining step

The independent Euler audit proves that every self-orthogonal module on
the 12-dimensional host has dimension divisible by 12. At dimension 12,
its graded Hilbert vector and graded endomorphism vector must both be
(1,5,5,1), up to shifting the module. Any projective-free candidate needs
minimal generators in different degrees. The exact proof and Rust QPA
presentation check are in the linked note.

Fresh Gorenstein-symmetry and Auslander–Gorenstein comparisons did not
give a more convincing immediate mechanism: the former still needs
unrestricted product preservation in a derived Nakayama construction,
and the latter still needs a reflexivity step not supplied by finite
Ext vanishing. Those comparisons were selection work, not new terminal
targets or claimed resolutions.

The [second-grading proof](2026-09-09-154032-two-gradings-and-the-smallest-tachikawa-candidate.md)
now reduces the first surviving dimension to a six-dimensional A-module
pair (U,V) and its dual-ideal action, which is surjective or has injective
adjoint. Classification of those triples is the next module test. No
nonprojective self-orthogonal module has yet been constructed or excluded
in full.

## Canonical implications

The active target changes from the Boundedness construction to TC2.
The broad classical goal remains active. Totals are 41 allocations,
30 union resolutions and one classical resolution; this allocation and
its restrictions add no resolution.

A subsequent [surjective-action theorem](2026-09-09-155255-the-smallest-generated-tachikawa-candidate-is-projective.md) excludes that entire
nonprojective dimension-12 case. The remaining case has nonsurjective
action and injective adjoint; higher dimensions also remain open. The
allocation and resolution counts are unchanged.

The [completed first-dimension proof](2026-09-09-160020-self-orthogonal-modules-below-dimension-twenty-four.md) also closes the
cogenerated case. The resulting bound holds over every characteristic-two
field: all self-orthogonal modules on this host of dimension below 24
are projective. Higher dimensions and the full classical target remain
open. No new resolution is counted.
