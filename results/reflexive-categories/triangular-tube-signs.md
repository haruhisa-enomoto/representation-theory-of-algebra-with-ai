# Finite sign audit for the triangular tube algebras

Date: 2026-09-25T12:00:00+09:00
Agent: /root (Codex)
Status: verified-computationally in the scope below

## Scope and conventions

Over GF(3), compare the two seven-dimensional algebras with loops x,y at
vertex old, an arrow a:new→old, and relations x²=y²=ax=0, together with
either xy+yx=0 (exterior) or xy−yx=0 (commutative).
Modules are right modules, matrices act on rows, and paths are multiplied
in traversal order.

For each algebra the eight inputs are L(k[t]/(p^n)) for p=t,t−1,t+1
with n=1,2, and p=t²+1 with n=1,2. Here L(V) has dimension vector
(2 dim V,0), with x=[0 I;0 0] and y=[0 T;0 0]. Linear-primary inputs
use Jordan matrices; quadratic inputs use companion matrices for p and p².
All inputs are deterministic and included in the certificate. This is a
finite verification of specified modules, not an indecomposable census or
a computation of the representative poset.

## Program and reproduction

Program: [verify_triangular_tube_signs.py](../../experiments/reflexive-categories/verify_triangular_tube_signs.py).

Run from the repository root:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/reflexive-categories/verify_triangular_tube_signs.py --write-certificate
```

To check an existing certificate against the QPA calculations:

```text
uv run python experiments/reflexive-categories/verify_triangular_tube_signs.py
```

Backend: qpa-rust 0.1.0 through `import qpa`; Python 3.12.11.
The qpa preflight passed. Exact prime-field arithmetic is used throughout.
Every algebra and module operation is delegated to QPA. There is no search
and no random seed.

Local certificate: `data/reflexive-categories/triangular-tube-signs.json`.
SHA256:
`0390ca0929a5ba793f1fe4bb438da5a7b5c0eebe4af68e19454a4b4c9ca18585`.

## Verified outcomes

Both algebras have dimension 7 and indecomposable projective dimension
vectors (4,0),(2,1). On each of the eight inputs of dimension vector
(2d,0), regular dual and double dual have dimension vectors (2d,d) and
(2d,0), and the module is isomorphic to its double dual. Ext¹ to both
projectives vanishes. These tests of abstract double-dual isomorphism do
not replace the proof that canonical evaluation is invertible.

For the exterior algebra, the first syzygy is L(T). For the commutative
algebra it is L(−T); the four linear-primary modules with eigenvalues
1,−1 are not isomorphic to their first syzygies, while the other four are.

All 64 ordered pairs per algebra, 128 in total, satisfy the expected
ordinary and stable Hom dimension formulas. Ordinary Hom has dimension
dim V·dim W+dim Hom_{k[t]}(V,W). For the exterior algebra stable Hom
has dimension 2 dim Hom_{k[t]}(V,W). For the commutative algebra it has
dimension dim Hom_{k[t]}(V,W)+dim Ext¹_{k[t]}(σV,W), with σ:t↦−t.
The program obtains stable Hom dimensions by subtracting the dimension
of the QPA space of maps factoring through projectives.

The [symbolic proof](../../threads/reflexive-categories/notes/2026-09-25-120000-field-independence-via-the-exterior-algebra.md)
establishes the all-field exterior counterexample and the lack of a meet
for the commutative example in characteristic different from two. The
computation audits signs and conventions but supplies no finite substitute
for those infinite statements.
