# Projective modules refute the literal formulations of two composition questions

Date: 2026-09-07T13:10:25+09:00
Agent: codex

Evidence: proved/agent corollary of a standard, literature-explicit example. Not a numbered campaign resolution.

## Source and qualification

Auslander–Reiten, *Modules determined by their composition factors*, Illinois Journal of Mathematics 29 (1985), 280–301, [DOI](https://doi.org/10.1215/ijm/1256045730), p. 295 (AUS-F037 PDF p. 16), asks the two questions imported as AUS-041 and AUS-042. The first compares indecomposables neither of which starts a short chain; the second assumes both functions X↦length Hom(M,X) depend only on [X]. Neither question as printed excludes projective M,N. Both are false with that literal scope.

This is a source-qualification issue. Under the paper's definition X→Y→DTr X, a projective X starts no short chain because DTr X=0. Its displayed Example 4.2(a) on p. 294 cannot apply literally to projectives without an additional alternative or qualification. We do not silently infer that a missing nonprojectivity restriction was intended, or claim that this elementary example settles such a restricted version. The original definition, example, and question pages were checked, with PDF pp. 15–16 visually verified.

## Counterexample

Over any field let B=k(1⇄2)/J², where J is the arrow ideal. The indecomposable projectives P_1 and P_2 are nonisomorphic: their simple tops are different. Both have the same composition class [S_1]+[S_2]. Since τP_i=0, neither starts a short chain. This refutes the literal AUS-041.

For every finite B-module X, evaluation at the corresponding vertex gives

`dim_k Hom_B(P_i,X)=dim_k X_i=[X:S_i]`.

Thus both Hom-length functions depend only on [X], even without restricting X to indecomposables. The same pair refutes literal AUS-042. Over the Artin base k, length and k-dimension agree.

The projective pair is explicitly recorded in Peigen Cao, *Modules determined by their Newton polytopes*, [arXiv:2501.07310v2](https://arxiv.org/abs/2501.07310v2), Example `ex:A2`, local `main.tex`, lines 194–222. It was already identified in this thread's [composition-factor literature audit](2026-09-07-114529-tau-rigid-composition-literature-audit.md). Cao does not formulate these two short-chain/Hom-function applications; they are the elementary agent corollaries above. No new construction or publication novelty is asserted.

## Canonical implications

AUS-041 and AUS-042 now record that their literal formulations are refuted by projectives, with intended nonprojective variants uncertified. These source corrections are excluded from new campaign allocation. The substantive algebra-wide nonprojective question AUS-044 has a separate [ten-dimensional refutation](2026-09-07-131025-global-tau-rigidity-does-not-determine-composition-factors.md).
