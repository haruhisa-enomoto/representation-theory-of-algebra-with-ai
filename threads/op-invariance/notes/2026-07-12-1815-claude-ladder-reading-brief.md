Date: 2026-07-12 18:15 JST
Agent: claude
Type: handoff

# Reading brief: Iyama's τ-categories I–III vs the corank-tower hole calculus

For a fresh session (owner-approved; this session at 76% context). Purpose:
targeted reading, NOT linear study — check whether the ladder calculus
already contains the lemmas the corank program is re-deriving, and import
them at `proved/literature` where exact.

## Sources (already fetched)

- `references/derived/text/iyama-tau-categories-i.txt` (Ladders)
- `references/derived/text/iyama-tau-categories-ii.txt` (Nakayama pairs)
- `references/derived/text/iyama-tau-categories-iii.txt` (Auslander orders)
- Context/dictionary: `references/items/arxiv/math0307392v1/source/TAU4new.tex`
  and the program note
  `threads/op-invariance/notes/2026-07-12-1352-claude-tau-mesh-calculus-program.md`.

## State to load first (in this order, nothing else needed)

1. `2026-07-12-1234-claude-corank3-theorem-complete.md` — the proved
   corank-3 machinery: Lemma E ("unit trick"), Lemmas C/D (2-cycles,
   τ-fixed partners), badness law `bad ⟺ τz = P`.
2. `2026-07-12-1608-claude-cbhr-triangle-vanishing-simplification.md` —
   CBHR: no sectional bypasses in finite type; chord clauses vacuous.
3. `2026-07-12-1712-claude-deletability-law-corank45.md` — law L4 (fed +
   founded + τ-chain kill), exact on the 143 corank-4 classes;
   corank-5: pattern-determination holds (223 classes, 0 mixed) but L4
   misses one mechanism: INTERNAL-τ MESH-COLLAPSE (`e∘ℓ = 0` of the
   almost-split sequence at a multi-fed member `m` with `τm ∈ D` makes
   its feeders' images redundant modulo each other).

## The three questions (read for these; stop when answered)

Q1 — LADDER TERMINATION. Is there a general lemma of the form: for `P`
noninjective with left almost-split `ℓ: P → E`, every radical map out of
`P` factors through `ℓ`, and iterated factorization through a FIXED
returning channel terminates because `1 − ρ` is invertible for
`ρ ∈ rad End(P)` (or a Harada–Sai-free equivalent)? This is Lemma E. If
[I1]'s ladder theory states it (likely as: ladders of a τ-sequence
stabilize / compute `radⁿ` with termination at walls), import it and cite;
our Lemma E becomes a corollary.

Q2 — MESH RELATIONS ALONG LADDERS. Does the ladder calculus have a lemma
computing, for an a.s. sequence `0 → τm → ⊕ᵢ Eᵢ → m → 0`, the mutual
redundancy of the component images `im(Eᵢ → m)` modulo the others plus a
trace ideal — i.e., the exactness relation `e∘ℓ = 0` packaged as a
statement about coverings/holes? This is the missing recursive clause of
L4 (the corank-5 mechanism). Look in [I1] where ladders pass a vertex
whose τ-translate is inside the ladder's support, and in [I2]'s
Nakayama-pair mechanics (`η⁺` recursion hitting interior vertices).

Q3 — HOLE MODULES. Our defect objects are `H(w) = w / t_C(w)` for a
cofinite `C`. Does the ladder/rejection formalism (also [I4-paper] =
`references/items/papers/iyama-rejective-subcategories` and τ-cat II–III)
treat quotients of a τ-category by the ideal `[C]` (factor τ-categories —
math/0307392 §1.3 cites [I4;1.4] "the factor category is again a
τ-category") in a way that makes `H(w)` and its coverings the
τ-sequences OF THE FACTOR CATEGORY `mod A/[C]`? If yes, the whole
deletability law may be re-stated as: `D` deletable ⟺ in the factor
τ-category `ind A/[ind A ∖ D]`, no member of `D` has a zero... (find the
right formulation there — this could make pattern-determination a
one-line consequence of the factor-category structure theorem.)

## What to do with answers

- Any YES: file the exact-source citation (statement + hypotheses + line
  range per AGENTS.md), restate the corank lemma as corollary, and mark
  the corresponding piece of L4's proof plan as literature-backed.
- Q3-YES is the big one: then formulate the uniform deletability law
  inside the factor τ-category and re-test against the committed
  corank-4 table (`data/op-invariance/corank4_pattern_recon_v1.json`,
  checker logic in `2026-07-12-1712-...` §1) and the corank-5 scratch
  scope.
- All NO: the hole calculus is genuinely new; proceed to prove L4
  clause-by-clause with our own machinery (plan in `...1712` §4).

## Warnings

- Ladders in [I1] may be stated for orders/lattices — check hypotheses
  transfer to artin algebras (math/0307392 §1.3.3 is the artin-algebra
  form of the recursion; use it as the bridge).
- Do not linear-read [I3-paper]; τ-cat III (Auslander orders) is likely
  only needed if Q3 leads into rejection theory.
- Cite by filename + line ranges; the extractions are OCR-ish text, so
  verify formula readings against math/0307392's restatements when
  possible.

## Proposed ledger changes

None (reading brief).
