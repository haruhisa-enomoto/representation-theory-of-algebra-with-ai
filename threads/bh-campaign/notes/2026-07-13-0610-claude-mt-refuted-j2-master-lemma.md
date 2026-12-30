Date: 2026-07-13 (sequence ID 0610; wall clock ~02:05 JST)
Agent: claude
Type: counterexample

# Conjecture MT refuted by the D4 highest root; Conjecture J2 (nonlocal = junction root) is the master lemma — it implies the CFY hard direction

## 1. MT is FALSE — classical witness

The highest-root module `W = (2,1,1,1)` of hereditary D4 in the SOURCE
orientation (`0→1, 0→2, 0→3`) has `rad W` = the three arm components, so
`top W = S₀²` — isotypic. Machine-certified (armesh: module index 8,
length 5, top `[2,0,0,0]`; the earlier "no isotypic tops" scans simply
did not include this algebra's tops). Conjecture MT (note 0545) is
REFUTED by a completely classical object; consistently, `W` is generated
by the single proper indecomposable `P₀` (projective cover `P₀² ↠ W`),
so the CFY-isotypic configuration is REAL — explaining why the CFY
residue resisted repeated attacks (owner's report).

## 2. The split-junction lemma (proved) and the corrected chain

> **Lemma SJ.** Every junction `(T, W)` (`|T| ≥ 2`, minimal) is split by
> some closed set. Proof: `C := cl(T ∖ {t₁})` for any `t₁ ∈ T`.
> Minimality gives `W ∉ C` and `t₁ ∉ C` (either membership would let
> `T ∖ {t₁}` generate `W`), while `t₂ ∈ C`. ∎

With Theorem UC-CIRC this upgrades the distributivity dictionary:

> `L_Q(A)` distributive ⟺ every closed set left-modular ⟺ NO junctions
> exist at all.

## 3. Conjecture J2 — the master lemma

> **Conjecture J2.** Every NONLOCAL indecomposable is a junction root:
> it admits at least one minimal jointly-epi team of size ≥ 2 (possibly
> alongside singleton teams).

Certified on hereditary D4-source: junction roots = `{W}` = the nonlocal
modules exactly, with three minimal teams `{9,10}, {9,11}, {10,11}`
(pairs of length-3 modules), COEXISTING with the singleton team `{P₀}`.
Trivially true on all-local algebras. Lemma J1 gives the converse
inclusion (junction roots ⊆ nonlocals). J2 ⟹:

1. **CFY hard direction, classification-free**: distributive ⟹ (Lemma
   SJ + UC-CIRC) no junctions ⟹ (J2) every indecomposable is local.
   Combined with CFY's own easy direction this is the sought conceptual
   proof of their Theorem 4.4/Prop 4.20.
2. **Junction roots = nonlocals exactly** ⟹ the supersolvability
   digraph's root set is read off the AR-mesh tops (note 0525).

Attack for J2: `W` nonlocal gives covers `W = U + V` by proper
submodules; need some cover whose neither "side" generates `W` alone —
in D4 the mixed pairs do it. Candidate: choose `U, V` of maximal length
among proper submodule covers, or via the two top-slots' partial traces.
Next session: corpus test of J2 (junction roots vs top-multiplicity
lists via Horn + armesh across all 20 algebras), then the proof.

## Proposed ledger changes

None without owner instruction. If recorded: MT refuted (this note §1,
certificate = D4-source armesh data); Lemma SJ `proved/agent`; the
distributivity dictionary of §2 `proved/agent`; Conjecture J2 as the
program's master open lemma with the two implications of §3.
