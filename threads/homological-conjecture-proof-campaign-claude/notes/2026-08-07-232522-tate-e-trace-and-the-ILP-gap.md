# The Tate e-trace exists; the exact EC-gap in the ILP trace method

Date: 2026-08-07T23:25:22+09:00
Agent: claude

Primary source digested in full:
`references/items/arxiv/1103.5361v1/source/arxiv-source.tex`.  ILP's
machine: the `e`-trace `tr_e(φ) ∈ HH₀(Λ_e)`, `Λ_e = Λ/Λ(1-e)Λ`,
defined for endomorphisms of modules with `e`-BOUNDED resolutions
(`e` kills the tops of almost all terms); additivity along exact
sequences; then, when `S_e` has finite injective dimension, EVERY
module is `e`-bounded, and tracing left-multiplication by a radical
lift `a` down the filtration `Λ ⊇ aΛ ⊇ a²Λ ⊇ … ⊇ 0` forces
`ā ∈ [Λ_e, Λ_e]`; for a basic idempotent with `eΛe/eJ²e` commutative
this kills `eJe/eJ²e` — no loop.

Decisive observation: for `e = e_v` and `M = S = S_v`, the
`e`-boundedness of the minimal resolution of `S` is LITERALLY
`Ext^i(S,S) = 0` for `i >> 0` — eventual rigidity.  ILP's trace is
therefore already defined on `End(S)` for any EC-counterexample
candidate.  The reason the method does not immediately prove EC is
located precisely below.

## Theorem (Tate e-trace; proved/agent)

Let `Λ` be symmetric, `S = S_v` eventually rigid.  Then the COMPLETE
resolution `T` of `S` is `e`-bounded on BOTH tails: positive degrees
by rigidity, negative degrees because Tate duality
(`\widehat{Ext}^{-j}(S,S)* ≅ \widehat{Ext}^{j-1}(S,S)`) makes the
window finite.  For a chain endomorphism `φ` of `T`,

```text
tr̂_e(φ) := Σ_{i∈ℤ} (-1)^i tr_e(φ_i) ∈ HH₀(Λ_e)
```

is a FINITE sum, and it is homotopy-invariant: the ILP telescoping
argument now runs in both directions and both boundary terms die on
`e`-killed tops.  This is the stable trace conjectured in round 32 —
it exists.  ∎

## Parity vanishing (proved/agent)

`tr̂_e(id_S) = [Σ_{i∈ℤ}(-1)^i dim \widehat{Ext}^i(S,S)]·ē = 0`: the
CY-Frobenius pairing (round 32) matches degree `i` with degree
`-1-i`, which have OPPOSITE parity, so the Tate Euler characteristic
of any finite window vanishes identically.  The stable trace of the
identity carries no obstruction — necessarily so.

## The exact gap (durable diagnosis)

ILP's contradiction is anchored at `tr_e(a·|_Λ) = ā ≠ 0` — a trace on
the REGULAR module, which is projective, hence ZERO as a stable
object: stabilization kills exactly the anchor.  Running their
unstable argument instead requires the filtration modules `a^iΛ` to
be `e`-bounded, which eventual rigidity of `S` does NOT give.  Worse,
the gap is unfixable along that filtration in the critical case: if
the loop lift generates a chain (`l-ann_{eΛ}(a) = aΛ`), then
`M = eΛ/aΛ` satisfies `ΩM ≅ M` with `top M = S`, so
`Ext^j(M, S) ≠ 0` for ALL `j` — maximally un-`e`-bounded.  (This is
the local chain situation of rounds 16–28 reappearing inside the
corner `eΛe`: the campaign's transporter machinery is the native tool
for these filtration modules.)

## Reduced problem and two live sub-routes

EC for symmetric algebras now reduces to relocating the trace anchor:

1. FILTRATION ROUTE: find, for some lift `a` of the loop class, an
   `a`-stable filtration of `eΛ` whose subquotients are `e`-bounded.
   Equivalent obstruction: propagate eventual rigidity from `S` to
   annihilator-tower modules — precisely the ann-chain analysis this
   campaign has developed.
2. HALF-TRACE ROUTE: the unstable half-resolution trace
   `tr_e(id_S) = χ_{≥0}(S)·ē` with
   `χ_{≥0} = Σ_{i≥0}(-1)^i dim Ext^i(S,S)` IS defined (ILP's own
   lemma).  Target comparison theorem: over a symmetric algebra the
   projective-side and injective-side traces of `id_S` agree up to
   sign; this would force `χ_{≥0}(S)·ē` to be 2-torsion in
   `HH₀(Λ_e)`, a computable arithmetic constraint on the window —
   potentially contradicting `ē`'s behavior in `HH₀(Λ_e)` for loops
   surviving in `Λ_e` (compare ILP's cyclically-free analysis, where
   `W ⊆ HH₀(Λ_e)` spanned by cycle classes is shown nonzero).

## Canonical implications

- Ledger: round 33; the trace route's frontier is mapped exactly: the
  Tate trace exists but is parity-blind; the obstruction is the
  unstable anchor; two concrete sub-routes recorded.  Next: the
  half-trace comparison, and ILP's cyclically-free computation (lines
  530+) as the model for showing `ē`-classes survive in `HH₀(Λ_e)`.
