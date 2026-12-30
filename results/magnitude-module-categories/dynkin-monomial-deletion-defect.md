# Exact Dynkin monomial deletion-defect census

Date: 2026-08-21T06:06:01+09:00
Agent: Codex (GPT-5)

## Question and scope

For every orientation of the Dynkin trees `D5`, `D6`, and `E6`, enumerate every
admissible monomial ideal by its antichain of minimal zero paths of length at
least two.  For each resulting algebra `A` and every primitive vertex
idempotent `e`, compute the primitive-deletion correction

```text
delta_E = c_E-r_E,
```

where `c_E` is the number of new quotient irreducible arrows and `r_E` is the
number of new quotient meshes.  The computation also independently checks

```text
S(A)-S(A/AeA)=e(H_E)+delta_E,
S(A)=chi(A-mod)-rank(A).
```

This is an exact finite census over `GF(2)`, not evidence outside the stated
families.  Every algebra in the census is representation-finite because its
module category is a full subcategory of the module category of its Dynkin path
algebra.  AR knitting therefore runs without a coverage cap, and queue
exhaustion certifies each indecomposable catalog.

## Result

| Tree | Algebras | Primitive deletions | Distribution of `delta_E` |
|---|---:|---:|---|
| `D5` | 96 | 480 | `0:362, 1:86, 2:32` |
| `D6` | 354 | 2,124 | `0:1624, 1:368, 2:68, 3:64` |
| `E6` | 372 | 2,232 | `0:1622, 1:286, 2:224, 3:68, 4:32` |
| Total | 822 | 4,836 | `0:3608, 1:740, 2:324, 3:132, 4:32` |

No deletion had `delta_E<0`, no quotient had larger surplus than its parent,
and every internal deletion-identity check passed.  This verifies `c_E>=r_E`
only for these 4,836 deletions.

## Reproduction

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/magnitude-module-categories/dynkin_monomial_deletion_defect.py D5
uv run python experiments/magnitude-module-categories/dynkin_monomial_deletion_defect.py D6
uv run python experiments/magnitude-module-categories/dynkin_monomial_deletion_defect.py E6
```

The backend was the source-faithful QPA Rust port through its Python `qpa` API,
using QPA right modules over `GF(2)`.  The imported local module exposed no
package version string; the required QPA preflight passed.  The presentations
use QPA's quiver and path-product conventions.  The script validates positive
definiteness of the encoded Dynkin form before starting uncapped knitting; this
guard catches accidental affine or indefinite graph encodings.

No separate `data/` artifact is needed: the deterministic case generator is
the complete input manifest, and the aggregate output above is small.
