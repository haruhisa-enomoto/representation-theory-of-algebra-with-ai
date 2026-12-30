# Complete modular seed certificates for the two disk-completed cube mirrors

Date: 2026-10-10T04:47:00+09:00
Agent: /root for arithmetic; /root/cotilting_construction for the ordinary models.
Status: verified-computationally for the specified matrices modulo101.
The ordinary rational conclusions use proved/agent Hom inputs and the
argument below; those inputs are not independently audited or owner-checked.

The [ordinary construction and complete seed conventions](../../threads/gorenstein-symmetry-counterexample/notes/2026-10-10-044700-disk-cube-enlargement-and-homological-quotient.md) give two rational finite-dimensional mirrors. Both regular injective
dimensions are infinite in each example. A homological end-algebra
quotient onto the1383-dimensional block does not cancel their actual
regular seeds.

| Kernel coefficient | Module dimension | End algebra dimension | Mirror dimension | Simples | Return factor dimension |
| --- | ---: | ---: | ---: | ---: | ---: |
| A25, projective | 42051 | 30186 | 179088 | 498 | 9 |
| DA25, injective | 42051 | 27032 | 175934 | 498 | 12 |

The deterministic generator forms both complete255-column regular seeds
from the243-by255 module matrix G and the ordinary Hom matrix E. It uses
SymPy1.14.0, NumPy2.5.1 and Python3.12.11. Every finite-field product is
reduced modulo101 before another product, keeping int64 intermediates
bounded. These are matrix operations on proved Hom data, not replacement
algebra/module operations. The projective and injective generation runs
completed in25.01 and24.91 seconds respectively.

For each side, the generator factors the return matrix as Q=UV and
sets N=VU, of dimension r=9 or12. For the first column w of the complete
regular seed it computes a nonzero N^r Vw. In dimension r the kernels of
N^j stabilize by j=r, so this vector proves that Vw is never eventually
killed. The identity VQ^n w=N^n Vw then proves that no Q power kills w.
The same argument applies to the actual right-adjoint return and its
corrected reverse seed. Every matrix inverse in the construction exists
modulo101, so these reductions commute with the corresponding rational
operations. Nonvanishing modulo101 therefore proves nonvanishing over Q
at every power. This does not assert that the source ordinary models or
Hom calculations specialize unchanged to characteristic101.

Each certificate retains Q,U,V,N, the first complete seed vector, and
the stable nonzero probe on each side. The small standard-library verifier
checks both factorizations and recomputes the stable probe using Python
integers modulo101. It checks this finite certificate, not the source Hom
calculations. All255 columns are formed by the generator; one column
suffices to reject vanishing of their direct sum.

Local files and SHA256 hashes:

- `data/gorenstein-symmetry-counterexample/disk-projective-direct-cube-euler.json`: `201c411c60c334fa8f86c0f58d28218faf43fdc2e8cd2af025703f6fe8fe9353`.
- `data/gorenstein-symmetry-counterexample/disk-injective-direct-cube-euler.json`: `5c0376f23ea8d264a0a6e720ff4efd70be7c3a32b319b2c2d733ee0a1305c447`.

Regenerate and verify from the repository root:

```text
uv run python experiments/gorenstein-symmetry-counterexample/direct_cube_mirror_euler.py --coefficient projective --disks --output data/gorenstein-symmetry-counterexample/disk-projective-direct-cube-euler.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_direct_cube_euler.py data/gorenstein-symmetry-counterexample/disk-projective-direct-cube-euler.json
uv run python experiments/gorenstein-symmetry-counterexample/direct_cube_mirror_euler.py --disks --output data/gorenstein-symmetry-counterexample/disk-injective-direct-cube-euler.json
uv run python experiments/gorenstein-symmetry-counterexample/verify_direct_cube_euler.py data/gorenstein-symmetry-counterexample/disk-injective-direct-cube-euler.json
```

Both certificate verifications passed. No large ordinary algebra
presentation or resolution prefix was computed, and no subset census is
included in this exact two-example scope.
