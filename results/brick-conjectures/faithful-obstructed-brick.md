# Faithful obstructed brick: QPA verification

Date: 2026-09-06T18:57:50+09:00
Agent: codex

The computation verifies one eight-dimensional algebra A, its faithful
brick B of dimension vector (1,3,1), and the nonsplit self-extension T
of dimension vector (2,6,2), over Q, F_2, and F_3. It also verifies
C_lambda for lambda=0,1,2 over Q, all two parameters over F_2, and all
three parameters over F_3. These are eight family instances, not a
module census.

It also verifies the 21-dimensional algebra H of global dimension two
and the lifted modules B',T' over the same three fields. This second
algebra replaces the loop by two layers of parallel arrows with two
quadratic relations; its full presentation and the module-lift rule
are in the source code and JSON.

Conventions: finite-dimensional right modules, row-vector arrow actions,
and paths in traversal order. The quiver has a:1->2, b:3->2, and x:2->2;
the sole relation is x^2=0. The source code and JSON contain all matrices.

Run from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/brick-conjectures/verify_faithful_obstructed_brick.py
```

The preflight passed. The complete run finished on 2026-09-06 at
19:07:36+09:00 using the QPA Rust port through its Python binding,
qpa-rust 0.1.0, and Python 3.12.11. All assertions passed.

Expected invariants in each field:

- dim A=8; ann B=0; dim End(B)=1; B is not tau-rigid.
- Omega B=S_2 and Omega S_2=S_2, with S_2 nonprojective.
- Self-Ext dimensions of B in degrees 1 through 4 are all one.
- ann T=0; pd T=1; T is tau-rigid; Omega T=P_2.
- End(T) has dimension two and a one-dimensional square-zero radical;
  its radical image and DIJ quotient are both isomorphic to B.
- The displayed maps give an exact sequence 0->B->T->B->0;
  both Hom(B,T) and Hom(T,B) have dimension one, and
  Ext^1(B,T)=Ext^1(T,B)=Ext^1(T,T)=0.
- Each C_lambda is faithful, has endomorphism dimension one, self-Ext
  dimension one, projective dimension one, and syzygy P_2.
  Its displayed quotient from B has kernel S_2. Hom(B,C_lambda)=k,
  Hom(C_lambda,B)=0. The Hom matrix within each selected family is the
  identity, checking all 22 ordered pairs across the three fields.

For H, the verified invariants in each field are dim H=21 and simple
projective dimensions (1,1,2,1,0). Its faithful brick B' has dimension
vector (1,1,3,3,3), endomorphism dimension one, self-Ext dimensions 1
and 5 in degrees one and two, and projective dimension two. T' is
faithful and rigid with endomorphism dimension two and projective
dimension two; it is not tau-rigid.

The [mathematical proof](../../threads/brick-conjectures/notes/2026-09-06-185750-faithful-obstructed-brick-and-quotient-family.md)
establishes the all-field module assertions, the all-degree Yoneda
algebra for B, uniqueness at its dimension vector over algebraically
closed fields, the open orbits and deformation ring k[t]/(t^2) for
both B and B', and the infinite scope of the quotient families. These
are not asserted as
computational consequences of the eight parameters.

Artifacts:

- [Verification program](../../experiments/brick-conjectures/verify_faithful_obstructed_brick.py)
- Local ignored certificate: `data/brick-conjectures/faithful-obstructed-brick.json`

The JSON is not tracked by Git. The exact command above regenerates its
inputs, checks, provenance, and results. No shared engine or library code
was changed.
