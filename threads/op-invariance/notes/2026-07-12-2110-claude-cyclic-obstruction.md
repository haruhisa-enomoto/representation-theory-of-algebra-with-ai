Date: 2026-07-12 21:10 JST
Agent: claude
Type: computation

# Round-6 obstruction: the cyclic hook law needs τ-periodicity structure theory; 96 constrained hookless-kill patterns

Corank-4 campaign. The cyclic sector's hook law (killed ⟺ marked hook, on
rooted cyclic 4-sets) was attempted as a constrained-pattern exhaustion:
enumerate all decorated 4-patterns satisfying the PROVED realizability
filters —

- loop-free, internal mesh restriction, τ-injectivity;
- CBHR no-transitive-triangle (proved/literature);
- Lemma D (2-cycles have a τ-fixed member; row 33);
- Lemma X (wall 2-cycles are projective-injective; `...1940`);
- no arrow `τw → w` (mesh/loop argument);
- ladder termination ([I3;7.3], artinian) —

and check the law on the rooted cyclic survivors. Result
(`experiments/op-invariance/cyclic_hook_law_constrained_check.py`):
5140 constrained rooted cyclic patterns, 48 excluded by non-termination,
**96 violations** — patterns killed WITHOUT a hook. Representative:

```text
E = {0→2, 0→3, 1→2, 2→0, 3→0},  P = {1},  τ0 = 0, τ3 = 2:
dead member 3 (ladder: {0} → ({2,3} − 2)₊ = {3} → ({0} − 0)₊ = 0);
no marked hook (N⁻(3) = {0}, but N⁻(0) = {2,3} is not a singleton).
```

Its mechanism: a τ-FIXED vertex `0` whose 2-cycle partners `2, 3` lie in
ONE τ-ORBIT (`τ3 = 2`) inside `N(0)`. On the 16-algebra battery such
configurations never realize (the hook law verified unconditionally), so
these 96 patterns must be UNREALIZABLE — but excluding them requires
structure theory of τ-periodic vertices beyond the current lemma set.
What IS proved en route: the 2-cycle partners of a τ-fixed vertex `u` are
τ-PERIODIC with τ-orbit inside `N(u)` (slide `v → u` to `τv → u`;
`N(u)∖P` is finite and τ-stable). The missing input is of
Happel–Preiser–Ringel type (subadditive functions on stable translation
quivers / tube structure in rep-finite AR quivers): how τ-periodic orbits
can attach to walls and to each other in a FINITE connected AR quiver with
projectives. Options: (a) import HPR/Riedtmann-type literature (a
literature session against `references/`); (b) prove the needed exclusion
directly with length-defect arguments extending Lemma X to τ-orbit
neighbourhoods of τ-fixed vertices; (c) restate the corank-4 assembly to
carry the 96 patterns as explicitly-vanishing correction terms (their
embedding counts would need a separate vanishing proof — same work).

## Campaign status after round 6

PROVED: Theorems L, R, M, E0, C (cyclic packet sector, non-degenerate);
Lemmas X, NF, S1, S2, V, W, T1–T3, J1/J2 typologies, stratum lemma;
K₄ = W₄ᵗᵒᵗ − D₄ᵗᵒᵗ structure with the acyclic hook law.
PROVED-MODULO-TABULATION: the chain-sector flux identity (run-by-run
bookkeeping, `...2055` §3; generic cases closed, finite case list open).
OPEN WITH PRECISE OBSTRUCTION: cyclic hook law + τ-fixed cyclic-orbit
degeneracies + descent corrections — all gated on the τ-periodicity
structure input above.

## Proposed ledger changes

None applied without owner instruction. If recorded: the obstruction above
as the corank-4 frontier ("τ-periodicity structure input needed for the
cyclic sector; chain sector = flux tabulation"), with Theorem C and the
round-5/6 lemmas as new proved/agent rows per the earlier notes' proposals.
