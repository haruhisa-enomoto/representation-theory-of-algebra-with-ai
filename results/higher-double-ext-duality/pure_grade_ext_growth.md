# Pure positive-grade Ext growth: fixed calibration

Date: 2026-10-03T02:37:20+09:00
Agent: Codex (Astra, high)
Status: verified-computationally for the finite scope below;
the infinite-iteration statement is proved/agent symbolically.

Run from repository root:

    uv run python experiments/higher-double-ext-duality/pure_grade_ext_growth.py
    uv run python experiments/higher-double-ext-duality/verify_pure_grade_ext_growth.py

Backend: source-faithful qpa-rust 0.1.0, exact GF(2) and GF(5).
Right modules. A=k[u,v]/(u,v)^2 tensor k(a->b), dimension nine.
The generator gives both explicit bound-quiver presentations.

Checks: eight fixed Hom/Ext1 component-dimension profiles, consisting
of multiplicities one and two on the prescribed simple support,
on both algebra sides, over both fields. Hom profiles are zero;
Ext1 profiles are (0,2m) on A and (2m,0) on the opposite side.
The R-simple's ordinary dual is checked as a semisimple module of length two.

These are not all A-modules, nor an enumeration of iterations.
Module structures, purity, exponential growth in every degree of iteration
and canonical split inclusions are established in the proof note, not
inferred from these finite dimension checks. No higher-evaluation map
is claimed to have been computed.

Ignored local certificate:
data/higher-double-ext-duality/pure_grade_ext_growth.json

SHA-256:
61fe3d99039b2fa40a0bb54d1b1ef647e8f41c4fb4ca72ed5a86e342fd166e93

[Discovery dossier and symbolic proof](../../threads/higher-double-ext-duality/notes/2026-10-03-023720-pure-grade-does-not-stabilize-ext-iteration.md).
