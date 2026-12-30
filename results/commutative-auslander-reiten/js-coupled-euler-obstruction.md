# Euler obstruction and operator quotients of the full coupled module

Date: 2026-10-28T08:00:11+09:00
Agent: /root
Status: verified-computationally over Q for the fixed input below.

The input is the 240-dimensional module built from N(1/6859) and
C=1+g₁, J=H₄, K=g₂. The program uses qpa-rust 0.2.1, right
row-vector modules and commutative quotient path algebras. Every
Hom, Ext, kernel, annihilator and module relation check is native.
There are no random inputs or experiment imports.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/commutative-auslander-reiten/js_coupled_euler_obstruction.py --generate data/commutative-auslander-reiten/js-coupled-euler-obstruction.json
```

The complete run verifies:

| Calculation | Exact outcome |
|---|---|
| Euler extension | Dimensions 240→480→240; exact |
| End_R(M) | Dimension 973 |
| Hom_R(M,Euler extension) | Dimension 1941, below the split value 1946 |
| First Ext over R | Self 805; regular target 0 |
| Added operator | h(p)=zp−tq, h(q)=0; ring S has dimension 96 |
| End_S(M) | Dimension 828 |
| First Ext over S | Self 622; regular target 186 |
| Annihilator over S | Span of bxuv, byuv, bsuv; homogeneous degree four |
| Faithful image A | Dimension 93 |
| First Ext over A | Self 620; regular target 213 |
| Scalar C-translation | Factors through A; exact dimensions 240→480→240 |
| Scalar J and K translations | Do not factor through A; explicit annihilator-action witnesses recorded |

The [research note](../../threads/commutative-auslander-reiten/notes/2026-10-28-080011-euler-characters-and-coupled-module-extensions.md)
supplies the derivation-enlargement and syzygy arguments, the
separate matrix trace criterion, and the all-degree regular-target
input for R. The finite first-Ext table alone makes no higher-degree
claim and gives no ARC counterexample.

The ignored local artifact is
`data/commutative-auslander-reiten/js-coupled-euler-obstruction.json`:
22,237 bytes, SHA256
`2db53b4deabaddfb94eca52644092e0f34fd314ee4318d79cc07972643717bd8`.
It records the ring/module presentations, parameter and action
matrices, Euler exact-sequence checks, Hom and Ext dimensions,
annihilator, and translation witnesses. All assertions passed.

```bash
uv run python experiments/commutative-auslander-reiten/js_coupled_euler_obstruction.py --verify data/commutative-auslander-reiten/js-coupled-euler-obstruction.json
```

No separate replay or independent audit was performed. Engine
version is recorded as provenance rather than a compatibility gate.
