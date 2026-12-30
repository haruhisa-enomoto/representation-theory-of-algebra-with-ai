# A canonical quotient requiring non-brick tests

Date: 2026-10-03T00:52:56+09:00
Status: verified-computationally on the specified modules and finite
quotient. Constructing-agent checks; not an independent audit.

Run from the canonical repository:

    uv run python experiments/ringel-brick-chain-filtrations/canonical_nonbrick_substitute.py
    uv run python experiments/ringel-brick-chain-filtrations/verify_canonical_nonbrick_substitute.py

Backend: source-faithful qpa-rust 0.1.0. Right modules, row actions,
path products in traversal order. Algebra:
x:a->b, y,z:b->a, t:b->b with yx=xz=ty=tz=t^2=0.

The generator verifies dimension eleven, fifteen explicit subquotient
classes, the 225-entry Hom matrix over GF(2), GF(5), QQ, and all
submodule classes and actual inclusion orders over GF(2) and GF(5).
M has dimension (2,3), zero annihilator and endomorphism algebra
k[epsilon]/(epsilon^2). Its six solid parts give ten Hom-context
states; contracting the Cx edge produces its nine-class canonical
congruence.

The verifier checks exactly:

- filtration types of M: (Sb,B), (Sb,Dy,Dz), (Sa,E,Sb);
- filtration types of B: (B), (Dy,Dz), (Sa,Cx,Sb);
- filtration types of E: (E), (Sb,Sa);
- all 1000 congruence triples of the ten-element source;
- unchanged fibers and all 100 order pairs for
  M plus Sa,Sb,Dy,Dz,E;
- the contracted fiber where B changes from Sa to P;
- the retained B cover on which every compatible retained brick
  has constant part, ruling out every sum of bricks.

Thus internal-label closure for canonical quotients fails, but this
canonical quotient has an exact completion of the same M. These are
different assertions. The field-independent proof uses M's explicit
seven-submodule list and partial-permutation Hom equations; testing
three fields alone is not its justification.

Output:
data/ringel-brick-chain-filtrations/canonical_nonbrick_substitute.json

SHA-256:
7a95765ab8fb8dda4930b0cd71932e4fe2a0daa915c9ad843523c18d6206e377

[Full argument, failed routes and structural continuation](../../threads/ringel-brick-chain-filtrations/notes/2026-10-03-005256-canonical-quotients-can-require-nonbrick-tests.md).
