# Exact complete seeds for two ordinary F-stage mirrors

Date: 2026-10-10T05:51:29+09:00
Agent: /root
Status: verified-computationally for the exact integer identities below.

The [unchanged-block extension](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-055129-ordinary-f-extension-and-retained-quadratic-defect.md)
and [actual block replacement](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-055129-actual-f-block-replacement-and-complete-seeds.md)
have ordinary end algebras of finite global dimension by the constructing
proofs. Both resulting mirrors have two infinite regular injective
dimensions over Q. These are exclusions, not GSC counterexamples.

| Input | Module dimension | End dimension | Mirror dimension | Simples | Seed columns |
| --- | ---: | ---: | ---: | ---: | ---: |
| Add F3 to unchanged block | 99052 | 201527 | 464431 | 487 | 244 |
| Replace F block | 52584 | 66465 | 236433 | 486 | 243 |

The notes specify all ordinary dimension vectors and every higher-Ext
correction from the Euler matrix to the ordinary Hom matrix. Coordinates
use the four auxiliary vertices followed by the A25 vertex. Put

    D=GᵗC^(-t)G, T=CᵗC⁻¹,
    Q=T−G E⁻¹GᵗC⁻¹,
    W=QG+G E⁻¹Eᵗ,
    Z=−T⁻¹G E^(-t)E−G E^(-t)(E−D)E^(-t)E,
    Qr=CᵗQᵗC^(-t).

Every ordinary summand is retained in G,E,W,Z. The integer certificates
factor Q=UV with N=VU of size2. In the displayed input order,

    N_add=[[168,31],[-637,-117]],
    N_replace=[[-117,-637],[31,168]].

Both have determinant91 and characteristic polynomial t²−51t+91.
Thus Q and Qr are invertible on their respective images. Their complete
regular seeds have the following nonzero second-power entries:

| Input | `(Q²W₀)[120]` | `(Qr²Z₀)[0]` |
| --- | ---: | ---: |
| Add F3 | −299359 | −153632830 |
| Replace F block | −27436 | 736577361 |

Coordinates are zero-based. These entries certify permanent survival,
not merely bounded nontermination. Claim20 supplies the ordinary-mirror
criterion. No categorical vanishing is inferred from a zero Euler class.

Generate from the repository root:

```text
uv run python experiments/gorenstein-symmetry-counterexample/kernel65_mirror_euler.py --f3-extension --output data/gorenstein-symmetry-counterexample/f3-extension-mirror-euler.json
uv run python experiments/gorenstein-symmetry-counterexample/kernel65_mirror_euler.py --f-replacement --output data/gorenstein-symmetry-counterexample/f-block-replacement-mirror-euler.json
```

Use the same program with `--verify <data-path>` to check either certificate.
The verifier reconstructs all input matrices, checks the inverse, Q=UV,
N=VU, its nonzero determinant, both complete seed columns, and dimensions.
This is a direct exact certificate check, not an independent proof audit.

Backend: Python3.12.11, SymPy1.14.0, exact integers/rationals. These are
matrix operations on theoretically supplied inputs, not algebra/module
operations. Inputs are deterministic; timestamps are metadata. The data
files remain local and untracked.

- `data/gorenstein-symmetry-counterexample/f3-extension-mirror-euler.json`, run2026-10-10T05:32:38.480703+09:00; SHA-256
  `13fc1e382877ef13e8718febd1cb79ad756ee3c751c97e6842b240bdca833c75`.

- `data/gorenstein-symmetry-counterexample/f-block-replacement-mirror-euler.json`, run2026-10-10T05:49:40.595261+09:00; SHA-256
  `e5183a6fd34cd485309d6e7bf42ac47676d1d48a55c3f7431ea1d7efc0ecc341`.
