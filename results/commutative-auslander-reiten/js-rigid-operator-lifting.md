# Lifting the rigid JS operator through the A-direction deformation

Date: 2026-10-28T07:12:25+09:00
Agent: /root
Status: verified-computationally over Q in the two exact instances below.

The [research note](../../threads/commutative-auslander-reiten/notes/2026-10-28-071225-first-order-obstruction-to-the-rigid-js-operator.md)
gives a separate first-order proof applying to every free module lift,
and its consequence for arbitrary coefficient actions. The finite
calculation alone makes no universal lifting or ARC assertion.

The program uses qpa-rust 0.2.1 over Q, commutative quotient path
algebras and right row-vector modules. It invokes native QPA for
all algebra, module, Hom, radical, image, quotient and linear-space
calculations. There are no random inputs or experiment imports.

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/commutative-auslander-reiten/js_rigid_operator_lifting.py --generate data/commutative-auslander-reiten/js-rigid-operator-lifting.json
```

| Check | Reference first-order lift | Fixed coupled example |
|---|---:|---:|
| Ring dimension | 24 | 96 |
| Module dimension | 24 | 240 |
| Multiplicity fiber dimension | 12 | 12 |
| End dimension of the module | 33 | 973 |
| Image of End on the fiber | 16 | 16 |
| Rigidifying H lifts | No | No |

The first example is coker [[u,w],[z,v]] over the dual-number
A-direction algebra. The second uses the rational positive-gap
coefficient N(1/6859) and C=1+g₁, J=H₄, K=g₂. The coefficient
End radical has image dimension nineteen on N; quotienting by
that image gives the twelve-dimensional multiplicity module.

The seven explicit complementary operators from the note are
tested individually. All except a₅ lift. For the large example,
Hom into the quotient kernel has dimension 957. The prescribed
operator test, encoded as a three-vertex Hom calculation, returns
958 for the six liftable operators and 957 for a₅ and H. Thus
the test avoids materializing the full endomorphism basis.

The ignored local certificate is
`data/commutative-auslander-reiten/js-rigid-operator-lifting.json`:
20,950 bytes, SHA256
`b6353e8b64554079c1dd96374b45547a7318e2d3e9287b86960aa83dea7535ac`.
It includes presentations, coefficient and module action matrices,
the quotient map, the small End reduction matrix, operator images
and all reported Hom dimensions. All assertions passed in the
complete generation run, including the explicit complementary-basis
rank check.

Reconstruction is available with:

```bash
uv run python experiments/commutative-auslander-reiten/js_rigid_operator_lifting.py --verify data/commutative-auslander-reiten/js-rigid-operator-lifting.json
```

This compares every mathematical field; the engine version is
recorded as provenance. No separate verification replay or
independent audit was performed. No counterexample is claimed.
