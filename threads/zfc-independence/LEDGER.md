# Thread: ZFC independence and homological conjectures

Status: complete (initial bounded investigation complete 2026-11-21)
Active mode: none
Last updated: 2026-11-21T15:01:55+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)
Active state: none

## Owner direction

The owner requests a new thread investigating whether classical homological
or related representation-theoretic conjectures might be independent of ZFC,
motivated by the Whitehead problem, with a brief explanation requiring no
prior knowledge of logic or forcing. This authorizes the present initial
investigation, not a full-resolution independence campaign.

## Conventions

The homological conjectures concern finite-dimensional unital algebras over
the stated fields and finitely generated left modules. FDC means little
finitistic dimension. GSC explicitly compares both regular module sides.
The broader Artin-ring, arbitrary-module and big-FDC versions are not
silently included.

Independence means neither provability nor refutability in ZFC.
Forcing invariance means agreement between a ground universe and its
set-forcing extension; it does not mean agreement among all models of ZFC
or provability in ZFC. Independence results retain their consistency
hypotheses.

## Current theory map

The [introductory explanation](README.md) gives the initial assessment
without assuming logic background. For relative independence of a right
approximation in the category of all modules over a hereditary algebra, and further large-cardinal / Whitehead-splitting results (including transport of Claim 5 to `k[x,y]/(x,y)²` in Claim 39), see
[lpac-implications](../lpac-implications/CLAIMS.md) (Claims 1 and 4–39).

Whitehead independence and Osofsky's global-dimension/CH equivalence are
proved/literature examples involving uncountable groups or an infinite
product ring. They provide no independence theorem for a finite-dimensional
conjecture.

Over a fixed finite field, Cartan determinant has a Π⁰₁ formulation,
ARC and GSC have Π⁰₂ formulations, and little FDC has a Π⁰₃ formulation.
All are invariant under forcing. Countable descent gives the same
invariance for universal ARC, little FDC and GSC over arbitrary fields,
algebraically closed fields, and C. The homological applications are
proved/agent and have not been independently audited.

The initial targeted search (2026-11-21) found no independence theorem for ARC,
little FDC, GSC or CDC. Subsequently, **three of the four conjectures have been refuted in ZFC over every field** (hence are decidable/false in ZFC, assuming `Con(ZFC)`): ARC over every nonzero commutative ring (`hexagon:2612.03817v1`, `PALOMAR-2026-12-24-000158`), GSC over every field (`hexagon:2612.01488v1`, `PALOMAR-2026-12-23-000024`), and little FDC over every field (`hexagon:2612.01488v1` Cor. B; `openai-homological-counterexample-audit:5, 9`). The logical-complexity and forcing-invariance statements of Claims 3–4 remain mathematically valid, with **CDC** now the sole open conjecture of the four.

For the ordinary Kronecker algebra over ℂ or 𝔽₂, [splitting against one countable-dimensional module and its direct sums](notes/2026-11-21-150155-whitehead-splitting-for-kronecker-modules.md) gives a Whitehead-type independence theorem in the category of all modules.

## Evidence

- [Logical complexity, countable descent and forcing](notes/2026-09-25-235043-logical-complexity-and-forcing.md).
- [Source checks and search boundary](notes/2026-09-25-235043-source-checks.md).
- [Related homological conjecture map](../homological-implications/LEDGER.md).

## Current opportunities

A useful next investigation would examine an actual reduction from an
independent arithmetic statement, or identify the proof-theoretic strength
of one precisely scoped conjecture. Merely changing CH by forcing cannot
change the assertions covered by claim 4.

The general Artin-ring and big-module formulations need their own coding
and absoluteness analyses. No extension to them is automatic.
