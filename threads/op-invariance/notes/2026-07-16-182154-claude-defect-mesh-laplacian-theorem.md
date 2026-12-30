Date: 2026-07-16T18:21:54+09:00
Agent: claude
Type: theory
Campaign: universal-op-algebraically-closed
Strand: hom-matrix-pivot

# THEOREM: the global defect mesh Laplacian; Schur = K_FF^{-1} proved

Developing consequence 1 of the u-mesh recursion (note 182002).

## Theorem (defect Laplacian)

E passing unimodularity and gate 1; delta(W) := H(e_W - u~(W)) the
defect column of W notin E (so delta(X') = 0 for X' in E).  Then for
every nonprojective W notin E:

    delta(tau W) + delta(W) - sum_middles delta(M)  =  e_W,

(projective W: delta(W) - sum delta(rad-middles) = e_W), i.e. the
defect two-variable array restricted to F x F (F = complement of E)
is a two-sided inverse of the mesh block K_FF.

Proof: apply H to the K-column identity (HK = I gives the e_W source)
and subtract the u-mesh recursion (which makes the u~-part vanish;
E-middles enter as u~ = e and delta = 0).  QED

## Corollary (claim-94 co-package identity, now PROVED)

    H / H_EE  =  (K_FF)^{-1}

for every E passing unimodularity and gate 1 — previously a verified
numerical identity (note 153224); now derived from AR theory (the
sink-map factorization).  Hence the Schur gate IS inverse-positivity
of the complement mesh block, module-theoretically, and the
tube-exclusion Green's-function machinery applies to ARBITRARY E on
the full AR quiver: delta(-, W) is the mesh Green's function with
Dirichlet boundary E and source W.

## What this arms

- The knitting converse in final form: unimodular K_FF with
  nonnegative Green's functions and inward boundary => E closed.
  All positivity tools (level sums, folding, resonance, integrality)
  now apply with E as Dirichlet data.
- The sliver: its forced kernel-defect is a Green's-function value;
  mesh positivity constraints on Green's functions at Dirichlet
  boundaries are exactly what the tube theorem quantified.
- Gate B: reciprocity's co-package counts are counts of nonneg mesh
  Green's data — the (STAR)/peeling apparatus and this theorem
  manipulate the same objects.  One calculus, two counting problems.

## Proposed ledger changes

- Record the defect-Laplacian THEOREM and the proved co-package
  identity at proved/agent; converse rephrased as Green's-positivity
  with Dirichlet boundary.
