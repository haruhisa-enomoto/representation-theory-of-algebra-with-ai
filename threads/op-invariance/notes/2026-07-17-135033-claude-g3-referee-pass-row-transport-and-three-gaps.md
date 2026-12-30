Date: 2026-07-17T13:50:33+09:00
Agent: claude
Type: theory
Campaign: representation-directed-green-duality
Strand: killed-green-duality
Related strands: mesh-reciprocity, weak-OP

# G3: referee pass on G2, the row-transport identity, and the three remaining gaps

Full detail:
`.research-scratch/op-invariance/claude-rr-20260717/g3-deliverable.md`
with scripts `g3_affine_recount.py`, `g3_gamma_lab.py`, `g3_rules.py`,
`g3_div.py` and saved outputs (exact arithmetic, exhaustive over all
subsets of all twelve acyclic specimens, seconds-scale; pending
promotion to `experiments/`).

## 1. G2 refereed: all VALID, one gap patched

Interleaving lemma, reading-order invariance (so the G1b' promotion is
safe), the dictionary formulation with hand-reproduced specimen and
embeddings, the hereditary-freeness audit, Law 1 (C)-case, and Theorem
4.7 with its op-symmetry step and claim-93 scope use: all VALID. One
genuine gap in the general window lemma (the consistency step covered
only ladder chains) was closed by the referee's own Lemma G3.0 (a
rational grading `g` on the orbit diagram with `0 < g(b)-g(a) < 1`
across edges, existing since `Delta` is acyclic and simple); statement
unaffected. The affine specimen was independently recounted: 162
spellable elements of the infinite `W(D~4)`, graded
`1,5,14,26,35,35,26,14,5,1`, equal to Q-good and to S-good; `|F|=317`,
`|reduced|=280`. Note for the eventual [SI] source pin: the
"letter = orbit = Z Delta line" clause is load-bearing.

## 2. New proved tools

- Row-transport identity (proved; verified on 47,708 rows, zero
  mismatches): `N_D[u,z] = -phi_u(z)`, where `phi_u` is computed by a
  mesh-local automaton on orbit slots (kept position: zero the slot;
  deleted position: slot <- sum of predecessor slots minus slot). While
  no divergence occurs, this is exactly the coefficient vector of the
  delta-walk root: the certificate IS the walk, made matrix-exact.
- Law 1 exact, both slide cases (proved, closing G1's open (B)-case):
  every commutation or braid slide has `N_D[u,x] = 1` exactly, no `F`
  hypothesis; verified on 7,201 slides.
- Nesting identity `G_D[x,.] = -N_(D_>x)[x,.]` and "reducedness forces
  internal walks not to cancel" (proved), reducing gamma1 to a
  first-row statement.
- First structural fact about `F` minus reduced: every non-reduced `D`
  has an internal canceling walk, and `G_D >= 0` forces every such walk
  to be broken (else a `-1` entry appears).

## 3. The three gaps (with gamma1-gamma3 and OP downstream)

- GAP1 (Lemma W): first-row nonnegativity for reduced suffixes; proved
  in the divergence-free case by root positivity; FALSE without the
  F-or-reduced hypothesis (witnesses filed).
- GAP2 (MASK): the maximal canceling unused position is
  divergence-free, hence sees certificate entry exactly 1; verified
  2,720/2,720 for `D in F`; FALSE outside `F` (317 witnesses) — its
  proof must consume `G_D >= 0`.
- GAP3 (SLIDE-EX): every non-reduced `D in F` admits a slide; verified
  533/533.

Chain (refereed): GAP1 + GAP2 + GAP3 => gamma1-gamma3 => (Theorem 4.7)
graded OP for every basic representation-directed algebra over an
algebraically closed field. The crux common to GAP1/GAP2 is the
pruned-vector expansion: after breakage events `(q_b, c_b)` the row is
the honest positive walk root minus `sum_b c_b` times later walk roots,
and the missing ingredient is exactly how `G_D >= 0` constrains the
breakage coefficients `c_b`. Negative findings filed: the pure-Coxeter
shortcut DIV is false even for reduced `D in F`; Lemma W needs its
hypothesis.

## Proposed ledger changes

At the next safe synchronization: record the G3 package (referee
verdicts, the row-transport identity and exact Law 1 as proved tools at
their scopes, the GAP1-3 reduction with its verified scopes and
counterexample witnesses). The campaign's open set is now exactly:
GAP1, GAP2, GAP3, and the [SI] source pin. No OP-status change yet.
