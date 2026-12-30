# Computation: a faithful brick with a nonabelian perpendicular

Date: 2026-09-29T03:04:55+09:00
Agent: /root
Status: verified-computationally

## Question and scope

Verify the fixed module construction proving that the Hom--Ext perpendicular
of a faithful rigid brick need not be abelian. The computation covers one
19-dimensional algebra and the displayed modules and maps over Q, F_2 and
F_3. It is not a census of modules or subcategories. The
[proof note](../../threads/brick-semibrick-bicompact/notes/2026-09-29-030151-faithful-wide-generators-can-have-nonabelian-perpendiculars.md)
supplies the all-field argument and identifies the brick-finiteness input.

## Conventions and encoding

All modules are finite right modules. Matrices act on row vectors and paths
multiply in traversal order. The vertex order is 0,1,2,3,4,5. Arrows and
relations are

    a:0->2, c:0->4, u:1->0, b:2->0,
    v:3->2, d:4->0, w:5->4;
    ab+cd=0, ba=bc=da=dc=0.

The verifier and local output contain the integer matrices for B,Y,Z.
Unspecified arrow matrices incident with a zero-dimensional space are
omitted from the QPA checked constructor. S denotes S_0, and P_i=e_i A.

## Implementation

- Program: [verify_faithful_nonabelian_perpendicular.py](../../experiments/brick-semibrick-bicompact/verify_faithful_nonabelian_perpendicular.py).
- Backend: source-faithful QPA Rust port through its Python binding.
- Package: qpa-rust 0.1.0; Python 3.12.11.
- Preflight: `uv run python tools/research_preflight.py --profile qpa`, passed.
- Command: `uv run python experiments/brick-semibrick-bicompact/verify_faithful_nonabelian_perpendicular.py`.
- Run: 2026-09-29T03:00:46+09:00.
- Inputs are fixed. No sampling, randomized decomposition or search is used.

The program forms R=Y+Z and the signed diagonal socle inclusion j:S->R.
It constructs G=L(P_0) by three pushouts along the first QPA Ext basis
vector, checking that the remaining Ext dimensions are 3,2,1,0.
For the unique Hom basis map h:G->S it forms f=p_Y j h. Algebra,
Hom, Ext, syzygy, pushout, kernel and cokernel operations all belong to QPA.

## Output and decisive invariants

Local untracked certificate:
`data/brick-semibrick-bicompact/faithful-nonabelian-perpendicular.json`.

Each field passes the same 25 checked assertions. The decisive values are:

| Quantity | Value |
| --- | --- |
| dim A; dim ann(B) | 19; 0 |
| dim End(B); dim Ext^1(B,B) | 1; 0 |
| Omega B | P_2+P_4+S_0 |
| (dim Hom(B,S_0), dim Ext^1(B,S_0)) | (0,1) |
| Ext dimensions into P_0,...,P_5 | (3,1,2,1,2,1) |
| dimvec Y; dimvec Z | (2,1,1,0,1,1); (2,1,1,1,1,0) |
| Hom(B,Y), Ext^1(B,Y), Hom(B,Z), Ext^1(B,Z) | all zero |
| j:S_0->Y+Z | monic, nonsplit, cokernel B |
| dimvec G | (11,6,7,3,7,3) |
| Hom(B,G), Ext^1(B,G) | both zero |
| Hom(G,S_0) | dimension one, with nonzero map surjective |
| image f | S_0 |
| Hom(B,ker f), Ext^1(B,ker f) | both zero |
| kernel of p_Y:Y+Z->Y | Z, nonzero |

The proof identifies Y+Z as the categorical coimage of f inside E.
Therefore the displayed projection is the coimage comparison, and its
nonzero kernel proves failure of abelianness. Merely computing an
ambient image outside E would not establish this stronger assertion.

The finite checks do not independently establish brick finiteness or extend
the result to other fields. Those conclusions have the algebraic proof
and cited original construction recorded in the note. Independent proof
audits remain deferred.

## Canonical implications

The package strengthens the boundary in Four-target Claim 136: faithfulness
and the global brick-finite/all-wide hypotheses do not make the finite
Hom--Ext reflection an abelian reduction. No full campaign target is resolved.
