# Explicit ARC presentation: diagonal relations and graded materialization

Date: 2026-10-10T20:36:11+09:00
Agent: OpenAI coding agent
Status: verified-computationally for the finite rational calculations listed below; final bound-quiver presentation incomplete

## Scope

The owner requested an expanded bound-quiver presentation of the recorded
7708-dimensional rational ARC algebra, not another minimization search.
This checkpoint prepares its diagonal presentation and materializes the
relative kernel used before the branch extensions. It does **not** provide
all connecting arrows or relations of the final algebra.

The construction being materialized is
[the relative-complex construction](../../threads/auslander-reiten-counterexample/notes/2026-10-09-160349-arc-below-ten-thousand.md),
followed by [the compatible quotient](../../threads/auslander-reiten-counterexample/notes/2026-10-09-222659-arc-7708-compatible-quotients.md).
The pre-existing all-degree ARC argument retains its proved/agent status;
this computation is not an independent audit of that argument.

## 1. The diagonal core now has 31 explicit defining relations

Program:
[`prepare_arc_diagonal_core.py`](../../experiments/auslander-reiten-counterexample/prepare_arc_diagonal_core.py).
It uses native QPA's ideal-generating-set operation and then checks **both**
ideal containments against the saved 508-relation presentation. The compact
quotient has dimension 190 and the same Cartan matrix. The program normalizes
the rational relations to primitive integer coefficient lists. No claim of
minimality of this list is needed.

The vertices are `v0=ee+`, `v1=ee-`, `v2=m`, `v3=ff+`. Its arrows are:

```text
a0,a1: v0 -> v0       a2: v0 -> v1       a3: v0 -> v2
a4:    v1 -> v0       a5,a6: v1 -> v1    a7: v1 -> v2
a8:    v2 -> v0       a9: v2 -> v1       a10: v2 -> v2
a11:   v2 -> v3       a12: v3 -> v2
```

All the following expressions are zero; multiplication is in traversal order:

```text
a0*a2
2*a0*a1 + a1*a0
a1*a1
a0*a0 + a2*a4
a2*a5
a1*a2 + 2*a2*a6
a0*a3 - a2*a7 - a3*a10
a4*a0
a5*a4
a4*a2 + a5*a5
2*a4*a1 + a6*a4
2*a5*a6 + a6*a5
a6*a6
a4*a3 - a5*a7 + a7*a10
a7*a11
a8*a0 - a9*a4 - a10*a8
a8*a2 - a9*a5 + a10*a9
a10*a10
a12*a9
3*a1*a0 - 2*a1*a3*a8 - a3*a8*a1
6*a2*a6 + 2*a1*a3*a9 + a3*a9*a6
6*a2*a7 + 3*a3*a10 - a3*a8*a3 - a3*a9*a7
a3*a8*a3 - a3*a9*a7 - a3*a11*a12
3*a6*a4 - 2*a6*a7*a8 - a7*a8*a1
3*a6*a5 - 2*a6*a7*a9 - a7*a9*a6
6*a5*a7 - 3*a7*a10 - a7*a8*a3 - a7*a9*a7
12*a9*a4 + 6*a10*a8 - a8*a3*a8 - a9*a7*a8
12*a9*a5 - 6*a10*a9 - a8*a3*a9 - a9*a7*a9
a8*a3*a8 - a9*a7*a8 - a11*a12*a8
3*a10*a11 + a8*a3*a11 - 2*a11*a12*a11
6*a12*a10 + a12*a8*a3 - 2*a12*a11*a12
```

The final algebra has two copies of these vertices, arrows and relations.
This gives its 26 internal arrows and 62 internal defining relations, **not**
the missing inter-layer arrows and relations. Killing the off-diagonal
bimodule ideal does not change either diagonal algebra.

## 2. A grading bypasses the original dense-storage obstruction

Program:
[`materialize_arc_graded_kernel.py`](../../experiments/auslander-reiten-counterexample/materialize_arc_graded_kernel.py).

Let `E` be the 200-dimensional tensor-first core and put
`S=E^op tensor E`, acting on the right in QPA. Give the two seed factors
internal degrees `deg x=2`, `deg u=deg t=1`. The dual-ideal generator `w`
of `E` has internal bidegree `(1,1)` and dual-ideal degree one. The other
arrows have dual-ideal degree zero. On `S` retain the sum of the two
internal degrees across the left and right actions, and retain the two
separate dual-ideal degrees. This gives four grading coordinates.

In the saved projective resolution of the relative seed complex, the
zeroth term has generator degree zero and the nth term, for n>0, has
generator degree `2n-1`. Tensor the two copies with the usual differential
sign. A summand from degrees `(i,j)` has generator bidegree
`(2i-1,2j-1)`, replacing either coordinate by zero when its index is zero.
Both dual-ideal generator degrees are zero.

The program constructs the small factor projectives and projective maps
natively in QPA. Host code only forms external tensor products and reindexes
them by homogeneous component. QPA checks the resulting module maps and
computes cokernels and socles. No host-language kernel, projective-cover,
injective-envelope or quotient algorithm is substituted for QPA.

For `d8:K8 -> K7`, the ungraded source has dimension 70656. Its graded
arrow matrices have **14,670,120** scalar entries, versus **2,502,287,360**
in the previous ungraded forecast. Its largest nonzero homogeneous vertex
space has dimension 80. The rational cokernel computation completed at
about **3.2 GiB peak resident memory**.

The grading-support quiver is only a computational representation of these
modules. It is **not** the eight-vertex quiver sought for Lambda. Kernels
and cokernels are computed on this support quiver, where those operations
agree with the original graded module operations. No injective envelope of
the relation-free support-quiver algebra is used.

## 3. The five cosyzygies

Write `W_n=coker(d_n)`. Exact rational computations give:

| Object | Dimension | Socle dimension |
|---|---:|---:|
| W8 | 28416 | 24 |
| W7 | 23808 | 20 |
| W6 | 19200 | 16 |
| W5 | 14592 | 13 |

The tensor differential squares to zero. The rank equalities from these
four cokernels give exactness at `K7`, `K6`, and `K5`. For example,
`rank d8 + rank d7 = 33024 + 28416 = dim K7`. The other two equalities
are `28416+23808=52224` and `23808+19200=43008`.
The computed graded socles of W8, W7 and W6 coincide with those of K6,
K5 and K4, respectively. Thus the induced injections into these injective
projectives are essential. These are the first three minimal cosyzygies.
The input relative-complex certificate was also replayed successfully with
QPA 0.2.0; the signed tensor construction preserves its chain identities.

The fourth envelope is `K3 direct-sum K0`, of dimension 25600. The natural
map `W5 -> K3` has a one-dimensional kernel. Native QPA projective maps and
a native linear kernel find a homogeneous map to K0 detecting this kernel.
The combined map is checked injective, with the same socle as its target.
Its cokernel has dimension **11008**.

The fifth envelope is K2 together with four graded external projectives of
dimension 1536 each, hence total dimension 21504. In core vertex order
`(ee,ef,fe,ff)`, their vertex pairs and generator bidegrees are

```text
(fe,ff), (ff,fe): (0,-1)
(ef,ff), (ff,ef): (-1,0).
```

The natural map to K2 has kernel dimension 1041. The four additional maps
are obtained from homogeneous maps on the known preceding projectives,
subject to vanishing on the preceding inclusion. Each of the four
projective Hom spaces has dimension 31; the corresponding native linear
kernel has dimension 13. Socle detection selects the required maps.
Native QPA again checks injectivity and equality of socles.

The resulting cokernel is the recorded relative kernel
`V=Omega_S^(-5) W8`, of dimension **10496**, with its full graded arrow
actions saved. Its ungraded corner matrix is

```text
[[960,800,800,656],
 [800,640,656,512],
 [800,656,640,512],
 [656,512,512,384]].
```

All envelope targets are explicitly constructed external projectives over
the inherited Frobenius algebra S. Forgetting the grading is exact, and
the checked equality of socles certifies essentiality after forgetting it.
Thus these computations identify the module with the relative kernel in
the recorded construction, not merely with an arbitrary module of the same
dimension. They do not yet construct the two branch extensions of V.

## 4. Reproduction and local outputs

Backend: Python QPA (`qpa-rust` 0.2.0), Python 3.12.11. All definitive runs
above use Q. A separate GF(101) run tests the finite pipeline only: it is
not a finite-field ARC counterexample, and no rational answer is inferred
from modular reconstruction.

Run from the repository root:

```bash
uv run python experiments/auslander-reiten-counterexample/prepare_arc_diagonal_core.py --output data/auslander-reiten-counterexample/arc-diagonal-core-compact.json
uv run python experiments/auslander-reiten-counterexample/prepare_arc_diagonal_core.py --verify data/auslander-reiten-counterexample/arc-diagonal-core-compact.json

uv run python experiments/auslander-reiten-counterexample/materialize_arc_building_blocks.py --verify data/auslander-reiten-counterexample/materialization-relative-complex.json

for n in 8 7 6 5; do
  uv run python experiments/auslander-reiten-counterexample/materialize_arc_graded_kernel.py --degree "$n" --socle --output "data/auslander-reiten-counterexample/arc-graded-cokernel-d$n.json"
done

uv run python experiments/auslander-reiten-counterexample/materialize_arc_graded_kernel.py --degree 5 --fifth --socle --save-actions --output data/auslander-reiten-counterexample/arc-graded-relative-kernel.json

# Optional finite-field pilot, not a characteristic-zero certificate:
uv run python experiments/auslander-reiten-counterexample/materialize_arc_graded_kernel.py --prime 101 --degree 5 --fifth --socle --save-actions --output data/auslander-reiten-counterexample/arc-graded-relative-kernel-f101.json
```

Inputs are the existing `factor-swap-core-corner.json`,
`tensor-first-core.json`, and `materialization-relative-complex.json`
under `data/auslander-reiten-counterexample/`. Regeneration is documented in
[the corner manifest](factor-swap-core-corner.md),
[the tensor-first manifest](tensor-first-core.md), and
[the building-block manifest](arc-materialization-building-blocks.md).
Output metadata records input hashes, field, backend version and scope.
The kernel outputs contain the grading labels, ungraded corner dimensions,
and all nonzero arrow coefficients as exact strings. The four tail outputs
record dimensions and socles; regenerate their actions with `--save-actions`
if needed. All seven new data files are local and ignored by Git.

The successful rational kernel output has 7,124,636 bytes and 106,566
nonzero action entries. Its SHA-256 is
`c1a71de386276ab50af29250a4124df75f3f38e9ca589437ffe6c525fcd005f9`.
The GF(101) output has 7,091,344 bytes and SHA-256
`2a18f65c6ec71cdbc603d97a7cf4b2bdf4b045f44cb7317ef9dc7b90d27b9615`.
The rational run took about 384 seconds before the subsequent optimization
that tests a socle vector before constructing an induced map. That
optimization was exercised in the 42-second modular run. A serialization
check confirms that all 106,566 rational sparse entries have valid shapes,
have denominators invertible modulo 101, and reduce entrywise to that modular
output. This is finite consistency evidence, not an independent mathematical
audit or a modular reconstruction of the rational result. Timing, timestamp
and allocator-dependent memory fields can change on regeneration.

The direct generic Hom calculation for the fifth envelope exceeded the
18-GiB process guard in a modular pilot. The successful route instead uses
Hom from the known external projectives and QPA linear kernels. Also,
QPA's global induced-cokernel convenience operation constructs full basis
vectors; the program calls that same operation on homogeneous vertex blocks
and checks the assembled module morphism. These are implementation choices,
not new algebraic obstructions. GAP was not used and no backend was changed.

## Remaining work

Subsequent progress is recorded in
[the equivariant materialization and compatible quotient](arc-equivariant-materialization.md):
that package supplies the branch extensions and final connecting action matrices.
The list below describes the boundary of this earlier checkpoint.

The final ARC presentation is **not complete**. Still required are the two
normalized branch extensions, compatible factor-interchange action, basic
corner, embedded 1980-dimensional quotient, and extraction of the resulting
bimodule generators and path relations. The diagonal presentation and the
relative kernel are now explicit, but neither determines those remaining
actions on its own. The 7708/110 record and its evidence status are unchanged;
no minimization or independent all-degree audit was undertaken.
