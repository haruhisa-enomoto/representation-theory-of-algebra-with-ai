Date: 2026-07-13 (sequence ID 0050; wall clock 2026-07-12 ~21:35 JST)
Agent: claude
Type: handoff

# The classical toolbox for Lemma L and the R-residues: ARS properly-irreducible/α(C) theory and Krause's Four-Terms theorem

Literature reconnaissance for the residues of
`2026-07-13-0035-claude-r1-r2-reduction.md` (source:
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr.txt`).

1. **ARS Theorem 5.9** (OCR lines 18846–18849; notes at 19273: conjectured
   by Brenner, proved independently by Brenner and Krause, proof in ARS
   modified from [Kra1]): if `0 → A → B → C → 0` is exact with `A`
   indecomposable, the morphism properly irreducible, and `C` NOT simple,
   then the almost split sequence `0 → DTr C → E → C → 0` has
   INDECOMPOSABLE middle term (`α(C) = 1`).
2. Consequence sought for **Lemma L**: for an internal chain target `m`
   (local, hence typically non-simple) realized as such a cokernel, the
   middle `E(m)` is just `u`, the AR sequence is `0 → τm → u → m → 0`,
   and the partner `τm → u` is mono — Lemma L holds wherever Theorem 5.9
   applies. The remaining work: (i) realize `m` as the cokernel of a
   properly irreducible morphism with indecomposable source from the
   chain data (candidate: the kernel inclusion `K_f ↪ u` of the
   irreducible epi `f : u ↠ m`; ARS's "properly irreducible" definition
   and Theorems 5.2/5.8 around OCR line 18793 are the tools to check);
   (ii) the simple-`m` case separately (ARS notes explicitly that simple
   `C` can have `α(C) > 1`) — for simple `m` the chain is extreme epi
   type; note the D5 example (hereditary `0→1→2→{3,4}`) where the single
   internal target IS the simple top.
3. **Krause, "On the Four Terms in the Middle Theorem for almost split
   sequences"** (ARS bibliography, OCR line 20146) is the exact source
   for the Bautista–Brenner-type bound used in the R2 reduction; the
   `proved/agent modulo literature` flag of note 0035 §3 should be
   checked against Krause's statement (rep-finite hypothesis, the
   projective-injective clause in the 4-summand case).

Next session: pull ARS Ch. XIII (waists/properly irreducible) fully,
verify (i)–(ii), and close Lemma L; then the ℓ = 2 corner via Krause;
then R3 booking. With those, BH at level 3 for `v ≥ 3` is a theorem.

## Proposed ledger changes

None (literature reconnaissance record).
