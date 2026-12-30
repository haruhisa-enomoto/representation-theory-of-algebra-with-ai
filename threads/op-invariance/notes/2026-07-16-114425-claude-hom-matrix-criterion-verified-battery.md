Date: 2026-07-16T11:44:25+09:00
Agent: claude
Type: computation
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot
Related strands: auslander-coordinates, long-pivots

# The Hom-matrix principal-pivot criterion is exact on the full battery

## Source and audit

The owner supplied
`2026-0716-113300-chatgpt-independent-new-response.md`, proposing: with
`H` the Hom-dimension matrix of `ind(mod A)` (the Cartan matrix of the
Auslander algebra up to transpose), a subset `E` is quotient-closed iff

    det H_EE = +-1,   H_EE^{-1} H_(E,E^c) >= 0,   H/H_EE >= 0,

and submodule-closed iff the mirror condition
`H_(E^c,E) H_EE^{-1} >= 0` holds with the same unimodularity and Schur
positivity (entrywise).  The forward implications (its Theorems 1--2)
pass audit:

- the trace/reflector multiplicity identities
  `u_Y = H_EE^{-1} H_(E,Y)` and `v_Y = H_EE^{-T} H_(Y,E)^T` are correct
  (the trace inclusion/coreflection is a universal map; `t_E(Y)` and
  `Y/r_E(Y)` lie in `add E` by closure, as in the claim-76 audits);
- the Schur complement is the Hom matrix of the additive quotient
  `mod A/[E]` (both `[E](X,Y) ~= Hom(X, t_E Y)` and
  `~= Hom(l_E X, Y)` were audited for claim 76);
- unimodularity: quotient-closed `E` is right rejective, so `End(T_E)` is
  (right-strongly) quasi-hereditary by this repo's closed qh-bridge
  thread, hence of finite global dimension, and Cartan matrices of
  finite-global-dimension algebras are unimodular (Eilenberg).  This
  replaces the source's sketched representable-functor argument with
  already-recorded infrastructure.

## Exhaustive verification of the converse

`experiments/op-invariance/hom_matrix_pivot_criterion.py` compares the
numerical families with the actual closure families over ALL `2^n`
subsets by exact rational linear algebra:

- **exact match, both sides, on all sixteen exhaustive controls**: A2,
  linear A3, inward A3, `k[x]/x^2`, cyclic Nakayama C3 `rad^2` and
  `rad^3`, Nakayama A4 `rad^2`, `res7_k2`, lollipop, loop-two-exits,
  string 2-cycle, bowtie, commutative square, hereditary D4, crossing,
  star-tail (about 90,000 subsets in total, including every chirality
  witness of claim 77);
- forward inclusions verified on the two large controls (Auslander
  algebra of `k[x]/x^3`, `n=21`; hereditary D5, `n=20`) for every closed
  set.

The source note's own battery (D4, diamond, Nakayama families) is
independently reproduced and strictly extended by the loop/cyclic
controls it lacked.

## Consequences

1. On all available evidence, quotient/submodule closure is a function of
   the Hom matrix alone.  Combined with the source's exact reduction,
   OP becomes — conditional only on the "unimodular approximation
   (knitting) lemma" — the pure matrix reciprocity

       Q_num(H, q) = Q_num(H^T, q)

   for Hom matrices of representation-finite module categories: a
   principal-pivot symmetry of the AR-mesh matrix `H^{-1}` (whose columns
   are the mesh relations).  The source exhibits a positive unimodular
   3x3 matrix where the reciprocity fails, so the mesh structure is
   essential — consistent with this campaign's realizability cautions.
2. No conflict with claim 77: the criterion is not a rigid statistic —
   the two families come from `H` and `H^T`, and the chirality of the
   non-self-opposite controls is exactly the asymmetry of `H`.
3. The normalization hunt (O13 v1-v4) is superseded as the leading route:
   the reciprocity needs no normal form, no exchange, and no ownership
   data.  The complex-level exchange machinery built today
   (`experiments/op-invariance/complex_level_exchange.py`, delivered by a
   subagent with A2 parity checks passing and the measured
   blowup/three-term taxonomy on lollipop) is retained as
   infrastructure; the v4 normal-form design remains a fallback route.

## The two open gates (new leading targets)

- **A. Knitting lemma**: if `H(w) >= 0` with `w = [Y] - [T_Y]` supported
  as in (27)-(28) of the source (a nonnegative combination of AR-mesh
  columns vanishing on `E`), then the candidate trace `T_Y` embeds in
  `Y`.  This would prove the criterion and is a finite AR-quiver
  statement, amenable to the thread's mesh technology.
- **B. Mesh principal-pivot reciprocity**: `Q_num(H,q) = Q_num(H^T,q)`
  for AR-mesh matrices.  Low-corank instances are the known mesh
  rotation / path-fork / shortcut cancellations.  Next discriminator:
  test reciprocity on synthetic IT-realizable translation-quiver mesh
  matrices (infrastructure from `it_abcd_battery`) to locate whether it
  needs full algebra realizability, mirroring the IT-ABCD story.

## Reproduction

- Script: `experiments/op-invariance/hom_matrix_pivot_criterion.py`
- Command:
  `uv run python experiments/op-invariance/hom_matrix_pivot_criterion.py`
- Certificate: `data/op-invariance/hom_matrix_pivot_criterion.json`
- Summary: `results/op-invariance/hom_matrix_pivot_criterion.md`
- Scope: the eighteen listed fixed algebras over GF(2) (Hom dimensions
  from the QPA GF(2) hom bases; exhaustive for `n<=14`).

## Proposed ledger changes

1. Add a claim package (90): forward Theorems 1--2 at `proved/agent`
   (audited as above), the converse at `verified-computationally`
   (exact exhaustive scope), and the two open gates A/B.
2. Refocus the universal campaign's leading route from O13 normalization
   to the Hom-matrix criterion and reciprocity; retain O13 as fallback.
3. Absorb the complex-level exchange artifacts as infrastructure.
