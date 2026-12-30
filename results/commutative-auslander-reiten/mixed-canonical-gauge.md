# Cubic deformations of the canonical cover

Date: 2026-10-27 13:02:20 JST
Agent: /root/dg_realization; promoted by /root
Status: verified-computationally over F₂ for the ranks; proved/agent for the extension and deformation interpretations. Not independently audited or owner-checked.

For S=A₃₀/soc A₃₀, canonical square-zero extension classes have dimensions 0, 364 and 14 in conormal degrees two, three and four. Fix the first pure quartic parameter λ₄=F∘∂/∂x₁. Cubic perturbations then have a 286-dimensional image in the internal weight-one part of HH²(R₅₈,R₅₈). The [constructing proof](../../threads/commutative-auslander-reiten/notes/2026-10-27-130220-mixed-canonical-extensions.md) distinguishes these ring tangents from extension classes with quotient fixed and from intrinsic nongradedness, which is not claimed.

Native QPA computes:

| Map | Matrix size | Rank |
| --- | --- | ---: |
| Quadratic Jacobian | 91×196 | 91 |
| Cubic Jacobian | 560×196 | 196 |
| All weight-one linear gauges | 798×1862 | 666 |
| Gauges together with cubic cocycles | 1358×1862 | 952 |

The 560 cubic cocycles are independent as cochains. Their image modulo gauges therefore has dimension 952−666=286. The first individual monomial functional outside the gauge image is the coefficient of x₁²x₂. It defines the exact flat family λ₄+t·(x₁²x₂)*.

Run from the repository root:

```sh
uv run python experiments/commutative-auslander-reiten/mixed_canonical_gauge.py
uv run python experiments/commutative-auslander-reiten/mixed_canonical_gauge.py --verify data/commutative-auslander-reiten/mixed-canonical-gauge.json
```

Manifest:

- Main data: `data/commutative-auslander-reiten/mixed-canonical-gauge.json`, 5,373,165 bytes; SHA-256 `f42238bb4543bba25231dd1a857c469651e67eec65475d6efb130509922f78b1`.
- Coupled input: `data/commutative-auslander-reiten/mixed-canonical-input.json`, 92,547 bytes; SHA-256 `950b1246979bc4f7eda1c7cb2bf37ada5284dbd81578c5786044d8ebe4fcf5ee`.
- Both data files are local and ignored. The first embeds all source supports, quartic input and cochain/Jacobian matrices; the second records the homogeneous weights, full sparse R multiplication, and chosen cubic cocycle.
- Backend: qpa-rust 0.2.1, exact GF(2), Python 3.12.11 through uv. Native quotient, structure-constant, rank and preimage operations; row-vector maps for finite vector spaces.
- Generation reads `data/commutative-auslander-reiten/quartic-canonical-extensions.json`, whose regeneration is recorded in [the upstream manifest](quartic-canonical-extensions.md). Verification reads only its own certificate and reconstructs all listed matrices and ranks.
- Validation: generation and standalone verification completed; a corrupted rank-derived invariant was rejected with `Certificate mismatch: results`. Promotion changes only output paths and preserves certificate bytes.

The coupled module lift and its uniform first-Ext obstruction have separate evidence in [the module record](mixed-canonical-module.md). No all-degree ARC witness is supplied.
