# Commutative diamond: one thin-module discriminating check

Date: 2026-10-03T03:03:26+09:00
Agent: Codex
Status: verified-computationally for the exact scope below.

Question: does ac=bd eliminate the path-ratio family of thin waist modules
without changing the ordinary diamond quiver?

- Field: GF(3).
- Engine: source-faithful qpa-rust 0.1.0; qpa preflight passed.
- Algebra: arrows a:1->2, b:1->3, c:2->4, d:3->4, relation ac-bd.
  QPA dimension: 9.
- Conventions: finite right modules, row-vector action, traversal-order paths.
- Scope: all nonzero dimension vectors in {0,1}^4 and all arrow matrices
  over GF(3) on their active vertices. No random inputs or search cap.
- Verification: QPA checked module construction against relations; complete
  QPA submodule lattices and inclusion factorization detected waists; QPA
  isomorphism testing grouped the positive modules.

Outcome: 135 attempted presentations; 56 relation rejections; 79 valid;
24 with proper waists; seven waist-module isomorphism classes. Their
dimension vectors are 0011, 0101, 0111, 1010, 1100, 1110, 1111,
one class each.

Two additional fixed controls over the unrestricted path algebra have
dimension vector 1111 and arrows (1,1,1,lambda), lambda=1,2.
Both have six submodules and the proper waists 0001,0111; QPA confirms
they are nonisomorphic. Only lambda=1 satisfies the added relation.

Reproduce from repository root:

    uv run python experiments/finite-waist-type/commutative_diamond_thin_check.py

Local ignored output:
data/finite-waist-type/commutative_diamond_thin_check.json

SHA256:
e42eefc79857aeb6b9011c1975fda2899eb0208831c97b67639efc4a8d79bd62

The experiment takes under one second in the current environment.
The general Schurian criterion is NOT computationally certified here.
Thinness of arbitrary waist modules and the infinite-field statement
belong to the symbolic proof candidate in the discovery dossier.
