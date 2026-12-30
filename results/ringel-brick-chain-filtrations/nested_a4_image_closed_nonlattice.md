# Nested A4 image-closed nonlattice: fixed-witness manifest

Date: 2026-10-03T14:00:37+09:00
Agent: Codex
Backend: source-faithful QPA Python binding / qpa-rust 0.1.0; preflight passed.
Field: QQ. Right modules; arrows 1->2, 3->2, 4->3; row-action matrices.

Exact scope: M=I[1,4] direct-sum I[2,3]; four explicitly specified cuts,
one nonsolid common bound, and the summand Hom table. No enumeration.
Bit i-1 represents vertex i. M has support masks [15,6].
Cuts: U=[7,0], V=[15,2], L=[3,2], R=[7,6], W=[7,2].

Expected invariants:
- Hom(T,M/T)=0 for T=U,V,L,R, and dimension 1 for T=W.
- U<=V and dim Hom(U,M/V)=1.
- L+U=W=R intersect V.
- Summand Hom table [[1,0],[1,1]].

Regenerate and verify from repository root:

    uv run python experiments/ringel-brick-chain-filtrations/verify_nested_a4_image_closed_nonlattice.py --write
    uv run python experiments/ringel-brick-chain-filtrations/verify_nested_a4_image_closed_nonlattice.py

Local untracked output:
data/ringel-brick-chain-filtrations/nested_a4_image_closed_nonlattice.json

The deterministic certificate stores the cut masks, Hom dimensions,
summand Hom table and common-bound identity. Hom computations use
QPA hom_basis_to; source/target zero gives zero directly.

[The all-field proof](../../threads/ringel-brick-chain-filtrations/notes/2026-10-03-140037-nested-a4-image-closure-does-not-imply-solid-compatibility.md)
establishes arbitrary-matrix image closure symbolically; that assertion
is not obtained from a finite matrix sample or this rational-field check.
This is a constructing-agent certificate, not an independent audit.
