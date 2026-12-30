# Ψ(F₄): SBD found; Ψ(H₄): P1/P2 verified at scale (SBD search in progress)

Date: 2026-07-02
Time: 18:40 JST

Scripts: `scripts/python/shard_general2.py` (v2 pipeline: F₄ via rational
reflection matrices, H₄ via exact Q(√5); fast cover-labeling — the label of
y ⋖ x is the unique minimal join-irreducible ≤ x, ≰ y, no join computations
needed), `f4_h4_run.py`, `h4_retry.py`. Data: `data/wide_shard_sbd_f4.json`.

## Ψ(F₄)  (|W| = 1152)

- Whitney (1, 236, 678, 236, 1); γ = (1, 232, 208).
- P1 bijection, P1 identity, P2: all hold (instance of the lattice theorem,
  memo 2026-07-02-1746; independent computational confirmation).
- Core census (rk,|supp|→count): (0,0):1, (1,2):8, (1,3):28, (1,4):196,
  (2,3):28, (2,4):600, (3,4):196.
- **SBD found and exactly verified: B₄-skeleton + 232·B₂ + 208·B₀**
  (ILP/HiGHS, seconds). New.

## Ψ(H₄)  (|W| = 14400, non-crystallographic)

- Whitney (1, 2636, 9126, 2636, 1); γ = (1, 2632, 3856).
- P1 bijection, P1 identity, P2: all hold — the largest test of the
  lattice-theoretic P1/P2 theorem, in the non-crystallographic case where
  no algebra exists.
- Core census: (0,0):1, (1,2):10, (1,3):52, (1,4):2570, (2,3):52,
  (2,4):8996, (3,4):2570.
- SBD: UNDECIDED. The ILP (96,868 binaries) hit its 1800 s limit without
  deciding; a mask-based randomized backtracker (40 seeds, 3M-node caps,
  1543 s) found nothing. Neither outcome is evidence of infeasibility
  (the same backtracker failed on B4 where the ILP succeeded instantly).
  Open computational item; deprioritized in favor of theory per the
  2026-07-02 evening redirection (see memo on DIRRT/forcing order).

## Scoreboard: SBDs for shard intersection orders

Type A all n (Petersen, valley-hopping); B₃, B₄, D₄, H₃, F₄ (this
project, explicit + exactly verified); H₄ pending; I₂(m) trivial
(skeleton B₂ + (m−2)·B₀). Conjecture: all finite Coxeter groups.
