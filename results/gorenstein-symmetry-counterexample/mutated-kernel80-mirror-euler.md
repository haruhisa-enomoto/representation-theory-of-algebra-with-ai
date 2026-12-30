# Complete seed survivors for two repaired cube mirrors

Date: 2026-10-10T05:23:51+09:00
Agent: /root
Status: verified-computationally for the exact integer identities below.

The [full80-word construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-051833-ordinary-cosyzygy-and-coupled-kernel-repair.md)
and the [coupled universal-extension construction](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-052351-coupled-kernel-end-algebra-and-complete-seed-survivors.md)
have finite-global-dimension ordinary end algebras by their constructing
proofs. This calculation certifies a permanent complete regular seed on
each side of each mirror. Both mirrors have two infinite regular injective
dimensions over Q.

| Input | Module dimension | End dimension | Mirror dimension | Return rank |
| --- | ---: | ---: | ---: | ---: |
| Full80-word replacement | 40926 | 44575 | 191227 | 3 |
| First coupled repair | 81388 | 153411 | 380987 | 2 |

Both mirrors have486 simples. All243 bottom summand generators are retained;
nontermination of the first seed column suffices to exclude each finite side.
The ambient Cartan matrix C uses the four auxiliary coordinates followed by
the A25 vertex. G lists the three staircase summands,195 first-P summands,
then45 final summands. In the coupled case the first three are the ordinary
cosyzygies and the final45 are the universal extensions. All dimension
vectors are generated explicitly from the exact sequences in the notes.

Put D=GᵗC^(-t)G. The ordinary Hom matrix E is D with precisely its last
45 rows and first3 columns set to zero, as justified in the notes. Use

    T=CᵗC⁻¹,
    Q=T−G E⁻¹GᵗC⁻¹,
    W=QG+G E⁻¹Eᵗ,
    Z=−T⁻¹G E^(-t)E−G E^(-t)(E−D)E^(-t)E,
    Qr=CᵗQᵗC^(-t).

The certificate contains integer factorizations Q=UV and N=VU. For the
full replacement and the coupled repair respectively,

    N3=[[76,-61,13],[31,-24,5],[7,-5,1]],
    N2=[[-10,8],[-87,62]].

Their characteristic polynomials are `(t−1)(t²−52t+1)` and `t²−52t+76`;
their determinants are1 and76. Thus Q is invertible on its image, and the
same holds for Qr. The following nonzero second-power coordinates therefore
certify survival at every later power, not merely a finite prefix:

| Input | `(Q²W₀)[120]` | `(Qr²Z₀)[0]` |
| --- | ---: | ---: |
| Full80-word replacement | 466221 | −4119177 |
| First coupled repair | −329383 | −261953140 |

Coordinates are zero-based. No modular or floating-point inference is used.
The proof of the ordinary seed criterion is claim20 of the campaign catalog;
the calculation does not replace the modules' eligibility proofs.

Generate from the repository root:

```text
uv run python experiments/gorenstein-symmetry-counterexample/kernel65_mirror_euler.py --full-kernel --output data/gorenstein-symmetry-counterexample/mutated-kernel80-mirror-euler.json
uv run python experiments/gorenstein-symmetry-counterexample/kernel65_mirror_euler.py --coupled-kernel --output data/gorenstein-symmetry-counterexample/coupled-kernel80-mirror-euler.json
```

Check either file with the same program's `--verify <data-path>` option.
The checker reconstructs C,G,D,E, checks E⁻¹ and Q, verifies Q=UV and
N=VU with nonzero determinant, and recomputes both complete seed columns
from the full matrices. This is a direct certificate check with the same
backend, not an independent implementation or proof audit. The two data
files contain all matrices and integer witnesses; they remain local and
untracked.

Backend: Python3.12.11, SymPy1.14.0, exact integers/rationals. These are
matrix operations on theoretical dimension/Cartan inputs, not algebra or
module operations. Inputs are deterministic; timestamps are run metadata.

- `data/gorenstein-symmetry-counterexample/mutated-kernel80-mirror-euler.json`,
  run2026-10-10T05:20:30+09:00; SHA-256
  `37606f00026fe96844d45a559ef47c5da95d2a6d29d83c69492886b83a0d7298`.
- `data/gorenstein-symmetry-counterexample/coupled-kernel80-mirror-euler.json`,
  run2026-10-10T05:22:39+09:00; SHA-256
  `454fa34720146c851657ef635180e191d6ae801af5942454d1f86ebcb8797628`.
