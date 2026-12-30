# Iyama exterior maximum-principle probe

Date: `2026-07-13T11:47:17+09:00`

Command: `bash tools/uv-run python experiments/op-invariance/iyama_exterior_maximum_probe.py`

Conventions: finite-dimensional right modules; `Phi=I-Theta^++Tau^+`;
deleted-set principal Green rows/columns use exact rational arithmetic.
Packets are complements of principal-criterion Q/S bi-closed residuals,
and the shell is the closed undirected one-AR-arrow neighborhood.

## Actual-algebra obstruction

For `k(1->2->1)/(aba,bab), selfinjective Nakayama with two simples and Loewy length three`, the packet `[0, 1]` has bi-closed
residual `[2, 3, 4, 5]`.  From the empty base, restore
`[1]`.  In deleted order `[0, 2, 3, 4, 5]`, both
Green vectors are `['3/2', 1, '-1/2', '1/2', '1/2']`.  The deleted shell
`[0, 4, 5]` is strictly positive, while the exterior
`[2, 3]` is not.  Its matrix is
`[[1, 1], [1, 1]]`, of rank one.

Thus plain shell positivity does not imply exterior positivity.  The
exterior is singular, so this does not contradict the theorem for a
nonsingular exterior with nonnegative inverse and a nonpositive cross
block; it shows that that Schur decomposition is not exhaustive.

## Fixed-corpus theorem check

The exhaustive fixed scope contains `13` actual AR
meshes with at most `13` indecomposables,
`17510` packet/base/side states, and
`1782780` restorations.  The strict/tau-separated
hypotheses hold on `15200`
base/side states and are applied to `164042`
boundary-positive restorations.  Theorem failures: `0`.
Raw shell-positivity failures: `8`, all
in the displayed Nakayama case and all with singular exterior.

This finite check is a regression certificate, not the proof.  The proof
is the support-preserving nonnegative Green-kernel argument in the paired
campaign note.
