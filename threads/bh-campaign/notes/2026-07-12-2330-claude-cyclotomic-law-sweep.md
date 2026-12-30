Date: 2026-07-12 23:30 JST
Agent: claude
Type: computation

# Cyclotomic-product law: full-corpus confirmation (278/278), the trivial half proved, and the q-integer refinement

Row 28's census law (2026-07-10, "palindromic ⟺ product of cyclotomic
polynomials, 281/281") re-tested on the full current stored corpus with an
independent exact-arithmetic implementation. Run record:
`results/bh-campaign/cyclotomic_law_sweep_v1.md`,
`data/bh-campaign/cyclotomic_law_sweep_v1.json`.

## 1. The trivial half is a proof

**Proposition.** Every profile that is a product of cyclotomic polynomials
is palindromic. Proof: `R_A(1) = #closed sets > 0`, so `Φ₁ = q − 1` does
not divide `R_A`; every `Φ_d` with `d ≥ 2` is reciprocal; a product of
reciprocal polynomials is reciprocal, and a reciprocal polynomial with
positive leading/constant terms is palindromic in the profile sense. ∎

So the entire content of the law is the converse: **palindromy forces all
roots onto the unit circle** (by Kronecker's theorem this is the correct
equivalent form: reciprocal + all roots on `|z| = 1` ⟺ cyclotomic
product). A palindromic profile with Mahler measure > 1 would refute it.

## 2. Sweep outcome

508 distinct stored profile vectors (all `data/**` JSONs, keys
`profile`/`rank_poly`, excluding `data/bh-campaign` self-outputs), 278
palindromic: **278/278 are cyclotomic products, zero violations.**
Methodological caveat recorded in the results file: an over-broad first
harvest (also matching `whitney`/`poly` keys) produced 316 spurious
violations — all non-algebra vectors (abstract convex geometries, fiber
polynomials, including this program's own outputs). Corpus hygiene
matters; the provenance field in the data file makes future audits easy.

## 3. Refinement: the cyclotomic monoid is the right class

At least 208 of the 278 are products of q-integers `[k]_q` (Weyl-Poincaré
style), but at least 70 are cyclotomic products that greedy `[k]_q`
factorization rejects. So palindromic profiles genuinely occupy the larger
cyclotomic monoid — any structural proof should target cyclotomics (unit
circle), not q-integer factorizations.

## 4. Standing of row 28 and next steps

The palindromy characterization now has: the radical/socle obstruction
(note 1910 Corollary 3, necessary condition), the crossing mechanism (note
2050 §4), the law confirmed at 278/278 with the trivial half proved, and
the Mahler-measure reformulation. Natural attacks: (i) prove the law for
closed classes where profiles factor (Nakayama, rad²-zero — the latter's
`[W(G)]_q/(1+q)^s` form is already a cyclotomic product, so the law HOLDS
THERE by row 28(a) + Proposition 1); (ii) hunt violations in fresh
territory (algebras outside all stored censuses — e.g. the poset/mesh
battery families at larger size); (iii) connect palindromy ⟹ unit-circle
to a self-duality of some graded object (no candidate yet; row 17 warns
rank symmetry is NOT lattice self-duality).

## Proposed ledger changes

None without owner instruction. If recorded: row 28(b) upgrade the census
law's evidence to this sweep (278 distinct profiles, zero violations,
independent implementation), add the proved trivial half (§1) and the
Mahler-measure equivalent form, and note the q-integer refinement (§3).
