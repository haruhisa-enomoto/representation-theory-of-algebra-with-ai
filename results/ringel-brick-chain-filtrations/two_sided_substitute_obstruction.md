# Two-sided compatible generator obstruction

Date: 2026-10-03T01:52:36+09:00
Agent: Codex (Astra, high)
Status: verified-computationally at the finite scopes below;
the unrestricted obstruction is proved/agent in the linked note.

Run from repository root:

    uv run python experiments/ringel-brick-chain-filtrations/two_sided_substitute_obstruction.py
    uv run python experiments/ringel-brick-chain-filtrations/verify_two_sided_substitute_obstruction.py

Backend: source-faithful qpa-rust 0.1.0, right modules, row-vector actions,
path products in traversal order. No random seed or broad enumeration.
One fixed fifteen-dimensional bound-quiver algebra, eight monomial zero
relations, and twenty-five explicitly specified modules are in the generator.

Exact scope:

- 625 Hom dimensions over each of GF(2), GF(5), QQ, all identical.
- All submodules and quotients of those twenty-five modules over GF(2)
  and GF(5); 632 actual intersection/inclusion comparisons per field.
- Faithfulness of M, End(M) dimension three with two independent
  square-zero radical generators, and self-duality of M,B,Cx over all
  three fields.
- Thirteen finite Hom concepts obtained by singleton-join closure,
  without a 2^25 subset scan.
- Nine quotient classes; 2197 congruence triples and 169 exact
  kernel/inclusion-order pairs.
- M+Sa+Sb+Dy+Dz+G realizes exactly the canonical quotient.
- B changes within the contracted tors(Sa)/tors(Cx) class, while
  every compatible brick component is constant on the retained B-cover.

The all-field and all-dimension conclusions rely on the symbolic proof,
not on finite-field sampling or exhaustion of candidate substitutes.
The certificate verifier is finite lattice arithmetic, not an independent
implementation of module operations or an independent mathematical audit.

Local ignored output:
data/ringel-brick-chain-filtrations/two_sided_substitute_obstruction.json

SHA-256:
0488124243e094f57c7fdaa19b93b4608d83a22f6fd80c537cd6acce8715f0eb

Expected shadow masks:
0,1,2,10,18,50,58,129,133,385,389,453,511.
Nonsingleton classes: {1,129,133}, {385,389,453}.
Retained bricks: Sa,Sb,Dy,Dz,B,G.
Compatible bricks: Sa,Sb,Dy,Dz,G.

[Proof, hypotheses and global obstruction](../../threads/ringel-brick-chain-filtrations/notes/2026-10-03-015236-two-sided-compatible-generators-can-fail.md).
