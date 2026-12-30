# Maximal-semibrick perpendicular certificate

Date: 2026-09-29T04:30:06+09:00
Agent: /root
Status: verified-computationally over Q, F_2 and F_3

The fixed certificate verifies the maximality criterion and nonabelian
perpendicular construction in the
[mathematical note](../../threads/brick-semibrick-bicompact/notes/2026-09-29-043006-maximal-semibricks-can-have-nonabelian-perpendiculars.md).
There is no search or census of modules, semibricks or algebras.

## Manifest

- Program: [verify_maximal_nonabelian_perpendicular.py](../../experiments/brick-semibrick-bicompact/verify_maximal_nonabelian_perpendicular.py).
- Invocation from the repository root:
  `uv run python experiments/brick-semibrick-bicompact/verify_maximal_nonabelian_perpendicular.py`.
- Backend: source-faithful QPA Rust port, Python binding `qpa-rust` 0.1.0;
  Python 3.12.11.
- Exact coefficient fields: Q, F_2, F_3.
- Conventions: right modules, row-vector actions, traversal-order paths;
  vertices and dimension-vector entries ordered 0,1,2,3,4,5.
- Inputs: the six fixed modules T,B,C,D,U,V, with integer matrices in
  the program; the algebra has relations ab+cd, ba, bc, da, dc.
- Local untracked output:
  `data/brick-semibrick-bicompact/maximal-nonabelian-perpendicular.json`.
- Run date: 2026-09-29T04:29:57+09:00. All assertions passed.

## Expected invariants

The algebra has dimension 19. Sigma={B,C,D} has identity Hom matrix
and zero first-Ext matrix; B is faithful. The faithful module T has
projective dimension one and zero self-Ext. Its indicated radical
endomorphism has cokernel B and image a quotient of B.

All six minimal left add(T) approximations of indecomposable
projectives are monic and have cokernels E_i of projective dimension
at most one. Repeated rejection by B of tau T,tau E_0,...,tau E_5
terminates in 0,0,0,C,C,D,D, respectively, after two steps. Every
intermediate module and approximation matrix is serialized in the
output. The note proves why this finite condition establishes
maximality; vanishing on a sampled collection of potential bricks
is not substituted for that proof.

Both U and V have zero Hom and first Ext from Sigma. The explicit
monomorphism j:S_0->U+V has cokernel B+C+D. The reflected projectives
G_0 and G_1 have respective dimension vectors (11,6,8,4,8,4) and
(5,3,4,2,4,2). The map G_0->S_0 is surjective and extends a nonzero
top map on P_0. Its composite through j and projection to U has
image S_0 and kernel in the perpendicular. The categorical coimage
comparison has nonzero kernel V.

## Scope

The construction and all checks are finite and exact. The note's
scalar-extension argument transfers the certificate to algebraically
closed fields of characteristic zero, two and three. It does not
infer maximality in every characteristic from these three checks.
The mathematical argument and certificate were produced by /root;
no independent mathematical audit or owner check was performed.
