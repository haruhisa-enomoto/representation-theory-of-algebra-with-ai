Date: 2026-07-16T13:41:39+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# The Zwara sandwich: both realization sequences are E-exact

Source: Zwara, *Degenerations for modules over representation-finite
algebras* (local `references/derived/text/zwara-degenerations-representation-finite.txt`,
Theorem 1, lines 61-66): for representation-finite `A` over an
algebraically closed field, `M <=_Hom N` yields test modules `Z, Z'` and
exact sequences `0 -> N -> M + Z -> Z -> 0` and
`0 -> Z' -> M + Z' -> N -> 0`.

Applied to the knitting base case (`M = T_Y`, `N = Y`; the package gives
`T_Y <=_Hom Y` with `E`-equality):

1. **Both sequences are E-exact** (proved): applying `[X, -]`, `X in E`,
   the connecting images `e_X`, `d_X` satisfy `[X, T] = [X, Y] - e_X`
   resp. `- d_X`, and the package's `E`-equality forces both to vanish.
   So both are conflations of the `add E`-relative structure.
2. **The sandwich** (proved): `Y` is simultaneously a quotient of an
   `add E`-module (the violation datum) and a SUBMODULE of `T_Y (+) Z`
   with `T_Y in add E` and cokernel `Z` (first Zwara sequence).  Dually
   `Y` is a quotient of `T_Y (+) Z'` with kernel `Z'`.
3. The remaining freedom is the test module `Z`: if `Z` could be chosen
   in `add E` (or its non-`E` part absorbed by iteration/minimality),
   then `Y in Sub(add E) cap Fac(add E)`, and the clash would reduce to
   a Gen-cap-Cogen statement — the projective-quotient-algebra identity
   `Gen C cap Cogen C = Add C` (Crawley-Boevey--Sauter, pinned in
   `2026-07-16-065433`) is the model for when such sandwiches collapse.
   Controlling `Z` (Riedtmann-style iteration, minimal choice, or the
   explicit construction inside Zwara's proof, Section 3.3 of the local
   text) is the sharpest current form of the knitting gap.

## Proposed ledger changes

- Record facts 1-2 at `proved/agent`; the knitting gap is now
  test-module control in the Zwara sandwich (with the CBS collapse as
  the model finish), replacing the flow/ledger plan.
