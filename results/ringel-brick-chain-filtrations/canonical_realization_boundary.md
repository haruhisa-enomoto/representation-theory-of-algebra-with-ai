# Canonical realization: focused homological and order checks

Date: 2026-10-03T00:10:36+09:00
Status: verified-computationally over QQ and GF(5), and on the
specified saved finite lattices. Constructing-agent verification.

Run:

    uv run python experiments/ringel-brick-chain-filtrations/canonical_realization_boundary.py

Module backend: source-faithful qpa-rust 0.1.0, right modules, row
actions, paths multiplied in traversal order. Algebra:
x:a->b, y,z:b->a with yx=xz=0. B has the same explicit matrices
as the earlier non-realizability certificate.

Both fields give Ext1(B,B)=0, Ext1(B,Sa/Sb)=(1,0), and
Ext1(Sa/Sb,B)=(0,1). The projective cover has dimension (3,2)
and kernel Sa; the injective envelope has dimension (2,3) and
cokernel Sb. Both covering objects have endomorphism dimension two.
The separate symbolic proof, not field sampling, supplies the
field-independent assertions.

The six-part observation of Cx direct-sum Dy has a congruence kernel
(all 729 triples checked), but actual submodule inclusion is not
the quotient lattice order. The two atoms have incomparable minimal
upper bounds with length pairs (2,1) and (1,2). Adding Sa and Sb
keeps the same kernel and fixes the order (all 81 pairs checked).
The two five-element component quotients combine into a six-element
common refinement.

On B, masks 0 and 2 have equal zero parts; joining with mask 1
produces masks 1 and 63 with parts of lengths 1 and 4. This certifies
the contextual distinction used to explain Q(B).

Pinned inputs:

- nonrealizable_finite_quotient.json:
  f082a3418b9c12b737722391c609da0ffa7fb5d9d06875517161e454bec627a1
- minimal_torsion_observation.json:
  80ccd3c51d027ed97697aec117ebdfe9be34e76c92ff0500c2dffd357cfa67f1

Both are under data/ringel-brick-chain-filtrations/.

Output: data/ringel-brick-chain-filtrations/canonical_realization_boundary.json
SHA-256: 96b34aa51d4ee0e5239112170d9d49ef4a0a296c67ba97473bc6a28bd85efbf7.

[Theorem, annihilator obstruction and next question](../../threads/ringel-brick-chain-filtrations/notes/2026-10-03-001036-realizing-canonical-observations-through-length-four.md).
