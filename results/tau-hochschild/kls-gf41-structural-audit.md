# KLS explicit-instance structural audit over `GF(41)`

Status: exploratory exact computation over one finite-field presentation; not a
characteristic-zero verdict and not a tau-Han certificate.

## Instance and conventions

The experiment constructs the Kong--Liu--Shen partial-resolution algebra from
the strong exceptional-collection algebra

```text
Gamma = End(O, O(E_1), ..., O(E_10), O(H), O(2H))
Lambda = Gamma tensor GF(41)[epsilon]/(epsilon^2)
A = End_Lambda(Lambda + Fold(O) + sum_i Fold(D_i) + Fold(F) + Fold(2F)).
```

For the main minimax symmetric presentation the tilting bundle is twisted by
`G=-18H+5 sum_i E_i`.  The ten affine points are chosen deterministically with
seed `260800177`:

```text
(33,31), (16,5), (18,36), (2,21), (11,26),
(15,21), (26,37), (21,32), (11,1), (39,19).
```

`Gamma` has dimension 105 and `Lambda` dimension 210.  The 13 folds have
dimensions

```text
604; 396 (ten times); 159; 669.
```

QPA performs all quotient-algebra, module-Hom, composition, kernel,
projective-resolution and approximation calculations.  Geometry-side code only
prepares exact fat-point linear systems and folding matrices.

- Engine: Python `qpa` binding from `QPA_rust_python` commit
  `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.
- Field: `GF(41)`.
- Modules: right modules; dualized modules are right modules over
  `Lambda^op`.
- Presentation: reversed exceptional-collection quiver in the experiment,
  tensor-product epsilon loops, and folded minimal right `Gamma`-projective
  resolutions.

## Exact finite-field findings

1. For every one of the 13 indecomposable `Lambda`-projective summands, the
   nonidentity dual-number endomorphism lies in `rad^2 End_Lambda(M)`.  A
   nonzero factorization through a folded exceptional summand was found at
   every vertex.  At `P_q`, every fold except `Fold(2F)` supplies such a
   factorization.  Thus none of the 13 evident epsilon maps is an arrow in the
   Gabriel quiver of this `A`.

2. On the right-`A` side, all six maps `P_h -> P_q` lie in `rad^2`, already by
   factorization through `Fold(F)`.  In the full 26-summand category,

   ```text
   dim Irr(Fold(F), P_q) = 1.
   ```

   A representative has kernel dimension vector

   ```text
   (20, 2,2,2,2,2,2,2,2,2,2, 0,0)
   ```

   and image vector

   ```text
   (12, 10,10,10,10,10,10,10,10,10,10, 6,1).
   ```

   Projective factorizations span 101 of the 102 dimensions of
   `Hom(Fold(F),P_q)`; none of `Fold(O)`, the ten `Fold(D_i)`, or `Fold(2F)`
   kills the remaining class.  The kernel has ordinary `Lambda`-top
   `(7,1,...,1,0,0)`, and its next ordinary `Lambda`-syzygy is
   `(14,0,...,0)`.

3. The preceding calculation resolves a **right** `A`-simple.  It is therefore
   opposite/co-plus-side evidence unless supplemented by the Peirce
   orientation.  It is not by itself a test of infinite `+` global dimension.

4. On dualizing all summands, `End(DM) ~= A^op`; right-simple calculations now
   resolve left `A`-simples, as required by the syzygy-return criterion.  For
   the `q` vertex, the apparent arrow

   ```text
   D Fold(F) -> D P_q
   ```

   survives if `Fold(F)` is the only exceptional fold present, but is in
   `rad^2` as soon as `D Fold(O)` is included.  The factorization rank is one in
   the one-dimensional ambient Hom space.  The next candidate
   `D Fold(O) -> D P_q` has ambient Hom dimension three.  A folded-chain
   argument now proves that later exceptional folds and radical self-maps have
   zero `q`-block, so none of them kills these classes.  The full irreducible
   quotient has dimension three.  The argument, including its
   characteristic-zero general-point scope, is recorded in
   `threads/tau-hochschild/notes/2026-08-04-174947-kls-q-arrow-chain-certificate.md`.

5. The construction depends on a legitimate but noncanonical tilting-bundle
   choice.  Twisting changes the folded modules and can change `A` and its
   `+` invariant.  For example, in the untwisted presentation
   `Fold(O)=S_o`; in the partial generator `Lambda+Fold(O)`, the unique map
   `Fold(O)->P_o` is injective with zero kernel.  The other twelve folds must be
   restored before drawing a conclusion about the full untwisted algebra.
   Results from different twists must not be combined into a verdict for one
   algebra.

6. For the minimax twist, the `P_q` multiplicities in the minimal
   `Gamma`-projective resolutions are `[3,0,0]` for `O`, `[2,0,0]` for every
   `D_i`, `[1,0,0,0]` for `F`, and `[0,0,0]` for `2F`.  Thus every `P_q`
   summand lies in degree zero.  Evaluating the three basis maps
   `P_q -> Fold(O)` gives a map

   ```text
   P_q -> Fold(O)^3
   ```

   with equal kernel and image vectors

   ```text
   (6,5,5,5,5,5,5,5,5,5,5,3,1)
   ```

   and cokernel vector

   ```text
   (414,127,127,127,127,127,127,127,127,127,127,60,8).
   ```

   Dualizing this map gives the first differential for the left `q`-simple
   after the `D Fold(F)` arrow is removed.  The cokernel is the fold of a
   rank-two vector bundle `V`, defined by

   ```text
   0 -> O(-16H+5 sum E_i) -> O^3 -> V -> 0.
   ```

   An exact base-point-free certificate plus a Chern-class argument proves
   that `V` contains none of Krah's thirteen exceptional line bundles; the
   folded complex is minimal, so it has no projective `Lambda` summand either.
   Hence the cokernel already has no `add(M)` summand.  See
   `threads/tau-hochschild/notes/2026-08-04-180054-kls-coevaluation-vector-bundle.md`.

7. The basic quiver has a single strongly connected component.  For every
   projective `P_v`, the central epsilon endomorphism factors nontrivially as
   `P_v -> Fold(L_i) -> P_v` through every exceptional fold (with the sole
   exception of `P_q` through `Fold(2F)`).  Thus every projective and every fold
   are connected in both directions by paths of irreducibles.  SCC reduction
   therefore does not shrink this example.  The all-Peirce-nonzero criterion
   also does not apply, because the acyclic ordering of the projective
   `Gamma`-summands leaves Peirce-zero ordered pairs.

8. Continuing the geometric right mutations reduces eventual left-`q` return
   to one phantom-membership test.  Put

   ```text
   Q = O_X(-16H+5 sum E_i) = O_X(F-K_X).
   ```

   If its total right mutation through
   `<O,D_1,...,D_10,F,2F>` is nonzero, the resulting folded phantom object
   gives an actually one-periodic eventual left syzygy whose `q` component is
   nonzero.  Hence `A` is then infinite `+`.  Equivalently, it remains to test
   whether `Q` belongs to the exceptional subcategory.  Additive invariants do
   not decide this: in `K_0(X)`,

   ```text
   [Q] = 3[O] - sum_i[D_i] + 12[F] - 4[2F],
   ```

   so the final phantom projection has zero class.  The reduction is proved in
   `threads/tau-hochschild/notes/2026-08-04-181616-kls-phantom-membership-reduction.md`.

## Reproduction

QPA preflight:

```text
UV_CACHE_DIR=/tmp/homological-uv-cache \
  uv run tools/research_preflight.py --profile qpa --json
```

Full fold and loop-factorization audit:

```text
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/tau-hochschild/kls-instance/build.py \
  --prime 41 --minimax-twist \
  --modules o,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,f,2f \
  --fold --loop-filter --quiet-resolutions
```

Right-side irreducible quotient (full exceptional generator):

```text
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/tau-hochschild/kls-instance/build.py \
  --prime 41 --minimax-twist \
  --modules o,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,f,2f \
  --fold --irr-pair n:f,p:q --quiet-resolutions
```

Dual-side factorization which kills `D Fold(F) -> D P_q`:

```text
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/tau-hochschild/kls-instance/build.py \
  --prime 41 --minimax-twist --modules o,f --fold \
  --dual-irr-pair n:f,p:q --quiet-resolutions
```

Three-map coevaluation controlling the next dual-side differential:

```text
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/tau-hochschild/kls-instance/build.py \
  --prime 41 --minimax-twist --modules o --fold \
  --coevaluation p:q,n:o --quiet-resolutions
```

The command prints the map and cokernel data.  Generic `add(M)` stripping is no
longer needed: the geometric argument proves that the cokernel has no such
summand.

Folded-complex `P_q` support certificate:

```text
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/tau-hochschild/kls-instance/build.py \
  --prime 41 --minimax-twist \
  --modules o,d1,d2,d3,d4,d5,d6,d7,d8,d9,d10,f,2f \
  --resolution-support q --quiet-resolutions
```

Base-point-free certificate for the coevaluation net:

```text
UV_CACHE_DIR=/tmp/homological-uv-cache uv run python \
  experiments/tau-hochschild/kls-instance/basepoint_probe.py
```

The recorded run used Singular 4.2.1.  It returns net dimension three, gcd
degree zero for the leading jets on all ten exceptional divisors, and unit
ideal after removal of the prescribed point components.

## Scope limits

- The module ranks are exact for the displayed `GF(41)` instance.  The
  base-point-free property is open in the point parameters, and the exact
  finite-field witness proves a nonempty general characteristic-zero locus.
- No full basic bound-quiver presentation of `A` is yet emitted.
- Eventual left-`q` return is now conditional on the explicit membership test
  `O_X(F-K_X) notin <O,D_i,F,2F>`.  That test is not yet decided.  Therefore
  this file neither proves nor refutes infinite `+` global dimension.
