# Thread: ZFC independence and homological conjectures

Status: complete (initial investigation 2026-11-21, legacy results updated 2026-12-31)
Active mode: none
Last updated: 2026-12-31T21:12:05+09:00 by Codex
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
An Artin algebra is finite over a commutative Artinian ring. Results
for Artin algebras, general Artinian rings and big FDC (arbitrary
left modules) are indicated separately.

Independence means neither provability nor refutability in ZFC.
Forcing invariance means agreement between a ground universe and its
set-forcing extension; it does not mean agreement among all models of ZFC
or provability in ZFC. Independence results retain their consistency
hypotheses.

## Current theory map

The [introductory explanation](README.md) gives the initial assessment
without assuming logic background. For relative independence of a right
approximation in the category of all modules over a hereditary algebra, and further large-cardinal / Whitehead-splitting results (including transport of Claim 5 to `k[x,y]/(x,y)²` in Claim 39), see
[lpac-implications](../lpac-implications/CLAIMS.md) (Claims 1 and 4–41).

Whitehead independence and Osofsky's global-dimension/CH equivalence are
proved/literature examples involving uncountable groups or an infinite
product ring. They provide no independence theorem for a finite-dimensional
conjecture.

[Arithmetic bounds for all Artin algebras](notes/2026-12-31-211030-arithmetic-forms-over-all-artin-algebras.md) now give
Π⁰₁ for Cartan determinant, Π⁰₂ for ARC, GSC and big FDC, and Π⁰₃
for little FDC. They apply also over arbitrary fields, fixed finite
fields and ℂ. Any CDC failure in these scopes would have a finite
checkable certificate. [Finite coefficient descent](notes/2026-12-31-210817-finitistic-dimensions-and-finite-coefficient-data.md)
preserves both finitistic dimensions even in mixed characteristic.
For a fixed left Artinian ring, [big finitistic dimension](notes/2026-12-31-210917-finite-certificates-for-big-finitistic-bounds.md)
is forcing invariant. Claims 6–7 include the general Artinian ring
bounds and distinguish the one-sided case. These homological
applications are proved/agent, without independent audit or owner check.

The initial targeted search (2026-11-21) found no independence theorem for ARC,
little FDC, GSC or CDC. Subsequently, **three of the four conjectures have been refuted in ZFC over every field** (hence are decidable/false in ZFC, assuming `Con(ZFC)`): ARC over every nonzero commutative ring (`hexagon:2612.03817v1`, `PALOMAR-2026-12-24-000158`), GSC over every field (`hexagon:2612.01488v1`, `PALOMAR-2026-12-23-000024`), and little FDC over every field (`hexagon:2612.01488v1` Cor. B; `openai-homological-counterexample-audit:5, 9`). The little FDC counterexamples also refute universal big FDC. **CDC** remains open.

For the ordinary Kronecker algebra over ℂ or 𝔽₂, [splitting against one countable-dimensional module and its direct sums](notes/2026-11-21-150155-whitehead-splitting-for-kronecker-modules.md) gives a Whitehead-type independence theorem in the category of all modules.

## Evidence

- [Logical complexity, countable descent and forcing](notes/2026-09-25-235043-logical-complexity-and-forcing.md).
- [Source checks and search boundary](notes/2026-09-25-235043-source-checks.md).
- [Related homological conjecture map](../homological-implications/LEDGER.md).

## Current opportunities

Whether the Cartan determinant conjecture is provable or independent
remains open. The arithmetic bounds restrict the possibilities for
independence. Changing CH by forcing cannot change these assertions.
