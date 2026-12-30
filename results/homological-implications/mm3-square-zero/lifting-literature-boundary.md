# Nilpotent quotients and silting generation: supporting source boundary

Author: /root/homological_candidates, 2026-09-28. Bounded theorem retrieval for the Martínez–Mendoza Conjecture3 strand. No other agent's proof was read or checked. No new conjecture is selected.

## Requested interface

For a finite-dimensional algebra A and a general nilpotent ideal I, put B=A/I. The supplied problem has a presilting perfect A-complex R whose reduction B⊗_A R is tilting, together with a surjection on degree-zero endomorphism rings. The desired conclusion is that R generates per(A). Centrality of I and a splitting B→A are not available.

No primary theorem matching this interface was located in the bounded search. This is a search result, not a claim that such a theorem does not exist.

## Exact retrieved boundaries

1. Eisele, *Bijections of silting complexes and derived Picard groups*, arXiv:2101.06258v2, local `source/silting_reduction.tex`, §6 lines863–940; published DOI10.1112/jlms.12591.

   The setting is an order Γ over a complete discrete valuation ring R, reduced modulo its central uniformizer π. Proposition `prop reduction silting` reflects and preserves positive Hom-vanishing. Proposition `prop silti to silt` identifies reduction being silting with the lift being **torsion-silting**, a weaker definition explicitly introduced there. The discussion at921 distinguishes this from actual generation. The remark at918 invokes Rickard's Theorem3.3 to lift an actually tilting reduction in this DVR-order setting. These statements do not apply to an arbitrary noncentral nilpotent ideal.

   Primary published page: https://londmathsoc.onlinelibrary.wiley.com/doi/full/10.1112/jlms.12591

2. Eisele–Janssens–Raedschelders, *A reduction theorem for τ-rigid modules*, arXiv:1603.04293v1, local `source/master.tex`, main theorem678–682; DOI10.1007/s00209-018-2067-4.

   It treats **two-term** rigid/silting complexes and assumes I⊆(Z(A)∩rad A)A. The introduction361–365 describes successive centrally generated quotients. This gives neither arbitrary nilpotent ideals nor arbitrary-length complexes. Eisele's later introduction at200 explicitly warns that the analogous lifting assertions fail for longer complexes.

   Primary record: https://arxiv.org/abs/1603.04293

3. Gnedin, *Silting theory under change of rings*, arXiv:2204.00608v1. The official arXiv record checked on2026-09-28 lists only v1, submitted2022-04-01. The abstract concerns an R-algebra over a commutative noetherian complete local base and quotients Λ⊗_R R/a by base ideals. The local catalog had no item. No source was fetched, per the parent's instruction not to fetch merely to confirm this visibly central-base boundary. Exact internal theorem hypotheses have therefore not been read and are not asserted.

   Primary record: https://arxiv.org/abs/2204.00608v1

4. Split-by-nilpotent extension results found by the search explicitly assume a splitting. For example Gao–Huang, *Support τ-Tilting Modules under Split-by-Nilpotent Extensions*, arXiv:2004.14141, states that hypothesis in its official abstract. This cannot supply the nonsplit interface.

   Primary record: https://arxiv.org/abs/2004.14141

## Why an unrestricted lifting slogan is insufficient

There is an elementary obstruction even if a presilting lift is already given. Use representations of Q:1→2. Let P₁=(k→k), P₂=(0→k), and R=(P₂→P₁) in degrees−1,0, with the natural inclusion. Then R is the minimal projective resolution of the exceptional simple S₁. Thus End(R)=k, Hom(R,R[i])=0 for every i≠0, and thick(R) is the rank-one exceptional subcategory equivalent to per(k), not per(kQ).

For I=rad(kQ), B=k×k and the reduced differential is zero. Thus R⊗_A B≅S₂[1]⊕S₁, which is a tilting generator of per(B): its two summands are shifts of the two distinct simple projectives. Nevertheless R is not a generator of per(A).

The induced endomorphism map is k→k×k, λ↦(λ,λ), and is not surjective. Consequently this example does **not** contradict the supplied stronger interface. It shows that endomorphism-surjectivity cannot be dropped from any proposed theorem. It is a direct symbolic example, with no computational dependency.

## Search coverage and remaining boundary

Local catalog queries covered silting/nilpotent, Eisele's bijections paper, Rickard lifting, Gnedin change of rings, and noetherian silting. Focused web queries combined silting or tilting complexes with nilpotent ideals, lifting, endomorphism-surjectivity, central reduction, and noncommutative change of rings. Primary pages and the locally available Eisele/EJR sources were used for the assertions above. No citation-provider job or catalog mutation was performed.

The missing input remains a genuinely noncentral, nonsplit generation-lifting theorem with the supplied additional endomorphism condition, or a new direct proof using the special truncated-resolution structure. Nothing in the retrieved literature closes that step.
