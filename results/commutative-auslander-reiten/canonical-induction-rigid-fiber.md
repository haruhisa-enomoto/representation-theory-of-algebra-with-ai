# Canonical induction of the rigid JS fiber

Date: 2026-10-28T09:24:13+09:00
Agent: /root
Status: verified-computationally over Q, in the finite scope below.

Let A and U be the eleven-dimensional commutative algebra and
twelve-dimensional rigid module in the
[JS rigidification record](js-commuting-rigidification.md).
For T=A⋉DA and X=T⊗_A U, ordinary induction fails to preserve
rigidity: dim Ext_T¹(X,X)=16. This changes the underlying module,
so it is a different test from the previously excluded unchanged
inflation. No flatness assumption or derived-induction formula is
used to construct X: its presentation is obtained by using the
same four relation columns over T.

The source algebra is the commutative quotient of Q[u,v,w,z,t,h]
by

    u², v², wz, 2uw+vw, uz+vz,
    w²+2ut−vt, z²+ut−vt, wt, zt, t²,
    uv, uh, vh+uz+uw, wh−vt/2,
    zh−vt, th−uz, h²−vt+ut/2.

The module U has generators p,q and relations

    up+zq=0,       wp+vq=0,
    (h−z)p+(t−u)q=0,       tp/2+hq=0.

The standalone program constructs the native canonical trivial
extension and checks the following exact invariants.

| Object or invariant | Result |
|---|---|
| A: dimension and type | 11 and 4 |
| U: dimension and A-dual dimension | 12 and 12 |
| Kernel of U→U** | Dimension 2, semisimple |
| Ext_A¹(U,U), Ext_A¹(U,A) | 0, 8 |
| T: dimension and type | 22 and 1 |
| X: dimension and radical layers | 24; (2,16,6) |
| End_T(X) dimension | 29 |
| Betti numbers in degrees 0,1,2 | 2,4,26 |
| Syzygy dimensions in degrees 0,1,2 | 24,20,68 |
| Self-Ext dimensions in degrees 1,2,3 | 16,155,1420 |
| Regular-target Ext dimensions in degrees 1,2,3 | 0,0,0 |

The all-degree regular-target vanishing follows separately from
the self-injectivity of the canonical trivial extension T. The
finite self-Ext calculation alone already excludes X as an ARC
counterexample. The
[higher-Tor obstruction](../../threads/commutative-auslander-reiten/notes/2026-10-28-091814-two-layer-actions-and-higher-tor-obstructions.md)
also applies: its lower evaluation kernel is nonzero, and
Tor_1^A(DA,U) has dimension 8 by duality with Ext_A¹(U,A).
That theorem detects a higher self-extension, whereas this
computation already detects one in degree one.

The program uses qpa-rust 0.2.1, rational coefficients, quotient
path algebras with explicit commutativity relations, and right
row-vector modules. Presentation columns are module relations.
All algebra, Hom, kernel, image, syzygy and Ext computations use
native QPA. There are no random inputs or experiment imports.

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/commutative-auslander-reiten/canonical_induction_rigid_fiber.py --generate data/commutative-auslander-reiten/canonical-induction-rigid-fiber.json
```

The local ignored artifact is
`data/commutative-auslander-reiten/canonical-induction-rigid-fiber.json`,
6,585 bytes, SHA256
`481c8b596f5d36a45888ec6cc28fe24f232d7965d77bdbfd804351fc8c972993`.
It records the algebra presentations, module action matrices,
source dual maps and evaluation-kernel inclusion, and the table's
invariants. These data are not required to regenerate the result.
The program also accepts `--verify` with the same path; this
recomputes the closed calculation and compares the certificate,
apart from the recorded engine version. Generation completed with
all assertions passing. No separate verification replay or
independent mathematical audit was performed.
