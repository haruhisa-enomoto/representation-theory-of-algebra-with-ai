# Computation: two-sided witnesses for the faithful E_6 quotient brick

Date: 2026-09-29T00:46:03+09:00
Agent: /root
Status: verified-computationally over Q, F_2 and F_3

## Question and scope

Check the additional submodule witness R=S_0 for the existing
19-dimensional E_6 quotient algebra, its faithful brick B, and its
two-dimensional quotient witness Q. Verify an explicit map between
objects of Q^perp intersect {}^perp R whose kernel and cokernel leave
that intersection. This is one displayed example over three exact
fields, not a census or a new computation of brick finiteness.

## Conventions and implementation

Modules are finite right modules with row-vector actions and paths in
traversal order. The quiver, relations, integer action matrices, field
names and map-selection recipe are included in the certificate and
verifier. Q denotes the module called I in the original certificate.

- Program: [verify_e6_faithful_contraction.py](../../experiments/brick-semibrick-bicompact/verify_e6_faithful_contraction.py).
- Backend: QPA Rust Python binding, qpa-rust 0.1.0; exact arithmetic.
- Preflight: `uv run python tools/research_preflight.py --profile qpa` passed.
- Command: `uv run python experiments/brick-semibrick-bicompact/verify_e6_faithful_contraction.py`.
- Inputs are deterministic; no random sampling is used.
- Python version and run timestamp are recorded in the output.

## Output and decisive invariants

The existing local certificate was regenerated at
`data/brick-semibrick-bicompact/e6-faithful-contraction.json`.
Its original checks remain present. The added `two_sided_witnesses`
record in each field verifies

    dim R=1,   dim Q=2,   dim B=11,   ann B=0,
    Ext^1(R,B)=1,   Ext^1(B,Q)=1,   Ext^1(Q,R)=0,
    Hom(R,B)=1,     Hom(B,R)=0=Hom(Q,R).

For a nonzero i:R->B and p:B->Q selected from the QPA Hom bases,
the verifier checks that i is monic, p is epic, and p i=0. With
K=ker p and L=coker i, it verifies

    dimvec K=(2,1,2,1,2,1),    dimvec L=(2,2,2,1,2,1),
    Hom(Q,K)=Hom(K,R)=Hom(Q,L)=Hom(L,R)=0,
    ker(K->L)=R,              coker(K->L)=Q,

where K->L is the composite of the canonical kernel inclusion and
cokernel projection. All three fields passed all checks.

## Mathematical consequence

The [proof note](../../threads/brick-semibrick-bicompact/notes/2026-09-29-004603-two-sided-stable-witnesses-do-not-give-wide-descent.md)
proves the assertions over every field and proves that the wide
closure is all of mod A. Over an algebraically closed field, inherited
brick finiteness supplies the global all-wide hypothesis. The example
excludes a local reduction using the two stable witnesses alone; it
does not settle a full campaign conjecture. This run extends the
existing certificate and is not an independent proof audit.
