# Infinite-field profiniteness: exact gap and a Kronecker diagnostic

Date: 2026-10-03T07:13:05+09:00
Agent: Codex, Windows/WSL bounded source follow-through
Status: primary-source comparison; symbolic diagnostic proved/agent. The existing core retains the bounded independent no-gap check reported by dot; this note is not a new independent audit or priority certification.

## Strongest defensible assessment

For a finite-dimensional algebra A over any field and any finite right module M, the checked core constructs a finite N=M direct-sum G such that T -> t_T(N), ordered by inclusion of actual submodules, is a finite complete lattice quotient retaining t_T(M). Its added summands have length at most length(M). This implies profiniteness of tors A. The core needs only Enomoto's solid-cut finiteness, arXiv:2609.10217v2, Theorem 2.5(2), with arbitrary-field conventions at source/main.tex:264--278 and theorem/proof at 464--499. Brick-only completion has separate constructing-agent evidence and is not needed for this conclusion.

This extends the FINITE-DIMENSIONAL ALGEBRA CASE of Barkley's finite-field theorem to arbitrary fields and supplies an actual-module realization. His theorem also covers infinite-dimensional quotients of finite-quiver path algebras over finite fields; our core does not claim that whole scope over arbitrary fields. Relative to the precise prior results located, this is a substantive extension, not merely another realization of a located all-fields theorem. Publication priority for the general assertion remains unresolved. No named open problem has been verified as solved.

Core proof and its evidence provenance: [existing proof](2026-10-03-020536-core-finite-completion-proof.md). The [preceding comparison](2026-10-03-065951-profinite-torsion-lattices-prior-theorem-comparison.md) retains the broader table and removes finite bounded-brick sets from possible novelty.

## Exact primary-source boundary

[Barkley, *Infinite root systems in algebra and geometry*, April 2025](https://gtbarkley.org/papers/Thesis.pdf):

- Definition 2.4.3, printed p.31 (PDF 41): a cofinite congruence is a COMPLETE lattice congruence with finite quotient; profinite means every two unequal elements are separated by one such congruence. Thus arbitrary joins and meets, including empty families, matter, not only finite operations or finite sets of observations.
- Lemma 4.4.6, p.76 (PDF 86): k=F_p, A a quotient of kQ for a finite quiver Q, and the category is rep_fd(A). Contract bricks of dimension greater than d; Lemma 4.4.5 makes that set forcing-closed. Finitely many representation structures of bounded dimension over a finite field make the quotient finite. Increasing d separates torsion classes. The counting argument works over every finite field; this is an immediate extension of the literal F_p statement.
- Corollary 2.4.28, p.43 (PDF 53), with Proposition 4.4.4, p.75: for the brick factorization system, profiniteness reduces to each brick belonging to a finite forcing-open subset. Images/coimages already exist. Over an infinite field, the missing counting step is NOT repaired by the fact that forcing predecessors have bounded length/dimension: infinitely many isoclasses can have one fixed small dimension.
- Corollary 4.5.3, pp.84--85 (PDF 94--95), is a genuine infinite-field precedent for affine preprojective algebras with finite-dimensional NILPOTENT modules, under the algebraically closed field convention in Section 4.1. Its proof keeps one imaginary brick together with finitely many relevant real bricks. Adaptive finite selection is therefore already present in a special setting.
- Lemma 2.4.8, pp.32--33, and Proposition 2.4.11, pp.35--36, already provide abstract cofinality and inverse-limit formalism. Credit them separately from the module construction.

I searched the whole 126-page thesis text and checked the relevant surrounding statements. No explicit general question or conjecture asserting profiniteness of tors A over arbitrary/infinite fields was located. Conjecture 3.0.7, p.47 (PDF 57), is instead about Bic(W) for Coxeter groups. Neither an identification with arbitrary tors A nor an implication solving that conjecture is supplied here.

The closely related primary sources inspected in this follow-through also do not supply such a formulation or general finite-separation theorem:

- [Barkley, arXiv:2502.05875v1](https://arxiv.org/abs/2502.05875v1), source/main.tex:397--405: the conjecture concerns extended weak order for Coxeter groups.
- [Reading--Speyer--Thomas, arXiv:1907.08050v2](https://arxiv.org/abs/1907.08050v2), Theorem 6.3, source/arxiv-source.tex:2458--2474: restriction to a forcing-upset gives a complete quotient. Finiteness of suitable retained sets is additional.
- [DIRRT, arXiv:1711.01785v4](https://arxiv.org/abs/1711.01785v4), Theorem 3.1 and Proposition 3.2, source/arxiv-source.tex:1388--1403, and forcing discussion 1589--1614: complete semidistributivity, bialgebraicity and forcing restrictions do not themselves state finite complete-quotient separation.
- [Treffinger, arXiv:2608.04233v1](https://arxiv.org/abs/2608.04233v1), source/main.tex:918--922: tors A is the inverse limit of bounded-length restrictions tors_ell A, which need not be finite. The introduction at 340--343 conjectures connectedness of their Hasse quivers, not profiniteness of tors A.

This is a bounded source check, not examination of every item in the thesis bibliography or an exhaustive forward-citation search. Absence of a located formulation is not evidence that nobody has asked the question.

## Diagnostic: infinitely many short bricks, seven observation values

Take an infinite field k and the Kronecker algebra A=k(a=>b), with arrows x,y:a->b and the right-module convention that arrows act in this direction. Let Sa,Sb be its simples. For lambda in k put R_lambda=(k,k; x=1,y=lambda), and put R_inf=(k,k; x=0,y=1). These are pairwise nonisomorphic bricks of composition length 2.

For distinct parameters lambda and mu, the equations for a morphism between the two one-dimensional representations give Hom(R_lambda,R_mu)=0. Hence tors(R_lambda) lies in left-perp(R_mu) and does not contain R_mu. Its bounded-length restriction does contain R_lambda. Thus tors_2 A is infinite; so is tors_4 A. This proves the required global infinitude without enumerating representations or torsion classes.

Now prescribe M=R_0 direct-sum R_inf, of length 4, and choose

    N=M direct-sum Sa direct-sum Sb.

The [existing four-brick argument](2026-10-03-021958-finite-observations-need-not-be-torsion-lattices.md) applies over any field. Each selected R has only the submodules 0,Sb,R, with R/Sb=Sa. Therefore H={Sa,Sb,R_0,R_inf}, together with zero, contains all submodule/quotient endpoints of its members. Restrictions of a torsion pair to H are mutual Hom orthogonals. Intersection on the torsion side gives arbitrary meets, and intersection on the torsion-free side gives arbitrary joins; full-summand tests identify the resulting complete quotient with actual t_T(N).

Its membership patterns are exactly empty, {Sb}, {Sa} union X for X a subset of {R_0,R_inf}, and H: seven in total. The listed patterns occur as 0, tors(Sb), tors(Sa direct-sum sum(X)), and mod A. No global classification is used. We retain the earlier example's proved/agent status and do not turn its finite QPA checks into the reason for infinite-field validity.

The addition has a real role. Set T=tors(M), V=mod A, and W=tors(Sb). Then

    t_T(M)=t_V(M)=M,
    T meet W=0,   V meet W=W,
    t_W(M)=soc(R_0) direct-sum soc(R_inf) != 0.

Indeed Hom(M,Sb)=0, so T is contained in left-perp(Sb), while W=add(Sb). Equality of M's observations therefore fails to be a meet congruence. Adding Sa,Sb repairs complete-quotient compatibility. The quotient can forget all unselected regular parameters even though bounded-length restriction must distinguish them. This is the structural distinction the example diagnoses, not a newly claimed Kronecker theorem.

## What remains worth asking

The unresolved priority question is precise: has finite forcing-open neighborhood existence for EVERY brick of EVERY finite-dimensional algebra over an arbitrary field already been proved elsewhere? By Barkley's criterion this would already give the abstract profiniteness consequence. A located theorem with these hypotheses would materially change the attribution; a result only for finite fields, affine preprojectives, or finite bounded-brick sets would not.

For the present research narrative, the explanatory question has a positive answer: can finite actual-module observations be made compatible with all lattice operations even when global length truncations remain infinite? The core says yes, by recursively retaining only solid-cut endpoints; the example shows both the need for completion and the failure of global counting. No further conjecture is manufactured at this checkpoint. Recommend a bounded forward-citation/priority check of the precise finite-neighborhood assertion if parent wants to continue, rather than re-proving inverse-limit formalism or resuming canonical realization.

## Source preservation and canonical implications

A new full-text derivative was prepared with the repository tool from the already preserved thesis PDF, without changing its original or the earlier selected-page derivative:

- references/derived/text/barkley-infinite-root-systems-thesis-full.txt
- references/derived/text/barkley-infinite-root-systems-thesis-full.metadata.json

Original SHA256 remains de16a1250bb06028e4d428e93b4d31e27da27e4578e34e9a19fd4a8c4ed059ae. Earlier visual checks cover the main definitions/theorems; the existing rendered PDF page 95 was additionally inspected for the affine proof. The short narrative is added to the existing ledger. Claim statements and audit levels are unchanged. No new computation, thread, manuscript edit, publication, or remote push is part of this checkpoint.
